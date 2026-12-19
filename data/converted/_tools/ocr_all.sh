#!/bin/bash
# OCR every image; upscale small images 2x for better recognition.
export OMP_THREAD_LIMIT=1
cd /home/user/work/out/images
find . -type f \( -name '*.png' -o -name '*.jpg' \) ! -path './family-trees/*' | sort | \
xargs -P 4 -I{} bash -c 'f="{}"; o="/home/user/work/ocr/${f#./}"; o="${o%.*}.txt"; mkdir -p "$(dirname "$o")"; [ -s "$o" ] && exit 0; python3 -I -c "
import sys
from PIL import Image, ImageOps
im=Image.open(sys.argv[1]).convert(\"L\")
if im.width<1400: im=im.resize((im.width*2, im.height*2), Image.LANCZOS)
im.save(sys.argv[2])" "$f" "/tmp/ocr_$$.png" && tesseract "/tmp/ocr_$$.png" "${o%.txt}" --psm 3 -l eng >/dev/null 2>&1; rm -f /tmp/ocr_$$.png'
