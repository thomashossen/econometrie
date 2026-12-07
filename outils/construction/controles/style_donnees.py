"""Règles de rédaction dans les données rédigées pour le site (exercices, questions, points à retenir,
corrigés détaillés), en français et en anglais :
- une phrase, un paragraphe, une question (a), (b)… ou un élément de liste ne commence pas par une formule
  (les réponses proposées d'une question en sont dispensées) ;
- « clef » et non « clé » ;
- une formule centrée est annoncée par deux points et ne se termine pas par une ponctuation ;
- virgule décimale en français, point décimal en anglais ; guillemets « » en français, “ ” en anglais ;
- accolades équilibrées dans chaque formule ;
- aucune formule dans un titre d'exercice (les titres s'affichent sans rendu des formules).
Usage : python3 style_donnees.py"""
import re
import sys

from commun import OK, PROBLEMES
from textes_donnees import textes

problemes = []


def pb(lab, langue, quoi, ctx=''):
    problemes.append((lab, langue, quoi, ctx.replace('\n', ' ')[:70]))


for lab, langue, t, genre in textes():
    if genre == 'titre':
        if re.search(r'\\\(|\\\[|\$', t):
            pb(lab, langue, 'formule dans un titre d’exercice', t)
        continue
    u = re.sub(r'```.*?```', ' CODE ', t, flags=re.S)
    u = re.sub(r'\\\[.*?\\\]', ' FORMULE ', u, flags=re.S)
    if genre == 'texte':
        for m in re.finditer(r'(?:^|[.!?]\s+|\n\s*|\([a-h]\)\s+|\n- )(\\\()', u):
            if u[max(0, m.start() - 4):m.start() + 1].endswith(('e.g.', 'i.e.')):
                continue
            pb(lab, langue, 'phrase commençant par une formule', u[max(0, m.start() - 30):m.start() + 40])
    if re.search(r'\b[Cc]lé', t):
        pb(lab, langue, '« clé » au lieu de « clef »')
    m = re.search(r'[A-Za-zÀ-ÿ,;]\s*\n\\\[', t)
    if m:
        pb(lab, langue, 'formule centrée non annoncée par deux points', t[max(0, m.start() - 40):m.end()])
    if re.search(r'\\\[[^\]]*?[.,;]\s*\\\]', re.sub(r'\\(?:right|left)\.', '', t)):
        pb(lab, langue, 'ponctuation à la fin d’une formule centrée')
    formules = re.findall(r'\\\((.*?)\\\)', t, re.S) + re.findall(r'\\\[(.*?)\\\]', t, re.S)
    for f in formules:
        g = f.replace('\\{', '').replace('\\}', '')
        if g.count('{') != g.count('}'):
            pb(lab, langue, 'accolades déséquilibrées', f)
    if langue == 'fr':
        for f in formules:
            m = re.search(r'(?<![\w.])\d+\.\d', re.sub(r'\\text\{[^}]*\}', '', f))
            if m:
                pb(lab, langue, 'point décimal en français', f)
                break
        if re.search(r'[“”]', u):
            pb(lab, langue, 'guillemets anglais en français')
    else:
        if re.search(r'\d\{,\}\d', t):
            pb(lab, langue, 'virgule décimale en anglais')
        if re.search(r'[«»]', u):
            pb(lab, langue, 'guillemets français en anglais')

print(len(problemes), 'problèmes de rédaction')
for p in problemes[:60]:
    print('  ', ' | '.join(p))
sys.exit(PROBLEMES if problemes else OK)
