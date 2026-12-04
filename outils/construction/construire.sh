#!/bin/sh
# Reconstruit tout le site à partir du LaTeX : la version française, puis la version anglaise (dossier en/).
#   ECO_LATEX=/chemin/vers/econometrie  ECO_GENERATEURS=/chemin/vers/Site_internet  sh construire.sh
set -e
cd "$(dirname "$0")"
[ -d node_modules/katex ] || npm install
python3 convert.py
python3 mathcollect.py
node katex_batch.js work/math_in.json work/math_out.json
python3 lhcheck.py
python3 images.py
python3 latex_imgs.py
rm -rf ../../econometrie ../../data-mining ../../econometrie-appliquee
python3 build.py
echo "Version française reconstruite."
sh construire_en.sh
echo "Site reconstruit."
