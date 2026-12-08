#!/bin/sh
# Rebuilds every Stage 3 output from screens.html
set -e
mkdir -p png svg
cd "$(dirname "$0")"
python3 shot.py
python3 extract.py
python3 build_pptx.py
python3 pdf.py
python3 anim.py
mkdir -p png && cp png/s*.png ../../assets/stage3/screens/
python3 contact.py
