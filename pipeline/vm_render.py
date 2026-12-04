"""Verified Markets renderer: Sekine-style calm cinematic edit adapted to finance.
Usage: python3 vm_render.py spec.json out.mp4
spec: {"total":s, "date_badge":str, "segments":[{clip,clip_start,t0,t1,card:{...}}],
       "words":[{"w":str,"t0":s,"t1":s,"line":i}], "sources":[{"t0","t1","text"}]}
"""
import json, sys, subprocess, math
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
F = 'fonts/'
GREEN, RED, GOLD, WHITE, MUTED = (46, 204, 113), (235, 77, 75), (255, 209, 102), (255, 255, 255), (170, 182, 196)
spec = json.load(open(sys.argv[1])); OUT = sys.argv[2]
TOTAL = spec['total']
if spec.get('accent'): GOLD = tuple(spec['accent'])

def font(name, size): return ImageFont.truetype(F + name, size)
FT = {k: font(*v) for k, v in {
    'badge': ('Poppins-SemiBold.ttf', 30), 'cap': ('Poppins-Bold.ttf', 60), 'src': ('Poppins-SemiBold.ttf', 28),
    'h1': ('Poppins-Bold.ttf', 84), 'h2': ('Poppins-Bold.ttf', 56), 'lab': ('Poppins-SemiBold.ttf', 36),
    'num': ('IBMPlexMono-Bold.ttf', 96), 'numS': ('IBMPlexMono-SemiBold.ttf', 50), 'axis': ('IBMPlexMono-SemiBold.ttf', 26)}.items()}

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def env(t, a, b, fi=0.35, fo=0.35):
    if t < a or t > b: return 0.0
    return max(0, min(1, (t - a) / fi, (b - t) / fo))

def tri(d, cx, cy, s, up, fill):
    pts = [(cx, cy - s), (cx - s, cy + s * .8), (cx + s, cy + s * .8)] if up else [(cx, cy + s), (cx - s, cy - s * .8), (cx + s, cy - s * .8)]
    d.polygon(pts, fill=fill)

def check_icon(d, x, y, r, col=GREEN):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.line([(x - r * .45, y), (x - r * .1, y + r * .38), (x + r * .5, y - r * .38)], fill=(10, 20, 30), width=max(3, int(r * .28)), joint='curve')

def panel(d, box, a=200):
    d.rounded_rectangle(box, radius=28, fill=(8, 16, 28, a), outline=(255, 255, 255, 40), width=2)

def text_c(d, y, s, f, fill, cx=W // 2, stroke=0):
    w = d.textlength(s, font=f); d.text((cx - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))

# ---------- cards (drawn on transparent RGBA layer, local time p in seconds since card start) ----------
def card_hook(d, c, p):
    a = ease(p / 0.5)
    y0 = 640 + (1 - a) * 40
    panel(d, (90, y0 - 40, 990, y0 + 380), int(190 * a))
    tri(d, 175, y0 + 62, 30, True, GREEN + (int(255 * a),))
    d.text((225, y0 + 8), c['up'], font=FT['h2'], fill=GREEN + (int(255 * a),))
    b = ease((p - 0.5) / 0.5)
    tri(d, 175, y0 + 222, 30, False, RED + (int(255 * b),))
    d.text((225, y0 + 168), c['down'], font=FT['h2'], fill=RED + (int(255 * b),))

def card_chart(d, c, p):
    a = ease(p / 0.4)
    x0, x1, y0, y1 = 150, 930, 600, 1120
    panel(d, (80, 470, 1000, 1250), int(200 * a))
    d.text((120, 500), c['title'], font=FT['lab'], fill=MUTED + (int(255 * a),))
    vals = c['values']; lo, hi = min(vals), max(vals); pad = (hi - lo) * .15; lo -= pad; hi += pad
    pts = [(x0 + i * (x1 - x0) / (len(vals) - 1), y1 - (v - lo) / (hi - lo) * (y1 - y0)) for i, v in enumerate(vals)]
    for gy in range(4):
        yy = y0 + gy * (y1 - y0) / 3; d.line([(x0, yy), (x1, yy)], fill=(255, 255, 255, int(28 * a)), width=1)
    prog = ease((p - 0.3) / 1.6) * (len(pts) - 1)
    k = int(prog); fr = prog - k
    drawn = pts[:k + 1] + ([(pts[k][0] + (pts[k + 1][0] - pts[k][0]) * fr, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * fr)] if k < len(pts) - 1 else [])
    LC = RED if c.get('down') else GREEN  # optional 'down': true draws a falling series in red
    if len(drawn) > 1: d.line(drawn, fill=LC + (255,), width=8, joint='curve')
    for i, (x, y) in enumerate(pts[:k + 1]):
        r = 11 if i == len(pts) - 1 else 7
        d.ellipse((x - r, y - r, x + r, y + r), fill=LC + (255,) if i else MUTED + (255,))
        if i > 0 and c.get('number_steps'):
            d.text((x - 9, y - 52), str(i), font=FT['axis'], fill=WHITE + (int(220 * a),))
    for i, lab in enumerate(c['labels']):
        if lab: d.text((pts[i][0] - d.textlength(lab, font=FT['axis']) / 2, y1 + 22), lab, font=FT['axis'], fill=MUTED + (int(230 * a),))
    b = ease((p - 1.9) / 0.5)
    if b > 0:
        d.text((120, 1170), c['close'], font=FT['numS'], fill=WHITE + (int(255 * b),))
        cw = d.textlength(c['change'], font=FT['numS'])
        d.text((960 - cw, 1170), c['change'], font=FT['numS'], fill=LC + (int(255 * b),))

def card_quotes(d, c, p):
    for j, q in enumerate(c['rows']):
        a = ease((p - j * 0.45) / 0.5); y = 560 + j * 330 + (1 - a) * 30
        panel(d, (90, y, 990, y + 290), int(200 * a))
        d.text((140, y + 32), q['name'], font=FT['lab'], fill=MUTED + (int(255 * a),))
        d.text((140, y + 90), count_str(q['value'], p - j * 0.45), font=FT['num'], fill=WHITE + (int(255 * a),))
        col = GREEN if q['up'] else RED
        cw = d.textlength(q['change'], font=FT['numS'])
        if q['change'] and q.get('arrow', True): tri(d, 940 - cw - 34, y + 62, 18, q['up'], col + (int(255 * a),))
        d.text((945 - cw, y + 28), count_str(q['change'], p - j * 0.45), font=FT['numS'], fill=col + (int(255 * a),))

def card_stock(d, c, p):
    a = ease(p / 0.5); y = 620 + (1 - a) * 30
    panel(d, (90, y, 990, y + 420), int(205 * a))
    d.text((140, y + 36), c['name'], font=FT['lab'], fill=MUTED + (int(255 * a),))
    tri(d, 170, y + 175, 30, c['up'], (GREEN if c['up'] else RED) + (int(255 * a),))
    d.text((222, y + 112), c['move'], font=FT['h1'], fill=(GREEN if c['up'] else RED) + (int(255 * a),))
    b = ease((p - 0.6) / 0.5)
    for i, ln in enumerate(c.get('note', [])):
        d.text((140, y + 262 + i * 52), ln, font=FT['lab'], fill=WHITE + (int(235 * b),))

def card_text(d, c, p):
    a = ease(p / 0.5); y = 680 + (1 - a) * 30
    panel(d, (90, y, 990, y + 120 + 96 * len(c['lines'])), int(195 * a))
    d.text((140, y + 36), c['kicker'], font=FT['lab'], fill=GOLD + (int(255 * a),))
    for i, ln in enumerate(c['lines']):
        b = ease((p - 0.3 - i * 0.35) / 0.5)
        d.text((140, y + 100 + i * 96), ln, font=FT['h2'], fill=WHITE + (int(255 * b),))

def card_end(d, c, p):
    a = ease(p / 0.6)
    check_icon(d, W // 2, 690, 62, GREEN + (int(255 * a),))
    text_c(d, 790, 'VERIFIED MARKETS', FT['h2'], WHITE + (int(255 * a),))
    b = ease((p - 0.5) / 0.6)
    text_c(d, 880, c.get('tag', 'Every number, checked.'), FT['lab'], GOLD + (int(255 * b),))
    text_c(d, 950, 'Not financial advice.', FT['src'], MUTED + (int(255 * b),))

def wrap(d, text, f, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out

def card_tribute(d, c, p):
    a = ease(p / 0.5)
    text_c(d, 660, c['name'], FT['h1'], WHITE + (int(255 * a),))
    b = ease((p - 0.25) / 0.5)
    text_c(d, 770, c['years'], FT['numS'], GOLD + (int(255 * b),))
    d.line([(W // 2 - 140, 860), (W // 2 + 140, 860)], fill=(255, 255, 255, int(90 * b)), width=2)
    cc = ease((p - 0.5) / 0.5)
    for i, ln in enumerate(c.get('sub', [])):
        text_c(d, 890 + i * 50, ln, FT['lab'], MUTED + (int(240 * cc),))

def card_quote(d, c, p):
    a = ease(p / 0.5)
    f = font('Poppins-Bold.ttf', 60)
    lines = wrap(d, c['text'], f, 820)
    h = 90 + len(lines) * 78 + 120
    y = 560 + (1 - a) * 30
    panel(d, (90, y, 990, y + h), int(195 * a))
    d.text((130, y - 10), '\u201c', font=font('Poppins-Bold.ttf', 150), fill=GOLD + (int(255 * a),))
    for i, ln in enumerate(lines):
        b = ease((p - 0.2 - i * 0.12) / 0.4)
        d.text((140, y + 90 + i * 78), ln, font=f, fill=WHITE + (int(255 * b),))
    b = ease((p - 0.8) / 0.5)
    d.text((140, y + h - 90), c['by'], font=FT['src'], fill=MUTED + (int(240 * b),))

import re
def count_str(sv, p, dur=0.6):
    # numbers in the string count up to their final value within `dur` seconds (rule h); final text is exact
    k = ease(p / dur)
    if k >= 1: return sv
    def rep(m):
        txt = m.group(0); dec = len(txt.split('.')[1]) if '.' in txt else 0
        v = float(txt.replace(',', '')) * k
        return f'{v:,.{dec}f}' if ',' in txt else f'{v:.{dec}f}'
    return re.sub(r'\d[\d,]*(?:\.\d+)?', rep, sv)

def card_big(d, c, p):
    # hook card: finished at p=0 when c['p0'] is set (frame 0 = thumbnail), gentle drift afterwards
    p = p + c.get('p0', 0)
    a = ease(p / 0.4); y = 560 + (1 - a) * 30 - min(p, 6) * 4
    col = RED if not c.get('up') else GREEN
    panel(d, (80, y, 1000, y + 640), int(215 * a))
    d.text((130, y + 40), c['kicker'], font=FT['lab'], fill=GOLD + (int(255 * a),))
    fbig = font('Poppins-Bold.ttf', 132)
    d.text((126, y + 100), c['name'], font=fbig, fill=WHITE + (int(255 * a),))
    fm = font('IBMPlexMono-Bold.ttf', 150)
    tri(d, 185, y + 375, 44, bool(c.get('up')), col + (int(255 * a),))
    d.text((260, y + 268), count_str(c['move'], p), font=fm, fill=col + (int(255 * a),))
    for i, ln in enumerate(c.get('sub', [])):
        d.text((130, y + 480 + i * 56), ln, font=FT['h2'], fill=WHITE + (int(235 * a),))

CARDS = dict(big=card_big, tribute=card_tribute, quote=card_quote, hook=card_hook, chart=card_chart, quotes=card_quotes, stock=card_stock, text=card_text, end=card_end)

# ---------- captions ----------
def cap_chunks(ch):
    # display window per chunk: from up to cap_lead s before its first word (never before the previous chunk ends)
    # to 0.15 s after its last word (min 0.4 s), never past the next chunk's start. Shared with captions_srt.py.
    raw = [(c[0]['t0'], c[-1]['t1'], c) for c in ch]; out = []; prev_end = 0.0
    for i, (a, b, c) in enumerate(raw):
        nxt = raw[i + 1][0] - spec.get('cap_lead', 0.05) if i + 1 < len(raw) else b + 0.6
        end = max(min(max(b + 0.15, a + 0.4), nxt), b)
        st = max(prev_end, a - spec.get('cap_lead', 0.05), 0.0)
        out.append((a, b, c, st, end)); prev_end = end
    return out
words = spec['words']
def caption_layer(d, t):
    # group words into chunks of <=4 words within the same line
    if not hasattr(caption_layer, 'chunks'):
        ch, cur = [], []
        for w in words:
            if cur and (len(cur) >= spec.get('cap_max_words', 4) or w['line'] != cur[-1]['line'] or cur[-1]['w'][-1] in '.,?!'
                        or sum(len(x['w']) + 1 for x in cur) + len(w['w']) > spec.get('cap_max_chars', 28)):  # keep chunks inside 1080 px
                ch.append(cur); cur = []
            cur.append(w)
        if cur: ch.append(cur)
        caption_layer.chunks = cap_chunks(ch)
    for a, b, c, st, end in caption_layer.chunks:
        if st <= t < end:
            f = FT['cap']; sp = d.textlength(' ', font=f)
            ws = [x['w'] for x in c]; tw = sum(d.textlength(x, font=f) for x in ws) + sp * (len(ws) - 1)
            x = W / 2 - tw / 2; y = 1360
            for wd in c:
                col = GOLD if wd['t0'] - 0.03 <= t < wd['t1'] + 0.05 else WHITE
                d.text((x, y), wd['w'], font=f, fill=col + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 255))
                x += d.textlength(wd['w'], font=f) + sp
            break

# ---------- background ----------
caps = {}
LASTF, LASTIMG = {}, {}
def clip_frame(seg, t):
    path = seg['clip']
    if path not in caps: caps[path] = cv2.VideoCapture(path)
    cap = caps[path]
    fps = cap.get(cv2.CAP_PROP_FPS) or 30; n = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    local = seg.get('clip_start', 0) + (t - seg['t0']) * seg.get('speed', 1.0)
    fi = int(local * fps) % max(1, int(n))
    last = LASTF.get(path, -10)
    if fi == last:
        fr = LASTIMG[path].copy(); ok = True
    elif fi == last + 1:
        ok, fr = cap.read()
    else:
        cap.set(cv2.CAP_PROP_POS_FRAMES, fi); ok, fr = cap.read()
    if ok: LASTF[path] = fi; LASTIMG[path] = fr
    if not ok: cap.set(cv2.CAP_PROP_POS_FRAMES, 0); ok, fr = cap.read()
    h, w = fr.shape[:2]
    prog = (t - seg['t0']) / max(0.1, seg['t1'] - seg['t0'])
    z = 1.0 + 0.07 * prog
    sc = max(W / w, H / h) * z
    fr = cv2.resize(fr, (int(w * sc) + 2, int(h * sc) + 2), interpolation=cv2.INTER_LINEAR)
    hh, ww = fr.shape[:2]; x0 = (ww - W) // 2 + int(seg.get('pan', 0) * prog); y0 = (hh - H) // 2
    x0 = max(0, min(ww - W, x0))
    y0 = max(0, min(hh - H, y0))
    out = fr[y0:y0 + H, x0:x0 + W]
    if out.shape[0] != H or out.shape[1] != W:
        out = cv2.resize(fr, (W, H), interpolation=cv2.INTER_LINEAR)
    return out.astype(np.float32) / 255.0

yy, xx = np.mgrid[0:H, 0:W]
VIG = np.clip(1 - 0.6 * (((xx - W / 2) / (W / 1.25)) ** 2 + ((yy - H / 2) / (H / 1.35)) ** 2), 0.3, 1)[..., None].astype(np.float32)
GRADE = np.array(spec.get('grade', [1.05, 0.98, 0.86]), np.float32)  # BGR: default cool navy-teal

def bg(t):
    fr = None
    for s in spec['segments']:
        if s['t0'] - 0.5 <= t <= s['t1']:
            cur = clip_frame(s, t)
            if fr is None: fr = cur
            else:
                a = ease((t - (s['t0'] - 0.5)) / 0.5); fr = fr * (1 - a) + cur * a
    gray = fr.mean(axis=2, keepdims=True)
    fr = (fr * 0.7 + gray * 0.3) * GRADE * 0.55 * VIG
    return fr

def overlay(t):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img, 'RGBA')
    # top badge
    check_icon(d, 112, 252, 20); d.text((144, 232), 'VERIFIED MARKETS', font=FT['badge'], fill=WHITE + (235,))
    bw = d.textlength(spec['date_badge'], font=FT['badge']); d.text((W - 90 - bw, 232), spec['date_badge'], font=FT['badge'], fill=MUTED + (235,))
    d.line([(90, 296), (W - 90, 296)], fill=(255, 255, 255, 50), width=2)
    for s in spec['segments']:
        c = s.get('card')
        if c and s['t0'] <= t <= s['t1']:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay, 'RGBA')
            CARDS[c['type']](ld, c, t - s['t0'])
            if spec.get('drift'):
                pp = t - s['t0']; sc = 1.0 + 0.025 * min(1, pp / max(0.1, s['t1'] - s['t0']))
                if c['type'] != 'big' or pp > 0:
                    lw, lh = int(W * sc), int(H * sc)
                    lay = lay.resize((lw, lh), Image.BILINEAR).crop(((lw - W) // 2, (lh - H) // 2, (lw - W) // 2 + W, (lh - H) // 2 + H))
            fo = env(t, s['t0'], s['t1'], 0.01, 0.35) if not c.get('p0') else min(1.0, max(0.0, (s['t1'] - t) / 0.35))
            if fo < 1: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * fo)))
            img = Image.alpha_composite(img, lay); d = ImageDraw.Draw(img, 'RGBA')
    caption_layer(d, t)
    for s in spec.get('sources', []):
        a = env(t, s['t0'], s['t1'])
        if a > 0: text_c(d, 1540, s['text'], FT['src'], MUTED + (int(230 * a),))
    return np.array(img).astype(np.float32) / 255.0

if len(sys.argv) > 3:
    for ts in sys.argv[3].split(','):
        t = float(ts); fr = bg(t); ov = overlay(t); a = ov[..., 3:4]
        fr = fr * (1 - a) + ov[..., :3][..., ::-1] * a
        cv2.imwrite(f'out/prev_{ts}.png', cv2.resize((np.clip(fr,0,1)*255).astype(np.uint8), (360, 640)))
    sys.exit(0)
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                       '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
N = int(TOTAL * FPS)
for n in range(N):
    t = n / FPS
    fr = bg(t); ov = overlay(t)
    a = ov[..., 3:4]; fr = fr * (1 - a) + ov[..., :3][..., ::-1] * a
    g = min(1, 1 if spec.get('no_fade_in') else t / 0.3, 1 if spec.get('no_fade_out') else (TOTAL - t) / 0.5)
    ff.stdin.write((np.clip(fr * g, 0, 1) * 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print('rendered', N, 'frames')
