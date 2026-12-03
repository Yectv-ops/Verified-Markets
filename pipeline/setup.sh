#!/usr/bin/env bash
# One-time setup in a fresh session. Run from the repo root: bash pipeline/setup.sh
set -e
mkdir -p fonts out
for f in poppins/Poppins-Bold.ttf poppins/Poppins-SemiBold.ttf ibmplexmono/IBMPlexMono-SemiBold.ttf ibmplexmono/IBMPlexMono-Bold.ttf; do
  [ -s "fonts/$(basename $f)" ] || curl -sfL -o "fonts/$(basename $f)" "https://raw.githubusercontent.com/google/fonts/main/ofl/$f"
done
python3 -c "import cv2, PIL, numpy" 2>/dev/null || pip install -q --break-system-packages opencv-python-headless pillow numpy
which ffmpeg >/dev/null
for k in ELEVEN_KEY PIXABAY_KEY FRED_KEY COINGECKO_KEY; do [ -n "${!k}" ] || echo "WARNING: $k is not set"; done
echo "setup ok"
