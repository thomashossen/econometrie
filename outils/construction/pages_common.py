"""Étape 3 : pages communes (accueil, exercices, révisions, glossaire), données JS,
copie des générateurs, favicon, README."""
import html as H
import json
import os
import re
import shutil
import subprocess

import curriculum as C
import glossaire as GL

from config import WORK as W, OUT, HERE, GEN
LITE = json.load(open(f'{W}/pages_lite.json'))['pages']



def page_url(num):
    p = LITE.get(num)
    if not p:
        return None
    if p['e']:
        return p['u']
    # section sans page : première sous-section
    for k, q in LITE.items():
        if k.startswith(num + '.') and q['e']:
            return q['u']
    return p['u']


# ---------------------------------------------------------------------------
# Glossaire : rendu KaTeX des définitions
# ---------------------------------------------------------------------------
def katex_batch(items):
    json.dump(items, open(f'{W}/g_in.json', 'w'))
    subprocess.run(['node', HERE + '/katex_batch.js', f'{W}/g_in.json', f'{W}/g_out.json'], check=True)
    return json.load(open(f'{W}/g_out.json'))


def tex_html(s):
    parts = re.split(r'(\\\(.*?\\\))', s)
    maths = [p[2:-2] for p in parts if p.startswith('\\(')]
    out = katex_batch([[m, False] for m in maths]) if maths else []
    res, k = [], 0
    for p in parts:
        if p.startswith('\\('):
            o = out[k]; k += 1
            res.append(o.get('html') or H.escape(p))
        else:
            res.append(H.escape(p, quote=False))
    return ''.join(res)


def plain_tex(s):
    return re.sub(r'\\\((.*?)\\\)', lambda m: re.sub(r'\\[a-zA-Z]+|[{}^_]', ' ', m.group(1)), s)


GLOSS = []
for gid, terme, en, formes, page, df in GL.G:
    GLOSS.append(dict(id=gid, terme=terme, en=en, formes=formes, page=page_url(page) or '',
                      def_=tex_html(df), texte=re.sub(r'\s+', ' ', plain_tex(df)),
                      ex=tex_html(GL.EXEMPLES[gid]) if gid in GL.EXEMPLES else '', voir=GL.VOIR.get(gid, [])))
GT = {g['id']: g['terme'] for g in GLOSS}
GLOSS.sort(key=lambda g: g['terme'].lower().replace('é', 'e').replace('œ', 'oe'))
js = 'window.GLOSSAIRE=' + json.dumps([dict(id=g['id'], terme=g['terme'], en=g['en'], formes=g['formes'], def_=g['def_'], texte=g['texte'], page=g['page']) for g in GLOSS], ensure_ascii=False, separators=(',', ':')).replace('"def_"', '"def"') + ';\n'
open(f'{OUT}/assets/js/glossaire-donnees.js', 'w', encoding='utf-8').write(js)

# ---------------------------------------------------------------------------
# Données partagées (générateurs, flash, épreuves, exercices corrigés)
# ---------------------------------------------------------------------------
flash_src = open(f'{OUT}/assets/js/flash.js', encoding='utf-8').read()
FLASH_T = dict(re.findall(r"T\['([\w-]+)'\] = \{ titre: '((?:[^'\\]|\\.)*)'", flash_src))
flash_page = {}
for num, ids in C.FLASH.items():
    for f in ids:
        flash_page.setdefault(f, num)
flash = {f: dict(titre=FLASH_T.get(f, f), page=page_url(n), num=n, chap=n.split('.')[0]) for f, n in flash_page.items()}
gens = {}
for k, g in C.GENERATEURS.items():
    gens[k] = dict(titre=g['titre'], cours=g['cours'], chap=g['chap'], epreuves=g['epreuves'], notions=g['notions'],
                   portee=g.get('portee', ''), q=g.get('q', ''), page=page_url(g['page']), num=g['page'])
corriges = []
for num, q in LITE.items():
    if q['k'] == 'sub' and (num.startswith('A.') or num.startswith('B.8.')):
        sec = LITE.get('.'.join(num.split('.')[:2]), {})
        corriges.append(dict(num=num, titre=q['t'], url=q['u'], theme=sec.get('t', ''),
                             cours='econometrie' if num.startswith('A.') else 'data-mining',
                             spade=('♠' in q['t'] or 'spadesuit' in q['t'])))
corriges.sort(key=lambda c: [int(x) if x.isdigit() else x for x in re.split(r'\.', c['num'])])


def section_items(nums):
    out = []
    for n in nums:
        if n in LITE:
            out.append(dict(num=n, titre=LITE[n]['t'], url=page_url(n)))
        else:
            # chapitre entier
            out.append(dict(num=n, titre='Chapitre %s en entier' % n, url='econometrie/chapitre-%s.html' % n.lower()))
    return out


def demos_for(nums):
    out = []
    for n in nums:
        q = LITE.get(n)
        if not q:
            continue
        for dmo in q['demos']:
            out.append(dict(titre=dmo['of'] or 'Démonstration', page=q['t'], url=q['u'] + '#' + dmo['id']))
    return out


epreuves = []
for e in C.EPREUVES:
    d = dict(e)
    d['sections'] = section_items(e['sections'])
    d['refaire'] = demos_for(e['refaire'])
    epreuves.append(d)

import comprehension as CP
comp = []
for num, d in CP.P.items():
    if d.get('qcm') and num in LITE and LITE[num]['e']:
        comp.append(dict(num=num, titre=LITE[num]['t'], url=LITE[num]['u'] + '#comprehension', n=len(d['qcm']),
                         chap=num.split('.')[0], cours=LITE[num]['c']))
DATA = dict(comprehension=comp, generateurs=gens, flash=flash, corriges=corriges, epreuves=epreuves,
            cours={k: v['titre'] for k, v in C.COURSES.items()})
open(f'{OUT}/assets/js/donnees.js', 'w', encoding='utf-8').write('window.ECO_DONNEES=' + json.dumps(DATA, ensure_ascii=False, separators=(',', ':')) + ';\n')

# ---------------------------------------------------------------------------
# Gabarit des pages communes
# ---------------------------------------------------------------------------
import render as R  # noqa: E402  (réutilise en-tête, pied et scripts)


def common_page(fname, title, outil, body, scripts=(), noglossaire=True):
    html = (R.head_html(title + ' | Économétrie', '') +
            '<body data-root="" data-page="%s"%s>\n' % (fname, ' data-noglossaire' if noglossaire else '') +
            R.header_html('', None, outil) +
            '\n<main id="contenu" class="page-commune" style="max-width:1180px;margin:0 auto;padding:56px 32px 96px">\n' + body + '\n</main>\n'
            '<footer class="pied">© Thomas Hossen · Tous droits réservés · Diffusion interdite sans autorisation écrite de l’auteur</footer>\n' +
            R.scripts_html('', scripts) + '\n</body>\n</html>\n')
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(html)


# Accueil
cartes = ''.join('<a class="carte" href="%s"><div class="ct">%s</div><div class="cd">%s</div></a>' % (
    R.first_url(k), v['titre'], H.escape(v['desc'])) for k, v in C.COURSES.items())
common_page('index.html', 'Accueil', None, '''
<h1 class="titre" style="margin-bottom:16px">Économétrie, data mining et économétrie appliquée</h1>
<p class="chapeau">Le cours complet, découpé en pages courtes, avec ses démonstrations, un glossaire, des exercices corrigés et des générateurs d’exercices à seed pour s’entraîner sans fin.</p>
<div class="accueil-cours">%s</div>
<div class="accueil-cours" style="margin-top:8px">
<a class="carte" href="exercices.html"><div class="ct">Exercices</div><div class="cd">Tous les exercices : générateurs, exercices corrigés, entraînements du cours. Recherche et filtres par épreuve.</div></a>
<a class="carte" href="revisions.html"><div class="ct">Révisions</div><div class="cd">Le programme du CC1, du CC2, de l’examen final et du data mining, avec les démonstrations à savoir refaire.</div></a>
<a class="carte" href="glossaire.html"><div class="ct">Glossaire</div><div class="cd">Les définitions du cours, en français et en anglais.</div></a>
</div>
<p class="chapeau" style="margin-top:48px;font-size:15px;line-height:26px;color:#5f6573">Astuce : <kbd>Ctrl</kbd> + <kbd>K</kbd> (ou <kbd>/</kbd>) ouvre la recherche depuis n’importe quelle page.</p>
''' % cartes)

# Glossaire
lettres = {}
for g in GLOSS:
    l = g['terme'][0].upper().replace('É', 'E').replace('Œ', 'O')
    lettres.setdefault(l, []).append(g)
gl_html = ['<h1 class="titre" style="margin-bottom:12px">Glossaire</h1>',
           '<p class="chapeau">%d définitions, avec leur équivalent anglais et, pour les principales, un exemple d’usage. Dans le cours, les termes soulignés en pointillés affichent leur définition au survol ou au toucher.</p>' % len(GLOSS),
           '<label style="display:flex;align-items:center;gap:10px;border:1px solid #d6d9e0;border-radius:12px;padding:0 16px;min-height:52px;margin:28px 0 8px;max-width:520px;font-family:var(--sans)">'
           '<input type="search" id="filtre-glossaire" placeholder="Filtrer les termes…" style="flex:1;border:0;outline:none;font:inherit;font-size:16px" aria-label="Filtrer le glossaire"></label>',
           '<nav aria-label="Lettres" style="display:flex;flex-wrap:wrap;gap:10px;font-family:var(--sans);font-size:14px;margin:16px 0 8px">' +
           ''.join('<a href="#lettre-%s">%s</a>' % (l, l) for l in sorted(lettres)) + '</nav>',
           '<dl class="glossaire">']
for l in sorted(lettres):
    gl_html.append('<h2 id="lettre-%s" style="font-family:var(--sans);font-size:22px;margin:40px 0 4px">%s</h2>' % (l, l))
    for g in lettres[l]:
        gl_html.append('<div class="gterme" id="%s" data-q="%s" style="padding:16px 0;border-bottom:1px solid var(--line-2)">'
                       '<dt style="font-family:var(--sans);font-weight:600;font-size:17px">%s <span style="font-weight:400;color:var(--muted);font-size:15px">· %s</span></dt>'
                       '<dd style="margin:6px 0 0;font-size:17px;line-height:30px;max-width:720px">%s%s%s%s</dd></div>' % (
                           g['id'], H.escape((g['terme'] + ' ' + g['en'] + ' ' + ' '.join(g['formes'])).lower()), H.escape(g['terme']), H.escape(g['en']), g['def_'],
                           (' <a href="%s" style="font-family:var(--sans);font-size:14px;white-space:nowrap">Voir dans le cours →</a>' % g['page']) if g['page'] else '',
                           ('<div class="g-ex"><span>Exemple</span> %s</div>' % g['ex']) if g['ex'] else '',
                           ('<div class="g-voir">Voir aussi : %s</div>' % ', '.join('<a href="#%s">%s</a>' % (v, H.escape(GT[v])) for v in g['voir'])) if g['voir'] else ''))
gl_html.append('</dl><script>document.getElementById("filtre-glossaire").addEventListener("input",function(e){var q=e.target.value.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"");document.querySelectorAll(".gterme").forEach(function(d){d.style.display=d.getAttribute("data-q").normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").indexOf(q)>=0?"":"none"})})</script>')
common_page('glossaire.html', 'Glossaire', 'glossaire', '\n'.join(gl_html))

# Exercices et Révisions : pages dynamiques
common_page('exercices.html', 'Exercices', 'exercices', '''
<h1 class="titre" style="margin-bottom:10px">Exercices</h1>
<p class="chapeau">Les générateurs à seed, les exercices corrigés et les exercices d’entraînement du cours. Chaque variante a sa seed, et la seed est dans l’adresse : un lien suffit pour retrouver exactement le même énoncé.</p>
<div id="exercices-app"></div>
''', scripts=('page-exercices.js',))
common_page('revisions.html', 'Révisions', 'revisions', '''
<h1 class="titre" style="margin-bottom:20px">Révisions</h1>
<div id="revisions-app"></div>
''', scripts=('page-revisions.js',))

# ---------------------------------------------------------------------------
# Générateurs copiés, favicon, fichiers GitHub Pages
# ---------------------------------------------------------------------------
gdir = f'{OUT}/generateurs'
os.makedirs(gdir, exist_ok=True)
src = GEN
THEME = '<link rel="stylesheet" href="../assets/css/generateur-theme.css">\n'
for k in C.GENERATEURS:
    g = open(f'{src}/{k}.html', encoding='utf-8').read()
    i = g.rfind('</head>')
    open(f'{gdir}/{k}.html', 'w', encoding='utf-8').write(g[:i] + THEME + g[i:])
open(f'{OUT}/assets/img/favicon.svg', 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="5" fill="#fff"/>'
    '<circle cx="5" cy="17" r="2" fill="#2448c7"/><circle cx="10" cy="12" r="2" fill="#2448c7"/><circle cx="15" cy="13" r="2" fill="#2448c7"/>'
    '<circle cx="19" cy="6" r="2" fill="#2448c7"/><path d="M3 20L21 4" stroke="#16181d" stroke-width="1.6"/></svg>')
open(f'{OUT}/.nojekyll', 'w').write('')
print('glossaire', len(GLOSS), 'flash', len(flash), 'générateurs', len(gens), 'corrigés', len(corriges))
