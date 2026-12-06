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
from bs4 import BeautifulSoup

from config import WORK as W, OUT, HERE, GEN, LANG
from i18n.ui import _
if LANG == 'en':
    from i18n.donnees import localiser as _localiser
    _localiser()
LITE = json.load(open(f'{W}/pages_lite.json'))['pages']



def page_url(num):
    p = LITE.get(num)
    if not p:
        return None
    if p['e']:
        return p['u']
    # section sans page : première sous-section, ou première page issue de son éclatement
    vu = False
    for k, q in LITE.items():
        vu = vu or k == num
        if vu and q['e'] and (k.startswith(num + '.') or re.match(re.escape(num) + r'[a-z]\d*$', k)):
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
    if LANG == 'en':
        # en anglais : le terme anglais, et son équivalent français à côté
        terme, en = en[0].upper() + en[1:], GL.FR[gid]
        if GL.FR[gid].startswith('\\('):
            # terme commençant par une formule (« k plus proches voisins ») : pas de majuscule, lettre en italique
            terme = '\\(%s\\)%s' % (terme[0].lower(), terme[1:])
    GLOSS.append(dict(id=gid, terme=terme, en=en, formes=formes, page=page_url(page) or '', c=GL.cours(page),
                      def_=tex_html(df), texte=re.sub(r'\s+', ' ', plain_tex(df)),
                      ex=tex_html(GL.EXEMPLES[gid]) if gid in GL.EXEMPLES else '', voir=GL.VOIR.get(gid, [])))
for g in GLOSS:
    g['th'] = GL.terme_html(g['terme'])
    g['terme'] = GL.terme_nu(g['terme'])
    g['en'] = GL.terme_nu(g['en'])
GT = {g['id']: g['th'] for g in GLOSS}
GLOSS.sort(key=lambda g: g['terme'].lower().replace('é', 'e').replace('œ', 'oe'))
js = 'window.GLOSSAIRE=' + json.dumps([dict(id=g['id'], terme=g['terme'], en=g['en'], formes=g['formes'], def_=g['def_'], texte=g['texte'], page=g['page'], c=g['c']) for g in GLOSS], ensure_ascii=False, separators=(',', ':')).replace('"def_"', '"def"') + ';\n'
open(f'{OUT}/assets/js/glossaire-donnees.js', 'w', encoding='utf-8').write(js)

# ---------------------------------------------------------------------------
# Données partagées (générateurs, flash, épreuves, exercices corrigés)
# ---------------------------------------------------------------------------
flash_src = open(f'{OUT}/assets/js/flash.js', encoding='utf-8').read()
FLASH_T = dict(re.findall(r"T\['([\w-]+)'\] = \{ titre: '((?:[^'\\]|\\.)*)'", flash_src))
# (en anglais, flash.js est déjà traduit par i18n/js_en.py : les titres sont pris tels quels)
flash_page = {}
for num, ids in C.FLASH.items():
    for f in ids:
        flash_page.setdefault(f, num)
def chap_lab(num):
    """Libellé affiché du chapitre d'une page : « Chapitre 3 », « Data mining · chapitre 4 »…"""
    q = LITE.get(num, {})
    ch = q.get('ch', '')
    c = q.get('c', 'econometrie')
    if not ch:
        return _('Annexe') if c == 'econometrie' else C.COURSES[c]['titre']
    lab = (_('Annexe') if ch.isalpha() else _('Chapitre')) + ' ' + ch
    return lab if c == 'econometrie' else '%s · %s' % (C.COURSES[c]['titre'], lab.lower())


flash = {f: dict(titre=FLASH_T.get(f, f), page=page_url(n), num=n, chap=n.split('.')[0], lab=chap_lab(n), cours=LITE.get(n, {}).get('c', 'econometrie'))
         for f, n in flash_page.items()}
gens = {}
for k, g in C.GENERATEURS.items():
    gens[k] = dict(titre=g['titre'], cours=g['cours'], chap=g['chap'], epreuves=g['epreuves'], notions=g['notions'],
                   portee=g.get('portee', ''), q=g.get('q', ''), page=page_url(g['page']), num=g['page'], lab=chap_lab(g['page']))
corriges = []
for num, q in LITE.items():
    # exercices de l'ancienne annexe A et QCM de data mining placés dans les pages de cours
    if num in C.ANNEXE_DEPLACEE:
        sec = LITE.get('.'.join(num.split('.')[:2]), {})
        hote = LITE.get(C.ANNEXE_DEPLACEE.get(num, ''), {})
        corriges.append(dict(num=num, n=q.get('n', ''), titre=q['t'], url=q['u'],
                             theme=hote.get('t', '') if hote else sec.get('t', ''),
                             cours='econometrie' if num.startswith('A.') else 'data-mining',
                             spade=('♠' in q['t'] or 'spadesuit' in q['t'])))
corriges.sort(key=lambda c: [int(x) if x.isdigit() else x for x in re.split(r'\.', c['num'])])


def section_items(nums):
    out = []
    for n in nums:
        if n in LITE:
            q = LITE[n]
            # le numéro est affiché à côté du titre : pas de « Chapitre n en entier »
            out.append(dict(num=n, aff=q['n'], titre=q['t'], url=page_url(n)))
        else:
            # chapitre entier
            out.append(dict(num=n, aff=n, titre=_('Chapitre %s en entier') % n, url='econometrie/chapitre-%s.html' % n.lower()))
    return out


def demos_for(nums):
    out = []
    for n in nums:
        q = LITE.get(n)
        if not q:
            continue
        for dmo in q['demos']:
            out.append(dict(titre=dmo['of'] or _('Démonstration'), page=q['t'], url=q['u'] + '#' + dmo['id']))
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
        comp.append(dict(num=num, aff=LITE[num]['n'], titre=LITE[num]['t'], url=LITE[num]['u'] + '#comprehension', n=len(d['qcm']),
                         chap=LITE[num]['ch'], cours=LITE[num]['c']))
try:
    _exos = json.load(open(f'{W}/exos.json'))
except OSError:
    _exos = []
exercices = [dict(t=e['t'], n=e['n'], u=e['u'], id=e['id'], num=e['num'], th=e['th'], cours=e['cours'], niv=e.get('niv')) for e in _exos]
# pages de cours, pour la page « Ma progression » : adresse, numéro, titre, cours et chapitre
pages_prog = [dict(u=q['u'], n=q['n'], t=q['t'], c=q['c'], ch=q['ch'], v=q.get('niv')) for k, q in LITE.items()
              if q.get('e') and '#' not in q['u'] and q.get('niv') in ('chapter', 'section', 'sub') and q.get('ch')]
_interros = json.load(open(f'{W}/interros.json'))
# adresses renommées par une restructuration (renommages/urls-AAAA-MM-JJ.json : identifiant -> ancienne adresse) :
# la page 404 redirige vers la nouvelle adresse, et site.js reporte la progression enregistrée sous l'ancienne
# Une table par restructuration, de l'adresse qu'avait alors chaque page à son adresse actuelle : site.js applique, dans
# l'ordre, celles qui sont postérieures à la dernière migration du navigateur ; la page 404 les consulte toutes.
_renommages, _rv, _versions = {}, '', []
for _f in sorted(__import__('glob').glob(os.path.join(HERE, 'renommages', 'urls-*.json'))):
    _rv = os.path.basename(_f)[5:-5]
    _table = {}
    for _num, _ancienne in json.load(open(_f, encoding='utf-8')).items():
        _nouvelle = LITE.get(_num, {}).get('u')
        if _nouvelle and '#' not in _nouvelle and _nouvelle != _ancienne:
            _table[_ancienne] = _nouvelle
    _versions.append([_rv, _table])
    _renommages.update(_table)
DATA = dict(comprehension=comp, generateurs=gens, flash=flash, corriges=corriges, exercices=exercices, pages=pages_prog, interros=_interros, renommages=_renommages, renommages_v=_rv, renommages_versions=_versions, epreuves=epreuves,
            cours={k: v['titre'] for k, v in C.COURSES.items()})
open(f'{OUT}/assets/js/donnees.js', 'w', encoding='utf-8').write('window.ECO_DONNEES=' + json.dumps(DATA, ensure_ascii=False, separators=(',', ':')) + ';\n')

# ---------------------------------------------------------------------------
# Gabarit des pages communes
# ---------------------------------------------------------------------------
import render as R  # noqa: E402  (réutilise en-tête, pied et scripts)


def common_page(fname, title, outil, body, scripts=(), noglossaire=True):
    html = (R.head_html(title + ' | ' + _('Analyse de données'), '') +
            '<body data-root="" data-shared="%s" data-page="%s"%s>\n' % ('../' if LANG == 'en' else '', fname, ' data-noglossaire' if noglossaire else '') +
            R.header_html('', None, outil, chemin=fname) +
            '\n<main id="contenu" class="page-commune" style="max-width:1180px;margin:0 auto;padding:56px 32px 96px">\n' + body + '\n</main>\n' +
            R.pied_html('') +
            R.scripts_html('', scripts) + '\n</body>\n</html>\n')
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(html)


# Accueil
def figure_accueil():
    """Nuage de points, droite de régression et résidus : l'emblème du cours."""
    import random
    rnd = random.Random(7)
    pts = []
    for k in range(18):
        x = 30 + k * 21 + rnd.uniform(-6, 6)
        y = 250 - 0.52 * (x - 30) + rnd.gauss(0, 22)
        pts.append((x, y))
    n = len(pts)
    mx = sum(p[0] for p in pts) / n
    my = sum(p[1] for p in pts) / n
    b = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    a = my - b * mx
    f = lambda x: a + b * x
    res = ''.join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#c9d3f4" stroke-width="1.5"/>' % (x, y, x, f(x)) for x, y in pts)
    dots = ''.join('<circle cx="%.1f" cy="%.1f" r="5" fill="#16181d"/>' % (x, y) for x, y in pts)
    grid = ''.join('<line x1="20" y1="%d" x2="420" y2="%d" stroke="#eceef2"/>' % (y, y) for y in (60, 120, 180, 240))
    return ('<svg class="ah-figure" viewBox="0 0 440 300" role="img" aria-label="' + _('Nuage de points et droite de régression') + '">'
            '%s%s<line x1="20" y1="%.1f" x2="420" y2="%.1f" stroke="#2448c7" stroke-width="3" stroke-linecap="round"/>%s'
            '<line x1="20" y1="282" x2="420" y2="282" stroke="#16181d" stroke-width="1.2"/>'
            '<line x1="20" y1="20" x2="20" y2="282" stroke="#16181d" stroke-width="1.2"/></svg>') % (grid, res, f(20), f(420), dots)


def chapitres_du_cours(c):
    out = []
    for num, q in LITE.items():
        if q['c'] == c and q.get('niv') == 'chapter' and q['e'] and q.get('n') != '' :
            out.append((q['n'], q['t'], q['u']))
    return out


def nb_pages(c):
    return sum(1 for q in LITE.values() if q['c'] == c and q['e'])


cartes = []
for i, (k, v) in enumerate(C.COURSES.items()):
    chs = chapitres_du_cours(k)
    lis = ''.join('<li><a href="%s"><span>%s</span>%s</a></li>' % (u, H.escape(n), H.escape(t)) for n, t, u in chs)
    cartes.append('<article class="ah-carte"><div class="ah-idx">0%d</div><h3><a href="%s">%s</a></h3>'
                  '<p>%s</p><ol class="ah-chap">%s</ol>'
                  '<a class="ah-go" href="%s">%s →</a></article>' % (
                      i + 1, R.first_url(k), v['titre'], H.escape(v['desc']), lis, R.first_url(k), _('Commencer')))
n_qcm = sum(c['n'] for c in comp)
chiffres = [(str(sum(nb_pages(k) for k in C.COURSES)), _('pages de cours')), (str(len(gens)), _('générateurs d’exercices')),
            (str(n_qcm), _('questions de compréhension')), (str(len(GLOSS)), _('définitions au glossaire'))]
common_page('index.html', _('Accueil'), None, '''
<section class="ah-hero">
<div class="ah-texte">
<p class="ah-sur">%s</p>
<h1>%s</h1>
<p class="ah-chapeau">%s</p>
<div id="accueil-reprendre" hidden></div>
</div>
%s
</section>
<h2 class="ah-titre">%s</h2>
<div class="ah-cours">%s</div>
<h2 class="ah-titre">%s</h2>
<div class="ah-outils">
<a href="exercices.html"><strong>%s</strong><span>%s</span></a>
<a href="revisions.html"><strong>%s</strong><span>%s</span></a>
<a href="glossaire.html"><strong>%s</strong><span>%s</span></a>
<a href="formulaire.html"><strong>%s</strong><span>%s</span></a>
</div>
<h2 class="ah-titre" id="ma-progression">%s</h2>
<div id="accueil-progression" class="ah-progression"><p class="ap-vide">%s</p></div>
''' % (_('Licence 3 · Master 1'), _('Économétrie, intelligence artificielle, data mining et économétrie appliquée'),
       _('De la théorie à la pratique : modéliser, tester et prévoir à partir des données.'),
       figure_accueil(),
       _('Les cours'), ''.join(cartes), _('Pour s’entraîner'),
       _('Exercices'), _('Problèmes, exercices, questions de compréhension et entraînements, feuilles à imprimer.'),
       _('Révisions'), _('Le programme de chaque épreuve et les démonstrations à savoir refaire.'),
       _('Glossaire'), _('Les définitions du cours, en français et en anglais.'),
       _('Formulaire'), _('Les formules essentielles de chaque cours, à imprimer.'),
       _('Ma progression'), _('La progression s’affiche ici après la lecture d’une première page.')))

# Glossaire
lettres = {}
for g in GLOSS:
    l = g['terme'][0].upper().replace('É', 'E').replace('Œ', 'O')
    lettres.setdefault(l, []).append(g)
gl_html = ['<h1 class="titre" style="margin-bottom:12px">%s</h1>' % _('Glossaire'),
           '<label style="display:flex;align-items:center;gap:10px;border:1px solid #d6d9e0;border-radius:12px;padding:0 16px;min-height:52px;margin:28px 0 8px;max-width:520px;font-family:var(--sans)">'
           '<input type="search" id="filtre-glossaire" placeholder="' + _('Filtrer les termes…') + '" style="flex:1;border:0;outline:none;font:inherit;font-size:16px" aria-label="' + _('Filtrer le glossaire') + '"></label>',
           '<nav aria-label="' + _('Lettres') + '" style="display:flex;flex-wrap:wrap;gap:10px;font-family:var(--sans);font-size:14px;margin:16px 0 8px">' +
           ''.join('<a href="#lettre-%s">%s</a>' % (l, l) for l in sorted(lettres)) + '</nav>',
           '<dl class="glossaire">']
for l in sorted(lettres):
    gl_html.append('<h2 id="lettre-%s" style="font-family:var(--sans);font-size:22px;margin:40px 0 4px">%s</h2>' % (l, l))
    for g in lettres[l]:
        gl_html.append('<div class="gterme" id="%s" data-q="%s" style="padding:16px 0;border-bottom:1px solid var(--line-2)">'
                       '<dt style="font-family:var(--sans);font-weight:600;font-size:17px">%s <span style="font-weight:400;color:var(--muted);font-size:15px">· %s</span></dt>'
                       '<dd style="margin:6px 0 0;font-size:17px;line-height:30px;max-width:720px">%s%s%s%s</dd></div>' % (
                           g['id'], H.escape((g['terme'] + ' ' + g['en'] + ' ' + ' '.join(g['formes'])).lower()), g['th'], H.escape(GL.terme_nu(g['en'])), g['def_'],
                           (' <a href="%s" style="font-family:var(--sans);font-size:14px;white-space:nowrap">%s →</a>' % (g['page'], _('Voir dans le cours'))) if g['page'] else '',
                           ('<div class="g-ex"><span>%s</span> %s</div>' % (_('Exemple'), g['ex'])) if g['ex'] else '',
                           ('<div class="g-voir">' + _('Voir aussi') + ' : %s</div>' % ', '.join('<a href="#%s">%s</a>' % (v, GT[v]) for v in g['voir'])) if g['voir'] else ''))
gl_html.append('</dl><script>document.getElementById("filtre-glossaire").addEventListener("input",function(e){var q=e.target.value.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"");document.querySelectorAll(".gterme").forEach(function(d){d.style.display=d.getAttribute("data-q").normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").indexOf(q)>=0?"":"none"})})</script>')
_gl = BeautifulSoup('\n'.join(gl_html), 'html.parser')
R.typo_soup(_gl)
R.colle_ponctuation(_gl)  # ni ponctuation ni parenthèse ouvrante séparée de sa formule
common_page('glossaire.html', _('Glossaire'), 'glossaire', str(_gl))

# Exercices et Révisions : pages dynamiques
# feuilles d'exercices imprimables, une par chapitre (render.ecrire_feuilles) : un onglet par cours, une carte par chapitre
_feuilles = json.load(open(f'{W}/feuilles.json'))
IMPRIMANTE = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
              'stroke-linejoin="round" aria-hidden="true"><path d="M6 9V3h12v6"></path><rect x="3" y="9" width="18" height="8" rx="2"></rect>'
              '<path d="M6 14h12v7H6z"></path></svg>')
_onglets, _grilles = [], []
for _c in C.COURSES:
    _l = [x for x in _feuilles if x['cours'] == _c]
    if not _l:
        continue
    _prem = not _onglets
    _onglets.append('<button type="button" role="tab" id="fe-tab-%s" aria-controls="fe-%s" aria-selected="%s" data-c="%s">%s</button>' % (
        _c, _c, 'true' if _prem else 'false', _c, H.escape(C.COURSES[_c]['titre'])))
    _grilles.append('<div class="fe-grille" role="tabpanel" id="fe-%s" aria-labelledby="fe-tab-%s" data-c="%s"%s>%s</div>' % (
        _c, _c, _c, '' if _prem else ' hidden', ''.join(
            '<a class="fe-carte" href="%s"><span class="fe-n">%s</span><span class="fe-t">%s</span>'
            '<span class="fe-pied"><span>%s</span>%s</span></a>' % (
                x['u'], _('Chapitre %s') % x['ch'], H.escape(x['t']),
                (_('%d exercices') % x['n']) if x['n'] > 1 else _('1 exercice'), IMPRIMANTE) for x in _l)))
common_page('exercices.html', _('Exercices'), 'exercices', '''
<h1 class="titre" style="margin-bottom:20px">%s</h1>
<section class="feuilles" aria-labelledby="feuilles-titre"><div class="fe-tete"><div><h2 id="feuilles-titre">%s</h2><p>%s</p></div>
<div class="fe-onglets" role="tablist" aria-label="%s">%s</div></div>%s</section>
<div id="exercices-app"></div>
''' % (_('Exercices'), _('Feuilles d’exercices à imprimer'), _('Énoncés puis corrigés, chapitre par chapitre, à imprimer ou à enregistrer en PDF.'),
       _('Cours'), ''.join(_onglets), ''.join(_grilles)),
            scripts=('page-exercices.js',))
_gens_plan = ''.join('<li><a href="generateurs/%s.html%s">%s</a></li>' % (k, '?lang=en' if LANG == 'en' else '', H.escape(g['titre']))
                     for k, g in C.GENERATEURS.items())
common_page('plan-du-site.html', _('Plan du site'), None, '''
<h1 class="titre" style="margin-bottom:12px">%s</h1>
<p class="ps-intro">%s</p>
%s
<section class="ps-cours" id="plan-outils"><h2>%s</h2><div class="ps-chapitres">
<div class="ps-chap"><h3>%s</h3><ul>
<li><a href="index.html">%s</a></li><li><a href="exercices.html">%s</a></li><li><a href="revisions.html">%s</a></li>
<li><a href="glossaire.html">%s</a></li><li><a href="formulaire.html">%s</a></li><li><a href="progression.html">%s</a></li></ul></div>
<div class="ps-chap"><h3>%s</h3><ul>%s</ul></div>
</div></section>
''' % (_('Plan du site'), _('Toutes les pages des quatre cours, chapitre par chapitre, avec la feuille d’exercices et l’interrogation de chaque chapitre.'),
       R.plan_site_html(), _('Outils'), _('Pages communes'), _('Accueil'), _('Exercices'), _('Révisions'), _('Glossaire'), _('Formulaire'), _('Ma progression'),
       _('Problèmes (générateurs d’énoncés)'), _gens_plan))
common_page('progression.html', _('Ma progression'), 'progression', '''
<h1 class="titre" style="margin-bottom:20px">%s</h1>
<div id="progression-app"></div>
''' % _('Ma progression'), scripts=('page-progression.js',))
common_page('revisions.html', _('Révisions'), 'revisions', '''
<h1 class="titre" style="margin-bottom:20px">%s</h1>
<div id="revisions-app"></div>
''' % _('Révisions'), scripts=('page-revisions.js',))

# Formulaire imprimable (formulaire.py) : formules rendues par KaTeX, filtre par cours, impression
import formulaire as FO  # noqa: E402
_fo_tex = []
for _c, _chs in FO.FORMULES.items():
    for _ch, _items in _chs:
        for _it in _items:
            _f = _it[2]
            _fo_tex.append([(_f[1] if LANG == 'en' else _f[0]) if isinstance(_f, tuple) else _f, True])
_fo_html = katex_batch(_fo_tex)
for _o, _t in zip(_fo_html, _fo_tex):
    if 'error' in _o:
        raise SystemExit('formulaire : formule invalide %r (%s)' % (_t[0][:80], _o['error']))
_k = 0
fo = ['<h1 class="titre" style="margin-bottom:12px">%s</h1>' % _('Formulaire'),
      '<p class="fo-intro">%s</p>' % _('Les formules essentielles de chaque cours, chapitre par chapitre. Choisissez un cours, puis imprimez-le ou enregistrez-le en PDF : chaque cours tient en quelques pages A4.'),
      '<div class="fo-barre" role="group" aria-label="%s"><button type="button" class="fo-filtre" data-c="" aria-pressed="true">%s</button>' % (_('Choix du cours'), _('Tous les cours')) +
      ''.join('<button type="button" class="fo-filtre" data-c="%s" aria-pressed="false">%s</button>' % (c, H.escape(C.COURSES[c]['titre'])) for c in FO.FORMULES) +
      '<button type="button" class="bouton bleu fo-imprimer" onclick="window.print()">%s</button></div>' % _('Imprimer'),
      '<div class="formulaire">']
for _c, _chs in FO.FORMULES.items():
    fo.append('<section class="fo-cours" data-c="%s"><h2>%s</h2>' % (_c, H.escape(C.COURSES[_c]['titre'])))
    for _ch, _items in _chs:
        _p = LITE[_ch]
        fo.append('<div class="fo-chap"><h3><a href="%s">%s %s · %s</a></h3>' % (page_url(_ch), _('Chapitre'), _p['n'], H.escape(_p['t'])))
        for _it in _items:
            lib, note = (_it[1], _it[4]) if LANG == 'en' else (_it[0], _it[3])
            fo.append('<div class="fo-item"><div><p class="fo-lib">%s</p>%s</div><div class="fo-f">%s</div></div>' % (
                H.escape(lib), ('<p class="fo-note">%s</p>' % H.escape(note)) if note else '', _fo_html[_k]['html']))
            _k += 1
        fo.append('</div>')
    fo.append('</section>')
fo.append('</div>')
fo.append('<script>(function(){var b=document.querySelectorAll(".fo-filtre"),s=document.querySelectorAll(".fo-cours");'
          'function choisir(c){b.forEach(function(x){x.setAttribute("aria-pressed",String(x.getAttribute("data-c")===c));});'
          's.forEach(function(x){x.classList.toggle("masque",!!c&&x.getAttribute("data-c")!==c);});}'
          'b.forEach(function(x){x.addEventListener("click",function(){choisir(x.getAttribute("data-c"));history.replaceState(null,"",x.getAttribute("data-c")?"#"+x.getAttribute("data-c"):location.pathname);});});'
          'var h=location.hash.slice(1);if(h&&document.querySelector(\'.fo-cours[data-c="\'+h+\'"]\'))choisir(h);})();</script>')
common_page('formulaire.html', _('Formulaire'), 'formulaire', '\n'.join(fo))

# ---------------------------------------------------------------------------
# Générateurs copiés, favicon, fichiers GitHub Pages
# ---------------------------------------------------------------------------
gdir = f'{OUT}/generateurs'
os.makedirs(gdir, exist_ok=True)
src = GEN
THEME = ('<link rel="stylesheet" href="../assets/css/generateur-theme.css">\n'
         # bouton du corrigé : même libellé que les replis « Corrigé » du site, quel que soit l'état
         '<script>document.addEventListener("DOMContentLoaded",function(){var b=document.getElementById("toggle-btn");'
         'if(!b)return;var en=/[?&]lang=en\\b/.test(location.search),t=en?"Solution":"Corrigé";'
         'function f(){if(b.textContent!==t)b.textContent=t;}f();'
         'new MutationObserver(f).observe(b,{childList:true,characterData:true,subtree:true});});</script>\n'
         # une formule en ligne et la ponctuation qui la suit restent sur la même ligne (comme dans le cours)
         '<script>(function(){function colle(){document.querySelectorAll("mjx-container:not([display=\\"true\\"])").forEach(function(m){'
         'if(m.dataset.colle)return;var n=m.nextSibling;if(!n||n.nodeType!==3)return;'
         'var r=/^[ \\u00a0\\u202f]?[,.;:!?)\\u00bb\\]]+/.exec(n.data);if(!r)return;m.dataset.colle="1";'
         'var s=document.createElement("span");s.style.whiteSpace="nowrap";m.parentNode.insertBefore(s,m);s.appendChild(m);'
         's.appendChild(document.createTextNode(r[0]));n.data=n.data.slice(r[0].length);});}'
         'var t=null;new MutationObserver(function(){clearTimeout(t);t=setTimeout(colle,60);})'
         '.observe(document.documentElement,{childList:true,subtree:true});})();</script>\n'
         # « Pour aller plus loin » : encadré replié sous un titre à chevron
         '<script>(function(){function plis(){document.querySelectorAll(".persp-box:not([data-pli])").forEach(function(b){'
         'b.setAttribute("data-pli","1");var t=null;for(var i=0;i<b.children.length;i++){var c=b.children[i];'
         'if(c.classList.contains("sol-sub")){t=c;break;}if(c.tagName==="STRONG"||c.tagName==="P"){break;}}'
         'if(!t){var st=b.querySelector("strong");if(st&&/plus loin|further/i.test(st.textContent)){t=document.createElement("div");'
         't.className="sol-sub";t.textContent=st.textContent.replace(/[.:\\s]+$/,"");var nx=st.nextSibling;st.remove();'
         'if(nx&&nx.nodeType===3)nx.data=nx.data.replace(/^\\s+/,"");var p=document.createElement("p");'
         'while(b.firstChild)p.appendChild(b.firstChild);b.appendChild(t);b.appendChild(p);}}'
         'if(!t)return;t.classList.add("persp-titre");t.setAttribute("role","button");t.tabIndex=0;'
         'function bascule(){b.classList.toggle("ouvert");t.setAttribute("aria-expanded",b.classList.contains("ouvert"));}'
         't.addEventListener("click",bascule);t.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();bascule();}});});}'
         'var u=null;new MutationObserver(function(){clearTimeout(u);u=setTimeout(plis,80);})'
         '.observe(document.documentElement,{childList:true,subtree:true});})();</script>\n')
for k in (C.GENERATEURS if LANG == 'fr' else ()):   # générateurs partagés par les deux langues
    gk = C.GENERATEURS[k]
    g = open(f'{src}/{gk.get("source", k)}.html', encoding='utf-8').read()
    i = g.rfind('</head>')
    choix = ''
    if gk.get('type'):
        # générateur à plusieurs types d'énoncés (ANOVA à un ou deux facteurs) : le type est fixé et le sélecteur masqué
        choix = ('<script>document.addEventListener("DOMContentLoaded",function(){try{selectType(%d);'
                 'var b=document.querySelector(".btn-group");if(b)b.style.display="none";}catch(e){}});</script>\n' % gk['type'])
    open(f'{gdir}/{k}.html', 'w', encoding='utf-8').write(g[:i] + THEME + choix + g[i:])
open(f'{OUT}/assets/img/favicon.svg', 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="5" fill="#fff"/>'
    '<circle cx="5" cy="17" r="2" fill="#2448c7"/><circle cx="10" cy="12" r="2" fill="#2448c7"/><circle cx="15" cy="13" r="2" fill="#2448c7"/>'
    '<circle cx="19" cy="6" r="2" fill="#2448c7"/><path d="M3 20L21 4" stroke="#16181d" stroke-width="1.6"/></svg>')
open(f'{OUT}/.nojekyll', 'w').write('')
if LANG == 'fr':
    import page_404  # noqa: E402  (page 404 bilingue, à la racine)
    page_404.ecrire()
print('glossaire', len(GLOSS), 'flash', len(flash), 'générateurs', len(gens), 'corrigés', len(corriges))
