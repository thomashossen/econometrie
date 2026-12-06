"""Étape 2 : assemble le site à partir des fragments pandoc.

- rend les formules (KaTeX à la construction) ; les formules en ligne trop hautes
  pour l'interligne sont passées en formule centrée ;
- structure théorèmes, démonstrations, corrigés ;
- numérote figures et tableaux, résout les renvois ;
- écrit une page HTML par sous-section, avec plan, sommaire et extras
  (figures interactives, exercices flash, générateurs).
"""
import html as H
import json
import os
import re
import shutil
import subprocess
import unicodedata

from bs4 import BeautifulSoup, NavigableString

import curriculum as C
from convert import THEO, BOXES

from config import WORK as W, OUT, HERE, LANG, REPO
from i18n.ui import _
if LANG == 'en':
    from i18n.donnees import localiser as _localiser
    with open(os.path.join(W, 'donnees_manquantes.txt'), 'w', encoding='utf-8') as _fh:
        _fh.write('\n'.join(sorted(_localiser())))
    from i18n.traduire import code as _code_en
else:
    def _code_en(s):
        return s

d = json.load(open(f'{W}/pages.json'))
PAGES = d['pages']
ENVS = {int(k): v for k, v in d['envs'].items()}
LATEX_IMGS = d['latex_imgs']
IMAGES = json.load(open(f'{W}/images.json'))
from alt_images import ALT as ALT_IMAGES, ALT_LATEX
MATH_IN = json.load(open(f'{W}/math_in.json'))
MATH_OUT = json.load(open(f'{W}/math_out.json'))
PROMOTE = set(json.load(open(f'{W}/promote.json')))
MATH = {(t, bool(dd)): o.get('html') for (t, dd), o in zip(MATH_IN, MATH_OUT)}
MIDX = {(t, bool(dd)): k for k, (t, dd) in enumerate(MATH_IN)}

exec(open(HERE + '/mathcollect.py').read().split('items={}')[0].split('d=json.load')[0])
src_mc = open(HERE + '/mathcollect.py').read()
exec(src_mc[src_mc.index('\ndef '):src_mc.index('items={}')])

SPAN = re.compile(r'<span class="math (inline|display)">(.*?)</span>', re.S)


def slugify(s, n=60):
    s = s.replace('χ', 'khi').replace('α', 'alpha').replace('β', 'beta')
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s[:n].rstrip('-')


SUP = str.maketrans('0123456789+-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')


def plain(htmlstr):
    s = re.sub(r'<sup>([0-9+-]+)</sup>', lambda m: m.group(1).translate(SUP), htmlstr)
    if 'katex' in s:
        # formules : texte tiré du MathML, exposants numériques en caractères en exposant (χ², R²)
        sp = BeautifulSoup(s, 'html.parser')
        for k in sp.select('span.katex'):
            mm = k.find('math')
            if mm is None:
                continue
            for a in mm.find_all('annotation'):
                a.decompose()
            for sup in mm.find_all('msup'):
                enf = [c for c in sup.children if getattr(c, 'name', None)]
                if len(enf) == 2 and re.fullmatch(r'[0-9+\-−]+', enf[1].get_text().strip()):
                    sup.replace_with(enf[0].get_text() + enf[1].get_text().strip().replace('−', '-').translate(SUP))
            k.replace_with(mm.get_text(''))
        s = str(sp)
    s = re.sub(r'<span class="katex-mathml">.*?</span>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    return H.unescape(s).strip()


# ---------------------------------------------------------------------------
# Formules : passe 1, formules en ligne à passer en mode centré
# ---------------------------------------------------------------------------
def math_tex(kind, inner):
    tex = H.unescape(inner)
    if kind == 'inline':
        return re.sub(r'^\\\(|\\\)$', '', tex)
    return re.sub(r'^\\\[|\\\]$', '', tex)


# Formules un peu hautes : laissées dans le texte, débordement neutralisé (voir lhcheck.py)
TASSE = {int(k): v for k, v in json.load(open(f'{W}/tasse.json')).items()}
# Ponctuation qui suit une ligne mathématique : supprimée (une ligne mathématique est annoncée
# par deux points et ne contient jamais de ponctuation)
SPAN_P = re.compile(SPAN.pattern + r'([ \u00a0\u202f]*)([,.;:](?![\w.]))?', re.S)
promoted_src = {}
for p in PAGES:
    for kind, inner in SPAN.findall(p['html'] + p.get('title_html', '')):
        if kind != 'inline':
            continue
        tex = math_tex(kind, inner)
        k = MIDX.get((clean(tex, False), False))
        if k in PROMOTE:
            promoted_src[tex] = None
lst = [[clean(t, True), True] for t in promoted_src]
json.dump(lst, open(f'{W}/promo_in.json', 'w'))
subprocess.run(['node', HERE + '/katex_batch.js', f'{W}/promo_in.json', f'{W}/promo_out.json'], check=True)
for t, o in zip(promoted_src, json.load(open(f'{W}/promo_out.json'))):
    promoted_src[t] = o.get('html')


def render_math(h, allow_promote=True):
    def rep(m):
        kind, inner, sp, punct = m.group(1), m.group(2), m.group(3), m.group(4) or ''
        tex = math_tex(kind, inner)
        if kind == 'inline':
            if allow_promote and promoted_src.get(tex):
                return '<span class="math-bloc">' + promoted_src[tex] + '</span>' + sp
            k = MIDX.get((clean(tex, False), False))
            out = MATH.get((clean(tex, False), False))
            if out is not None and k in TASSE and allow_promote:
                a, b = TASSE[k]
                out = '<span class="math-tasse" style="margin:-%spx 0 -%spx">%s</span>' % (a, b, out)
            if out is None:
                out = '<code>' + H.escape(tex) + '</code>'
            return out + sp + punct
        out = MATH.get((clean(tex, True), True))
        if out is None:
            out = '<code>' + H.escape(tex) + '</code>'
        return out + sp
    return SPAN_P.sub(rep, h)


_SUP = str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')


def _nombre_simple(tex):
    """« 3.280\times 10^{-5} », « (1.388\times 10^{-5}) », « ^{***} »… -> HTML en texte simple, ou None."""
    t = tex.strip().replace(' ', '')
    m = re.fullmatch(r'(\()?(-?)([\d.]+)?(?:\\times10\^\{(-?\d+)\})?(\))?(?:\^\{(\*+)\})?', t)
    if not m or not (m.group(3) or m.group(6)):
        return None
    out = (m.group(1) or '') + ('−' if m.group(2) else '') + (m.group(3) or '')
    if m.group(4):
        out += ' × 10' + m.group(4).translate(_SUP)
    out += (m.group(5) or '')
    if m.group(6):
        out += '<sup>%s</sup>' % m.group(6)
    return out


_BLOCS = ('p', 'li', 'dd', 'td', 'div', 'section', 'details', 'blockquote')


def annonce_formules(soup):
    """Une formule centrée sur sa propre ligne (KaTeX en mode display, ou formule compilée en image) est
    annoncée par deux points : le texte qui la précède immédiatement reçoit « : » s'il n'en a pas."""
    deux_points = ':' if LANG == 'en' else ' :'
    for d in soup.select('.katex-display, img.math-svg'):
        if d.find_parent(class_='katex-display') is not None:
            continue
        node = d
        prev = None
        while True:
            node = node.previous_element
            if node is None:
                break
            if isinstance(node, NavigableString):
                if node.find_parent(class_='katex') is not None or not str(node).strip():
                    continue
                prev = node
                break
        if prev is None or prev.find_parent(['h1', 'h2', 'h3', 'h4', 'summary', 'th', 'caption', 'pre', 'code']) is not None \
                or prev.find_parent(class_='etiquette') is not None:
            continue
        # même bloc que la formule, ou bloc qui la précède directement
        bp = prev.find_parent(_BLOCS)
        bd = d.find_parent(_BLOCS)
        if bp is not bd:
            frere = bd.find_previous_sibling() if bd is not None else None
            if frere is None or (frere is not bp and bp not in frere.find_all(_BLOCS)):
                continue
        t = str(prev).rstrip()
        if t.endswith(':'):
            continue
        if t.endswith(','):
            prev.replace_with(NavigableString(t[:-1].rstrip() + deux_points))
        elif re.search(r'[\w)»»’]$', t):
            prev.replace_with(NavigableString(t + deux_points))


def majuscules_items(soup, p):
    """AFC et ACM : chaque élément de liste commence par une majuscule."""
    if not p['num'].startswith(('B.5', 'B.6')):
        return
    for li in soup.find_all('li'):
        for node in li.descendants:
            if isinstance(node, NavigableString):
                if not str(node).strip():
                    continue
                if node.find_parent(class_='katex') is not None:
                    break
                t = str(node)
                m = re.match(r'(\s*)([a-zàâéèêîôûç])', t)
                if m:
                    node.replace_with(NavigableString(m.group(1) + m.group(2).upper() + t[m.end():]))
                break


def tables_stat(soup, p):
    """Tables statistiques (annexe) : l'exemple de lecture passe sous la table, et chaque table reçoit
    une zone de lecture remplie au clic sur une cellule (assets/js/tables-stat.js)."""
    loi = {'C.1': 'normale', 'C.2': 'student', 'C.3': 'fisher', 'C.4': 'khi2', 'C.5': 'dw'}.get(p['num'])
    if not loi:
        return False
    tables = soup.select('div.tableau > table')
    niveaux = ['0.01', '0.05', '0.10'] if loi in ('fisher', 'dw') else ['']
    for k, t in enumerate(tables):
        t['class'] = (t.get('class') or []) + ['stat']
        t['data-loi'] = loi
        if niveaux[0]:
            t['data-alpha'] = niveaux[min(k, len(niveaux) - 1)]
        wrap = t.parent
        ident = 'lecture-%d' % (k + 1)
        t['data-lecture'] = ident
        # paragraphe d'introduction qui précède la table : son exemple passe sous la table
        intro = wrap.find_previous_sibling('p')
        ex = None
        if intro is not None:
            sc = next((x for x in intro.find_all('span', class_='smallcaps') if x.get_text(strip=True) in ('Exemple', 'Example')), None)
            if sc is not None:
                ex = soup.new_tag('p', attrs={'class': 'exemple-table'})
                noeuds = [sc] + list(sc.next_siblings)
                for n in noeuds:
                    ex.append(n.extract())
        apres = wrap
        if ex is not None:
            apres.insert_after(ex)
            apres = ex
        lec = soup.new_tag('p', attrs={'class': 'lecture-table', 'id': ident, 'aria-live': 'polite'})
        lec.string = (_('Cliquez sur une cellule du tableau pour en obtenir la lecture.') if loi != 'dw'
                      else _('Cliquez sur une valeur du tableau : la paire de bornes correspondante est sélectionnée et sa lecture s’affiche ici.'))
        apres.insert_after(lec)
    return bool(tables)


NOTE_RX = re.compile(r'^\s*(?:\\mathcal\s*S_\{?([PA])\}?\s*:)?(?:\s|\\,|\\;|\\quad|\\phantom\{[^}]*\})*([+\-\u2212]{1,3})\s*$')
NOTES = {'+++': ('n3p', 'indispensable'), '++': ('n2p', 'important'), '+': ('n1p', 'bonus'),
         '-': ('n1m', 'point négatif'), '--': ('n2m', 'à éviter'), '---': ('n3m', 'ligne rouge')}


def _note(soup, sym):
    cl, lib = NOTES[sym]
    sp = soup.new_tag('span', attrs={'class': 'note ' + cl, 'title': _(lib)})
    sp.string = sym.replace('-', '\u2212')
    return sp


def criteres_backtest(soup):
    """Grille d'évaluation d'un backtest (liste à deux niveaux dont chaque critère se termine par une
    cotation « +++ » … « −−− », éventuellement double « S_P : … S_A : … ») : une table par catégorie,
    la cotation dans une colonne sous forme de pastille, et une légende des pastilles."""
    for ol in soup.find_all('ol', recursive=False):
        cats = []
        for it in ol.find_all('li', recursive=False):
            titre, sous = it.find('p', recursive=False), it.find('ol', recursive=False)
            if titre is None or sous is None:
                cats = None
                break
            lignes = []
            for li in sous.find_all('li', recursive=False):
                notes, marques = {}, []
                for k in li.select('.katex'):
                    an = k.find('annotation')
                    m = NOTE_RX.match(an.get_text()) if an is not None else None
                    if m:
                        notes[m.group(1) or '*'] = m.group(2).replace('\u2212', '-')
                        marques.append(k)
                if not notes:
                    cats = None
                    break
                lignes.append((li, notes, marques))
            if cats is None or not lignes:
                cats = None
                break
            cats.append((titre, lignes))
        if not cats:
            continue
        bloc = soup.new_tag('div', attrs={'class': 'criteres'})
        leg = soup.new_tag('div', attrs={'class': 'crit-legende'})
        for sym in ('+++', '++', '+', '-', '--', '---'):
            e = soup.new_tag('span', attrs={'class': 'crit-item'})
            e.append(_note(soup, sym))
            e.append(' ' + _(NOTES[sym][1]))
            leg.append(e)
        bloc.append(leg)
        for i, (titre, lignes) in enumerate(cats, 1):
            double = any('P' in n or 'A' in n for _l, n, _m in lignes)
            h = soup.new_tag('p', attrs={'class': 'crit-cat'})
            num = soup.new_tag('span', attrs={'class': 'crit-n'})
            num.string = '(%d)' % i
            h.append(num)
            sc = titre.find('span', class_='smallcaps') or titre
            for n in list(sc.contents):
                h.append(n.extract())
            bloc.append(h)
            wrap = soup.new_tag('div', attrs={'class': 'tableau'})
            t = soup.new_tag('table', attrs={'class': 'criteres' + (' double' if double else '')})
            th = soup.new_tag('thead')
            tr = soup.new_tag('tr')
            for lib in ([_('Critère'), _('Stratégie prudente'), _('Stratégie agressive')] if double else [_('Critère'), _('Importance')]):
                c = soup.new_tag('th')
                c.string = lib
                tr.append(c)
            th.append(tr)
            t.append(th)
            tb = soup.new_tag('tbody')
            for li, notes, marques in lignes:
                for k in marques:
                    k.decompose()
                tr = soup.new_tag('tr')
                c = soup.new_tag('td')
                par = li.find('p') or li
                for n in list(par.contents):
                    c.append(n.extract())
                # espaces (\hfill, \hspace) laissés en fin de critère
                while c.contents and isinstance(c.contents[-1], NavigableString) and not c.contents[-1].strip():
                    c.contents[-1].extract()
                if c.contents and isinstance(c.contents[-1], NavigableString):
                    c.contents[-1].replace_with(NavigableString(str(c.contents[-1]).rstrip()))
                for vide in c.find_all('span', class_=re.compile('hspace|mspace')):
                    if not vide.get_text(strip=True):
                        vide.decompose()
                tr.append(c)
                for cle in (['P', 'A'] if double else ['*']):
                    n = soup.new_tag('td', attrs={'class': 'crit-note'})
                    sym = notes.get(cle) or notes.get('*')
                    if sym:
                        n.append(_note(soup, sym))
                    tr.append(n)
                tb.append(tr)
            t.append(tb)
            wrap.append(t)
            bloc.append(wrap)
        ol.replace_with(bloc)


def questions_corrige(soup):
    """Corrigés rédigés « Question 1. … Question 2. … » : même présentation que les autres corrigés,
    une liste (1), (2)… dont chaque élément garde les paragraphes et blocs (code, figures) qui suivent."""
    rx = re.compile(r'^\s*Question\s+(\d+)\s*\.?\s*$')

    def numero(k):
        if k.name != 'p':
            return None
        sc = k.find(True)
        if sc is None or sc.name != 'span' or 'smallcaps' not in (sc.get('class') or []):
            return None
        avant = ''.join(str(x) for x in k.contents[:k.contents.index(sc)])
        m = rx.match(sc.get_text())
        return m.group(1) if m and not avant.strip() else None
    for c in soup.select('details.corrige > .contenu'):
        kids = [k for k in c.children if getattr(k, 'name', None)]
        debut = next((k for k in kids if numero(k)), None)
        if debut is None:
            continue
        ol = soup.new_tag('ol', attrs={'class': 'sousq'})
        debut.insert_before(ol)
        li = None
        for k in kids[kids.index(debut):]:
            n = numero(k)
            if n:
                li = soup.new_tag('li', attrs={'data-l': chr(96 + int(n))})  # questions d'exercice : (a), (b), (c)…
                ol.append(li)
                k.find('span', class_='smallcaps').extract()
                if k.contents and isinstance(k.contents[0], NavigableString):
                    k.contents[0].replace_with(NavigableString(str(k.contents[0]).lstrip()))
            li.append(k.extract())


def tables_larges(soup):
    """Tables à nombreuses colonnes (tables statistiques) : police réduite, première colonne fixe
    lors du défilement horizontal."""
    for t in soup.find_all('table'):
        r = t.find('tr')
        if r is not None and len(r.find_all(['td', 'th'])) >= 11:
            t['class'] = (t.get('class') or []) + ['large']


def entetes_longues(soup):
    """Tableaux de texte (pandoc prend la première ligne pour un en-tête) : une ligne d'en-tête faite de
    longues cellules de texte redevient une ligne ordinaire, sans gras."""
    for t in soup.find_all('table'):
        th = t.find('thead')
        if th is None:
            continue
        cells = th.find_all('th')
        if not cells or min(len(c.get_text(' ', strip=True)) for c in cells) < 80:
            continue
        body = t.find('tbody')
        if body is None:
            body = soup.new_tag('tbody')
            t.append(body)
        for c in cells:
            c.name = 'td'
        for r in reversed(th.find_all('tr')):
            r['class'] = [x for x in (r.get('class') or []) if x != 'header']
            body.insert(0, r.extract())
        th.decompose()


def tables_regression(soup):
    """Tables de régression (type stargazer) : nombres en texte (même police que le reste du tableau),
    erreurs-types sous le coefficient en petit, filets horizontaux seulement (style « booktabs »)."""
    for t in soup.find_all('table'):
        txt = t.get_text(' ')
        if 'Variable expliquée' not in txt and 'Dependent variable' not in txt:
            continue
        t['class'] = (t.get('class') or []) + ['reg']
        for k in t.select('span.katex'):
            ann = k.find('annotation')
            h = _nombre_simple(ann.get_text()) if ann else None
            if h is not None:
                k.replace_with(BeautifulSoup('<span class="nb">%s</span>' % h, 'html.parser'))
        lignes = [r for r in t.find_all('tr')]
        for r in lignes:
            if not r.get_text(strip=True):
                r.decompose()
        lignes = [r for r in t.find_all('tr')]

        def premiere(r):
            c = r.find(['td', 'th'])
            return c.get_text(strip=True) if c else ''
        k0 = next((i for i, r in enumerate(lignes) if premiere(r)), len(lignes))
        for r in lignes[:k0]:
            r['class'] = ['entete']
        if k0:
            lignes[k0 - 1]['class'] = ['entete', 'fin-entete']
        stat_vu = False
        for i in range(k0, len(lignes)):
            r = lignes[i]
            if premiere(r):
                suiv = lignes[i + 1] if i + 1 < len(lignes) else None
                if suiv is not None and not premiere(suiv) and suiv.get_text(strip=True).startswith('('):
                    r['class'] = ['coef']
                    suiv['class'] = ['et']
                elif 'et' not in (r.get('class') or []):
                    r['class'] = ['stat'] + ([] if stat_vu else ['debut-stat'])
                    stat_vu = True


def annonce_lignes(soup):
    """Une formule passée sur une ligne à part est annoncée par deux points."""
    for blk in soup.find_all('span', class_='math-bloc'):
        prev = blk.previous_sibling
        while isinstance(prev, NavigableString) and not str(prev).strip():
            prev = prev.previous_sibling
        if isinstance(prev, NavigableString):
            t = str(prev).rstrip()
            if not t.endswith(':'):
                prev.replace_with(NavigableString(t + '\u00a0:'))
        elif prev is not None:
            prev.insert_after(NavigableString('\u00a0:'))
        nxt = blk.next_sibling
        if isinstance(nxt, NavigableString):
            nxt.replace_with(NavigableString(re.sub(r'^[\s\u00a0\u202f]*[,.;:](?![\w.])', '', str(nxt))))


# ---------------------------------------------------------------------------
# Textes ajoutés au cours : points à retenir, questions, glossaire
# ---------------------------------------------------------------------------
import comprehension as CP
import retenir_pages as RTP
import en_pratique as EPR
import glossaire as GL
import python_r as PYR
import exercices_cours as EXC
import exercices_titres as ET

def _strings():
    out = []
    for num, d in CP.P.items():
        out += d.get('retenir', [])
        for q, opts, k, e in d.get('qcm', []):
            out += [q, e] + list(opts)
    out += [g[5] for g in GL.G]
    out += list(GL.EXEMPLES.values())
    for paras, _m in EPR.EP.values():
        out += paras
    for d in (EXC.RAPPELS, EXC.FIN):
        for lst in d.values():
            for en, co in lst:
                out += [en, co]
    # audit de décembre 2026 : points à retenir revus et exercices ajoutés (ajoutés aux pages plus loin)
    import exos_pages as _EXP
    for lst in (RTP.RETENIR_EN if LANG == 'en' else RTP.RETENIR).values():
        out += lst
    for lst in (_EXP.FIN_EN if LANG == 'en' else _EXP.FIN).values():
        for en, co in lst:
            out += [en, co]
    for lst in (_EXP.QCM_EN if LANG == 'en' else _EXP.QCM).values():
        for q, opts, k, e in lst:
            out += [_EXP._en(x) if LANG == 'en' else x for x in [q, e] + list(opts)]
    return out


def _render_texts(strings):
    maths = []
    for s in strings:
        maths += [(coupable(m), False) for m in re.findall(r'\\\((.*?)\\\)', s, re.S)]
        maths += [(m.strip(), True) for m in re.findall(r'\\\[(.*?)\\\]', s, re.S)]
    uniq = list(dict.fromkeys(maths))
    json.dump([[m, d] for m, d in uniq], open(f'{W}/extra_in.json', 'w'))
    subprocess.run(['node', KATEX_JS, f'{W}/extra_in.json', f'{W}/extra_out.json'], check=True)
    res = json.load(open(f'{W}/extra_out.json'))
    for (m, d), o in zip(uniq, res):
        if o.get('error'):
            print('KATEX', m[:80], o['error'][:80])
    out = {(m, d): (o.get('html') or H.escape(m)) for (m, d), o in zip(uniq, res)}
    # Même traitement que le texte du cours (lhcheck.py) : une formule en ligne plus haute
    # que la ligne est « tassée » par des marges négatives (au plus 10 px de chaque côté).
    inl = [(m, d) for (m, d) in uniq if not d and out[(m, d)].startswith('<span class="katex')]
    marges = _mesurer_hauteurs([out[k] for k in inl])
    for k, mg in zip(inl, marges):
        if mg is None:
            continue
        a, b = mg
        if a > 10 or b > 10:
            print('TROP HAUTE', k[0][:90])
        out[k] = '<span class="math-tasse" style="margin:-%spx 0 -%spx">%s</span>' % (min(a, 10.5), min(b, 10.5), out[k])
    return out


def _mesurer_hauteurs(htmls):
    cache_f = f'{W}/extra_lh.json'
    try:
        cache = json.load(open(cache_f))
    except Exception:
        cache = {}
    manquants = [h for h in dict.fromkeys(htmls) if h not in cache]
    if manquants:
        from playwright.sync_api import sync_playwright
        site = REPO + '/assets'
        page = (f'<html><head><link rel="stylesheet" href="file://{site}/vendor/katex/katex.min.css">'
                f'<link rel="stylesheet" href="file://{site}/css/site.css"></head><body>'
                '<div class="prose" style="width:3000px"><p id="ref"><span class="r">Ab</span> cd</p>')
        for k, h in enumerate(manquants):
            page += f'<p id="m{k}"><span class="r">Ab</span> {h} cd</p>'
        page += '</div></body></html>'
        open(f'{W}/lh_extra.html', 'w').write(page)
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto(f'file://{W}/lh_extra.html')
            pg.wait_for_timeout(1500)
            hs = pg.evaluate("[...document.querySelectorAll('p')].map(e=>[e.id,e.getBoundingClientRect().height,"
                             "e.querySelector('.r').getBoundingClientRect().top-e.getBoundingClientRect().top])")
            b.close()
        ref = [x for x in hs if x[0] == 'ref'][0]
        LH, R0 = ref[1], ref[2]
        for id_, hgt, rt in hs:
            if id_ == 'ref':
                continue
            k = int(id_[1:])
            if hgt <= LH + 0.5:
                cache[manquants[k]] = None
            else:
                a = max(rt - R0, 0)
                cache[manquants[k]] = [round(a + 0.5, 1), round(max(hgt - LH - a, 0) + 0.5, 1)]
        json.dump(cache, open(cache_f, 'w'))
    return [cache[h] for h in htmls]


KATEX_JS = HERE + '/katex_batch.js'
_TEX = _render_texts(_strings())


# ---------------------------------------------------------------------------
# Typographie française dans les nœuds texte
# ---------------------------------------------------------------------------
from typo import NBSP, NNBSP, typo_text, typo_soup  # noqa: E402,F401
import code_exos as CE  # noqa: E402


def tx(s):
    parts = re.split(r'(\\\(.*?\\\)|\\\[.*?\\\])', s, flags=re.S)
    out = []
    for k, p in enumerate(parts):
        if p.startswith('\\('):
            out.append(_TEX.get((coupable(p[2:-2]), False), H.escape(p)))
        elif p.startswith('\\['):
            out.append('</p>' + _TEX.get((p[2:-2].strip(), True), H.escape(p)) + '<p>')
        else:
            # code entre accents graves (`git push`, code_exos.py) : en police de code, à l'abri de la typographie
            for j, q in enumerate(re.split(r'(`[^`\n]*`)', p)):
                if q.startswith('`') and q.endswith('`') and len(q) > 1:
                    # un fragment à plusieurs mots (commande) : classe cmd, son paragraphe est aligné à gauche (site.css)
                    out.append('<code%s>%s</code>' % (' class="cmd"' if ' ' in q.strip('`').strip() else '',
                                                      H.escape(q[1:-1], quote=False)))
                    continue
                t = H.escape(typo_text(q, k > 0 or j > 0), quote=False)
                # noms de fichiers, de commandes et d'arguments écrits \texttt{…} dans les données : en police de code
                t = re.sub(r'\\texttt\{([^{}]*)\}', lambda m: '<code>%s</code>' % m.group(1).replace('\\_', '_'), t)
                out.append(t)
    return re.sub(r'<p>\s*</p>', '', ''.join(out))


GLOSS_PAGE = []
for gid, terme, en, formes, page, df in GL.G:
    if LANG == 'en':
        # en anglais : le terme anglais d'abord, son équivalent français à côté
        terme, en = en[0].upper() + en[1:], terme
    GLOSS_PAGE.append(dict(id=gid, terme=terme, en=en, formes=formes, cours=GL.cours(page),
                           re=re.compile(r'(?<![A-Za-zÀ-ÿ])(' + '|'.join((re.escape(f) if sum(c.isupper() for c in f) >= 2 else '(?i:' + re.escape(f) + ')') for f in formes) + r')(?![A-Za-zÀ-ÿ])'),
                           html=tx(df), ex=tx(GL.EXEMPLES[gid]) if gid in GL.EXEMPLES else ''))


# ---------------------------------------------------------------------------
# Adresses des pages
# ---------------------------------------------------------------------------
def sans_point(t):
    """Un titre ne se termine jamais par un point."""
    return re.sub(r'(?<!\.\.)\.\s*$', '', t.rstrip())


for i, p in enumerate(PAGES):
    p['i'] = i
    p['title_html'] = sans_point(p['title_html'])
    p['plain'] = typo_text(sans_point(plain(render_math(p['title_html'], False))))
    p['folder'] = C.COURSES[p['course']]['dossier']
    if p.get('apropos'):
        p['file'] = p['apropos']
    elif p['niv'] == 'chapter' and p['chap'] == 'C':
        p['file'] = 'tables-statistiques.html'
    elif p['niv'] == 'chapter':
        p['file'] = 'chapitre-%s.html' % p['achap'].lower()
    elif p['aff']:
        p['file'] = '%s-%s.html' % (p['aff'].replace('.', '-').lower(), slugify(p['plain'], 50))
    else:
        p['file'] = '%s-%s.html' % (p['chap'].lower(), slugify(p['plain'], 50))
    p['url'] = '%s/%s' % (p['folder'], p['file'])
    # pages réellement écrites
    p['emit'] = p['niv'] in ('chapter', 'sub') or (p['niv'] == 'section' and (p.get('has_intro') or not p.get('has_subs')))

# Noms de fichiers : ceux de la version française dans les deux langues (la bascule FR / EN garde le
# chemin). La construction française les note dans work/fichiers.json ; l'anglaise les reprend.
_FICHIERS = os.path.join(HERE, 'work', 'fichiers.json')
if LANG == 'fr':
    with open(_FICHIERS, 'w', encoding='utf-8') as _fh:
        json.dump(['%s|%s|%s' % (p['num'], p.get('apropos') or '', p['file']) for p in PAGES], _fh)
elif os.path.exists(_FICHIERS):
    _fr = json.load(open(_FICHIERS, encoding='utf-8'))
    assert len(_fr) == len(PAGES), 'structure différente entre les versions française et anglaise'
    for p, _e in zip(PAGES, _fr):
        _num, _ap, _f = _e.split('|')
        assert _num == p['num'] and _ap == (p.get('apropos') or ''), (_num, p['num'])
        p['file'] = _f
        p['url'] = '%s/%s' % (p['folder'], p['file'])

BYNUM = {p['num']: p for p in PAGES if p['num']}
# Ancienne annexe A : une page remplacée par un générateur renvoie vers le générateur intégré à la
# page de cours ; un exercice déplacé renvoie vers sa place dans la page hôte.
for p in PAGES:
    if p.get('remplace'):
        g = C.GENERATEURS[p['remplace']]
        hote = BYNUM[g['page']]
        graine = C.GRAINE_RENVOI.get(p['num'])
        p['url'] = hote['url'] + ('?seed-%s=%s' % (p['remplace'], graine) if graine else '') + '#exercice-' + p['remplace']
        p['aff'] = hote['aff']
    elif p.get('hote'):
        hote = BYNUM[p['hote']]
        p['ancre'] = 'exercice-' + p['num'].replace('.', '-').lower()
        p['url'] = hote['url'] + '#' + p['ancre']
        p['aff'] = hote['aff']
# pour une section sans introduction : lien vers sa première sous-section
for i, p in enumerate(PAGES):
    if p['niv'] == 'section' and not p['emit']:
        p['target'] = PAGES[i + 1]['url']
    else:
        p['target'] = p['url']
EMITTED = [p for p in PAGES if p['emit']]


# ---------------------------------------------------------------------------
# Structure des environnements
# ---------------------------------------------------------------------------
CHEVRON = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#2448c7" stroke-width="2.5" aria-hidden="true"><path d="M9 6l6 6-6 6"></path></svg>'
THEO_SLUG = {'theo': 'theoreme', 'prop': 'proposition', 'coro': 'corollaire', 'lemme': 'lemme', 'defi': 'definition', 'axiome': 'axiome'}


def build_envs(h, page):
    """Remplace les marqueurs par la structure HTML ; renvoie (html, liste d'énoncés)."""
    enonces = []
    pat = re.compile(r'<p>ZZ(BEGIN|END)x(\w+)x(\d+)ZZ</p>(?:\s*<p>ZZTITLE (.*?)</p>)?', re.S)

    def rep(m):
        kind, env, eid, title = m.group(1), m.group(2), int(m.group(3)), (m.group(4) or '').strip()
        if kind == 'END':
            tail = m.group(0)[m.group(0).index('</p>') + 4:]
            close = '</div></details>' if env in ('proof', 'meth', 'pouce', 'focusplus') else '</div>'
            return close + (tail if tail.strip() else '')
        info = ENVS.get(eid, {})
        if env in THEO:
            num = info.get('num', '')
            anchor = '%s-%s' % (THEO_SLUG[env], num or 'c%d' % eid)
            name = ('%s %s' % (THEO[env], num)) if num else THEO[env]
            enonces.append(dict(id=anchor, name=name, title=title, env=env, num=num))
            lab = '<b>%s</b>' % name + (' <span>(%s)</span>' % title if title else '')
            return '<div class="enonce %s" id="%s"><p class="etiquette">%s</p>' % (env, anchor, lab)
        if env == 'proof':
            last = [e for e in enonces if e['env'] != 'proof']
            of = ''
            if last:
                if LANG == 'en':
                    of = ('Proof of %s %s' % (THEO[last[-1]['env']], last[-1]['num'])).rstrip()
                else:
                    art = {'theo': 'du théorème', 'prop': 'de la proposition', 'lemme': 'du lemme', 'coro': 'du corollaire',
                           'defi': 'de la définition', 'axiome': 'de l’axiome'}[last[-1]['env']]
                    of = ('Démonstration %s %s' % (art, last[-1]['num'])).rstrip()
                if last[-1]['title']:
                    of += ' (' + plain(render_math(last[-1]['title'], False)) + ')'
            enonces.append(dict(id='demo-%d' % eid, name=BOXES['proof'], title='', env='proof', of=of))
            return '<details class="repli demo" id="demo-%d"><summary>%s%s</summary><div class="contenu">' % (eid, CHEVRON, BOXES['proof'])
        if env in ('meth', 'pouce'):
            cls = 'corrige' if env == 'meth' else 'pouce'
            label = BOXES[env] + (((': ' if LANG == 'en' else ' : ') + title) if title else '')
            return '<details class="repli %s"><summary>%s%s</summary><div class="contenu">' % (cls, CHEVRON, label)
        # encadrés du cours d'intelligence artificielle
        if env == 'focusplus':
            return '<details class="repli focusplus"><summary>%s%s %s <span class="pastille">%s</span></summary><div class="contenu">' % (
                CHEVRON, BOXES[env], title, _('approfondissement'))
        if env in ('focus', 'vigilance', 'debat', 'synthese', 'codeia'):
            label = {'focus': '%s %s' % (BOXES[env], title), 'vigilance': title or BOXES[env],
                     'debat': BOXES[env] + ((' : ' if LANG != 'en' else ': ') + title if title else ''),
                     'synthese': BOXES[env], 'codeia': title or BOXES[env]}[env]
            return '<div class="bloc %s"><p class="etiquette">%s</p>' % (env, label)
        label = BOXES[env] + (' (%s)' % title if title else '')
        if env == 'retenir':
            # tout est à retenir : pas de cadre, un simple intertitre
            return '<div class="retenir-chap"><h2 id="retenir-chapitre">%s</h2>' % label
        return '<div class="bloc %s"><p class="etiquette">%s</p>' % (env, label)

    return pat.sub(rep, h), enonces


# ---------------------------------------------------------------------------
# Passe sur toutes les pages : HTML, ancres, figures
# ---------------------------------------------------------------------------
LABELS = {}       # id de label -> (url, ancre, texte)
FIGNUM = [0]
TABNUM = [0]
FIGC, TABC = {}, {}   # numérotation des figures et tableaux propre à chaque cours


def alt_latex(kind, src):
    """Texte alternatif d'une formule ou d'un schéma compilé depuis le LaTeX : le nom de la matrice
    définie, ou les textes des nœuds du schéma (remplacés par la légende quand la figure en a une)."""
    en = LANG == 'en'
    if kind == 'math':
        m = re.match(r'\s*(\\widehat\{)?\\textbf\{(\w+)\}(_\{?(\w+)\}?)?', src)
        nom = (m.group(2) + (m.group(4) or '') + ((' hat' if en else ' chapeau') if m.group(1) else '')) if m else ''
        return (('Matrix ' if en else 'Matrice ') + nom).strip()
    for motif, fr_, en_ in ALT_LATEX:
        if re.search(motif, src, flags=re.S):
            return en_ if en else fr_
    textes = []
    for st in re.findall(r'\\node\b(.*?);', src, flags=re.S):
        gr = re.findall(r'\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}', st)
        if not gr:
            continue
        t = gr[-1]
        t = t.replace('\\\\', ' ').replace('\\%', '%').replace('\\ ', ' ')
        t = re.sub(r'\[\d+pt\]', ' ', t)
        t = re.sub(r'\\(?:color|textcolor)\{[^{}]*\}', ' ', t)
        t = re.sub(r'\\[a-zA-Z]+\*?', ' ', t)
        t = re.sub(r'[{}$_^~]', ' ', t)
        t = re.sub(r'\s+', ' ', t).strip(' .,;')
        if len(t) > 1 and t not in textes and not re.fullmatch(r'[\d\s.,()+\-]+', t):
            textes.append(t)
    tete = 'Diagram' if en else 'Schéma'
    corps = ('; ' if en else ' ; ').join(textes)
    if len(corps) > 300:
        corps = corps[:300].rsplit(' ', 1)[0] + '…'
    return tete + (': ' if en else ' : ') + corps if corps else tete


def img_tag(src, style):
    if src.startswith('ZZLATEXIMG'):
        k = int(src[len('ZZLATEXIMG'):])
        kind = LATEX_IMGS[k][0]
        cls = 'math-svg' if kind == 'math' else 'figure-latex'
        # taille : le LaTeX est compilé en 11 pt (1 pt = 1 px dans le SVG) ; agrandi pour que ses caractères
        # aient la taille des formules du texte (KaTeX, environ 22 px en display), un peu moins pour les dessins
        st = ''
        try:
            with open(os.path.join(OUT, 'assets', 'img', 'latex', 'latex-%d.svg' % k), encoding='utf-8') as fh:
                w = float(re.search(r'<svg[^>]*\swidth="([\d.]+)', fh.read(600)).group(1))
            st = ' style="width:%dpx"' % round(w * (1.9 if kind == 'math' else 1.45))
        except (OSError, AttributeError, ValueError):
            pass
        img = '<img class="%s" src="../assets/img/latex/latex-%d.svg" alt="%s" loading="lazy"%s>' % (
            cls, k, H.escape(alt_latex(kind, LATEX_IMGS[k][1])), st)
        # formule compilée en image : jamais réduite (même taille que les formules KaTeX) ; trop large, elle défile
        return '<span class="math-svg-defile">%s</span>' % img if kind == 'math' else img
    out = IMAGES.get(src)
    if not out:
        return '<span class="manque">[%s : %%s]</span>' % _('figure absente de l’archive') % H.escape(src.split('/')[-1])
    st = ''
    m = re.search(r'width:\s*([\d.]+)\s*cm', style or '')
    if m:
        st = ' style="width:%dpx"' % round(float(m.group(1)) * 55)
    alt = ALT_IMAGES.get(out, ('', ''))[LANG == 'en']
    return '<img src="../assets/img/cours/%s" alt="%s" loading="lazy"%s>' % (out, H.escape(alt), st)


def numeroter_titres(soup, p):
    """Intertitres de la page (\\subsubsection, \\paragraph) : numérotés à la suite du numéro de
    la page, sans point final. Les intertitres déjà repérés par une lettre (« a) ») gardent la leur."""
    base = '' if (p.get('hote') or p.get('remplace')) else p['aff']
    k2 = k3 = 0
    vu_h2 = False
    for h in soup.find_all(['h2', 'h3']):
        if h.find_parent(class_='footnotes') or (h.get('id') or '').startswith('retenir'):
            continue
        for t in reversed(list(h.find_all(string=True))):
            if t.strip():
                t.replace_with(NavigableString(sans_point(str(t))))
                break
        txt = h.get_text(' ', strip=True)
        if not base or re.match(r'^[a-zA-Z]\)\s', txt):
            continue
        if h.name == 'h2' or not vu_h2:
            if h.name == 'h2':
                vu_h2 = True
            k2 += 1
            k3 = 0
            n = '%s.%d' % (base, k2)
        else:
            k3 += 1
            n = '%s.%d.%d' % (base, k2, k3)
        sp = soup.new_tag('span', attrs={'class': 'hn'})
        sp.string = n
        h.insert(0, ' ')
        h.insert(0, sp)


LANGUES = ('<span class="langages" role="group" aria-label="%s">' % _('Langage du code') +
           '<button type="button" data-lang="r" aria-pressed="true">R</button>'
           '<button type="button" data-lang="py" aria-pressed="false">Python</button></span>')


_PY_DEJA = {}


def bascule_python(soup, p):
    """Codes R accompagnés de leur équivalent Python : une bascule R / Python dans l'encadré."""
    cle = p.get('py_de', p['num'])
    if cle not in PYR.PAGES:
        return
    a, b = PYR.PAGES[cle]
    pres = soup.find_all('pre')
    if 'py_de' in p:
        # page découpée (eclatements.py) : ses encadrés suivent ceux des pages précédentes du découpage
        a += _PY_DEJA.get(cle, 0)
        _PY_DEJA[cle] = _PY_DEJA.get(cle, 0) + len(pres)
        b = min(b, a + len(pres))
    assert len(pres) == b - a, (p['num'], len(pres), b - a)
    boites = []
    for k, pre in enumerate(pres):
        pre['class'] = (pre.get('class') or []) + ['lang-r']
        py = soup.new_tag('pre', attrs={'class': 'lang-py', 'hidden': ''})
        code = soup.new_tag('code', attrs={'class': 'language-python'})
        code.string = _code_en(PYR.PY[a + k])
        py.append(code)
        pre.insert_after(py)
        boite = pre.find_parent('div', class_='code') or pre.find_parent('div', class_='code2')
        if boite is not None and boite not in boites:
            boites.append(boite)
            et = boite.find('p', class_='etiquette')
            if et is not None:
                lab = et.get_text()
                et.clear()
                r = soup.new_tag('span', attrs={'class': 'lab-r'})
                r.string = lab
                y = soup.new_tag('span', attrs={'class': 'lab-py', 'hidden': ''})
                y.string = lab.replace('sous R', 'en Python').replace('langage R', 'langage Python')
                et.append(r)
                et.append(y)
                et.append(BeautifulSoup(LANGUES, 'html.parser'))
        elif boite is None:
            pre.insert_before(BeautifulSoup('<div class="bascule-code">' + LANGUES + '</div>', 'html.parser'))


def paras(s):
    """Paragraphes d'un énoncé ou d'un corrigé. Les questions repérées par (a), (b)… ou 1., 2.… forment
    une liste, présentée comme les listes du cours ; les paragraphes qui suivent une question (calculs,
    suite du raisonnement) restent dans celle-ci."""
    # blocs de code entre ``` : préservés tels quels (lignes, espaces), rendus en <pre>
    codes = []

    def garde(m):
        codes.append(m.group(1).strip('\n'))
        return '\n\nZZCODE%dZZ\n\n' % (len(codes) - 1)
    s = re.sub(r'```\n?(.*?)```', garde, s, flags=re.S)
    s = CE.marquer(s)
    s = re.sub(r'\n(?=\([a-h]\)\s)', '\n\n', s.strip())
    out, liste = [], None

    def bloc(x):
        m = re.fullmatch(r'ZZCODE(\d+)ZZ', x)
        if m:
            return '<pre><code>%s</code></pre>' % H.escape(codes[int(m.group(1))], quote=False)
        lignes = x.split('\n')
        k = next((i for i, l in enumerate(lignes) if l.startswith('- ')), None)
        if k is not None and all(l.startswith('- ') for l in lignes[k:]):
            # liste à puces : lignes « - … », éventuellement précédées d'une phrase d'introduction
            intro = '\n'.join(lignes[:k]).strip()
            return (('<p>%s</p>' % tx(intro) if intro else '') +
                    '<ul>%s</ul>' % ''.join('<li><p>%s</p></li>' % tx(l[2:].strip()) for l in lignes[k:]))
        return '<p>%s</p>' % tx(x)

    def fermer(liste):
        return '<ol class="sousq">%s</ol>' % ''.join(
            '<li data-l="%s">%s</li>' % (chr(96 + int(lab)) if lab.isdigit() else lab, ''.join(bloc(x) for x in corps)) for lab, corps in liste[1])
    for x in re.split(r'\n\s*\n', s):
        x = x.strip()
        if not x:
            continue
        m = re.match(r'\(([a-h])\)\s+|(\d{1,2})\.\s+(?=[A-ZÉÈÀÂÊÎÔÛÇ])', x)
        if m:
            genre = 'a' if m.group(1) else '1'
            if liste is not None and liste[0] != genre:
                out.append(fermer(liste))
                liste = None
            if liste is None:
                liste = [genre, []]
            liste[1].append([m.group(1) or m.group(2), [x[m.end():]]])
        elif liste is not None:
            liste[1][-1][1].append(x)
        else:
            out.append(bloc(x))
    if liste is not None:
        out.append(fermer(liste))
    return re.sub(r'<p>\s*</p>', '', ''.join(out))


def exo_html(etiquette, en, co, ident='', niveau=None):
    # niveau de difficulté (niveaux.py) : attribut data-niveau et pastille à la suite du titre
    nv = (' data-niveau="%s"' % niveau) if niveau is not None else ''
    pastille = NV.badge(niveau, _) if niveau is not None else ''
    return ('<div class="bloc exo"%s%s><p class="etiquette">%s%s</p>%s'
            '<details class="repli corrige"><summary>%s%s</summary><div class="contenu">%s</div></details></div>') % (
                (' id="%s"' % ident) if ident else '', nv, etiquette, pastille, paras(en), CHEVRON, BOXES['meth'], paras(co))


def exercices_rappels(soup, p):
    """Chapitre 1 : un court exercice corrigé après chaque élément rappelé (intertitre numéroté)."""
    lst = EXC.RAPPELS.get(p['num'])
    if not lst:
        return
    titres = [h for h in soup.find_all(['h2', 'h3'], recursive=False) if h.find('span', class_='hn')]
    assert len(titres) == len(lst), (p['num'], len(titres), len(lst))
    for k, (h, (en, co)) in enumerate(zip(titres, lst)):
        n = h.find('span', class_='hn').get_text()
        bloc = BeautifulSoup(exo_html(_('Exercice') + ' ' + n, en, co, 'exercice-' + n.replace('.', '-')), 'html.parser')
        if k + 1 < len(titres):
            titres[k + 1].insert_before(bloc)
        else:
            soup.append(bloc)


def titre_renvoi(p):
    """Texte d'un renvoi (\\ref) vers une page : son numéro, ou le titre de l'exercice pour
    les exercices de l'ancienne annexe A (déplacés dans une page ou remplacés par un générateur)."""
    if p.get('remplace'):
        return _('« %s »') % C.GENERATEURS[p['remplace']]['titre']
    if p.get('hote'):
        return _('« %s »') % p['plain']
    return p['aff']


def process_page(p):
    h = p['html']
    h = re.sub(r'<embed src="([^"]+)"(?: style="([^"]*)")? />', lambda m: img_tag(m.group(1), m.group(2)), h)
    h = re.sub(r'<img src="(?!\.\./assets/)([^"]+)"(?: style="([^"]*)")?[^>]*/?>', lambda m: img_tag(m.group(1), m.group(2)), h)
    h, enonces = build_envs(h, p)
    h = render_math(h)
    # niveaux de titres : la page est le h1
    h = re.sub(r'<(/?)h3([ >])', r'<\1h2\2', h)
    h = re.sub(r'<(/?)h4([ >])', r'<\1h3\2', h)
    soup = BeautifulSoup(h, 'html.parser')
    numeroter_titres(soup, p)
    # (chapitre 1 : les exercices des rappels sont regroupés en fin de page, voir article_extras)
    # paragraphes ne contenant que des images : centrés
    for para in soup.find_all('p'):
        kids = [k for k in para.contents if not (isinstance(k, str) and not k.strip())]
        if kids and all(getattr(k, 'name', None) == 'img' for k in kids):
            para['class'] = para.get('class', []) + ['illustration']
    # étapes de démonstration
    for ul in soup.select('details.demo ul'):
        lis = ul.find_all('li', recursive=False)
        if lis and all((li.find(['p']) or li).find('span', class_='smallcaps') for li in lis):
            ul['class'] = ['etapes']
            for li in lis:
                sc = (li.find('p') or li).find('span', class_='smallcaps')
                sc['class'] = ['etape']
    # tableaux
    for t in soup.find_all('table'):
        if t.parent.name != 'div' or 'tableau' not in (t.parent.get('class') or []):
            wrap = soup.new_tag('div', attrs={'class': 'tableau'})
            t.wrap(wrap)
        cap = t.find('caption')
        if cap:
            TABNUM[0] += 1
            TABC[p['course']] = TABC.get(p['course'], 0) + 1
            t['data-num'] = str(TABC[p['course']])
            b = soup.new_tag('b')
            b.string = _('Tableau') + ' %d. ' % TABC[p['course']]
            cap.insert(0, b)
        for el in t.find_all(['th', 'td']):
            if el.get('style'):
                al = re.search(r'text-align:\s*(\w+)', el['style'])
                el['style'] = 'text-align:%s' % al.group(1) if al else ''
    # figures
    for f in soup.find_all('figure'):
        cap = f.find('figcaption')
        if cap and cap.get_text(strip=True):
            FIGNUM[0] += 1
            FIGC[p['course']] = FIGC.get(p['course'], 0) + 1
            f['data-num'] = str(FIGC[p['course']])
            # schéma compilé depuis le LaTeX : sa légende lui sert de texte alternatif
            im = f.find('img', class_='figure-latex')
            if im is not None:
                cc = BeautifulSoup(str(cap), 'html.parser')
                for x in cc.select('.katex-html'):
                    x.decompose()
                for x in cc.select('.katex-mathml'):
                    an = x.find('annotation')
                    x.replace_with(' %s ' % (an.get_text() if an else ''))
                im['alt'] = re.sub(r'\s+', ' ', cc.get_text(' ', strip=True)).strip()
            b = soup.new_tag('b')
            b.string = _('Figure') + ' %d. ' % FIGC[p['course']]
            cap.insert(0, b)
    # notes de bas de page
    for a in soup.find_all('aside', class_='footnotes'):
        a['class'] = ['footnotes']
    # centrage pandoc
    for dv in soup.find_all('div', class_='center'):
        dv['class'] = ['centre']
    # ancres de label
    for t in list(soup.find_all(string=re.compile('ZZLABEL'))):
        s = str(t)
        for lid in re.findall(r'ZZLABEL(\w+)ZZ', s):
            enon = t.find_parent('div', class_='enonce')
            fig = t.find_parent('figure')
            tab = t.find_parent('table')
            if enon is None and fig is None and tab is None:
                # \\label placé juste après la légende : pandoc le sort du tableau ou de la figure
                blk = t.find_parent(['p', 'div'])
                prev = blk.find_previous_sibling() if blk is not None else None
                if prev is not None and prev.name == 'div' and 'tableau' in (prev.get('class') or []):
                    tab = prev.find('table')
                elif prev is not None and prev.name == 'figure':
                    fig = prev
            ancre = None
            for el in (fig, tab):
                if el is not None and el.get('data-num'):
                    el['id'] = el.get('id') or lid
                    ancre = el['id']
            if enon is not None:
                text = enon.get('id', '').split('-')[-1]
                kind = enon.get('id', '').split('-')[0]
                label_txt = text
            elif fig is not None:
                label_txt = fig.get('data-num', p['aff'])
            elif tab is not None:
                label_txt = tab.get('data-num', p['aff'])
            else:
                label_txt = titre_renvoi(p)
            LABELS[lid] = ((p['url'] if p['emit'] else p['target']) + ('#' + ancre if ancre else ''), lid, label_txt)
        new = re.sub(r'ZZLABEL(\w+)ZZ', '', s)
        t.replace_with(NavigableString(new))
        par = None
    # paragraphes vides (étiquettes seules, espaces) : supprimés
    for para in soup.find_all('p'):
        if para.get('class'):
            continue
        if not para.get_text().replace('\u2063', '').replace('\xa0', '').strip() and not para.find(True):
            para.decompose()
    # appel de note : jamais seul en début de ligne
    for a in soup.find_all('a', class_='footnote-ref'):
        prev = a.previous_sibling
        if isinstance(prev, NavigableString):
            txt = str(prev)
            m = re.search(r'(\S+)\s*$', txt)
            if m:
                prev.replace_with(NavigableString(txt[:m.start()]))
                w = soup.new_tag('span', attrs={'class': 'insec'})
                a.insert_before(w)
                w.append(NavigableString(m.group(1)))
                w.append(a.extract())
        elif prev is not None and getattr(prev, 'name', None) == 'span' and 'katex' in (prev.get('class') or []):
            w = soup.new_tag('span', attrs={'class': 'insec'})
            prev.insert_before(w)
            w.append(prev.extract())
            w.append(a.extract())
    for lid in p.get('title_labels', []):
        LABELS[lid] = (p['target'], '', titre_renvoi(p))
    bascule_python(soup, p)
    # étiquettes ancres réelles : on pose un id sur l'élément porteur
    p['soup'] = soup
    p['enonces'] = enonces


for p in PAGES:
    process_page(p)

# ancres : remet les id après coup (on garde simple : renvoi vers la page)
FILE_OF_URL = {}


def ref_html(lid, from_folder):
    tgt = LABELS.get(lid)
    if not tgt:
        return '?'
    url, anchor, txt = tgt
    return '<a href="../%s">%s</a>' % (url, H.escape(txt))


# ---------------------------------------------------------------------------
# Plan (navigation) par cours
# ---------------------------------------------------------------------------
def nav_tree(course):
    """Plan d'un cours selon la numérotation affichée : chapitres > sections > sous-sections."""
    chaps = []
    cur = None
    for p in PAGES:
        if p['course'] != course or not p['niv']:
            continue
        if p['niv'] == 'chapter':
            cur = dict(page=p, secs=[])
            chaps.append(cur)
        elif p['niv'] == 'section':
            cur['secs'].append(dict(page=p, subs=[]))
        else:
            cur['secs'][-1]['subs'].append(p)
    return chaps


def chapitre_de(p):
    """Page de chapitre (numérotation affichée) dont relève la page p."""
    for q in PAGES:
        if q['niv'] == 'chapter' and q['course'] == p['course'] and not q.get('apropos') and q['achap'] == p['achap']:
            return q
    return p


def mot_chapitre(p):
    return _('Annexe') if (p['achap'].isalpha() or not p['achap']) else _('Chapitre')


NAV = {c: nav_tree(c) for c in C.COURSES}


def chap_label(p):
    return '' if p.get('apropos') else p['achap']


def nav_html(page):
    course = page['course']
    out = ['<nav class="plan" id="plan" aria-label="%s"><div class="titre-cours">%s</div>' % (_('Plan du cours'), C.COURSES[course]['titre'])]
    for ch in NAV[course]:
        cp = ch['page']
        opened = cp is chapitre_de(page)
        hp = cp['chap'] in C.HORS_PROGRAMME
        label = cp['plain']
        if cp['chap'] == 'C':
            label = _('Tables statistiques')
        if cp.get('apropos'):
            label = _('Présentation du cours')
        note = ' <span class="hp">(M1)</span>' if hp else ''
        cur = ' aria-current="page"' if cp is page else ''
        n = chap_label(cp)
        out.append('<div class="chap%s"><a href="../%s"%s><span class="n">%s</span><span>%s%s</span></a>' % (
            ' ouvert' if opened else '', cp['target'], cur, n, H.escape(label), note))
        out.append('<div class="secs">')
        for s in ch['secs']:
            sp = s['page']
            inside = sp is page or any(x is page for x in s['subs'])
            cur = ' aria-current="page"' if sp is page else ''
            out.append('<div class="sec%s"><a href="../%s"%s>%s</a>' % (' ouvert' if inside else '', sp['target'], cur, H.escape(sp['plain'])))
            if s['subs']:
                out.append('<div class="subs">')
                for sb in s['subs']:
                    cur = ' aria-current="page"' if sb is page else ''
                    out.append('<a href="../%s"%s>%s</a>' % (sb['url'], cur, H.escape(sb['plain'])))
                out.append('</div>')
            out.append('</div>')
        out.append('</div></div>')
    out.append('<div class="sep"></div><a href="../exercices.html">%s</a><a href="../revisions.html">%s</a><a href="../glossaire.html">%s</a><a href="../formulaire.html">%s</a><a href="../progression.html">%s</a>' % (_('Tous les exercices'), _('Révisions'), _('Glossaire'), _('Formulaire'), _('Ma progression')) + '')
    out.append('</nav>')
    return '\n'.join(out)


def plan_site_html():
    """Plan détaillé du site (page plan-du-site.html, écrite par pages_common) : pour chaque cours, ses chapitres,
    leurs sections et leurs pages, avec la feuille d'exercices et l'interrogation de chaque chapitre."""
    out = ['<nav class="ps-sommaire" aria-label="%s">' % _('Cours') + ''.join(
        '<a href="#plan-%s">%s</a>' % (c, info['titre']) for c, info in C.COURSES.items()) + '<a href="#plan-outils">%s</a></nav>' % _('Outils')]
    for c, info in C.COURSES.items():
        pres = [ch['page'] for ch in NAV[c] if ch['page'].get('apropos')]
        out.append('<section class="ps-cours" id="plan-%s"><h2>%s</h2>%s<div class="ps-chapitres">' % (c, info['titre'], ''.join(
            '<p class="ps-presentation"><a href="../%s">%s</a></p>' % (q['target'], _('Présentation du cours')) for q in pres)))
        for ch in NAV[c]:
            cp = ch['page']
            if cp.get('apropos'):
                continue
            label = cp['plain']
            if cp['chap'] == 'C':
                label = _('Tables statistiques')
            if cp.get('apropos'):
                label = _('Présentation du cours')
            n = chap_label(cp)
            out.append('<div class="ps-chap"><h3><a href="../%s">%s%s</a></h3>' % (
                cp['target'], ('<span class="n">%s</span>' % n) if n else '', H.escape(label)))
            if ch['secs']:
                out.append('<ul>')
                for sct in ch['secs']:
                    sp = sct['page']
                    out.append('<li><a href="../%s"><span class="n">%s</span>%s</a>' % (sp['target'], sp['aff'], H.escape(sp['plain'])))
                    if sct['subs']:
                        out.append('<ul>' + ''.join('<li><a href="../%s"><span class="n">%s</span>%s</a></li>' % (
                            sb['url'], sb['aff'], H.escape(sb['plain'])) for sb in sct['subs']) + '</ul>')
                    out.append('</li>')
                out.append('</ul>')
            extras = []
            if cp.get('_interro'):
                extras.append('<a href="../%s">%s</a>' % (cp['_interro'][0], _('Interrogation')))
            if cp.get('_feuille'):
                extras.append('<a href="../%s">%s</a>' % (cp['_feuille'][0], _('Feuille d’exercices')))
            if extras:
                out.append('<p class="ps-extras">%s</p>' % ' · '.join(extras))
            out.append('</div>')
        out.append('</div></section>')
    return ''.join(out).replace('href="../', 'href="')


LOGO = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
        '<circle cx="5" cy="17" r="2" fill="#2448c7"></circle><circle cx="10" cy="12" r="2" fill="#2448c7"></circle>'
        '<circle cx="15" cy="13" r="2" fill="#2448c7"></circle><circle cx="19" cy="6" r="2" fill="#2448c7"></circle>'
        '<path d="M3 20L21 4" stroke="#16181d" stroke-width="1.6"></path></svg>')


def first_url(course):
    ch = NAV[course][0]['page']
    if course == 'econometrie':
        return [p for p in PAGES if p['num'] == '2.1.1'][0]['url']
    if course == 'data-mining':
        return [p for p in PAGES if p['num'] == 'B.2'][0]['url']
    if course == 'intelligence-artificielle':
        return [p for p in PAGES if p['num'] == 'B.1'][0]['url']
    return [c['page'] for c in NAV[course] if not c['page'].get('apropos')][0]['url']


def bascule_langue(prefix, chemin):
    """Lien vers la même page dans l'autre langue (même chemin, avec ou sans en/)."""
    if not chemin:
        return ''
    if LANG == 'en':
        return '<a class="langue" href="%s../%s" hreflang="fr" lang="fr" title="Version française">FR</a>' % (prefix, chemin)
    return '<a class="langue" href="%sen/%s" hreflang="en" lang="en" title="English version">EN</a>' % (prefix, chemin)


def header_html(prefix, course=None, outil=None, chemin=''):
    onglets = []
    for c, info in C.COURSES.items():
        cur = ' aria-current="page"' if c == course else ''
        onglets.append('<a href="%s%s"%s>%s</a>' % (prefix, first_url(c), cur, info['titre']))
    outils = []
    for key, href, lab in [('exercices', 'exercices.html', _('Exercices')), ('revisions', 'revisions.html', _('Révisions')), ('glossaire', 'glossaire.html', _('Glossaire')), ('formulaire', 'formulaire.html', _('Formulaire'))]:
        cur = ' aria-current="page"' if outil == key else ''
        outils.append('<a href="%s%s"%s>%s</a>' % (prefix, href, cur, lab))
    return ('<a class="saut" href="#contenu">%s</a>\n<header class="barre"><div class="barre-in">'
            '<button class="bouton-menu" id="bouton-menu" aria-expanded="false" aria-controls="plan">%s</button>'
            '<a class="marque" href="%sindex.html">%s<span>%s</span></a>'
            '<nav class="cours-onglets" aria-label="%s">%s</nav>'
            '<div class="recherche-btn"><button type="button" id="ouvrir-recherche" aria-label="%s"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#5f6573" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path></svg><span>%s</span><kbd>Ctrl K</kbd></button></div>'
            '<nav class="outils" aria-label="%s">%s%s</nav></div></header>') % (
                _('Aller au contenu'), _('Menu'), prefix, LOGO, _('Analyse de données'), _('Choix du cours'), ''.join(onglets),
                _('Rechercher dans le site'), _('Rechercher'), _('Outils'), ''.join(outils), bascule_langue(prefix, chemin))


def pied_html(prefix):
    """Pied de page : mention de droits et lien vers le plan du site (seule la mention s'imprime, en bas de chaque page)."""
    return ('<footer class="pied"><span class="pied-droits">© Thomas Hossen · %s</span>'
            '<span class="pied-liens"> · <a href="%splan-du-site.html">%s</a></span></footer>\n') % (_('Tous droits réservés'), prefix, _('Plan du site'))


def head_html(title, prefix, extra=''):
    return ('<!doctype html>\n<html lang="' + LANG + '">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n'
            '<link rel="stylesheet" href="%sassets/vendor/katex/katex.min.css">\n'
            '<link rel="stylesheet" href="%sassets/css/site.css">\n'
            '<link rel="icon" href="%sassets/img/favicon.svg" type="image/svg+xml">\n%s</head>\n') % (H.escape(title), prefix, prefix, prefix, extra)


def scripts_html(prefix, extra=()):
    s = ['<script src="%sassets/js/donnees.js"></script>' % prefix,
         '<script src="%sassets/js/glossaire-donnees.js"></script>' % prefix,
         '<script src="%sassets/js/site.js"></script>' % prefix]
    for e in extra:
        s.append('<script src="%sassets/js/%s"></script>' % (prefix, e))
    return '\n'.join(s)


def gen_block(code):
    g = C.GENERATEURS[code]
    q = g.get('q', '')
    portee = g.get('portee', '')
    return ('<section class="generateur" id="generateur-%s" data-gen="%s" data-q="%s" aria-label="%s">'
            '<div class="gbarre"><strong>%s</strong>%s'
            '<button type="button" class="lien-bouton" data-action="lien" style="min-height:0">%s</button>'
            '<a href="../generateurs/%s.html%s" target="_blank" rel="noopener" data-action="plein-ecran">%s ↗</a></div>'
            '<div class="gvide">%s</div></section>') % (
        code, code, q, H.escape(g['titre']), H.escape(g['titre']),
        (' <span class="etiq">%s</span>' % H.escape(portee)) if portee else '', _('Copier le lien de cet énoncé'),
        code, '?lang=en' if LANG == 'en' else '', _('Plein écran'), _('Le générateur se charge…'))


def sujets_html(num):
    items = C.DANS_LES_SUJETS.get(num, [])
    if not items:
        return ''
    out = ['<h2>%s</h2><ol class="examen">' % _('Dans les exercices d’examen')]
    for it in items:
        if it in C.GENERATEURS:
            g = C.GENERATEURS[it]
            ep = ', '.join(g['epreuves'])
            out.append('<li><a href="../generateurs/%s.html%s" target="_blank" rel="noopener">%s</a>%s</li>' % (
                it, '?lang=en' if LANG == 'en' else '', H.escape(g['titre']), (' <span>· %s</span>' % H.escape(ep)) if ep else ''))
        elif it in BYNUM:
            q = BYNUM[it]
            out.append('<li><a href="../%s">%s</a> <span>· %s</span></li>' % (q['target'], H.escape(q['plain']), _('exercice corrigé')))
    out.append('</ol>')
    return ''.join(out)


FLASH_TITRES = {}  # rempli par flash.js côté client ; titres pour le sommaire
FIG_TITRES = {'mco-carres': 'Somme des carrés des résidus selon la pente',
              'knn-frontiere': 'Frontière de décision des k plus proches voisins',
              'arbre-decoupage': 'Découpages successifs d’un arbre de décision',
              'svm-marge': 'Chercher la marge maximale',
              'neurone': 'Deux neurones et leur combinaison',
              'afc-ecart': 'Profils-lignes et écart à l’indépendance',
              'acm-disjonctif': 'Tableau disjonctif complet et tableau de Burt',
              'tendances-paralleles': 'Tendances parallèles et doubles différences',
              'rdd-fenetre': 'Régression sur discontinuité et choix de la fenêtre',
              'vi-biais': 'Biais des moindres carrés et variables instrumentales',
              'mco-convergence': 'Convergence et normalité asymptotique des MCO',
              'matrice-aire': 'Une matrice 2 × 2 transforme le plan',
              'derivee-tangente': 'De la sécante à la tangente',
              'lois-usuelles': 'Lois usuelles, espérance et variance',
              'tobit-censure': 'Censure et biais des moindres carrés',
              'cusum': 'Test CUSUM sur les résidus récursifs',
              'dependance-partielle': 'Dépendance partielle et courbes individuelles',
              'poisson-surdispersion': 'Lois de Poisson et binomiale négative',
              'heckman-selection': 'Biais de sélection et correction de Heckman',
              'logit-ordonne-seuils': 'Variable latente et seuils du logit ordonné',
              'perte-quantile': 'Perte quantile et quantile empirique',
              'bootstrap-tirages': 'Tirages bootstrap',
              'panel-heterogeneite': 'Hétérogénéité inobservée et effets fixes',
              'panel-quasi-centrage': 'Des moindres carrés empilés aux effets fixes',
              'etude-evenement': 'Lire une étude d’événement',
              'complieurs': 'Complieurs et estimateur de Wald',
              'score-propension': 'Support commun et appariement sur le score de propension',
              'controle-synthetique': 'Contrôle synthétique et placebos',
              'quantile-droites': 'Droites de régression quantile',
              'agent-fiabilite': 'Fiabilité d’un agent selon le nombre d’étapes',
              'fenetre-contexte': 'Remplir la fenêtre de contexte',
              'deploiement': 'Localiser une panne sur la chaîne de déploiement',
              'attention': 'Les poids d’attention d’une phrase',
              'plongements': 'Un espace de plongements',
              'penalisation': 'Pénalités ridge, lasso et elastic net',
              'dbscan': 'DBSCAN : rayon, densité et bruit',
              'r2-nuage': 'Corrélation linéaire et coefficient de détermination',
              'test-student': 'Région de rejet d’un test de Student',
              'test-fisher': 'Région de rejet d’un test de Fisher',
              'tlc': 'Le théorème central limite en action',
              'point-influent': 'Levier et point influent',
              'gauss-markov': 'Pourquoi les MCO sont les plus précis',
              'biais-omission': 'Le biais d’omission',
              'heteroscedasticite': 'Hétéroscédasticité et test de Breusch-Pagan',
              'ar1': 'Autocorrélation et statistique de Durbin-Watson',
              'ridge': 'Régression ridge : moins de variance, un peu de biais',
              'r2-ajuste': 'R² et R² ajusté face aux variables inutiles',
              'diff-in-diff': 'La logique des doubles différences',
              'logit-mpl': 'Modèle de probabilité linéaire et modèle logit',
              'loi-normale': 'Probabilités et loi normale',
              'ic-couverture': 'Que signifie un intervalle de confiance à 95 % ?',
              'anova': 'Analyse de la variance à un facteur',
              'acp-rotation': 'Trouver l’axe qui résume le mieux le nuage',
              'cah': 'Classification ascendante hiérarchique et dendrogramme',
              'kmeans': 'L’algorithme des k-means pas à pas',
              'biais-variance': 'Compromis biais-variance : erreur d’entraînement et erreur de test',
              'roc': 'Courbe ROC, seuil de décision et AUC',
              'softmax-temperature': 'Température et top-p : la distribution du prochain token',
              'cout-api': 'Coût mensuel d’un usage par API selon le nombre de requêtes',
              'memoire-quantification': 'Mémoire nécessaire selon la taille du modèle et la quantification',
              'rag-cosinus': 'Recherche des passages par similarité cosinus',
              'formes-series': 'Stationnarité en moyenne et en variance : quatre formes de séries',
              'bollinger': 'Bandes de Bollinger',
              'drawdown': 'Drawdown maximal d’une stratégie',
              'logistique': 'Paramètres et forme de la courbe logistique',
              'chow': 'Le test de Chow face à une rupture',
              'prevision': 'Intervalle de prévision et intervalle de confiance',
              'hetero-3d': 'Hétéroscédasticité : les lois conditionnelles en trois dimensions',
              'mcp': 'Moindres carrés pondérés : moins de poids aux observations bruitées',
              'autocorrelation': 'Autocorrélation des perturbations et corrélogramme',
              'dw-zones': 'Les zones de décision du test de Durbin-Watson',
              'multicolinearite': 'Quasi-multicolinéarité : des estimateurs instables',
              'projection': 'Les moindres carrés comme projection orthogonale',
              'acf-pacf': 'Autocorrélogrammes simple et partiel d’un processus ARMA',
              'prevision-ar': 'Prévoir un AR(1) : retour à la moyenne ou marche aléatoire',
              'regression-fallacieuse': 'Régression fallacieuse entre deux marches aléatoires indépendantes',
              'dickey-fuller': 'La distribution de Dickey-Fuller',
              'garch': 'Grappes de volatilité dans un modèle GARCH(1,1)',
              'stationnarite': 'Stationnarité : le comportement de nombreuses trajectoires',
              'reponse-choc': 'Représentation de Wold : la réponse à un choc',
              'bandes-bartlett': 'Autocorrélations d’un bruit blanc et test de Ljung-Box',
              'ma1-inversibilite': 'MA(1) : autocorrélation d’ordre 1 et inversibilité',
              'triangle-ar2': 'AR(2) : triangle de stationnarité et autocorrélations',
              'irf-var': 'Fonctions de réponse d’un VAR(1)',
              'cointegration': 'Cointégration et force de rappel',
              'arch-queues': 'ARCH(1) : des queues plus épaisses que la loi normale',
              'plan-regression': 'Le plan de régression en trois dimensions',
    'equite-seuils': 'Seuils de décision et critères d’équité', 'calendrier-ai-act': 'Le calendrier d’application du règlement sur l’IA',
    'seuil-calcul': 'Le seuil de calcul du risque systémique', 'anova-interaction': 'Effets principaux et interaction dans l’ANOVA à deux facteurs',
    'acp-eboulis': 'L’éboulis des valeurs propres et le choix du nombre d’axes', 'afc-triangle': 'Les profils-lignes dans le triangle des profils',
    'acm-valeurs-propres': 'Valeurs propres brutes et corrigées de l’ACM',
              'levier-mahalanobis': 'Le levier, une distance au centre du nuage des régresseurs',
              'frisch-waugh': 'Toutes choses égales par ailleurs : le nuage partiel de Frisch-Waugh-Lovell',
              'criteres-information': 'Choisir le nombre de régresseurs avec l’AIC et le BIC'}
FIG_TITRES = {k: _(v) for k, v in FIG_TITRES.items()}

# Emplacement des figures interactives dans le fil du texte : (page, figure) -> (balise, rang), la figure
# venant après le rang-ième enfant direct du corps de la page portant cette balise (« div.enonce » :
# balise et classe). Le repérage est structurel, donc identique en français et en anglais. Sans règle,
# la figure se place à la fin du texte du cours.
FIG_PLACE = {
    ('1.2.1', 'matrice-aire'): ('p', 8),
    ('1.3.1b', 'derivee-tangente'): ('apres-texte', 'admet une limite réelle lorsque'),
    ('1.4.2a', 'lois-usuelles'): ('ul', 2),
    ('5.2.1', 'mco-convergence'): ('p', 3),
    ('5.2.2', 'vi-biais'): ('p', 4),
    ('7.1.1', 'poisson-surdispersion'): ('apres-texte', 'au détriment des valeurs intermédiaires'),
    ('7.1.2', 'tobit-censure'): ('apres-texte', 'la droite des moindres carrés est aplatie'),
    ('7.1.3', 'heckman-selection'): ('apres-texte', 'la correction de Heckman la ramène vers elle'),
    ('7.1.4', 'logit-ordonne-seuils'): ('apres-texte', 'puis décroître celle de la modalité intermédiaire'),
    ('7.2.1', 'perte-quantile'): ('apres-texte', 'le minimum se déplace vers les grandes valeurs'),
    ('7.2.1', 'quantile-droites'): ('apres-texte', 'non le comportement d’un ménage particulier'),
    ('7.2.2', 'bootstrap-tirages'): ('apres-texte', 'se construit au fil des tirages'),
    ('B.2.1kp2', 'knn-frontiere'): ('apres-texte', 'la variance est nulle, mais le biais maximal'),
    ('B.2.2', 'arbre-decoupage'): ('ol', 1),
    ('B.2.3', 'svm-marge'): ('p', 3),
    ('B.2.4', 'neurone'): ('p', 2),
    ('B.5.1', 'afc-ecart'): ('p', 11),
    ('B.6.1', 'acm-disjonctif'): ('p', 6),
    ('EA.3.1', 'panel-heterogeneite'): ('apres-texte', 'de sorte que le nuage d’ensemble est croissant'),
    ('EA.3.2', 'panel-quasi-centrage'): ('apres-texte', 'passe continûment des moindres carrés empilés aux effets fixes'),
    ('EA.3.3', 'tendances-paralleles'): ('apres-texte', 'L’hypothèse des tendances parallèles autorise les deux groupes'),
    ('EA.3.4', 'etude-evenement'): ('apres-texte', 'La figure suivante présente ces situations sur des données simulées'),
    ('EA.4.1', 'complieurs'): ('apres-texte', 'quels que soient les effets sur les autres types'),
    ('EA.4.2', 'rdd-fenetre'): ('apres-texte', 'On présente donc les estimations pour plusieurs fenêtres'),
    ('EA.4.3', 'score-propension'): ('apres-texte', 'les distributions des deux groupes se superposent'),
    ('EA.4.4', 'controle-synthetique'): ('apres-texte', 'l’ampleur des écarts que l’on observe sans aucune politique'),
    ('IA4.3.1', 'agent-fiabilite'): ('p', 3),
    ('IA2.1.2', 'fenetre-contexte'): ('div.focus', 1),
    ('IA5.1.3', 'deploiement'): ('div.tableau', 1),
    ('IAF.2.1', 'attention'): ('apres-texte', 'Seuls comptent les écarts entre scores'),
    ('IAF.1.2', 'plongements'): ('apres-texte', 'sans qu’aucune règle n’ait été écrite'),
    ('B.2.1rp2', 'penalisation'): ('apres-texte', 'le long duquel les variables entrent une à une dans le modèle'),
    ('B.7.4b', 'dbscan'): ('p', 3),
    ('1.4.3', 'tlc'): ('p', 3),
    ('2.2.2', 'mco-carres'): ('details', 1),
    ('2.2.3', 'point-influent'): ('p', 4),
    ('2.3.1', 'projection'): ('p', 3),
    ('2.3.3', 'r2-nuage'): ('figure', 1),
    ('2.4.3', 'gauss-markov'): ('details', 1),
    ('2.6.4', 'logistique'): ('p', 2),
    ('3.1.1', 'biais-omission'): ('p', 3),
    ('3.1.2', 'plan-regression'): ('p', 1),
    ('IAR.1.2', 'equite-seuils'): ('apres-texte', 'n’est donc pas technique'),
    ('IAR.2.1', 'calendrier-ai-act'): ('apres-texte', 'suspension ni d’une dérégulation'),
    ('IAR.2.3', 'seuil-calcul'): ('apres-texte', 'son infrastructure (article 55)'),
    ('B.3.2p1', 'anova-interaction'): ('apres-texte', 'somme nulle sur chaque ligne et sur chaque colonne'),
    ('B.4.4p1', 'acp-eboulis'): ('apres-texte', 'L’éboulis n’est pas le seul critère'),
    ('B.5.2p1', 'afc-triangle'): ('apres-texte', 'les trois profils seraient égaux'),
    ('B.6.3', 'acm-valeurs-propres'): ('apres-texte', 'en affiche désormais près de'),
    ('3.2.3', 'levier-mahalanobis'): ('apres-texte', 'il s’agit là d’une règle arbitraire et empirique'),
    ('3.7.2', 'frisch-waugh'): ('p', 2),
    ('3.7.4', 'criteres-information'): ('p', 2),
    ('2.1.3', 'hetero-3d'): ('apres-texte', 'est homogène sur tout le spectre'),
    ('3.5.2', 'mcp'): ('p', 4),
    ('3.5.3', 'autocorrelation'): ('p', 2),
    ('3.5.3', 'formes-series'): ('ul', 2),
    ('B.7.4', 'kmeans'): ('p', 3),
    ('B.2.1a', 'biais-variance'): ('p', 4),
    ('B.2.1a', 'roc'): ('p', 10),
    ('IA2.3.1', 'softmax-temperature'): ('apres-texte', 'élimine définitivement la queue résiduelle'),
    ('IA2.2.1', 'cout-api'): ('div.codeia', 1),
    ('IA3.1.3', 'memoire-quantification'): ('div.tableau', 1),
    ('IA3.3.1', 'rag-cosinus'): ('figure', 1),
    ('3.6.1', 'multicolinearite'): ('p', 1),
    ('3.6.3', 'ridge'): ('p', 2),
    ('3.7.3', 'r2-ajuste'): ('div.enonce', 2),
    ('3.8.2', 'diff-in-diff'): ('p', 2),
    ('3.8.3', 'logit-mpl'): ('p', 2),
    ('4.1.1', 'loi-normale'): ('p', 2),
    ('4.1.2', 'ic-couverture'): ('p', 2),
    ('4.2.2', 'test-student'): ('ul', 1),
    ('4.2.3', 'test-fisher'): ('p', 3),
    ('4.2.4', 'chow'): ('p', 3),
    ('B.2.4i', 'dependance-partielle'): ('apres-texte', 'La figure suivante le montre sur un modèle simulé'),
    ('4.2.4', 'cusum'): ('apres-texte', 'montre la trajectoire de la somme cumulée et la bande de confiance'),
    ('4.2.5', 'prevision'): ('p', 3),
    ('4.3.1', 'ar1'): ('apres-texte', 'Il vient donc bien'),
    ('4.3.1', 'dw-zones'): ('apres-texte', 'est donc inconclusive'),
    ('4.4.2', 'heteroscedasticite'): ('p', 2),
    ('B.3.1', 'anova'): ('div.tableau', 1),
    ('B.4.2', 'acp-rotation'): ('figure', 1),
    ('B.9.1', 'bollinger'): ('p', 8),
    ('B.9.3', 'drawdown'): ('p', 4),
    ('6.2.3', 'acf-pacf'): ('apres-texte', 'on les estime tous, puis on les compare par des critères d’information'),
    ('6.2.5', 'prevision-ar'): ('apres-texte', 'La prévision revient géométriquement vers la moyenne'),
    ('6.3.1', 'regression-fallacieuse'): ('apres-texte', 'calculées comme si les résidus formaient un bruit blanc, sont beaucoup trop faibles'),
    ('6.3.2', 'dickey-fuller'): ('apres-texte', 'n’est adaptée qu’aux séries centrées par nature'),
    ('6.5.2', 'garch'): ('apres-texte', 'mesure la persistance de la volatilité. Sur les rendements quotidiens'),
    ('6.1.1', 'stationnarite'): ('apres-texte', 'Les deux situations n’appellent pas le même traitement'),
    ('6.1.3', 'reponse-choc'): ('apres-texte', 'qui la décrivent avec un petit nombre de paramètres'),
    ('6.1.4', 'bandes-bartlett'): ('apres-texte', 'Ces tests ont déjà été présentés, pour les résidus d’une régression'),
    ('6.2.1', 'ma1-inversibilite'): ('apres-texte', 'on retient par convention la représentation dite'),
    ('6.2.2', 'triangle-ar2'): ('apres-texte', 'peut ainsi reproduire des cycles'),
    ('6.4.1', 'irf-var'): ('apres-texte', 'Cet ordre est une hypothèse d’identification, qui doit être justifiée économiquement'),
    ('6.4.2', 'cointegration'): ('apres-texte', 'la moitié d’un écart à l’équilibre est corrigée en'),
    ('6.5.1', 'arch-queues'): ('apres-texte', 'mais elles ne sont pas indépendantes'),
}

# pages découpées (eclatements.py) : leurs données suivent les pages obtenues
import eclatements as ECL  # noqa: E402
ECL.remapper(C, CP, EXC, ET, EPR, FIG_PLACE, W)
# exercices ajoutés lors de l'audit (exos_pages.py) : directement sur les pages obtenues
import exos_pages as EXP  # noqa: E402
import niveaux as NV  # noqa: E402
EXP.ajouter(EXC, ET, LANG == 'en', CP)


_ANCRES = {}
if LANG != 'fr' and os.path.exists(os.path.join(HERE, 'work', 'ancres.json')):
    _ANCRES = json.load(open(os.path.join(HERE, 'work', 'ancres.json')))


def figures_dans_le_texte(soup, p):
    """Insère les figures interactives de la page entre les paragraphes du cours (voir FIG_PLACE)."""
    figs = C.FIGURES.get(p['num'], [])
    if not figs:
        return
    enfants = [k for k in soup.children if getattr(k, 'name', None)]
    fin = next((k for k in enfants if k.name == 'aside' and 'footnotes' in (k.get('class') or [])), None)
    places = {}
    for fid in figs:
        bloc = BeautifulSoup('<div class="figure-bloc" id="figure-%s"><p class="fi-titre"><span class="fi-kicker">%s</span>%s</p>'
                             '<div class="figure-int" data-figure="%s"></div></div>' % (fid, _('Figure interactive'), H.escape(FIG_TITRES[fid]), fid),
                             'html.parser').div
        regle = FIG_PLACE.get((p['num'], fid))
        cible = None
        if regle and regle[0] == 'apres-texte' and LANG == 'fr':
            # après le premier bloc du cours qui contient le texte indiqué (robuste aux découpages de pages) ;
            # le rang du bloc est noté pour la version anglaise, de même structure
            def _texte(k):
                k2 = BeautifulSoup(str(k), 'html.parser')
                for m in k2.select('.katex-mathml'):
                    m.decompose()
                return re.sub(r'\s+', ' ', k2.get_text(' '))
            cible = next((k for k in enfants if regle[1] in _texte(k)), None)
            if cible is None:
                print('FIGURE SANS ANCRE', p['num'], fid, regle)
            else:
                rang = [k for k in enfants if k.name == cible.name].index(cible) + 1
                _ANCRES['%s|%s' % (p['num'], fid)] = [cible.name, rang]
                json.dump(_ANCRES, open(os.path.join(HERE, 'work', 'ancres.json'), 'w'))
        elif regle and regle[0] == 'apres-texte':
            nom, rang = _ANCRES.get('%s|%s' % (p['num'], fid), (None, 0))
            vus = [k for k in enfants if k.name == nom]
            cible = vus[rang - 1] if 0 < rang <= len(vus) else None
            if cible is None:
                print('FIGURE SANS ANCRE', p['num'], fid, regle)
        elif regle:
            balise, rang = regle[:2]
            nom, _p, classe = balise.partition('.')
            vus = [k for k in enfants if k.name == nom and (not classe or classe in (k.get('class') or []))]
            if len(vus) >= rang:
                cible = vus[rang - 1]
            else:
                print('FIGURE SANS ANCRE', p['num'], fid, regle)
        if cible is not None and len(regle) > 2 and regle[2] == 'apres-formule':
            # la figure vient juste après la formule centrée du paragraphe, qui est coupé en deux
            disp = cible.find(class_='katex-display', recursive=False)
            if disp is not None and disp.next_sibling is not None:
                suite = soup.new_tag('p')
                for x in list(disp.next_siblings):
                    suite.append(x.extract())
                if isinstance(suite.contents[0], NavigableString):
                    suite.contents[0].replace_with(NavigableString(str(suite.contents[0]).lstrip()))
                cible.insert_after(suite)
        if cible is not None:
            # plusieurs figures au même endroit : dans l'ordre de C.FIGURES
            dernier = places.get(id(cible), cible)
            dernier.insert_after(bloc)
            places[id(cible)] = bloc
        elif fin is not None:
            fin.insert_before(bloc)
        else:
            soup.append(bloc)


_FIN_PHRASE = re.compile(r'(?<=[.!?])\s+(?=[A-ZÀÂÄÉÈÊËÎÏÔÖÙÛÜÇ«“])')


def synthese_vers_retenir(soup):
    """Cours d'intelligence artificielle : les encadrés « Ce qu'il faut retenir » (synthese) quittent le
    fil du texte et deviennent les points de la section « À retenir » en bas de page, comme dans les autres
    cours : une phrase par point (une liste reste une liste). Renvoie les points, en HTML."""
    points = []
    for b in soup.select('div.bloc.synthese'):
        for et in b.select('p.etiquette'):
            et.decompose()
        for el in [c for c in b.children if getattr(c, 'name', None)]:
            if el.name in ('ul', 'ol'):
                points += [li.decode_contents().strip() for li in el.find_all('li', recursive=False)]
                continue
            if el.name != 'p':
                points.append(str(el))
                continue
            segs = [[]]
            for ch in list(el.children):
                if isinstance(ch, NavigableString):
                    morceaux = _FIN_PHRASE.split(str(ch))
                    for j, m in enumerate(morceaux):
                        if j:
                            segs.append([])
                        segs[-1].append(H.escape(m, quote=False))
                else:
                    segs[-1].append(str(ch))
            points += [x for x in (''.join(s).strip() for s in segs) if x]
        b.decompose()
    return points


def retenir_html(num, en_plus=None):
    d = CP.P.get(num) or {}
    items = ['<li><p>%s</p></li>' % x for x in (en_plus or [])] + ['<li><p>%s</p></li>' % tx(x) for x in d.get('retenir', [])]
    if num in RTP.RETENIR:
        # points à retenir revus (retenir_pages.py) : ils remplacent ceux de la page et du LaTeX
        items = ['<li><p>%s</p></li>' % tx(x) for x in (RTP.RETENIR_EN if LANG == 'en' else RTP.RETENIR)[num]]
    if not items:
        return ''
    if len(items) == 1:
        # un seul point : un paragraphe, sans puce
        return ('<section class="bloc retenir" id="a-retenir" aria-labelledby="t-retenir"><h2 id="t-retenir">' + _('À retenir') + '</h2>'
                '<div class="prose retenir-seul">' + items[0][4:-5] + '</div></section>')
    return ('<section class="bloc retenir" id="a-retenir" aria-labelledby="t-retenir"><h2 id="t-retenir">' + _('À retenir') + '</h2>'
            '<ul class="prose liste-retenir">' + ''.join(items) + '</ul></section>')


def qcm_html(num):
    d = CP.P.get(num)
    if not d or not d.get('qcm'):
        return ''
    out = ['<section class="comprehension" id="comprehension"><h2>' + _('Questions de compréhension') + '</h2>'
           '<p class="qcm-score" aria-live="polite"></p>']
    for i, (q, opts, k, e) in enumerate(d['qcm']):
        if isinstance(k, list):
            # plusieurs bonnes réponses possibles : on coche, puis on valide
            out.append('<div class="qcm multi" data-ok="%s"><p class="qq"><span class="qn">%d</span>%s</p>'
                       '<p class="qconsigne">%s</p><div class="qopts">' % (','.join(map(str, k)), i + 1, tx(q), _('Une ou plusieurs bonnes réponses.')))
            for j, o in enumerate(opts):
                out.append('<button type="button" class="qopt" data-i="%d" aria-pressed="false"><span class="ql">(%s)</span> %s</button>' % (j, chr(97 + j), tx(o)))
            out.append('</div><p class="qvalider"><button type="button" class="lien-bouton" data-action="qcm-valider">%s</button></p>'
                       '<div class="qexp" hidden><p>%s</p></div></div>' % (_('Valider'), tx(e)))
            continue
        out.append('<div class="qcm" data-ok="%d"><p class="qq"><span class="qn">%d</span>%s</p><div class="qopts">' % (k, i + 1, tx(q)))
        for j, o in enumerate(opts):
            out.append('<button type="button" class="qopt" data-i="%d">%s</button>' % (j, tx(o)))
        out.append('</div><div class="qexp" hidden><p>%s</p></div></div>' % tx(e))
    out.append('<p class="qcm-actions"><button type="button" class="lien-bouton" data-action="qcm-reset">' + _('Recommencer les questions') + '</button></p></section>')
    return ''.join(out)


def vocab_html(p, text):
    found = []
    for g in GLOSS_PAGE:
        if not GL.visible(g['cours'], p['course']):
            continue
        m = g['re'].search(text)
        if m:
            found.append((m.start(), g))
    if not found:
        return '', 0
    found.sort(key=lambda x: GL.terme_nu(x[1]['terme']).lower().replace('é', 'e').replace('œ', 'oe'))
    items = ''.join('<div><dt><a href="../glossaire.html#%s">%s</a> <span>· %s</span></dt><dd>%s%s</dd></div>' % (
        g['id'], GL.terme_html(g['terme']), H.escape(GL.terme_nu(g['en'])), g['html'],
        ('<span class="g-ex"><span>%s</span> %s</span>' % (_('Exemple'), g['ex'])) if g['ex'] else '') for _k, g in found)
    return ('<section class="vocabulaire" id="vocabulaire"><h2>' + _('Vocabulaire de la page') + '</h2>'
            '<dl class="vocab">%s</dl></section>' % items), len(found)


def article_extras(p, text=''):
    num = p['num']
    parts = []
    toc = []
    # les figures interactives sont dans le fil du texte (figures_dans_le_texte)
    rt = retenir_html(num, p.get('_retenir_ia'))
    if rt:
        parts.append(rt)
        toc.append(('a-retenir', _('À retenir')))
    # Pas de section « Vocabulaire de la page » : le survol d'un terme affiche sa définition, et le lien
    # « Ouvrir dans le glossaire » donne le détail.
    qc = qcm_html(num)
    if qc:
        parts.append(qc)
        toc.append(('comprehension', _('Questions de compréhension')))
    # Tous les exercices de la page sont réunis en fin de page : ceux des rappels (chapitre 1), ceux de
    # l'ancienne annexe A rattachés à la page, puis les exercices de fin de page.
    # Entraînement (exercices flash), puis Exercices, puis exercices d'examen (générateurs)
    fl = C.FLASH.get(num, [])
    if fl:
        parts.append('<section class="entrainement" id="entrainement"><h2>' + _('Entraînement') + '</h2>%s</section>' %
                     ''.join('<div class="flash" data-flash="%s" id="flash-%s"></div>' % (f, f) for f in fl))
        toc.append(('entrainement', _('Entraînement')))
    titres = iter(ET.TITRES.get(num, []))
    fin = [('exo', en, co, next(titres, '')) for en, co in EXC.RAPPELS.get(num, [])] + [('dep',) + d for d in p.get('_deplaces', [])] + \
          [('exo', en, co, next(titres, '')) for en, co in EXC.FIN.get(num, [])]
    if fin:
        blocs = []
        for k, e in enumerate(fin):
            # chaque exercice porte un titre descriptif : il tient lieu d'étiquette (sans « Exercice n : »)
            lab = _('Exercice') + (' %d' % (k + 1) if len(fin) > 1 else '')
            if e[0] == 'exo':
                nv = NV.niveau(num, k, e[3], e[1], e[2])
                if e[3]:
                    lab = H.escape(e[3][:1].upper() + e[3][1:])
                blocs.append(exo_html(lab, e[1], e[2], 'exercice-%d' % (k + 1), nv))
            else:
                t = e[2]
                nv = NV.niveau(num, k, t, e[3], e[3])
                lab = (t[:1].upper() + t[1:]) if t and not t.startswith('<') else (lab + ' : ' + t if t else lab)
                blocs.append('<div class="bloc exo exo-annexe" id="%s" data-niveau="%s"><p class="etiquette">%s%s</p>%s</div>' % (e[1], nv, lab, NV.badge(nv, _), e[3]))
        parts.append('<section class="exercices-fin" id="exercices"><h2>%s</h2><div class="prose">%s</div></section>' % (_('Exercices'), ''.join(blocs)))
        toc.append(('exercices', _('Exercices')))
    gens = [k for k, g in C.GENERATEURS.items() if g['page'] == num]
    for g in gens:
        intro = ''.join('<p>%s</p>' % tx(x) for x in C.GENERATEURS[g].get('intro', []))
        # le type (« Problème », « Problème d'examen ») en surtitre, le titre du problème en intertitre
        parts.append('<h2 id="exercice-%s" class="titre-probleme"><span class="fi-kicker">%s</span>%s</h2>%s%s' % (g, _('Problème d’examen') if C.GENERATEURS[g]['epreuves'] else _('Problème'), H.escape(C.GENERATEURS[g]['titre']),
                                                         ('<div class="prose">%s</div>' % intro) if intro else '', gen_block(g)))
        toc.append(('exercice-' + g, C.GENERATEURS[g]['titre']))
    return ''.join(parts), toc


def sommaire_html(p, soup, extra_toc):
    items = []
    for h in soup.find_all(['h2', 'h3']):
        if h.find_parent(class_='footnotes'):
            continue
        hc = BeautifulSoup(str(h), 'html.parser')
        for k in hc.select('.katex'):
            # formule d'un titre : écrite en texte simple (R², comme pour les titres des énoncés), et non par le
            # texte des boîtes KaTeX, qui sépare les exposants (« R 2 »)
            if not k.find_parent(class_='katex'):
                k.replace_with(NavigableString(plain(str(k))))
        for k in hc.select('.katex-mathml, annotation'):
            k.decompose()   # formules : seul le rendu visible compte (pas le code LaTeX ni le MathML)
        txt = re.sub(r'\s+', ' ', hc.get_text(' ', strip=True)).strip()
        if not h.get('id'):
            h['id'] = slugify(txt, 40) or 'titre'
        items.append((h['id'], txt))
    for b in soup.select('.figure-bloc'):
        t = b.select_one('.fi-titre')
        items.append((b['id'], t.contents[-1].strip() if t else b['id']))
    for e in p['enonces']:
        if e['env'] == 'proof':
            continue
        lab = e['name'] + ((': ' if LANG == 'en' else ' : ') + typo_text(sans_point(plain(render_math(e['title'], False)))) if e['title'] else '')
        items.append((e['id'], lab))
    # ordre du document
    order = {}
    s = str(soup)
    for i, (a, _t) in enumerate(items):
        k = s.find('id="%s"' % a)
        order[a] = k if k >= 0 else 10 ** 9 + i
    items.sort(key=lambda x: order[x[0]])
    items += extra_toc
    out = []
    if items:
        out.append('<h2>%s</h2><ol>' % _('Sur cette page'))
        for a, t in items[:30]:
            out.append('<li><a href="#%s">%s</a></li>' % (a, H.escape(t)))
        out.append('</ol>')
    out.append(sujets_html(p['num']))
    return '<aside class="sommaire" aria-label="%s">%s</aside>' % (_('Sur cette page'), ''.join(out))


def fil_html(p):
    if p.get('apropos'):
        return '<div class="fil">%s · %s</div>' % (C.COURSES[p['course']]['titre'], _('Présentation'))
    chap = chapitre_de(p)
    mot = mot_chapitre(p)
    if p is chap:
        return '<div class="fil">%s</div>' % ('%s %s' % (mot, p['achap'])).strip()
    lab = ('%s %s' % (mot, p['achap'])).strip() + ' · ' + chap['plain']
    return '<div class="fil"><a href="../%s">%s</a>%s</div>' % (chap['url'], H.escape(lab), (' · ' + p['aff']) if p['aff'] else '')


def children_list(p):
    """Sommaire d'une page de chapitre (sections et sous-sections) ou de section (sous-sections)."""
    i = p['i']
    out = ['<ul class="liste-sections">']
    suite = [q for q in PAGES[i + 1:]]
    if p['niv'] == 'chapter':
        for j, q in enumerate(suite):
            if q['course'] != p['course'] or not q['niv']:
                continue
            if q['niv'] == 'chapter':
                break
            if q['niv'] == 'section':
                out.append('<li><a href="../%s"><span class="n">%s</span>%s</a>' % (q['target'], q['aff'], H.escape(q['plain'])))
                subs = []
                for r in suite[j + 1:]:
                    if r['course'] != p['course']:
                        continue
                    if r['niv'] != 'sub':
                        break
                    subs.append(r)
                if subs:
                    out.append('<ul>' + ''.join('<li><a href="../%s"><span class="n">%s</span>%s</a></li>' % (r['url'], r['aff'], H.escape(r['plain'])) for r in subs) + '</ul>')
                out.append('</li>')
    else:
        for r in suite:
            if r['course'] != p['course']:
                continue
            if r['niv'] != 'sub':
                break
            out.append('<li><a href="../%s"><span class="n">%s</span>%s</a></li>' % (r['url'], r['aff'], H.escape(r['plain'])))
    out.append('</ul>')
    return ''.join(out) if len(out) > 2 else ''


def neighbours(p):
    seq = [q for q in EMITTED if q['course'] == p['course']]
    k = seq.index(p)
    prev = seq[k - 1] if k > 0 else None
    nxt = seq[k + 1] if k + 1 < len(seq) else None
    out = ['<nav class="voisins" aria-label="%s">' % _('Pages voisines')]
    if prev:
        out.append('<a class="prec" href="../%s">← %s</a>' % (prev['url'], H.escape(prev['plain'])))
    if nxt:
        out.append('<a class="suiv" href="../%s">%s →</a>' % (nxt['url'], H.escape(nxt['plain'])))
    out.append('</nav>')
    return ''.join(out)


SEARCH = []


def colle_ponctuation(soup):
    """Une formule en ligne et la ponctuation qui la suit ne sont jamais séparées par un retour à la ligne.
    Formule courte (au plus trois blocs KaTeX) : formule et ponctuation sont réunies dans un
    span.colle insécable. Formule longue : seul son dernier bloc rejoint la ponctuation dans le
    span.colle, si bien que la formule elle-même reste sécable (après =, +, ou une virgule de premier
    niveau), ce qui évite les grands blancs du texte justifié. Formule tassée haute : gluon (U+2060)."""
    def cible(t):
        if t.name != 'span':
            return False
        cl = t.get('class') or []
        return 'math-tasse' in cl or ('katex' in cl and t.find_parent(class_='math-tasse') is None)
    for k in soup.find_all(cible):
        if k.find_parent(class_='katex') or k.find_parent(class_='math-bloc'):
            continue
        nxt = k.next_sibling
        if not isinstance(nxt, NavigableString):
            continue
        # ponctuation, ou suffixe accolé par un tiret (« $j$-ème », « $k$-means », « $j$-th »), suivi de sa ponctuation
        m = re.match(r'[\u00a0\u202f]?[%,.;:!?)»\]]+|-[^\W\d_]+[%,.;:!?)»\]]*', str(nxt))
        if not m:
            continue
        if len(k.select('.base')) <= 3 or 'math-tasse' in (k.get('class') or []):
            # formule courte, ou formule tassée (bloc déjà insécable) : la formule et sa ponctuation forment un bloc insécable
            # (le gluon seul ne suffit pas toujours à Chromium après une boîte en ligne)
            bloc = soup.new_tag('span', attrs={'class': 'colle'})
            k.replace_with(bloc)
            bloc.append(k)
            bloc.append(NavigableString(m.group(0)))
            reste = str(nxt)[m.end():]
            if reste:
                nxt.replace_with(NavigableString(reste))
            else:
                nxt.extract()
        elif 'katex' in (k.get('class') or []) and k.select('.katex-html > .base'):
            # formule longue : seul son dernier bloc est réuni à la ponctuation, dans une copie
            # de l'enveloppe KaTeX ; le reste de la formule demeure sécable
            dernier = k.select('.katex-html > .base')[-1]
            enveloppe = soup.new_tag('span', attrs={'class': 'katex'})
            corps = soup.new_tag('span', attrs={'class': 'katex-html', 'aria-hidden': 'true'})
            enveloppe.append(corps)
            corps.append(dernier.extract())
            bloc = soup.new_tag('span', attrs={'class': 'colle'})
            bloc.append(enveloppe)
            bloc.append(NavigableString(m.group(0)))
            k.insert_after(bloc)
            reste = str(nxt)[m.end():]
            if reste:
                nxt.replace_with(NavigableString(reste))
            else:
                nxt.extract()
        else:
            nxt.replace_with(NavigableString('\u2060' + str(nxt)))
    # parenthèse ou crochet ouvrant juste avant une formule : il ne reste jamais seul en fin de ligne
    for t in list(soup.find_all(string=re.compile(r'[(\[]$'))):
        if t.find_parent(class_='katex') or t.find_parent(['pre', 'code']):
            continue
        k = t.next_sibling
        if getattr(k, 'name', None) != 'span':
            continue
        cl = k.get('class') or []
        if not ('colle' in cl or 'math-tasse' in cl or 'katex' in cl):
            continue
        ouvrant = str(t)[-1]
        if 'colle' in cl:
            k.insert(0, NavigableString(ouvrant))
        elif 'katex' in cl and len(k.select('.katex-html > .base')) > 3:
            premier = k.select('.katex-html > .base')[0]
            enveloppe = soup.new_tag('span', attrs={'class': 'katex'})
            corps = soup.new_tag('span', attrs={'class': 'katex-html', 'aria-hidden': 'true'})
            enveloppe.append(corps)
            corps.append(premier.extract())
            bloc = soup.new_tag('span', attrs={'class': 'colle'})
            bloc.append(NavigableString(ouvrant))
            bloc.append(enveloppe)
            k.insert_before(bloc)
        else:
            bloc = soup.new_tag('span', attrs={'class': 'colle'})
            k.replace_with(bloc)
            bloc.append(NavigableString(ouvrant))
            bloc.append(k)
        reste = str(t)[:-1]
        if reste:
            t.replace_with(NavigableString(reste))
        else:
            t.extract()


def ep_html(num):
    d = EPR.EP.get(num)
    if not d:
        return ''
    paras, metiers = d
    return ('<aside class="en-pratique" aria-label="%s"><div class="ep-titre">%s</div>%s%s</aside>' % (_('En pratique'), _('En pratique'),
        ''.join('<p>%s</p>' % tx(x) for x in paras),
        ('<div class="ep-metiers">%s : %s</div>' % (_('Métiers concernés'), H.escape(metiers))) if metiers else ''))


def exercices_deplaces(p):
    """Exercices de l'ancienne annexe A rattachés à cette page : liste de (ancre, titre, html), placés
    dans la section « Exercices » de fin de page avec les autres exercices."""
    out = []
    for q in PAGES:
        if q.get('hote') != p['num']:
            continue
        s = str(q['soup'])
        s = re.sub(r'<(/?)h3([ >])', r'<\1h4\2', s)
        s = re.sub(r'<(/?)h2([ >])', r'<\1h3\2', s)
        if q.get('qcm'):
            # assertions repérées par des lettres capitales, comme dans le corrigé (« Réponses C, D et E »)
            s = s.replace('<ol>', '<ol type="A">', 1)
        titre = render_math(q['title_html'], False)
        if len(titre) > 1 and titre[0].isupper() and titre[1].islower():
            titre = titre[0].lower() + titre[1:]   # « Exercice : estimation de… », comme les autres titres d'exercice
        s = re.sub(r'<(/?)h3([ >])', r'<\1h4\2', s)
        if q['num'] in C.ECLATER:
            # un exercice par intertitre : « Exercice : coefficient de détermination ajusté », etc.
            sp = BeautifulSoup(s, 'html.parser')
            parts, cur = [], None
            for el in list(sp.contents):
                if getattr(el, 'name', None) == 'h4':
                    t = el.get_text(' ', strip=True)
                    t = re.sub(r'^(?:[A-Z]\.)?\d+(?:\.\d+)*\s+', '', t)
                    cur = [t, []]
                    parts.append(cur)
                elif cur is not None:
                    cur[1].append(str(el))
            for k, (t, corps) in enumerate(parts):
                t = t[0].lower() + t[1:] if len(t) > 1 and t[1].islower() else t
                out.append((q['ancre'] + ('' if k == 0 else '-%d' % (k + 1)), H.escape(t), ''.join(corps)))
            continue
        out.append((q['ancre'], titre, s))
    return out


# ---------- Feuilles d'exercices imprimables, une par chapitre ----------
# Les exercices de fin de page d'un chapitre sont réunis dans une page : les énoncés, puis les corrigés
# (numérotés de 1 à n dans le chapitre), avec la pastille de niveau ; un filtre par niveau et une case
# « corrigés » règlent ce qui est imprimé (site.js).
def collecter_feuille(p, e_soup):
    blocs = e_soup.select('#exercices .bloc.exo')
    if not blocs or not p.get('achap'):
        return
    lst = []
    for bloc in blocs:
        b = BeautifulSoup(str(bloc), 'html.parser').div
        nv = b.get('data-niveau')
        nv = int(nv) if nv and nv.isdigit() else nv
        et = b.find('p', class_='etiquette', recursive=False)
        for k in et.select('.niveau'):
            k.decompose()
        # titre de l'exercice, sans « Exercice n : » (les exercices sont renumérotés dans la feuille)
        premier = next((x for x in et.contents), None)
        if isinstance(premier, str):
            premier.replace_with(re.sub(r'^\s*(?:Exercice|Exercise)(?:\s+[\d.]+)?\s*(?::\s*|$)', '', str(premier)))
        titre = et.decode_contents().strip()
        cor = []
        for d in b.find_all('details', class_='corrige', recursive=False):
            c = d.find('div', class_='contenu')
            cor.append(c.decode_contents() if c else '')
            d.decompose()
        et.decompose()
        en = b.decode_contents()
        # renvois internes à la page d'origine : adresse complète
        en, cor = [re.sub(r'href="#', 'href="../%s#' % p['url'], x) for x in [en, ''.join(cor)]]
        lst.append(dict(titre=titre, nv=nv, en=en, co=cor))
    FEUILLES.setdefault((p['course'], p['achap']), []).append((p, lst))


def ecrire_feuilles():
    chapitres = {(q['course'], q['achap']): q for q in EMITTED if q['niv'] == 'chapter'}
    index = []
    for (cours, ch), pages in FEUILLES.items():
        cp = chapitres.get((cours, ch))
        if cp is None:
            continue
        rep = os.path.dirname(cp['url'])
        nom = 'feuille-exercices-chapitre-%s.html' % ch.lower()
        url = rep + '/' + nom
        n = sum(len(l) for _p, l in pages)
        niveaux = []
        for _p, l in pages:
            for e in l:
                if e['nv'] and e['nv'] not in niveaux:
                    niveaux.append(e['nv'])
        niveaux.sort(key=lambda v: 9 if v == 'S' else int(v))
        enonces, corriges, k = [], [], 0
        for q, l in pages:
            entete = '<h3 class="feuille-page"><a href="../%s">%s%s</a></h3>' % (q['url'], (q['aff'] + ' · ') if q['aff'] else '', H.escape(q['plain']))
            enonces.append(entete)
            corriges.append(entete)
            for e in l:
                k += 1
                nvh = NV.badge(e['nv'], _) if e['nv'] else ''
                attr = ' data-niveau="%s"' % e['nv'] if e['nv'] else ''
                ti = (' · ' + e['titre']) if e['titre'] else ''
                enonces.append('<div class="feuille-exo" id="enonce-%d"%s><p class="feuille-etiq"><span class="feuille-num">%s %d</span>%s%s</p>%s'
                               '<p class="feuille-renvoi"><a href="#corrige-%d">%s</a></p></div>' % (
                                   k, attr, _('Exercice'), k, ti, nvh, e['en'], k, _('Voir le corrigé')))
                corriges.append('<div class="feuille-exo" id="corrige-%d"%s><p class="feuille-etiq"><span class="feuille-num">%s</span>%s</p>%s'
                                '<p class="feuille-renvoi"><a href="#enonce-%d">%s</a></p></div>' % (
                                    k, attr, _('Corrigé de l’exercice %d') % k, ti, e['co'], k, _('Revenir à l’énoncé')))
        filtres = ''.join('<label class="feuille-filtre"><input type="checkbox" value="%s" checked>%s</label>' % (v, NV.badge(v, _)) for v in niveaux)
        corps = ('<div class="feuille-entete"><p class="fi-kicker">%s · %s</p>'
                 '<h1 class="titre">%s</h1>'
                 '<div class="feuille-barre">%s<label class="feuille-filtre"><input type="checkbox" id="feuille-corriges" checked>%s</label>'
                 '<button type="button" class="bouton" data-action="imprimer">%s</button></div>'
                 '<p class="feuille-retour"><a href="../%s">%s</a></p></div>'
                 '<section class="feuille-enonces prose"><h2>%s</h2>%s</section>'
                 '<section class="feuille-corriges prose" id="corriges"><h2>%s</h2>%s</section>') % (
            H.escape(C.COURSES[cours]['titre']), _('Feuille d’exercices'),
            _('Chapitre %s') % ch + ' · ' + H.escape(cp['plain']),
            ('<span class="feuille-lib">%s</span>' % _('Niveaux') + filtres) if len(niveaux) > 1 else '', _('Imprimer les corrigés'), _('Imprimer'),
            cp['url'], _('Retour au chapitre'),
            _('Énoncés'), ''.join(enonces), _('Corrigés'), ''.join(corriges))
        corps = re.sub(r'<details(?![^>]*\bopen\b)', '<details open', corps)
        titre_page = _('Feuille d’exercices') + ' · ' + _('Chapitre %s') % ch + ' | ' + C.COURSES[cours]['titre']
        html_out = (head_html(titre_page, '../') +
                    '<body data-root="../" data-shared="%s" data-page="%s" data-course="%s" class="page-feuille">\n' % ('../../' if LANG == 'en' else '../', nom, cours) +
                    header_html('../', cours, chemin=url) +
                    '\n<main class="feuille" id="contenu">\n' + corps + '\n</main>\n' +
                    pied_html('../') +
                    scripts_html('../') + '\n</body>\n</html>\n')
        open(os.path.join(OUT, url), 'w', encoding='utf-8').write(html_out)
        index.append(dict(cours=cours, ch=ch, t=cp['plain'], u=url, n=n))
        cp['_feuille'] = (url, n)
    json.dump(index, open(f'{W}/feuilles.json', 'w'), ensure_ascii=False)


# ---------- Interrogations de chapitre ----------
# Toutes les questions de compréhension d'un chapitre sont réunies dans une page ; site.js en tire dix au
# hasard à chaque visite (ou, avec ?revoir=1, celles dont la dernière réponse était fausse). Chaque question
# garde l'adresse de sa page d'origine (data-src), si bien que la réponse compte dans la progression de la page.
INTERROS = {}


def collecter_interro(p, e_soup):
    sec = e_soup.select_one('section.comprehension')
    if sec is None or not p.get('achap'):
        return
    lst = []
    for i, q in enumerate(sec.select('.qcm')):
        b = BeautifulSoup(re.sub(r'href="#', 'href="../%s#' % p['url'], str(q)), 'html.parser').div
        b['data-src'] = '%s#%d' % (p['url'], i)
        b.insert(0, BeautifulSoup('<p class="interro-source"><a href="../%s#comprehension">%s%s</a></p>' % (
            p['url'], (p['aff'] + ' · ') if p['aff'] else '', H.escape(p['plain'])), 'html.parser'))
        lst.append(str(b))
    if lst:
        INTERROS.setdefault((p['course'], p['achap']), []).append((p, lst))


def ecrire_interros():
    chapitres = {(q['course'], q['achap']): q for q in EMITTED if q['niv'] == 'chapter'}
    index = []
    for (cours, ch), pages in INTERROS.items():
        cp = chapitres.get((cours, ch))
        if cp is None:
            continue
        rep = os.path.dirname(cp['url'])
        nom = 'interrogation-chapitre-%s.html' % ch.lower()
        url = rep + '/' + nom
        n = sum(len(l) for _p, l in pages)
        corps = ('<div class="feuille-entete"><p class="fi-kicker">%s · %s</p><h1 class="titre">%s</h1>'
                 '<p class="feuille-meta" id="interro-meta" data-n="%d">%s</p>'
                 '<div class="interro-barre"><button type="button" class="bouton" data-action="nouveau-tirage">%s</button>'
                 '<a class="bouton-lu" href="%s?revoir=1" data-action="revoir">%s</a>'
                 '<a href="../%s">%s</a><a href="../progression.html">%s</a></div></div>'
                 '<section class="comprehension" id="comprehension"><p class="qcm-score" aria-live="polite"></p>%s</section>'
                 '<div class="interro-fin"><p id="interro-resultat" aria-live="polite"></p>'
                 '<div class="interro-barre"><button type="button" class="bouton" data-action="nouveau-tirage">%s</button>'
                 '<a class="bouton-lu" href="%s?revoir=1" data-action="revoir">%s</a></div></div>') % (
            H.escape(C.COURSES[cours]['titre']), _('Interrogation'), _('Chapitre %s') % ch + ' · ' + H.escape(cp['plain']),
            n, _('Dix questions tirées au hasard parmi celles du chapitre.'),
            _('Nouveau tirage'), nom, _('Questions à revoir'), cp['url'], _('Retour au chapitre'), _('Ma progression'),
            ''.join(x for _p, l in pages for x in l), _('Nouveau tirage'), nom, _('Questions à revoir'))
        titre_page = _('Interrogation') + ' · ' + _('Chapitre %s') % ch + ' | ' + C.COURSES[cours]['titre']
        html_out = (head_html(titre_page, '../') +
                    '<body data-root="../" data-shared="%s" data-page="%s" data-course="%s" class="page-interro">\n' % ('../../' if LANG == 'en' else '../', nom, cours) +
                    header_html('../', cours, chemin=url) +
                    '\n<main class="feuille interro" id="contenu">\n' + corps + '\n</main>\n' +
                    pied_html('../') + scripts_html('../') + '\n</body>\n</html>\n')
        open(os.path.join(OUT, url), 'w', encoding='utf-8').write(html_out)
        index.append(dict(cours=cours, ch=ch, u=url, n=n))
        cp['_interro'] = (url, n)
    json.dump(index, open(f'{W}/interros.json', 'w'), ensure_ascii=False)


def liens_chapitres():
    """Page de chapitre : liens vers l'interrogation et la feuille d'exercices du chapitre (marqueur <!--FEUILLE-->)."""
    for q in EMITTED:
        if q['niv'] != 'chapter':
            continue
        path = os.path.join(OUT, q['url'])
        h = open(path, encoding='utf-8').read()
        lignes = []
        if q.get('_interro'):
            u, n = q['_interro']
            lignes.append('<a href="../%s"><strong>%s</strong><span>%s</span></a>' % (
                u, _('Interrogation sur le chapitre'), _('Dix questions tirées au hasard parmi les %d du chapitre') % n if n > 10 else _('Les %d questions du chapitre') % n))
        if q.get('_feuille'):
            u, n = q['_feuille']
            lignes.append('<a href="../%s"><strong>%s</strong><span>%s</span></a>' % (
                u, _('Feuille d’exercices à imprimer'), (_('%d exercices corrigés') % n) if n > 1 else _('Un exercice corrigé')))
        bloc = ('<div class="vers-feuille">%s</div>' % ''.join(lignes)) if lignes else ''
        open(path, 'w', encoding='utf-8').write(h.replace('<!--FEUILLE-->', bloc))


def write_page(p):
    soup = p['soup']
    body = ep_html(p['num']) + str(soup)
    p['_deplaces'] = exercices_deplaces(p)
    body = re.sub(r'ZZREF(\w+)ZZ', lambda m: ref_html(m.group(1), p['folder']), body)
    def _lien(m):
        q = BYNUM.get(m.group(1).replace('-', '.'))
        if q is None:
            print('LIEN INCONNU', p['num'], m.group(1), body[max(0, m.start() - 120):m.start()])
            return '?'
        return '<a href="../%s">%s</a>' % (q['target'], q['aff'])
    body = re.sub(r'ZZLIENx([\w-]+)ZZ', _lien, body)
    soup = BeautifulSoup(body, 'html.parser')
    annonce_lignes(soup)
    annonce_formules(soup)
    majuscules_items(soup, p)
    tables_regression(soup)
    entetes_longues(soup)
    tables_larges(soup)
    p['_stat'] = tables_stat(soup, p)
    criteres_backtest(soup)
    questions_corrige(soup)
    figures_dans_le_texte(soup, p)
    typo_soup(soup)
    colle_ponctuation(soup)
    if p.get('course') == 'intelligence-artificielle':
        p['_retenir_ia'] = synthese_vers_retenir(soup)
    _s2 = BeautifulSoup(str(soup), 'html.parser')
    for _k in _s2.select('.katex, .katex-display, pre, code'):
        _k.decompose()
    page_text = _s2.get_text(' ')
    extras, extra_toc = article_extras(p, page_text)
    _e = BeautifulSoup(extras, 'html.parser')
    questions_corrige(_e)
    colle_ponctuation(_e)
    # exercices corrigés de la page : catalogue de la page Exercices et recherche
    for b in _e.select('.bloc.exo[id]'):
        et = b.select_one('.etiquette')
        if et is None:
            continue
        et2 = BeautifulSoup(str(et), 'html.parser')
        for k in et2.select('.katex-mathml, annotation'):
            k.decompose()
        for k in et2.select('.niveau'):
            k.decompose()   # pastille de niveau : hors du titre
        lab = re.sub(r'\s+', ' ', et2.get_text(' ', strip=True))
        titre = re.sub(r'^(?:Exercice|Exercise)\s+\d+\s*:?\s*', '', lab).strip() or lab
        b2 = BeautifulSoup(str(b), 'html.parser')
        for k in b2.select('.katex-mathml, annotation, details, .etiquette'):
            k.decompose()
        EXOS.append(dict(t=titre[:1].upper() + titre[1:], n=p['aff'], c=C.COURSES[p['course']]['titre'], cours=p['course'],
                         u=p['url'] + '#' + b['id'], id=b['id'], num=p['num'], th=p['plain'], niv=b.get('data-niveau'),
                         x=re.sub(r'\s+', ' ', b2.get_text(' ', strip=True))[:1200]))
    extras = str(_e)
    collecter_feuille(p, _e)
    collecter_interro(p, _e)
    has_proof = bool(soup.select('details.demo'))
    som = sommaire_html(p, soup, extra_toc)
    _t = BeautifulSoup(render_math(p['title_html'], False), 'html.parser')
    typo_soup(_t)
    title_html = str(_t)
    content = str(soup)
    if p['niv'] == 'chapter' and not p.get('apropos') and not soup.get_text(strip=True) and p['num'] in C.INTROS:
        content = ''.join('<p>%s</p>' % tx(x) for x in C.INTROS[p['num']]) + content
    comp = C.COMPLEMENTS.get(p['num'], []) if hasattr(C, 'COMPLEMENTS') else []
    if comp:
        content += '<p class="vers-complement">' + _('Pour aller plus loin') + ' : %s.</p>' % ', '.join(
            '<a href="../%s">%s, %s</a>' % (BYNUM[k]['target'], H.escape(BYNUM[k]['plain']), BYNUM[k]['aff']) for k in comp)
    intro_kids = ''
    if p['niv'] in ('chapter', 'section'):
        intro_kids = children_list(p)
    if p['niv'] == 'chapter':
        intro_kids += '<!--FEUILLE-->'
    bascule = '<div class="bascule-demos"><button type="button" data-action="demos">%s</button></div>' % _('Déplier toutes les démonstrations') if has_proof else ''
    page_title = p['plain'] + (' | ' + C.COURSES[p['course']]['titre'])
    needs = []
    if C.FLASH.get(p['num']) or C.FIGURES.get(p['num']):
        needs = ['../assets/vendor/katex/katex.min.js'.replace('../assets/js/', ''), ]
    extra_js = []
    if C.FLASH.get(p['num']) or C.FIGURES.get(p['num']):
        extra_js.append('stats.js')
    if C.FLASH.get(p['num']):
        extra_js.append('flash.js')
    if C.FIGURES.get(p['num']):
        extra_js.append('figures.js')
    if p.get('_stat'):
        extra_js.append('tables-stat.js')
    katex_js = '<script src="../assets/vendor/katex/katex.min.js"></script>\n' if extra_js else ''
    html_out = (head_html(page_title, '../') +
                '<body data-root="../" data-shared="%s" data-page="%s" data-course="%s">\n' % ('../../' if LANG == 'en' else '../', p['num'] or p['file'], p['course']) +
                header_html('../', p['course'], chemin=p['url']) +
                '\n<div class="cadre">\n' + nav_html(p) +
                '\n<main class="page" id="contenu"><article class="article">\n' + fil_html(p) +
                '<h1 class="titre">%s</h1>\n' % title_html + bascule +
                '<div class="prose">\n' + content + intro_kids + '\n</div>\n' + extras + neighbours(p) +
                '</article>\n' + som + '</main>\n</div>\n' +
                pied_html('../') +
                katex_js + scripts_html('../', extra_js) + '\n</body>\n</html>\n')
    path = os.path.join(OUT, p['url'])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(html_out)
    # index de recherche
    txt = soup.get_text(' ', strip=True)
    for kx in soup.select('.katex'):
        pass
    txt = re.sub(r'\s+', ' ', BeautifulSoup(re.sub(r'<span class="katex">.*?</span></span></span>', ' ', content, flags=re.S), 'html.parser').get_text(' '))
    SEARCH.append(dict(t=p['plain'], n=p['aff'], c=C.COURSES[p['course']]['titre'], u=p['url'],
                       e=[(e['name'] + ((': ' if LANG == 'en' else ' : ') + plain(render_math(e['title'], False)) if e['title'] else '')) for e in p['enonces'] if e['env'] != 'proof'],
                       x=txt[:6000]))


EXOS = []
FEUILLES = {}
for p in EMITTED:
    write_page(p)
ecrire_feuilles()
ecrire_interros()
liens_chapitres()

# données partagées pour les pages communes (exercices, révisions) et la recherche
PAGES_LITE = {p['num']: dict(t=p['plain'], u=p['url'], c=p['course'], k=p['kind'], e=p['emit'], n=p['aff'], ch=p['achap'], niv=p['niv'],
                             demos=[dict(id=e['id'], of=e.get('of', '')) for e in p['enonces'] if e['env'] == 'proof'])
              for p in PAGES if p['num']}
json.dump(dict(pages=PAGES_LITE), open(f'{W}/pages_lite.json', 'w'), ensure_ascii=False)
os.makedirs(f'{OUT}/assets/js', exist_ok=True)
with open(f'{OUT}/assets/js/recherche-index.js', 'w', encoding='utf-8') as fh:
    fh.write('window.RECHERCHE_PAGES=' + json.dumps(SEARCH, ensure_ascii=False, separators=(',', ':')) + ';\n')
    fh.write('window.RECHERCHE_EXOS=' + json.dumps([{k: e[k] for k in ('t', 'n', 'c', 'u', 'th', 'x')} for e in EXOS], ensure_ascii=False, separators=(',', ':')) + ';\n')
json.dump(EXOS, open(f'{W}/exos.json', 'w'), ensure_ascii=False)
NV.enregistrer()
print('pages écrites', len(EMITTED), 'labels', len(LABELS), 'figures', FIGNUM[0], 'tableaux', TABNUM[0])
