#!/bin/sh
# Construit la version anglaise du site (après la version française) et la place dans en/.
set -e
cd "$(dirname "$0")"
export ECO_LANG=en
W=$(python3 -c "from config import WORK; print(WORK)")
R=$(python3 -c "from config import REPO; print(REPO)")
mkdir -p "$W/site/assets/js" "$W/site/assets/img"
for f in flash figures site stats page-exercices page-revisions page-progression; do cp "$R/assets/js/$f.js" "$W/site/assets/js/"; done
python3 i18n/js_en.py "$W/site/assets/js/flash.js" "$W/site/assets/js/figures.js"
python3 convert.py
python3 mathcollect.py
node katex_batch.js "$W/math_in.json" "$W/math_out.json"
python3 lhcheck.py
python3 images.py
python3 latex_imgs.py
rm -rf "$W/site/econometrie" "$W/site/data-mining" "$W/site/econometrie-appliquee" "$W/site/intelligence-artificielle"
python3 build.py
python3 assembler_en.py
echo "Version anglaise construite."
