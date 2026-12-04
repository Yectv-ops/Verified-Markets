"""Write the renderer's caption chunks (same chunking and timing as vm_render.py) to an SRT and report reading speed.
Usage: python3 pipeline/captions_srt.py spec.json out/captions.srt   -> prints chunks above 20 characters/second."""
import json, sys
spec = json.load(open(sys.argv[1])); words = spec['words']
MAXC, MAXW = spec.get('cap_max_chars', 28), spec.get('cap_max_words', 4)
ch, cur = [], []
for w in words:
    if cur and (len(cur) >= MAXW or w['line'] != cur[-1]['line'] or cur[-1]['w'][-1] in '.,?!'
                or sum(len(x['w']) + 1 for x in cur) + len(w['w']) > MAXC):
        ch.append(cur); cur = []
    cur.append(w)
if cur: ch.append(cur)
raw = [(c[0]['t0'], c[-1]['t1'], c) for c in ch]; rows = []; prev_end = 0.0
for i, (a, b, c) in enumerate(raw):
    nxt = raw[i + 1][0] - spec.get('cap_lead', 0.05) if i + 1 < len(raw) else b + 0.6
    end = max(min(max(b + 0.15, a + 0.4), nxt), b)
    st = max(prev_end, a - spec.get('cap_lead', 0.05), 0.0)
    rows.append((st, end, ' '.join(x['w'] for x in c))); prev_end = end
def ts(t): return f'{int(t // 3600):02}:{int(t % 3600 // 60):02}:{int(t % 60):02},{int(round((t % 1) * 1000)) % 1000:03}'
open(sys.argv[2], 'w').write('\n'.join(f'{i + 1}\n{ts(a)} --> {ts(b)}\n{t}\n' for i, (a, b, t) in enumerate(rows)))
cps = [(i + 1, t, round(len(t) / (b - a), 1)) for i, (a, b, t) in enumerate(rows)]
print(len(rows), 'chunks; max cps', max(c[2] for c in cps), '; >20 cps:', [c for c in cps if c[2] > 20])
