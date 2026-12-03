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

from config import WORK as W, OUT, HERE

d = json.load(open(f'{W}/pages.json'))
PAGES = d['pages']
ENVS = {int(k): v for k, v in d['envs'].items()}
LATEX_IMGS = d['latex_imgs']
IMAGES = json.load(open(f'{W}/images.json'))
MATH_IN = json.load(open(f'{W}/math_in.json'))
MATH_OUT = json.load(open(f'{W}/math_out.json'))
PROMOTE = set(json.load(open(f'{W}/promote.json')))
MATH = {(t, bool(dd)): o.get('html') for (t, dd), o in zip(MATH_IN, MATH_OUT)}
MIDX = {(t, bool(dd)): k for k, (t, dd) in enumerate(MATH_IN)}

exec(open(HERE + '/mathcollect.py').read().split('items={}')[0].split('d=json.load')[0])
src_mc = open(HERE + '/mathcollect.py').read()
exec(src_mc[src_mc.index('def clean'):src_mc.index('items={}')])

SPAN = re.compile(r'<span class="math (inline|display)">(.*?)</span>', re.S)


def slugify(s, n=60):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s[:n].rstrip('-')


def plain(htmlstr):
    s = re.sub(r'<span class="katex-mathml">.*?</span>', '', htmlstr, flags=re.S)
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
import en_pratique as EPR
import glossaire as GL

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
    return out


def _render_texts(strings):
    maths = []
    for s in strings:
        maths += re.findall(r'\\\((.*?)\\\)', s)
    uniq = list(dict.fromkeys(maths))
    json.dump([[m, False] for m in uniq], open(f'{W}/extra_in.json', 'w'))
    subprocess.run(['node', KATEX_JS, f'{W}/extra_in.json', f'{W}/extra_out.json'], check=True)
    res = json.load(open(f'{W}/extra_out.json'))
    return {m: (o.get('html') or H.escape(m)) for m, o in zip(uniq, res)}


KATEX_JS = HERE + '/katex_batch.js'
_TEX = _render_texts(_strings())


def tx(s):
    parts = re.split(r'(\\\(.*?\\\))', s)
    return ''.join(_TEX.get(p[2:-2], H.escape(p)) if p.startswith('\\(') else H.escape(p, quote=False) for p in parts)


GLOSS_PAGE = []
for gid, terme, en, formes, page, df in GL.G:
    GLOSS_PAGE.append(dict(id=gid, terme=terme, en=en, formes=formes,
                           re=re.compile(r'(?<![A-Za-zÀ-ÿ])(' + '|'.join((re.escape(f) if sum(c.isupper() for c in f) >= 2 else '(?i:' + re.escape(f) + ')') for f in formes) + r')(?![A-Za-zÀ-ÿ])'),
                           html=tx(df), ex=tx(GL.EXEMPLES[gid]) if gid in GL.EXEMPLES else ''))


# ---------------------------------------------------------------------------
# Adresses des pages
# ---------------------------------------------------------------------------
for i, p in enumerate(PAGES):
    p['i'] = i
    p['plain'] = plain(render_math(p['title_html'], False))
    p['folder'] = C.COURSES[p['course']]['dossier']
    if p.get('apropos'):
        p['file'] = p['apropos']
    elif p['kind'] == 'chapter':
        p['file'] = 'chapitre-%s.html' % p['chap'].lower()
    elif p['num']:
        p['file'] = '%s-%s.html' % (p['num'].replace('.', '-').lower(), slugify(p['plain'], 50))
    else:
        p['file'] = '%s-%s.html' % (p['chap'].lower(), slugify(p['plain'], 50))
    p['url'] = '%s/%s' % (p['folder'], p['file'])
    # pages réellement écrites
    p['emit'] = p['kind'] in ('chapter', 'sub') or (p['kind'] == 'section' and (p['has_intro'] or not p['has_subs']))

BYNUM = {p['num']: p for p in PAGES if p['num']}
# pour une section sans introduction : lien vers sa première sous-section
for i, p in enumerate(PAGES):
    if p['kind'] == 'section' and not p['emit']:
        p['target'] = PAGES[i + 1]['url']
    else:
        p['target'] = p['url']
# la section « trading » ouvre le cours d'économétrie appliquée
for p in PAGES:
    if p['course'] == 'econometrie-appliquee' and p['kind'] == 'section':
        p['emit'] = True

EMITTED = [p for p in PAGES if p['emit']]


# ---------------------------------------------------------------------------
# Typographie française dans les nœuds texte
# ---------------------------------------------------------------------------
NBSP, NNBSP = ' ', ' '


def typo_text(s):
    s = re.sub(r'[  ]([;!?])', NNBSP + r'\1', s)
    s = re.sub(r'(?<=[^\s  (\[!?;])([;!?])(?=[\s )]|$)', NNBSP + r'\1', s)
    s = re.sub(r' :(?=[\s ]|$)', NBSP + ':', s)
    s = re.sub(r'(?<=[A-Za-zÀ-ÿ0-9»)\]])(:)(?=[\s ]|$)', NBSP + ':', s)
    s = s.replace("'", '’')
    return s


def typo_soup(root):
    for t in list(root.find_all(string=True)):
        par = t.parent
        if par is None:
            continue
        if par.find_parent(['code', 'pre', 'script', 'style']) or par.name in ('code', 'pre', 'script', 'style'):
            continue
        if par.find_parent(class_='katex') or (par.get('class') and 'katex' in ' '.join(par.get('class'))):
            continue
        new = typo_text(str(t))
        if new != str(t):
            t.replace_with(NavigableString(new))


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
            close = '</div></details>' if env in ('proof', 'meth', 'pouce') else '</div>'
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
                art = {'theo': 'du théorème', 'prop': 'de la proposition', 'lemme': 'du lemme', 'coro': 'du corollaire',
                       'defi': 'de la définition', 'axiome': 'de l’axiome'}[last[-1]['env']]
                of = ('Démonstration %s %s' % (art, last[-1]['num'])).rstrip()
                if last[-1]['title']:
                    of += ' (' + plain(render_math(last[-1]['title'], False)) + ')'
            enonces.append(dict(id='demo-%d' % eid, name='Démonstration', title='', env='proof', of=of))
            return '<details class="repli demo" id="demo-%d"><summary>%sDémonstration</summary><div class="contenu">' % (eid, CHEVRON)
        if env in ('meth', 'pouce'):
            cls = 'corrige' if env == 'meth' else 'pouce'
            label = BOXES[env] + (' : ' + title if title else '')
            return '<details class="repli %s"><summary>%s%s</summary><div class="contenu">' % (cls, CHEVRON, label)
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


def img_tag(src, style):
    if src.startswith('ZZLATEXIMG'):
        k = int(src[len('ZZLATEXIMG'):])
        kind = LATEX_IMGS[k][0]
        cls = 'math-svg' if kind == 'math' else 'figure-latex'
        return '<img class="%s" src="../assets/img/latex/latex-%d.svg" alt="" loading="lazy">' % (cls, k)
    out = IMAGES.get(src)
    if not out:
        return '<span class="manque">[figure absente de l’archive : %s]</span>' % H.escape(src.split('/')[-1])
    st = ''
    m = re.search(r'width:\s*([\d.]+)\s*cm', style or '')
    if m:
        st = ' style="width:%dpx"' % round(float(m.group(1)) * 55)
    return '<img src="../assets/img/cours/%s" alt="" loading="lazy"%s>' % (out, st)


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
            t['data-num'] = str(TABNUM[0])
            b = soup.new_tag('b')
            b.string = 'Tableau %d. ' % TABNUM[0]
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
            f['data-num'] = str(FIGNUM[0])
            b = soup.new_tag('b')
            b.string = 'Figure %d. ' % FIGNUM[0]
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
            if enon is not None:
                text = enon.get('id', '').split('-')[-1]
                kind = enon.get('id', '').split('-')[0]
                label_txt = text
            elif fig is not None:
                label_txt = fig.get('data-num', p['num'])
            elif tab is not None:
                label_txt = tab.get('data-num', p['num'])
            else:
                label_txt = p['num']
            LABELS[lid] = (p['url'] if p['emit'] else p['target'], lid, label_txt)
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
        LABELS[lid] = (p['target'], '', p['num'])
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
    chaps = []
    cur = None
    for p in PAGES:
        if p['course'] != course and not (course == 'econometrie-appliquee' and p['course'] == course):
            continue
        if p['kind'] == 'chapter' or (course == 'econometrie-appliquee' and p['kind'] == 'section'):
            cur = dict(page=p, secs=[])
            chaps.append(cur)
        elif p['kind'] == 'section':
            cur['secs'].append(dict(page=p, subs=[]))
        else:
            if course == 'econometrie-appliquee':
                cur['secs'].append(dict(page=p, subs=[]))
            else:
                cur['secs'][-1]['subs'].append(p)
    return chaps


NAV = {c: nav_tree(c) for c in C.COURSES}


def chap_label(p):
    k = p['chap']
    if p.get('apropos'):
        return ''
    if p['course'] == 'econometrie-appliquee':
        return ''
    return k


def nav_html(page):
    course = page['course']
    out = ['<nav class="plan" id="plan" aria-label="Plan du cours"><div class="titre-cours">%s</div>' % C.COURSES[course]['titre']]
    for ch in NAV[course]:
        cp = ch['page']
        opened = (cp['chap'] == page['chap'] and (course != 'econometrie-appliquee' or True))
        hp = cp['chap'] in C.HORS_PROGRAMME
        label = cp['plain']
        if cp['chap'] == 'A':
            label = 'Exercices corrigés'
        if cp['chap'] == 'C':
            label = 'Tables statistiques'
        if course == 'data-mining' and cp['chap'] == 'B':
            label = 'Introduction à l’intelligence artificielle'
        if cp.get('apropos'):
            label = 'Présentation du cours'
        note = ' <span class="hp">(hors programme)</span>' if hp else (' <span class="hp">(supposé acquis)</span>' if cp['chap'] in C.ACQUIS else '')
        cur = ' aria-current="page"' if cp is page else ''
        n = chap_label(cp) if course == 'econometrie' else ''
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
    out.append('<div class="sep"></div><a href="../exercices.html">Tous les exercices</a><a href="../revisions.html">Révisions</a><a href="../glossaire.html">Glossaire</a>')
    if course == 'econometrie':
        c = [p for p in PAGES if p['chap'] == 'C' and p['kind'] == 'chapter'][0]
        out.append('<a href="../%s">Tables statistiques</a>' % c['url'])
    out.append('</nav>')
    return '\n'.join(out)


LOGO = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
        '<circle cx="5" cy="17" r="2" fill="#2448c7"></circle><circle cx="10" cy="12" r="2" fill="#2448c7"></circle>'
        '<circle cx="15" cy="13" r="2" fill="#2448c7"></circle><circle cx="19" cy="6" r="2" fill="#2448c7"></circle>'
        '<path d="M3 20L21 4" stroke="#16181d" stroke-width="1.6"></path></svg>')


def first_url(course):
    ch = NAV[course][0]['page']
    if course == 'econometrie':
        return [p for p in PAGES if p['num'] == '2.1.1'][0]['url']
    if course == 'data-mining':
        return [p for p in PAGES if p['num'] == 'B.1'][0]['url']
    return [c['page'] for c in NAV[course] if not c['page'].get('apropos')][0]['url']


def header_html(prefix, course=None, outil=None):
    onglets = []
    for c, info in C.COURSES.items():
        cur = ' aria-current="page"' if c == course else ''
        onglets.append('<a href="%s%s"%s>%s</a>' % (prefix, first_url(c), cur, info['titre']))
    outils = []
    for key, href, lab in [('exercices', 'exercices.html', 'Exercices'), ('revisions', 'revisions.html', 'Révisions'), ('glossaire', 'glossaire.html', 'Glossaire')]:
        cur = ' aria-current="page"' if outil == key else ''
        outils.append('<a href="%s%s"%s>%s</a>' % (prefix, href, cur, lab))
    return ('<a class="saut" href="#contenu">Aller au contenu</a>\n<header class="barre"><div class="barre-in">'
            '<button class="bouton-menu" id="bouton-menu" aria-expanded="false" aria-controls="plan">Menu</button>'
            '<a class="marque" href="%sindex.html">%s<span>Économétrie</span></a>'
            '<nav class="cours-onglets" aria-label="Choix du cours">%s</nav>'
            '<div class="recherche-btn"><button type="button" id="ouvrir-recherche" aria-label="Rechercher dans le site"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#5f6573" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path></svg><span>Rechercher</span><kbd>Ctrl K</kbd></button></div>'
            '<nav class="outils" aria-label="Outils">%s</nav></div></header>') % (prefix, LOGO, ''.join(onglets), ''.join(outils))


def head_html(title, prefix, extra=''):
    return ('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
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
            '<button type="button" class="lien-bouton" data-action="lien" style="min-height:0">Copier le lien de cet énoncé</button>'
            '<a href="../generateurs/%s.html" target="_blank" rel="noopener" data-action="plein-ecran">Plein écran ↗</a></div>'
            '<div class="gvide">Le générateur se charge…</div></section>') % (
        code, code, q, H.escape(g['titre']), H.escape(g['titre']),
        (' <span class="etiq">%s</span>' % H.escape(portee)) if portee else '', code)


def sujets_html(num):
    items = C.DANS_LES_SUJETS.get(num, [])
    if not items:
        return ''
    out = ['<h2>Dans les exercices d’examen</h2><ol class="examen">']
    for it in items:
        if it in C.GENERATEURS:
            g = C.GENERATEURS[it]
            ep = ', '.join(g['epreuves'])
            out.append('<li><a href="../generateurs/%s.html" target="_blank" rel="noopener">%s</a>%s</li>' % (
                it, H.escape(g['titre']), (' <span>· %s</span>' % H.escape(ep)) if ep else ''))
        elif it in BYNUM:
            q = BYNUM[it]
            out.append('<li><a href="../%s">%s</a> <span>· annexe A</span></li>' % (q['url'], H.escape(q['plain'])))
    out.append('</ol>')
    return ''.join(out)


FLASH_TITRES = {}  # rempli par flash.js côté client ; titres pour le sommaire
FIG_TITRES = {'mco-carres': 'Somme des carrés des résidus selon la pente',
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
              'bollinger': 'Bandes de Bollinger',
              'drawdown': 'Drawdown maximal d’une stratégie',
              'logistique': 'La courbe logistique et son point d’inflexion',
              'chow': 'Le test de Chow face à une rupture',
              'prevision': 'Intervalle de prévision et intervalle de confiance'}


def retenir_html(num):
    d = CP.P.get(num)
    if not d or not d.get('retenir'):
        return ''
    return ('<section class="bloc retenir" id="a-retenir" aria-labelledby="t-retenir"><h2 id="t-retenir">À retenir</h2>'
            '<ul class="prose liste-retenir">' + ''.join('<li><p>%s</p></li>' % tx(x) for x in d['retenir']) + '</ul></section>')


def qcm_html(num):
    d = CP.P.get(num)
    if not d or not d.get('qcm'):
        return ''
    out = ['<section class="comprehension" id="comprehension"><h2>Questions de compréhension</h2>'
           '<p class="qcm-score" aria-live="polite"></p>']
    for i, (q, opts, k, e) in enumerate(d['qcm']):
        out.append('<div class="qcm" data-ok="%d"><p class="qq"><span class="qn">%d</span>%s</p><div class="qopts">' % (k, i + 1, tx(q)))
        for j, o in enumerate(opts):
            out.append('<button type="button" class="qopt" data-i="%d">%s</button>' % (j, tx(o)))
        out.append('</div><div class="qexp" hidden><p>%s</p></div></div>' % tx(e))
    out.append('<p class="qcm-actions"><button type="button" class="lien-bouton" data-action="qcm-reset">Recommencer les questions</button></p></section>')
    return ''.join(out)


def vocab_html(p, text):
    found = []
    for g in GLOSS_PAGE:
        m = g['re'].search(text)
        if m:
            found.append((m.start(), g))
    if not found:
        return '', 0
    found.sort(key=lambda x: x[1]['terme'].lower().replace('é', 'e').replace('œ', 'oe'))
    items = ''.join('<div><dt><a href="../glossaire.html#%s">%s</a> <span>· %s</span></dt><dd>%s%s</dd></div>' % (
        g['id'], H.escape(g['terme']), H.escape(g['en']), g['html'],
        ('<span class="g-ex"><span>Exemple</span> %s</span>' % g['ex']) if g['ex'] else '') for _, g in found)
    return ('<section class="vocabulaire" id="vocabulaire"><h2>Vocabulaire de la page</h2>'
            '<dl class="vocab">%s</dl></section>' % items), len(found)


def article_extras(p, text=''):
    num = p['num']
    parts = []
    toc = []
    for fid in C.FIGURES.get(num, []):
        parts.append('<h2 id="figure-%s">%s</h2><div class="figure-int" data-figure="%s"></div>' % (fid, FIG_TITRES[fid], fid))
        toc.append(('figure-' + fid, FIG_TITRES[fid]))
    rt = retenir_html(num)
    if rt:
        parts.append(rt)
        toc.append(('a-retenir', 'À retenir'))
    if p['kind'] != 'chapter':
        vb, n = vocab_html(p, text)
        if vb:
            parts.append(vb)
            toc.append(('vocabulaire', 'Vocabulaire de la page'))
    qc = qcm_html(num)
    if qc:
        parts.append(qc)
        toc.append(('comprehension', 'Questions de compréhension'))
    fl = C.FLASH.get(num, [])
    if fl:
        parts.append('<section class="entrainement" id="entrainement"><h2>Entraînement</h2>%s</section>' %
                     ''.join('<div class="flash" data-flash="%s" id="flash-%s"></div>' % (f, f) for f in fl))
        toc.append(('entrainement', 'Entraînement'))
    gens = [k for k, g in C.GENERATEURS.items() if g['page'] == num]
    for g in gens:
        parts.append('<h2 id="exercice-%s">Exercice d’examen : %s</h2>%s' % (g, H.escape(C.GENERATEURS[g]['titre'][0].lower() + C.GENERATEURS[g]['titre'][1:]), gen_block(g)))
        toc.append(('exercice-' + g, C.GENERATEURS[g]['titre']))
    return ''.join(parts), toc


def sommaire_html(p, soup, extra_toc):
    items = []
    for h in soup.find_all(['h2', 'h3']):
        if h.find_parent(class_='footnotes'):
            continue
        txt = h.get_text(' ', strip=True)
        if not h.get('id'):
            h['id'] = slugify(txt, 40) or 'titre'
        items.append((h['id'], txt))
    for e in p['enonces']:
        if e['env'] == 'proof':
            continue
        lab = e['name'] + (' : ' + plain(render_math(e['title'], False)) if e['title'] else '')
        items.append((e['id'], lab))
    # ordre du document
    order = {}
    s = str(soup)
    for i, (a, _) in enumerate(items):
        k = s.find('id="%s"' % a)
        order[a] = k if k >= 0 else 10 ** 9 + i
    items.sort(key=lambda x: order[x[0]])
    items += extra_toc
    out = []
    if items:
        out.append('<h2>Sur cette page</h2><ol>')
        for a, t in items[:30]:
            out.append('<li><a href="#%s">%s</a></li>' % (a, H.escape(t)))
        out.append('</ol>')
    out.append(sujets_html(p['num']))
    return '<aside class="sommaire" aria-label="Sur cette page">%s</aside>' % ''.join(out)


def fil_html(p):
    if p.get('apropos'):
        return '<div class="fil">%s · Présentation</div>' % C.COURSES[p['course']]['titre']
    chap = [x for x in PAGES if x['kind'] == 'chapter' and x['chap'] == p['chap']][0]
    if p['course'] == 'econometrie-appliquee':
        return '<div class="fil">Économétrie appliquée%s</div>' % (' · ' + p['num'] if p['num'] else '')
    if p['chap'].isalpha():
        lab = 'Annexe %s · %s' % (p['chap'], chap['plain'])
    else:
        lab = 'Chapitre %s · %s' % (p['chap'], chap['plain'])
    if p['kind'] == 'chapter':
        return '<div class="fil">%s</div>' % ('Annexe ' + p['chap'] if p['chap'].isalpha() else 'Chapitre ' + p['chap'])
    return '<div class="fil"><a href="../%s">%s</a>%s</div>' % (chap['url'], H.escape(lab), (' · ' + p['num']) if p['num'] else '')


def children_list(p):
    """Liste des sections / sous-sections pour une page de chapitre ou de section."""
    i = p['i']
    out = ['<ul class="liste-sections">']
    if p['kind'] == 'chapter':
        j = i + 1
        while j < len(PAGES) and PAGES[j]['kind'] != 'chapter':
            q = PAGES[j]
            if q['kind'] == 'section' and q['course'] == p['course']:
                out.append('<li><a href="../%s"><span class="n">%s</span>%s</a>' % (q['target'], q['num'], H.escape(q['plain'])))
                subs = []
                k = j + 1
                while k < len(PAGES) and PAGES[k]['kind'] == 'sub':
                    subs.append(PAGES[k])
                    k += 1
                if subs:
                    out.append('<ul>' + ''.join('<li><a href="../%s">%s %s</a></li>' % (s['url'], s['num'], H.escape(s['plain'])) for s in subs) + '</ul>')
                out.append('</li>')
            j += 1
    else:
        k = i + 1
        while k < len(PAGES) and PAGES[k]['kind'] == 'sub':
            s = PAGES[k]
            out.append('<li><a href="../%s"><span class="n">%s</span>%s</a></li>' % (s['url'], s['num'], H.escape(s['plain'])))
            k += 1
    out.append('</ul>')
    return ''.join(out) if len(out) > 2 else ''


def neighbours(p):
    seq = [q for q in EMITTED if q['course'] == p['course']]
    k = seq.index(p)
    prev = seq[k - 1] if k > 0 else None
    nxt = seq[k + 1] if k + 1 < len(seq) else None
    out = ['<nav class="voisins" aria-label="Pages voisines">']
    if prev:
        out.append('<a class="prec" href="../%s">← %s</a>' % (prev['url'], H.escape(prev['plain'])))
    if nxt:
        out.append('<a class="suiv" href="../%s">%s →</a>' % (nxt['url'], H.escape(nxt['plain'])))
    out.append('</nav>')
    return ''.join(out)


SEARCH = []


def colle_ponctuation(soup):
    """Une formule en ligne et la ponctuation qui la suit ne sont jamais séparées par un retour à la ligne."""
    def cible(t):
        if t.name != 'span':
            return False
        cl = t.get('class') or []
        return 'math-tasse' in cl or ('katex' in cl and t.find_parent(class_='math-tasse') is None)
    for k in soup.find_all(cible):
        if k.find_parent(class_='katex') or k.find_parent(class_='math-bloc') or k.find_parent(class_='insec'):
            continue
        nxt = k.next_sibling
        if not isinstance(nxt, NavigableString):
            continue
        m = re.match(r'[\u00a0\u202f]?[,.;:!?)»\]]+', str(nxt))
        if not m:
            continue
        w = soup.new_tag('span', attrs={'class': 'insec'})
        k.insert_before(w)
        w.append(k.extract())
        w.append(NavigableString(m.group(0)))
        nxt.replace_with(NavigableString(str(nxt)[m.end():]))


def ep_html(num):
    d = EPR.EP.get(num)
    if not d:
        return ''
    paras, metiers = d
    return ('<aside class="en-pratique" aria-label="En pratique"><div class="ep-titre">En pratique</div>%s%s</aside>' % (
        ''.join('<p>%s</p>' % tx(x) for x in paras),
        ('<div class="ep-metiers">Métiers concernés : %s</div>' % H.escape(metiers)) if metiers else ''))


def write_page(p):
    soup = p['soup']
    body = ep_html(p['num']) + str(soup)
    body = re.sub(r'ZZREF(\w+)ZZ', lambda m: ref_html(m.group(1), p['folder']), body)
    body = re.sub(r'ZZLIENx([\w-]+)ZZ', lambda m: '<a href="../%s">%s</a>' % (BYNUM[m.group(1).replace('-', '.')]['target'], m.group(1).replace('-', '.')), body)
    soup = BeautifulSoup(body, 'html.parser')
    annonce_lignes(soup)
    typo_soup(soup)
    colle_ponctuation(soup)
    _s2 = BeautifulSoup(str(soup), 'html.parser')
    for _k in _s2.select('.katex, .katex-display, pre, code'):
        _k.decompose()
    page_text = _s2.get_text(' ')
    extras, extra_toc = article_extras(p, page_text)
    has_proof = bool(soup.select('details.demo'))
    som = sommaire_html(p, soup, extra_toc)
    title_html = render_math(p['title_html'], False)
    content = str(soup)
    comp = C.COMPLEMENTS.get(p['num'], []) if hasattr(C, 'COMPLEMENTS') else []
    if comp:
        content += '<p class="vers-complement">Pour aller plus loin : %s.</p>' % ', '.join(
            '<a href="../%s">%s, %s</a>' % (BYNUM[k]['target'], H.escape(BYNUM[k]['plain']), k) for k in comp)
    intro_kids = ''
    if p['kind'] in ('chapter', 'section'):
        intro_kids = children_list(p)
    bascule = '<div class="bascule-demos"><button type="button" data-action="demos">Déplier toutes les démonstrations</button></div>' if has_proof else ''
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
    katex_js = '<script src="../assets/vendor/katex/katex.min.js"></script>\n' if extra_js else ''
    html_out = (head_html(page_title, '../') +
                '<body data-root="../" data-page="%s" data-course="%s">\n' % (p['num'] or p['file'], p['course']) +
                header_html('../', p['course']) +
                '\n<div class="cadre">\n' + nav_html(p) +
                '\n<main class="page" id="contenu"><article class="article">\n' + fil_html(p) +
                '<h1 class="titre">%s</h1>\n' % title_html + bascule +
                '<div class="prose">\n' + content + intro_kids + '\n</div>\n' + extras + neighbours(p) +
                '</article>\n' + som + '</main>\n</div>\n'
                '<footer class="pied">© Thomas Hossen · Tous droits réservés · Diffusion interdite sans autorisation écrite de l’auteur</footer>\n' +
                katex_js + scripts_html('../', extra_js) + '\n</body>\n</html>\n')
    path = os.path.join(OUT, p['url'])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(html_out)
    # index de recherche
    txt = soup.get_text(' ', strip=True)
    for kx in soup.select('.katex'):
        pass
    txt = re.sub(r'\s+', ' ', BeautifulSoup(re.sub(r'<span class="katex">.*?</span></span></span>', ' ', content, flags=re.S), 'html.parser').get_text(' '))
    SEARCH.append(dict(t=p['plain'], n=p['num'], c=C.COURSES[p['course']]['titre'], u=p['url'],
                       e=[(e['name'] + (' : ' + plain(render_math(e['title'], False)) if e['title'] else '')) for e in p['enonces'] if e['env'] != 'proof'],
                       x=txt[:6000]))


for p in EMITTED:
    write_page(p)

# données partagées pour les pages communes (exercices, révisions) et la recherche
PAGES_LITE = {p['num']: dict(t=p['plain'], u=p['url'], c=p['course'], k=p['kind'], e=p['emit'],
                             demos=[dict(id=e['id'], of=e.get('of', '')) for e in p['enonces'] if e['env'] == 'proof'])
              for p in PAGES if p['num']}
json.dump(dict(pages=PAGES_LITE), open(f'{W}/pages_lite.json', 'w'), ensure_ascii=False)
os.makedirs(f'{OUT}/assets/js', exist_ok=True)
with open(f'{OUT}/assets/js/recherche-index.js', 'w', encoding='utf-8') as fh:
    fh.write('window.RECHERCHE_PAGES=' + json.dumps(SEARCH, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('pages écrites', len(EMITTED), 'labels', len(LABELS), 'figures', FIGNUM[0], 'tableaux', TABNUM[0])
