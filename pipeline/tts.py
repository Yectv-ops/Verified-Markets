"""ElevenLabs TTS with word timings. Usage: python3 tts.py lines.json outdir
lines.json: ["sentence 1", "sentence 2", ...]  (key from env ELEVEN_KEY, voice from env VOICE_ID)
Writes outdir/l{i}.mp3 and outdir/words.json ([{w,t0,t1,line}] relative to each line start) and durations."""
import json, os, sys, base64, subprocess
key, voice = os.environ['ELEVEN_KEY'], os.environ.get('VOICE_ID', 'Dslrhjl3ZpzrctukrQSN')
lines = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
res = []
for i, text in enumerate(lines):
    body = {"text": text, "model_id": "eleven_multilingual_v2", "apply_text_normalization": "on",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.0, "use_speaker_boost": True, "speed": float(os.environ.get("SPEED", "1.0"))}}
    if i: body["previous_text"] = lines[i - 1]
    if i + 1 < len(lines): body["next_text"] = lines[i + 1]
    r = subprocess.run(['curl', '-s', '-m', '90', '-H', f'xi-api-key: {key}', '-H', 'Content-Type: application/json',
                        '-d', json.dumps(body), f'https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128'],
                       capture_output=True, text=True)
    d = json.loads(r.stdout)
    if 'audio_base64' not in d: sys.exit(f'TTS failed line {i}: {r.stdout[:300]}')
    open(f'{out}/l{i}.mp3', 'wb').write(base64.b64decode(d['audio_base64']))
    al = d.get('normalized_alignment') if False else d['alignment']
    ch, st, en = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
    words, cur, t0 = [], '', None
    for c, a, b in zip(ch, st, en):
        if c.isspace():
            if cur: words.append({'w': cur, 't0': t0, 't1': last, 'line': i}); cur = ''
            continue
        if not cur: t0 = a
        cur += c; last = b
    if cur: words.append({'w': cur, 't0': t0, 't1': last, 'line': i})
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{out}/l{i}.mp3'], capture_output=True, text=True).stdout)
    res.append({'line': i, 'dur': dur, 'words': words})
    print(i, round(dur, 2), ' '.join(w['w'] for w in words))
json.dump(res, open(f'{out}/words.json', 'w'), indent=1)
