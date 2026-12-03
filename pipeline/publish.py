"""Host a finished MP4 on the public `media` branch and print its permanent raw URL (md5-verified).
Usage: python3 pipeline/publish.py out/final.mp4 2026-12-03-topic-slug
Only MP4s go to the media branch. Never commit code, keys or notes there.
"""
import hashlib, os, shutil, subprocess, sys

src, name = sys.argv[1], sys.argv[2]
REPO = 'https://github.com/Yectv-ops/verified-markets'
MEDIA = '/tmp/vm-media'
def sh(*a, **k): return subprocess.run(a, check=True, text=True, capture_output=True, **k).stdout
if not os.path.isdir(MEDIA + '/.git'):
    sh('git', 'clone', '--depth', '1', '-b', 'media', REPO, MEDIA)
else:
    sh('git', '-C', MEDIA, 'pull', '--depth', '1', 'origin', 'media')
os.makedirs(MEDIA + '/videos', exist_ok=True)
dst = f'videos/{name}.mp4'
shutil.copy(src, f'{MEDIA}/{dst}')
sh('git', '-C', MEDIA, 'add', dst)
sh('git', '-C', MEDIA, '-c', 'user.name=Verified Markets bot', '-c', 'user.email=noreply@anthropic.com', 'commit', '-qm', f'media: {name}')
# Several scheduled runs can publish at the same time: on a rejected push, rebase onto the new tip and retry.
for attempt in range(4):
    try:
        sh('git', '-C', MEDIA, '-c', 'push.negotiate=true', 'push', 'origin', 'media')
        break
    except subprocess.CalledProcessError as e:
        if attempt == 3:
            sys.exit(f'push to media failed: {e.stderr[-400:]}')
        sh('git', '-C', MEDIA, 'fetch', '--depth', '5', 'origin', 'media')
        sh('git', '-C', MEDIA, '-c', 'user.name=Verified Markets bot', '-c', 'user.email=noreply@anthropic.com', 'rebase', 'origin/media')
url = f'https://raw.githubusercontent.com/Yectv-ops/verified-markets/media/{dst}'
local = hashlib.md5(open(src, 'rb').read()).hexdigest()
remote = hashlib.md5(subprocess.run(['curl', '-sL', url], capture_output=True).stdout).hexdigest()
if local != remote:
    sys.exit(f'MD5 mismatch: {local} vs {remote} (raw CDN may lag; retry in 30 s)')
print(url)
