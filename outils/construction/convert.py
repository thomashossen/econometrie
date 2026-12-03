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

from config import WORK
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
         'code': 'Application en langage R', 'code2': 'Comment obtenir cette sortie sous R ?'}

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
                    num = str(self.st['theo'])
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
                        ('enlargethispage', 1)]:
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
        s = re.sub(r'(page|à la page|en page)[~ ]\\pageref\{[^}]*\}', '', s)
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
    et prennent les numéros 2.6.4, 2.6.5, etc. Leurs énoncés ne sont pas numérotés, pour que
    la numérotation des théorèmes reste celle du PDF.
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

    # ------------------------------------------------------------------
    # Pré-traitement de chaque page, en ordre (compteurs globaux)
    # ------------------------------------------------------------------
    pre = Pre(state)
    for p in pages:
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
