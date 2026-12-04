"""ElevenLabs TTS with word timings. Usage: python3 tts.py lines.json outdir
lines.json: ["sentence 1", "sentence 2", ...]  (key from env ELEVEN_KEY, voice from env VOICE_ID)
Writes outdir/l{i}.mp3 and outdir/words.json ([{w,t0,t1,line}] relative to each line start) and durations.

Env:
  SPEED  speech speed (default 1.0; the channel uses 1.15).
  MODEL  eleven_multilingual_v2 (default) or eleven_v4 (A/B test, see CLAUDE.md section 7).
         eleven_v4 accepts only stability/similarity_boost (no style/speed), so with v4 the speed is applied
         afterwards with ffmpeg atempo and the word timings are scaled to match. If a v4 request fails, that line
         falls back to eleven_multilingual_v2 automatically and the fallback is printed and recorded in words.json."""
import json, os, sys, base64, subprocess
key, voice = os.environ['ELEVEN_KEY'], os.environ.get('VOICE_ID', 'Dslrhjl3ZpzrctukrQSN')
MODEL = os.environ.get('MODEL', 'eleven_multilingual_v2')
SPEED = float(os.environ.get('SPEED', '1.0'))
lines = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)


def request(text, i, model):
    if model == 'eleven_v4':
        vs = {"stability": 0.5, "similarity_boost": 0.8}
    else:
        vs = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.0, "use_speaker_boost": True, "speed": SPEED}
    body = {"text": text, "model_id": model, "apply_text_normalization": "on", "voice_settings": vs}
    if i: body["previous_text"] = lines[i - 1]
    if i + 1 < len(lines): body["next_text"] = lines[i + 1]
    r = subprocess.run(['curl', '-s', '-m', '90', '-H', f'xi-api-key: {key}', '-H', 'Content-Type: application/json',
                        '-d', json.dumps(body), f'https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128'],
                       capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
    except ValueError:
        d = {}
    return d, r.stdout


res = []
for i, text in enumerate(lines):
    model = MODEL
    d, raw = request(text, i, model)
    if 'audio_base64' not in d and model != 'eleven_multilingual_v2':
        print(f'line {i}: {model} failed ({raw[:200]}); falling back to eleven_multilingual_v2')
        model = 'eleven_multilingual_v2'
        d, raw = request(text, i, model)
    if 'audio_base64' not in d: sys.exit(f'TTS failed line {i}: {raw[:300]}')
    mp3 = f'{out}/l{i}.mp3'
    open(mp3, 'wb').write(base64.b64decode(d['audio_base64']))
    # v4 has no speed setting: speed the audio up afterwards and scale the timings by the same factor.
    scale = 1.0
    if model == 'eleven_v4' and abs(SPEED - 1.0) > 1e-3:
        tmp = f'{out}/l{i}_raw.mp3'
        os.replace(mp3, tmp)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-filter:a', f'atempo={SPEED}', '-c:a', 'libmp3lame',
                        '-b:a', '128k', mp3], check=True)
        os.remove(tmp)
        scale = 1.0 / SPEED
    al = d['alignment']
    ch, st, en = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
    words, cur, t0, last = [], '', None, 0.0
    for c, a, b in zip(ch, st, en):
        if c.isspace():
            if cur: words.append({'w': cur, 't0': round(t0 * scale, 3), 't1': round(last * scale, 3), 'line': i}); cur = ''
            continue
        if not cur: t0 = a
        cur += c; last = b
    if cur: words.append({'w': cur, 't0': round(t0 * scale, 3), 't1': round(last * scale, 3), 'line': i})
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3],
                               capture_output=True, text=True).stdout)
    res.append({'line': i, 'dur': dur, 'model': model, 'words': words})
    print(i, model, round(dur, 2), ' '.join(w['w'] for w in words))
json.dump(res, open(f'{out}/words.json', 'w'), indent=1)
