"""Mix the voice lines (placed at spec['starts']) with a music bed (or fallback pad) and optional sound effects,
then loudness-normalise to -14 LUFS (two passes).
Usage: python3 pipeline/mix.py spec.json tts_dir out/mix.wav

Optional spec keys:
  music: path to an instrumental bed (e.g. assets/audio/music/vm_bed_1.mp3). Mixed ~22 dB under the voice,
         fade in 0.3 s / out 1 s, trimmed to length. If missing or the file does not exist, the quiet synthesized pad is used.
  sfx:   [{"file": "sfx/whoosh_soft.wav", "t": 3.0, "db": -22}, ...]  (db = gain applied to the effect file;
         effects are peak -1 dBFS, so -20..-26 keeps them well under the voice. Never place one over a key spoken number.)
"""
import json, os, subprocess, sys

spec = json.load(open(sys.argv[1])); tts = sys.argv[2]; out = sys.argv[3]
st, T = spec['starts'], spec['total']; n = len(st)
ins, fl = [], []
for i, s in enumerate(st):
    ins += ['-i', f'{tts}/l{i}.mp3']; ms = int(s * 1000)
    fl.append(f'[{i}]aresample=44100,adelay={ms}|{ms}[a{i}]')
mix = ''.join(f'[a{i}]' for i in range(n))
fc = ';'.join(fl) + (f';{mix}amix=inputs={n}:normalize=0,aformat=channel_layouts=mono,highpass=f=70,'
                    f'acompressor=threshold=-18dB:ratio=2.5:attack=5:release=90,apad=whole_dur={T}[v];')
k = n
music = spec.get('music')
if music and os.path.exists(music):
    ins += ['-stream_loop', '-1', '-i', music]
    fc += (f'[{k}]aresample=44100,aformat=channel_layouts=mono,atrim=0:{T},volume=-22dB,'
           f'afade=t=in:d=0.3,afade=t=out:st={T-1}:d=1[bg];')
    k += 1
else:
    ins += ['-f', 'lavfi', '-t', str(T), '-i', 'sine=f=110:sample_rate=44100',
            '-f', 'lavfi', '-t', str(T), '-i', 'sine=f=164.81:sample_rate=44100',
            '-f', 'lavfi', '-t', str(T), '-i', 'anoisesrc=color=pink:amplitude=0.3:seed=3:sample_rate=44100']
    fc += (f'[{k}][{k+1}]amix=inputs=2,volume=0.05,tremolo=f=0.2:d=0.3[pad];[{k+2}]lowpass=f=900,highpass=f=120,volume=0.04[air];'
           f'[pad][air]amix=inputs=2:normalize=0,afade=t=in:d=1.5,afade=t=out:st={T-2}:d=2[bg];')
    k += 3
fx = spec.get('sfx', [])
layers = '[v][bg]'
if fx:
    for j, e in enumerate(fx):
        ins += ['-i', e['file']]; ms = int(e['t'] * 1000)
        fc += f'[{k}]aresample=44100,aformat=channel_layouts=mono,volume={e.get("db", -22)}dB,adelay={ms}|{ms}[x{j}];'
        k += 1
    fc += ''.join(f'[x{j}]' for j in range(len(fx))) + f'amix=inputs={len(fx)}:normalize=0,apad=whole_dur={T}[fx];'
    layers += '[fx]'
fc += f'{layers}amix=inputs={2 + bool(fx)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,atrim=0:{T}[out]'
raw = out + '.pre.wav'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', fc, '-map', '[out]', '-ar', '44100', '-ac', '2', raw], check=True)
# Second, linear loudnorm pass with measured values: single-pass dynamic loudnorm lands ~1.5 LU short of -14.
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
j = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', af, '-ar', '44100', '-ac', '2', out], check=True)
os.remove(raw)
print('mixed', out)
