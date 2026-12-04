"""Conversion du cours LaTeX en pages HTML (étape 1 : LaTeX -> fragments HTML bruts).

Produit build/work/pages.json : une entrée par page, avec le HTML pandoc (maths
non rendues), et les listes de formules et d'images à traiter.
"""
import hashlib
import html
import json
import os
import re
import subprocess
import unicodedata

import texparse as T
import retouches_site as RS

from config import WORK, LANG
os.makedirs(WORK, exist_ok=True)

FILES = [
    ('chap01_prise_de_vue.tex', '1'),
    ('chap02_modele_lineaire_simple.tex', '2'),
    ('chap03_modele_lineaire_multiple.tex', '3'),
    ('chap04_tests_statistiques.tex', '4'),
    ('chap05_master.tex', '5'),
    ('chap97_exercices.tex', 'A'),
    ('chap98_intro_ia.tex', 'B'),
    ('chap99_annexes.tex', 'C'),
]

THEO = {'theo': 'Théorème', 'prop': 'Proposition', 'coro': 'Corollaire',
        'lemme': 'Lemme', 'defi': 'Définition', 'axiome': 'Axiome'}
BOXES = {'proof': 'Démonstration', 'meth': 'Corrigé', 'appli': 'Exemple d’application',
         'retenir': 'Ce qu’il faut retenir du chapitre', 'pouce': 'Coup de pouce',
         'code': 'Application informatique', 'code2': 'Comment obtenir cette sortie ?'}
if LANG == 'en':
    THEO = {'theo': 'Theorem', 'prop': 'Proposition', 'coro': 'Corollary',
            'lemme': 'Lemma', 'defi': 'Definition', 'axiome': 'Axiom'}
    BOXES = {'proof': 'Proof', 'meth': 'Solution', 'appli': 'Worked example',
             'retenir': 'Chapter summary', 'pouce': 'Hint',
             'code': 'Computer application', 'code2': 'How to obtain this output'}

PREAMBLE = r"""
\newcommand{\mathds}[1]{\mathbb{#1}}
\newcommand{\dsum}[2]{\displaystyle\sum\limits_{#1}^{#2}}
\newcommand{\dprod}[2]{\displaystyle\prod\limits_{#1}^{#2}}
\newcommand{\dint}[2]{\displaystyle\int_{#1}^{#2}}
\newcommand{\dcup}[2]{\displaystyle\bigcup\limits_{#1}^{#2}}
\newcommand{\dcap}[2]{\displaystyle\bigcap\limits_{#1}^{#2}}
\newcommand{\N}{\mathbb N}
\newcommand{\Ns}{\mathbb N^\star}
\newcommand{\Z}{\mathbb Z}
\newcommand{\Q}{\mathbb Q}
\newcommand{\R}{\mathbb R}
\newcommand{\Rs}{\mathbb R^\star}
\newcommand{\Rp}{\mathbb R_+}
\newcommand{\Rm}{\mathbb R_-}
\newcommand{\Rps}{\mathbb R^\star_+}
\newcommand{\Rms}{\mathbb R^\star_-}
\newcommand{\Cs}{\mathbb C^\star}
\newcommand{\K}{\mathbb K}
\newcommand{\Ind}{\mathbb 1}
\newcommand{\E}[1]{\mathbb E\left[#1\right]}
\newcommand{\Var}[1]{\text{\textbf{Var}}\left(#1\right)}
\newcommand{\Cov}[1]{\text{\textbf{Cov}}\left(#1\right)}
\newcommand{\card}[1]{\text{Card}\left(#1\right)}
\newcommand{\id}{\text{id}}
\newcommand{\Deg}[1]{\text{deg}\left(#1\right)}
\newcommand{\Ker}[1]{\text{Ker}\left(#1\right)}
\newcommand{\Img}[1]{\text{Im}\left(#1\right)}
\newcommand{\Dim}[1]{\text{dim}\left(#1\right)}
\newcommand{\GL}{\text{GL}}
\newcommand{\tp}{\,^t\!\!}
\newcommand{\prs}[2]{\left\langle#1,#2\right\rangle}
\newcommand{\norme}[1]{\left\Vert #1\right\Vert}
\newcommand{\ii}{\mathrm{i}}
\newcommand{\ee}{\mathrm{e}}
\newcommand{\dd}{\mathrm{d}}
\newcommand{\ch}{\operatorname{ch}}
\newcommand{\sh}{\operatorname{sh}}
\newcommand{\pgcd}{\operatorname{pgcd}}
\newcommand{\Mat}[1]{\underset{#1}{\mathcal{M}at}}
"""

TEXT_MACROS = {
    r'\var': 'variable aléatoire réelle', r'\sce': 'système complet d’événements',
    r'\APCR': 'à partir d’un certain rang', r'\ssi': 'si, et seulement si, ',
    r'\lci': 'loi de composition interne', r'\lce': 'loi de composition externe',
    r'\evn': 'espace vectoriel normé', r'\sev': 'sous-espace vectoriel', r'\ev': 'espace vectoriel',
}
if LANG == 'en':
    TEXT_MACROS = {
        r'\var': 'real random variable', r'\sce': 'complete system of events',
        r'\APCR': 'from some rank onwards', r'\ssi': 'if, and only if, ',
        r'\lci': 'internal composition law', r'\lce': 'external composition law',
        r'\evn': 'normed vector space', r'\sev': 'vector subspace', r'\ev': 'vector space',
    }


def slugify(s, n=70):
    s = re.sub(r'\$[^$]*\$', '', s)
    s = re.sub(r'\\[a-zA-Z]+', ' ', s)
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s[:n].rstrip('-')


# ---------------------------------------------------------------------------
# Pré-traitement du LaTeX
# ---------------------------------------------------------------------------

def remove_cmd_with_args(s, name, nargs):
    """Supprime \\name{..}{..} (nargs groupes), éventuellement étoilé."""
    out = []
    i = 0
    pat = re.compile(r'\\' + name + r'\*?(?![a-zA-Z])')
    while True:
        m = pat.search(s, i)
        if not m:
            out.append(s[i:])
            break
        out.append(s[i:m.start()])
        j = m.end()
        ok = True
        for _ in range(nargs):
            while j < len(s) and s[j] in ' \t':
                j += 1
            if j < len(s) and s[j] == '{':
                _, j = T.read_group(s, j)
            else:
                ok = False
                break
        i = j if ok else m.end()
    return ''.join(out)


def split_verbatim(s):
    """Découpe en segments (texte, verbatim) pour ne pas toucher au code."""
    parts = []
    pos = 0
    for m in re.finditer(r'\\begin\{(lstlisting|verbatim)\}.*?\\end\{\1\}', s, re.S):
        parts.append((False, s[pos:m.start()]))
        parts.append((True, m.group(0)))
        pos = m.end()
    parts.append((False, s[pos:]))
    return parts


class Pre:
    """Pré-traitement d'un corps de page ; garde les compteurs globaux."""

    def __init__(self, state):
        self.st = state

    def env_markers(self, s):
        # environnements à titre optionnel
        def theo_rep(m):
            env = m.group(1)
            title, j = T.read_optional(s, m.end())
            return env, title, j
        out = []
        i = 0
        pat = re.compile(r'\\begin\{(' + '|'.join(list(THEO) + list(BOXES)) + r')\}|\\end\{(' + '|'.join(list(THEO) + list(BOXES)) + r')\}')
        stack = []
        while True:
            m = pat.search(s, i)
            if not m:
                out.append(s[i:])
                break
            out.append(s[i:m.start()])
            if m.group(1):
                env = m.group(1)
                title, j = T.read_optional(s, m.end())
                if env == 'proof' and title is not None:
                    pass
                self.st['envid'] += 1
                eid = self.st['envid']
                num = ''
                if env in THEO:
                    self.st['theo'] += 1
                    cpt = self.st.setdefault('theo_cours', {})
                    cpt[self.st.get('course')] = cpt.get(self.st.get('course'), 0) + 1
                    num = str(cpt[self.st.get('course')])
                stack.append((env, eid))
                self.st['envs'][eid] = dict(env=env, num=num)
                out.append('\n\nZZBEGINx%sx%dZZ\n\n' % (env, eid))
                if title:
                    out.append('ZZTITLE %s\n\n' % title.strip())
                if env in THEO:
                    self.st['cur_env'] = (env, num)
                i = j
            else:
                env = m.group(2)
                eid = stack.pop()[1] if stack else 0
                out.append('\n\nZZENDx%sx%dZZ\n\n' % (env, eid))
                if env in THEO:
                    self.st['cur_env'] = None
                i = m.end()
        return ''.join(out)

    def text(self, s):
        # liens vers une page du site : \\lien{2.5}
        s = re.sub(r'\\lien\{([^}]*)\}', lambda m: 'ZZLIENx%sZZ' % m.group(1).replace('.', '-'), s)
        # macros de texte
        for k, v in TEXT_MACROS.items():
            s = re.sub(re.escape(k) + r'(?![a-zA-Z])(\{\})?', v, s)
        if LANG == 'en':
            s = re.sub(r'\\og\s*(\{\})?\s*', '“', s)
            s = re.sub(r'\s*\\fg(\{\})?', '”', s)
        else:
            s = re.sub(r'\\og\s*(\{\})?\s*', '«~', s)
            s = re.sub(r'\s*\\fg\s*(\{\})?', '~»', s)
        s = re.sub(r'\\up\{', r'\\textsuperscript{', s)
        for name in ['newpage', 'clearpage', 'pagebreak', 'strut', 'noindent', 'smallskip',
                     'medskip', 'bigskip', 'centering', 'raggedright', 'vfill', 'hfill',
                     'qedhere', 'linebreak', 'nopagebreak', 'par(?=\\s)', 'normalsize',
                     'small(?![a-z])', 'footnotesize', 'scriptsize', 'tiny', 'large', 'Large',
                     'huge', 'appendix']:
            s = re.sub(r'\\' + name + r'(?![a-zA-Z])', '', s)
        for name, n in [('vspace', 1), ('hspace', 1), ('setlength', 2), ('addtocounter', 2),
                        ('setcounter', 2), ('phantom', 1), ('index', 1), ('addcontentsline', 3),
                        ('enlargethispage', 1), ('cline', 1), ('cmidrule', 1)]:
            s = remove_cmd_with_args(s, name, n)
        s = re.sub(r'\\begin\{appendices\}|\\end\{appendices\}', '', s)
        s = re.sub(r'\\tikzstyle\{[^}]*\}\s*=\s*\[[^\]]*\]', '', s)
        s = re.sub(r'\\(begin|end)\{(changemargin)\}(\{[^}]*\}\{[^}]*\})?', '', s)
        s = s.replace('{\\oe}', 'œ').replace('\\oe{}', 'œ').replace('\\oe ', 'œ')
        s = s.replace('{\\OE}', 'Œ').replace('\\OE{}', 'Œ')
        s = re.sub(r'\\enumerate\[[^\]]*\]', '', s)
        # options d'enumitem
        s = re.sub(r'\\begin\{(itemize|enumerate|description)\}\[[^\]]*\]', r'\\begin{\1}', s)
        # \label -> ancre ; \ref et \pageref
        s = re.sub(r'[~ ]*(page|à la page|en page)[~ ]\\pageref\{[^}]*\}', '', s)
        s = re.sub(r'\\pageref\{[^}]*\}', '', s)
        s = re.sub(r'\\label\{([^}]*)\}', lambda m: 'ZZLABEL%sZZ' % self.st['labid'](m.group(1)), s)
        s = re.sub(r'\\(?:ref|eqref)\{([^}]*)\}', lambda m: 'ZZREF%sZZ' % self.st['labid'](m.group(1)), s)
        return s


def extract_special(s, state):
    """Remplace tikzpicture et les formules à blockarray par des images LaTeX."""
    def tikz_rep(m):
        state['latex_imgs'].append(('tikz', m.group(0)))
        return '\n\n\\includegraphics{ZZLATEXIMG%d}\n\n' % (len(state['latex_imgs']) - 1)
    s = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', tikz_rep, s, flags=re.S)

    def disp_rep(m):
        body = m.group(1)
        if 'blockarray' in body or 'pspicture' in body:
            state['latex_imgs'].append(('math', body))
            return '\n\n\\includegraphics{ZZLATEXIMG%d}\n\n' % (len(state['latex_imgs']) - 1)
        return m.group(0)
    s = re.sub(r'\$\$(.*?)\$\$', disp_rep, s, flags=re.S)
    return s


def run_pandoc(tex):
    p = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html5', '--mathjax', '--wrap=none'],
                       input=PREAMBLE + '\n' + tex, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr[:2000])
    return p.stdout, p.stderr


import apropos

# Retouches du texte du cours pour le site (passages propres à une seule formation)
RETOUCHES = [
    ('chap98_intro_ia.tex', r"Pas de panique: la qualité du \\emph\{backtest\} en lui-même ne compte.*?sur 5~points\. Revenons maintenant aux", 'Venons-en aux'),
]


def front_matter():
    """Pages « Présentation » de chaque cours (apropos.py)."""
    out = []
    for k, d in enumerate(apropos.PAGES):
        body = re.sub(r'\\lien\{([^}]*)\}', lambda m: 'ZZLIENx%sZZ' % m.group(1).replace('.', '-'), d['tex'])
        out.append(dict(kind='chapter', chap='P%d' % (k + 1), num='', title=d['titre'], body=body,
                        course=d['course'], file='apropos.py', apropos=d['fichier']))
    return out


def inserer_complements(pages):
    """Insère les sous-sections de complements_cours.tex à leur place dans les chapitres.

    Chaque bloc commence par \\apres{2.6.3} : ses sous-sections suivent la sous-section 2.6.3
    et prennent les numéros 2.6.4, 2.6.5, etc. ; leurs énoncés sont numérotés avec ceux du cours.
    """
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'complements_cours.tex')
    src = T.strip_comments(open(chemin, encoding='utf-8').read())
    blocs = re.split(r'\\apres\{([^}]*)\}', src)
    for k in range(1, len(blocs), 2):
        cible, texte = blocs[k].strip(), blocs[k + 1]
        idx = next(i for i, p in enumerate(pages) if p.get('num') == cible)
        ref = pages[idx]
        base, n = cible.rsplit('.', 1)
        n = int(n)
        morceaux = re.split(r'\\subsection\{', texte)[1:]
        for m in morceaux:
            titre, j = T.read_group('{' + m, 0)
            n += 1
            idx += 1
            pages.insert(idx, dict(kind='sub', chap=ref['chap'], num='%s.%d' % (base, n), title=titre, short=None,
                                   body=m[j - 1:], course=ref['course'], sec=ref.get('sec'), file='complements_cours.tex',
                                   complement=True))


def _items(s):
    """Contenu des \\item de premier niveau du premier environnement de liste de s."""
    i = s.index('\\begin{enumerate}')
    j = s.index('}', i) + 1
    if s[j:j + 1] == '[':
        j = s.index(']', j) + 1
    prof, items, cur = 1, [], None
    pat = re.compile(r'\\begin\{(enumerate|itemize)\}|\\end\{(enumerate|itemize)\}|\\item\b')
    for m in pat.finditer(s, j):
        if m.group(1):
            prof += 1
        elif m.group(2):
            prof -= 1
            if prof == 0:
                if cur is not None:
                    items.append(s[cur:m.start()])
                return items
        elif prof == 1:
            if cur is not None:
                items.append(s[cur:m.start()])
            cur = m.end()
    raise ValueError('liste non fermée')


QCM_TITRES = ["QCM sur l'histoire, le développement et les enjeux de l'intelligence artificielle",
              "QCM sur l'apprentissage statistique supervisé", "QCM sur l'analyse des données"]
QCM_CONSIGNE = ("Indiquez, sans justifier vos réponses, quelle(s) assertion(s) est (sont) vraie(s) parmi les six "
                "suivantes. Il peut y avoir de une à six bonnes réponses.")


def eclater_qcm(pages):
    """Le QCM de révision des annales de data mining (B.8.8) est découpé en trois exercices,
    placés à la fin des pages de cours correspondantes (voir curriculum.ANNEXE_DEPLACEE)."""
    i = next(k for k, p in enumerate(pages) if p['num'] == 'B.8.8')
    q = pages[i]
    corps = q['body']
    k = corps.index('\\begin{meth}')
    blocs, corriges = _items(corps[:k]), _items(corps[k:])
    assert len(blocs) == 3 and len(corriges) == 3, (len(blocs), len(corriges))
    for n, (bl, co) in enumerate(zip(blocs, corriges), 1):
        enonce = bl[bl.index('\\begin{enumerate}'):bl.rindex('\\end{enumerate}') + len('\\end{enumerate}')]
        body = QCM_CONSIGNE + '\n\n' + enonce + '\n\n\\begin{meth}\n' + co.strip() + '\n\\end{meth}\n'
        pages.insert(i + n, dict(kind='sub', chap='B', num='B.8.8.%d' % n, title=QCM_TITRES[n - 1], short=None,
                                 body=body, course='data-mining', sec='B.8', file=q['file'], qcm=True))
    return pages


def renumeroter(pages):
    """Numérotation propre à chaque cours, distincte de celle du PDF.

    `num` reste l'identifiant de la page (numéro du PDF) : toutes les données annexes
    (programme, figures, questions…) y sont rattachées. `aff` est le numéro affiché,
    `niv` le niveau affiché (chapter, section, sub) et `achap` le chapitre affiché.
    - Économétrie : chapitres 1 à 5 inchangés ; l'annexe A (exercices) disparaît (voir
      curriculum.ANNEXE_REMPLACEE et ANNEXE_DEPLACEE) ; tables statistiques en annexe non numérotée.
    - Data mining : chaque section de l'ancienne annexe B devient un chapitre (B.3.1 -> 3.1).
    - Économétrie appliquée : chapitre 1 « Apprendre à coder en R » (ancien A.5),
      chapitre 2 « trading algorithmique » (ancien B.9).
    """
    import curriculum as CUR
    for p in pages:
        if p['course'] == 'econometrie' and p['kind'] == 'section' and p['chap'] == 'A' and not p['num']:
            p['num'] = 'A.0'          # petit guide de révision, sans numéro dans le PDF
        if p['num'] == 'A.5' or p['num'].startswith('A.5.'):
            p['course'] = 'econometrie-appliquee'
    # le chapitre R passe avant le trading
    r = [p for p in pages if p['num'] == 'A.5' or p['num'].startswith('A.5.')]
    reste = [p for p in pages if p not in r]
    pos = next(i for i, p in enumerate(reste) if p['num'] == 'B.9')
    pages = reste[:pos] + r + reste[pos:]
    # exercices de l'ancienne annexe A placés à la fin d'une page de cours : juste après elle
    for num, hote in CUR.ANNEXE_DEPLACEE.items():
        q = next(p for p in pages if p['num'] == num)
        pages.remove(q)
        i = next(k for k, p in enumerate(pages) if p['num'] == hote)
        q['hote'] = hote
        pages.insert(i + 1, q)

    def decale(n, k):  # A.1.2 -> A.2.2
        t = n.split('.')
        t[1] = str(int(t[1]) + k)
        return '.'.join(t)

    for p in pages:
        n, c = p['num'], p['course']
        p['niv'], p['aff'], p['achap'] = p['kind'], n, p['chap']
        if p.get('apropos'):
            p['niv'], p['aff'], p['achap'] = 'chapter', '', ''
        elif c == 'econometrie':
            if p['chap'] == 'A':
                # annexe supprimée : remplacée par les générateurs ou intégrée aux pages de cours
                p['niv'], p['aff'] = None, ''
                if n in CUR.ANNEXE_REMPLACEE:
                    p['remplace'] = CUR.ANNEXE_REMPLACEE[n]
            elif p['chap'] == 'C':
                # tables statistiques : une annexe sans numéro
                p['achap'], p['aff'] = '', ''
        elif c == 'data-mining':
            if n == 'B.8' or n.startswith('B.8.'):
                # annales supprimées : générateurs dans les pages, QCM découpé en trois exercices
                p['niv'], p['aff'] = None, ''
            elif p['kind'] == 'chapter':
                p['niv'], p['aff'], p['achap'] = None, '', ''
            else:
                p['aff'] = n[2:]
                p['achap'] = p['aff'].split('.')[0]
                p['niv'] = 'chapter' if p['kind'] == 'section' else 'section'
        else:
            base = '1' if n.startswith('A.5') else '2'
            p['aff'] = base + n[3:]
            p['achap'] = base
            p['niv'] = 'chapter' if p['kind'] == 'section' else 'section'
    return pages


def main():
    state = dict(theo=0, envid=0, envs={}, labels={}, latex_imgs=[], cur_env=None, fig=0, tab=0)
    lab_ids = {}

    def labid(name):
        if name not in lab_ids:
            lab_ids[name] = 'l%d' % (len(lab_ids) + 1)
        return lab_ids[name]
    state['labid'] = labid

    pages = front_matter()
    for fname, key in FILES:
        src = T.load_chapter(fname)
        for f_, pat, rep in RETOUCHES:
            if f_ == fname:
                src, n_ = re.subn(pat, rep, src, flags=re.S)
                if not n_:
                    print('RETOUCHE SANS EFFET', fname, pat[:40])
        for f_, ancien, nouveau in RS.R:
            if f_ == fname:
                if ancien not in src:
                    print('RETOUCHE SANS EFFET', fname, ancien[:60])
                src = src.replace(ancien, nouveau)
        tree = T.split_structure(src)
        chap = dict(key=key, title=tree['title'], pages=[])
        appendix = key.isalpha()

        def course_of(sec_idx):
            if key == 'B':
                return 'econometrie-appliquee' if 'trading' in tree['sections'][sec_idx]['title'] else 'data-mining'
            return 'econometrie'

        # page de chapitre
        pages.append(dict(kind='chapter', chap=key, num=key, title=tree['title'], body=tree['body'],
                          course='data-mining' if key == 'B' else 'econometrie', file=fname))
        sec_n = 0
        for si, sec in enumerate(tree['sections']):
            if not sec['star']:
                sec_n += 1
            snum = '%s.%d' % (key, sec_n) if not sec['star'] else ''
            course = course_of(si)
            has_intro = len(re.sub(r'\\(vspace|label)\{[^}]*\}|\s', '', sec['body'])) > 0
            pages.append(dict(kind='section', chap=key, num=snum, title=sec['title'], short=sec['short'],
                              body=sec['body'], course=course, has_subs=bool(sec['subs']),
                              has_intro=has_intro, file=fname))
            sub_n = 0
            for sub in sec['subs']:
                if not sub['star']:
                    sub_n += 1
                pages.append(dict(kind='sub', chap=key, num='%s.%d' % (snum, sub_n) if snum else '',
                                  title=sub['title'], short=sub['short'], body=sub['body'],
                                  course=course, sec=snum, file=fname))

    inserer_complements(pages)
    pages = eclater_qcm(pages)
    pages = renumeroter(pages)
    if LANG == 'en':
        from i18n import traduire as TRAD
        TRAD.traduire_pages(pages)
        with open(os.path.join(WORK, 'traductions_manquantes.txt'), 'w') as fh:
            fh.write('\n'.join('%s %s' % x for x in TRAD.MANQUANTS))
        print('unités non traduites :', len(TRAD.MANQUANTS))

    # ------------------------------------------------------------------
    # Pré-traitement de chaque page, en ordre (compteurs globaux)
    # ------------------------------------------------------------------
    pre = Pre(state)
    for p in pages:
        state['course'] = p['course']
        p['corps'] = p['body']          # LaTeX brut de la page (base de la traduction)
        body = p['body']
        body = extract_special(body, state)
        parts = split_verbatim(body)
        res = []
        for is_verb, seg in parts:
            if is_verb:
                res.append(seg)
            else:
                seg = pre.text(seg)
                seg = pre.env_markers(seg)
                res.append(seg)
        p['tex'] = ''.join(res)
        # titres
        t = pre.text(p['title'])
        p['title_tex'] = re.sub(r'ZZLABEL\w+ZZ', '', t)
        m = re.search(r'\\label\{([^}]*)\}', p['body'][:200])
        lbls = re.findall(r'ZZLABEL(\w+)ZZ', t)
        p['title_labels'] = lbls

    # ------------------------------------------------------------------
    # Pandoc
    # ------------------------------------------------------------------
    errs = 0
    for k, p in enumerate(pages):
        try:
            out, err = run_pandoc(p['tex'])
        except RuntimeError as e:
            print('PANDOC ERROR', p['num'], p['title'][:50], str(e)[:300])
            out, errs = '<p>[conversion impossible]</p>', errs + 1
        p['html'] = out
        tout, _ = run_pandoc(p['title_tex'])
        tout = re.sub(r'^<p>|</p>\s*$', '', tout.strip())
        p['title_html'] = tout
    for p in pages:
        p.pop('body', None)
    json.dump(dict(pages=pages, envs=state['envs'], latex_imgs=state['latex_imgs'], labels=lab_ids),
              open(os.path.join(WORK, 'pages.json'), 'w'), ensure_ascii=False)
    print('pages', len(pages), 'theo', state['theo'], 'latex imgs', len(state['latex_imgs']), 'errors', errs)


if __name__ == '__main__':
    main()
