"""Prune old videos from the public `media` branch so the repo stays small.
Keeps every video whose file name starts with a date (YYYY-MM-DD) within the last KEEP_DAYS days,
plus any file listed with --keep (e.g. the raw URLs of Buffer posts that are still scheduled).
Rewrites `media` as a single fresh commit and force-pushes it (old history is dropped, so the space is really freed).
Run ONLY after checking Buffer: every pruned video must already be status "sent".
Usage: python3 pipeline/prune_media.py [--days 7] [--keep videos/x.mp4 ...] [--dry-run]
"""
import argparse, datetime, os, shutil, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument('--days', type=int, default=7)
ap.add_argument('--keep', nargs='*', default=[])
ap.add_argument('--dry-run', action='store_true')
a = ap.parse_args()
REPO = 'https://github.com/Yectv-ops/verified-markets'
D = '/tmp/vm-media-prune'
def sh(*c, **k): return subprocess.run(c, check=True, text=True, capture_output=True, **k).stdout
shutil.rmtree(D, ignore_errors=True)
sh('git', 'clone', '--depth', '1', '-b', 'media', REPO, D)
cut = datetime.date.today() - datetime.timedelta(days=a.days)
keep, drop = [], []
for f in sorted(os.listdir(f'{D}/videos')):
    p = f'videos/{f}'
    try: d = datetime.date.fromisoformat(f[:10])
    except ValueError: d = datetime.date.today()   # undated files are kept
    (keep if d >= cut or p in a.keep or f in a.keep else drop).append(p)
size = sum(os.path.getsize(f'{D}/{p}') for p in drop) / 1e6
print(f'keep {len(keep)}, drop {len(drop)} ({size:.0f} MB)')
for p in drop: print('  drop', p)
if a.dry_run or not drop: sys.exit(0)
for p in drop: os.remove(f'{D}/{p}')
sh('git', '-C', D, 'checkout', '--orphan', 'media-new')
sh('git', '-C', D, 'add', '-A')
sh('git', '-C', D, '-c', 'user.name=Verified Markets bot', '-c', 'user.email=noreply@anthropic.com', 'commit', '-qm',
   f'media: keep last {a.days} days ({len(keep)} videos)')
sh('git', '-C', D, 'push', '--force', 'origin', 'media-new:media')
print('pruned; media branch now holds', len(keep), 'videos')
