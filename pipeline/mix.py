"""Mix the voice lines (placed at spec['starts']) with a very quiet ambient pad and loudness-normalise to -14 LUFS.
Usage: python3 pipeline/mix.py spec.json tts_dir out/mix.wav
"""
import json, os, subprocess, sys

spec = json.load(open(sys.argv[1])); tts = sys.argv[2]; out = sys.argv[3]
st, T = spec['starts'], spec['total']; n = len(st)
ins, fl = [], []
for i, s in enumerate(st):
    ins += ['-i', f'{tts}/l{i}.mp3']; ms = int(s * 1000)
    fl.append(f'[{i}]aresample=44100,adelay={ms}|{ms}[a{i}]')
ins += ['-f', 'lavfi', '-t', str(T), '-i', 'sine=f=110:sample_rate=44100',
        '-f', 'lavfi', '-t', str(T), '-i', 'sine=f=164.81:sample_rate=44100',
        '-f', 'lavfi', '-t', str(T), '-i', 'anoisesrc=color=pink:amplitude=0.3:seed=3:sample_rate=44100']
mix = ''.join(f'[a{i}]' for i in range(n))
fc = ';'.join(fl) + (f';{mix}amix=inputs={n}:normalize=0,aformat=channel_layouts=mono,highpass=f=70,'
                    f'acompressor=threshold=-18dB:ratio=2.5:attack=5:release=90,apad=whole_dur={T}[v];')
fc += (f'[{n}][{n+1}]amix=inputs=2,volume=0.05,tremolo=f=0.2:d=0.3[pad];[{n+2}]lowpass=f=900,highpass=f=120,volume=0.04[air];'
       f'[pad][air]amix=inputs=2:normalize=0,afade=t=in:d=1.5,afade=t=out:st={T-2}:d=2[bg];')
fc += f'[v][bg]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,atrim=0:{T}[out]'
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
