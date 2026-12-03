"""Final QA: transcribe the finished video/mix with ElevenLabs speech-to-text (scribe_v1) and compare with the approved script.
Usage: ELEVEN_KEY=... python3 pipeline/stt_check.py out/final.mp4 lines.json
Prints the transcript, a word-level similarity score and every mismatch. Numbers must match: check the printed diff by eye.
Exit code 1 if similarity < 0.93 or a number in the script is missing from the transcript.
"""
import difflib, json, os, re, subprocess, sys

media, lines_path = sys.argv[1], sys.argv[2]
key = os.environ['ELEVEN_KEY']
r = subprocess.run(['curl', '-s', '-m', '180', '-H', f'xi-api-key: {key}', '-F', 'model_id=scribe_v1',
                    '-F', 'language_code=en', '-F', f'file=@{media}', 'https://api.elevenlabs.io/v1/speech-to-text'],
                   capture_output=True, text=True)
d = json.loads(r.stdout)
if 'text' not in d:
    sys.exit(f'STT failed: {r.stdout[:300]}')
said = d['text']
script = ' '.join(json.load(open(lines_path)))

def norm(s):
    s = s.lower().replace(',', '').replace('$', ' dollars ').replace('%', ' percent ')
    return re.findall(r"[a-z0-9.']+", s)

a, b = norm(script), norm(said)
ratio = difflib.SequenceMatcher(None, a, b).ratio()
print('TRANSCRIPT:', said, '\n')
print(f'similarity {ratio:.3f}')
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
    if op != 'equal':
        print(f'  {op}: script "{" ".join(a[i1:i2])}" | heard "{" ".join(b[j1:j2])}"')
nums = set(re.findall(r'\d+(?:\.\d+)?', script.replace(',', '')))
heard = set(re.findall(r'\d+(?:\.\d+)?', said.replace(',', '')))
missing = sorted(nums - heard)
if missing:
    print('numbers in script not found as digits in transcript (check if spoken as words):', missing)
sys.exit(1 if ratio < 0.93 or missing else 0)
