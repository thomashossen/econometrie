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
import ia_source as IA

from config import WORK, LANG, SRC
os.makedirs(WORK, exist_ok=True)

FILES = [
    ('chap01_prise_de_vue.tex', '1'),
    ('chap02_modele_lineaire_simple.tex', '2'),
    ('chap03_modele_lineaire_multiple.tex', '3'),
    ('chap04_tests_statistiques.tex', '4'),
    ('chap05_master.tex', '5'),
    ('site:ts', '6'),
    ('site:cp', '7'),
    ('chap97_exercices.tex', 'A'),
    ('chap98_intro_ia.tex', 'B'),
    ('ia:IAF', 'IAF'),
    ('ia:IA2', 'IA2'),
    ('ia:IA3', 'IA3'),
    ('ia:IAR', 'IAR'),
    ('ia:IA4', 'IA4'),
    ('ia:IA5', 'IA5'),
    ('chap99_annexes.tex', 'C'),
]

THEO = {'theo': 'Théorème', 'prop': 'Proposition', 'coro': 'Corollaire',
        'lemme': 'Lemme', 'defi': 'Définition', 'axiome': 'Axiome'}
BOXES = {'proof': 'Démonstration', 'meth': 'Corrigé', 'appli': 'Exemple d’application',
         'retenir': 'Ce qu’il faut retenir du chapitre', 'pouce': 'Coup de pouce',
         'code': 'Application informatique', 'code2': 'Comment obtenir cette sortie ?'}
# encadrés du cours d'intelligence artificielle (ia_source.py)
BOXES.update({'focus': 'Focus sur', 'focusplus': 'Focus sur', 'vigilance': 'Point de vigilance', 'debat': 'Débat',
              'synthese': 'Ce qu’il faut retenir', 'codeia': 'Code'})
if LANG == 'en':
    THEO = {'theo': 'Theorem', 'prop': 'Proposition', 'coro': 'Corollary',
            'lemme': 'Lemma', 'defi': 'Definition', 'axiome': 'Axiom'}
    BOXES = {'proof': 'Proof', 'meth': 'Solution', 'appli': 'Worked example',
             'retenir': 'Chapter summary', 'pouce': 'Hint',
             'code': 'Computer application', 'code2': 'How to obtain this output'}
    BOXES.update({'focus': 'Focus on', 'focusplus': 'Focus on', 'vigilance': 'Watch out', 'debat': 'Debate',
                  'synthese': 'Key takeaways', 'codeia': 'Code'})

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
        # citations du cours d'intelligence artificielle : \\cite{Cle} -> « Auteur (année) », \\citep -> « (Auteur, année) »
        s = IA.citations(s, LANG)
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


def _table_fisher(niveau):
    """Tables de Fisher : les deux moitiés du PDF (colonnes 1 à 7, puis 8 à 30) réunies en une seule table."""
    lignes = {}
    entete = []
    ordre = []
    for moitie in ('1', '2'):
        src = open(os.path.join(SRC, '02_r', 'fisher%s%s.tex' % (niveau, moitie)), encoding='utf-8').read()
        corps = src[src.index('\\begin{tabular}'):src.index('\\end{tabular}')]
        rangs = [r.strip() for r in re.split(r'\\\\', corps.split('\\hline', 1)[1])]
        rangs = [re.sub(r'\\hline', '', r).strip() for r in rangs]
        rangs = [r for r in rangs if r]
        entete += [c.strip() for c in rangs[0].split('&')[1:]]
        for r in rangs[1:]:
            cel = [c.strip() for c in r.split('&')]
            if cel[0] not in lignes:
                lignes[cel[0]] = []
                ordre.append(cel[0])
            lignes[cel[0]] += cel[1:]
    n = len(entete)
    out = ['\\begin{tabular}{r' + 'r' * n + '}', '\\hline', ' & ' + ' & '.join(entete) + ' \\\\', '\\hline']
    out += ['%s & %s \\\\' % (k, ' & '.join(lignes[k])) for k in ordre]
    out += ['\\hline', '\\end{tabular}']
    return '\n'.join(out)


# Tables de Fisher : une seule table par niveau de risque ; intertitres sans lettre
# (les \\input sont déjà inclus : on reconnaît les tables à leur contenu)
# Économétrie 5.1.3 : la remarque signalée par un astérisque dans l'application à l'assurance devient une note de bas de page
def _note_assurance(m):
    note = re.sub(r'\\vspace\{-?\d+pt\}', '', m.group(3))
    note = re.sub(r'\s*\$\$(.*?)\$\$\s*', lambda x: ' $' + x.group(1).replace('[X=k]', '[N=k]') + '$. ', note, flags=re.S)
    note = re.sub(r'\s+', ' ', note).strip()
    return m.group(1) + '\\footnote{' + note + '})' + m.group(2).rstrip() + '\n\\end{appli}'


RETOUCHES.append(('chap05_master.tex', r'(\$Y\$ continue)\*\)(.*?)\\rule\{2in\}\{0\.5pt\}\s*\\setstretch\{1\.0\}\s*\\footnotesize\{\* (.*?)\}\s*\\end\{appli\}', _note_assurance))
# 5.1.3 : l'application à l'assurance forme une partie à elle seule (« Une application à l'assurance ») : sans étiquette « Exemple d'application »
RETOUCHES.append(('chap05_master.tex', r'\\begin\{appli\}\s*(Les résultats liés aux espérances conditionnelles.*?)\\end\{appli\}', r'\1'))
# 5.3.1 : de même pour « Une application au modèle logit »
RETOUCHES.append(('chap05_master.tex', r"\\begin\{appli\}\s*(Dans l'exercice \\ref\{chap24\}.*?)\\end\{appli\}", r'\1'))
# Économétrie 3.6.2 : deux retours à la ligne manquants dans les calculs de MP et de PM
RETOUCHES.append(('chap03_modele_lineaire_multiple.tex', r'(\\textbf\{X\}\^T)\n(&=)', r'\1\\\\\n\2'))
# Économétrie appliquée 1.3 : l'encadré « Ce qu'il faut retenir du chapitre » est repris dans la page de conclusion 1.4 (plus/fiche_ea1.tex)
RETOUCHES.append(('chap97_exercices.tex', r'\\bigskip\s*\\begin\{retenir\}\s*Pour réaliser une \\og bonne\\fg\{\} étude économétrique.*?\\end\{retenir\}', ''))
# corrigé du coefficient de détermination ajusté (audit de décembre 2026) : un exemple chiffré
_R2AJ = (r" Par exemple, avec $n=20$ observations et $k=5$ régresseurs, le seuil vaut $k/(n-1)=5/19\approx 0{,}26$ : "
         r"un modèle dont le $R^2$ vaut $0{,}2$ a un coefficient de détermination ajusté égal à "
         r"$1-0{,}8\times 19/14\approx -0{,}09$. Un coefficient de détermination ajusté négatif signale un modèle qui "
         r"n'explique pas davantage que des régresseurs sans lien avec la variable expliquée.")
RETOUCHES.append(('chap97_exercices.tex', r'(Ainsi, lorsque le coefficient de détermination \$R\^2\$ est compris entre 0 et \$\\dfrac\{k\}\{n-1\}<1\$, le coefficient de détermination ajusté est négatif\.)', lambda m: m.group(1) + _R2AJ))
RETOUCHES.append(('chap99_annexes.tex', r'\\newpage\s*\\paragraph\{[abc]\) Niveau de risque [^\n]*?\(suite\)\.\}.*?\\end\{table\}', ''))


def _fusion_fisher(m):
    if '& 1 & 2 & 3 & 4 & 5 & 6 & 7' not in m.group(3):
        return m.group(0)
    return m.group(1) + _table_fisher('%d' % (100 - int(m.group(2))))


RETOUCHES.append(('chap99_annexes.tex', r'(\\paragraph\{[abc]\) Niveau de risque \$\{\\bm\{\\alpha\}\}\$ = (\d+)~\\%\.\}.*?)(\\begin\{table\}.*?\\end\{table\})', _fusion_fisher))
RETOUCHES.append(('chap99_annexes.tex', r'\\paragraph\{[abc]\) Niveau de risque \$\{\\bm\{\\alpha\}\}\$ = (\d+)~\\%\.\}',
                  lambda m: '\\paragraph{Niveau de risque $\\alpha=%s$~\\%%.}' % m.group(1)))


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
        zero = cible.endswith('.0')
        if zero:
            # \\apres{3.9.0} : premières sous-sections de la section 3.9
            cible = cible[:-2]
        idx = next(i for i, p in enumerate(pages) if p.get('num') == cible)
        ref = pages[idx]
        sec = cible if zero else ref.get('sec')
        if zero:
            ref['has_subs'] = True
        suiv = pages[idx + 1] if idx + 1 < len(pages) else {}
        # au milieu d'une section : identifiants 1.3.1a, 1.3.1b… (ou 1.4.0a… en tête de section) ;
        # les numéros affichés sont recalculés par renumeroter
        milieu = suiv.get('kind') == 'sub' and suiv.get('sec') == sec
        if zero:
            base, n = cible, 0
        else:
            base, n = cible.rsplit('.', 1)
            n = int(n)
        morceaux = re.split(r'\\subsection\{', texte)[1:]
        for r, m in enumerate(morceaux):
            titre, j = T.read_group('{' + m, 0)
            if milieu:
                num = (cible + '.0' if zero else cible) + 'abcdefgh'[r]
            else:
                n += 1
                num = '%s.%d' % (base, n)
            idx += 1
            pages.insert(idx, dict(kind='sub', chap=ref['chap'], num=num, title=titre, short=None,
                                   body=m[j - 1:], course=ref['course'], sec=sec, file='complements_cours.tex',
                                   complement=True))


def inserer_pages_site(pages):
    """Insère les pages rédigées pour le site (pages_site.AJOUTS) à leur place dans les cours."""
    import pages_site as PS
    ici = os.path.dirname(os.path.abspath(__file__))
    for apres, num, fichier, niveau in PS.AJOUTS:
        idx = next(i for i, p in enumerate(pages) if p.get('num') == apres)
        ref = pages[idx]
        src = T.strip_comments(open(os.path.join(ici, fichier), encoding='utf-8').read())
        m = re.match(r'\s*\\(sub)?section\{', src)
        assert m, 'titre introuvable dans %s' % fichier
        titre, j = T.read_group(src, m.end() - 1)
        nouvelle = dict(kind=niveau, chap=ref['chap'], num=num, title=titre, short=None, body=src[j:], course=ref['course'],
                        sec=(ref.get('sec') or ref['num']) if niveau == 'sub' else num, file=fichier)
        if niveau == 'section':
            nouvelle.update(has_subs=True, has_intro=True)
        pages.insert(idx + 1, nouvelle)
    for num, origine in PS.SCISSIONS:
        # les pages du chapitre d'origine placées après le nouveau chapitre lui sont rattachées
        idx = next(i for i, p in enumerate(pages) if p.get('num') == num)
        for p in pages[idx + 1:]:
            if p['kind'] != 'sub':
                break
            if p.get('sec') == origine:
                p['sec'] = num
    for prefixe, num, fichier in PS.CHAPITRES:
        idx = max(i for i, p in enumerate(pages) if p.get('num') == prefixe or (p.get('num') or '').startswith(prefixe + '.'))
        ref = pages[idx]
        src = T.strip_comments(open(os.path.join(ici, fichier), encoding='utf-8').read())
        sec = T.split_structure('\\chapter{X}\n' + src)['sections'][0]
        nouvelles = [dict(kind='section', chap=num.split('.')[0], num=num, title=sec['title'], short=sec['short'],
                          body=sec['body'], course=ref['course'], has_subs=bool(sec['subs']), has_intro=True, file=fichier)]
        for k, sub in enumerate(sec['subs'], 1):
            nouvelles.append(dict(kind='sub', chap=num.split('.')[0], num='%s.%d' % (num, k), title=sub['title'],
                                  short=sub['short'], body=sub['body'], course=ref['course'], sec=num, file=fichier))
        pages[idx + 1:idx + 1] = nouvelles
    for garde, absorbee, titre in PS.FUSIONS:
        qa = next(p for p in pages if p.get('num') == garde)
        qb = next(p for p in pages if p.get('num') == absorbee)
        qa['body'] = qa['body'].rstrip() + '\n\n' + qb['body'].lstrip()
        qa['title'], qa['short'] = titre, None
        pages.remove(qb)
    for num, fichier in PS.FINS:
        q = next(p for p in pages if p.get('num') == num)
        q['body'] = q['body'].rstrip() + '\n\n' + T.strip_comments(open(os.path.join(ici, fichier), encoding='utf-8').read())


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


EXO_TRADING_TITRE = "Superposer la stratégie et le cours de l'Ethereum"
EXO_TRADING_ENONCE = r"""Ce petit exercice de codage prolonge le code de la stratégie des trois soldats construit dans les parties précédentes (140~lignes). On souhaite superposer, sur un même graphique, la courbe de l'évolution de la stratégie et celle du cours de clôture de l'Ethereum. On donne ci-dessous l'architecture du code: seules quelques informations manquent (sept en \texttt{R}, cinq en \texttt{Python}), indiquées par des points de suspension.

\begin{code}
\begin{lstlisting}[firstnumber = 141]
@@TROUS@@
\end{lstlisting}
\end{code}

Le graphique attendu, enregistré sous le nom \og\texttt{plot.pdf}\fg, est le suivant:

\begin{center}
\includegraphics[width=10cm]{02_r/plot}
\end{center}

\begin{enumerate}[leftmargin=*]
\item Compléter les informations manquantes pour que le code renvoie le graphique attendu.
\item Que remarquez-vous dans le choix des échelles du graphique? Dans quelle mesure la \og double échelle\fg{} de l'axe des ordonnées permet-elle de bien retranscrire la performance de la stratégie relativement à celle du sous-jacent?
\item Analyser la performance de la stratégie en une page environ, en prenant appui sur les critères d'évaluation d'un bon \emph{backtest} présentés dans cette page.
\end{enumerate}

\begin{meth}
\textsc{Question 1.} À la ligne 148, l'argument \texttt{main} donne le titre du graphique, qui se lit sur le graphique attendu (la syntaxe \texttt{"ligne 1 \textbackslash n ligne 2"} force le retour à la ligne). La syntaxe type du graphe d'une courbe est \texttt{plot(x, y)}, où \texttt{y} est la variable représentée en ordonnée (le prix de clôture, puis la performance de la stratégie) et \texttt{x} la variable en abscisse, la date: c'est la colonne \texttt{week} de la base \texttt{db\_week}, d'où \texttt{db\_week\$week} aux lignes 148 et 154. À la ligne 151, les bornes de l'axe des abscisses sont la date la plus ancienne et la date la plus récente de cette même colonne. Enfin, le vecteur \texttt{lnames} de la ligne 157 (pour \emph{legend names}) contient les deux libellés de la légende, affichée en haut à gauche par la ligne 158. Le code complété est donc le suivant:

\begin{code}
\begin{lstlisting}[firstnumber = 141]
@@COMPLET@@
\end{lstlisting}
\end{code}

\textsc{Question 2.} Les deux courbes n'ont pas la même échelle: le cours de l'Ethereum se lit sur l'axe de gauche (en bleu, de 0 à environ 4500~USDT), la performance cumulée de la stratégie sur l'axe de droite (en rouge, de 0 à environ 900~\%). Chaque échelle est choisie pour que sa courbe occupe toute la hauteur du graphique: la double échelle permet donc de comparer le \emph{calendrier} des deux évolutions (à quels moments la stratégie gagne quand le cours monte, comment elle réagit quand il chute), mais pas leur \emph{ampleur}. La hauteur relative des deux courbes ne dépend que du choix des échelles et ne dit rien de la performance de l'une par rapport à l'autre. Pour comparer les performances, il faut les exprimer dans la même unité: le cours passe d'environ 300 à environ 3000~USDT, soit une hausse de l'ordre de 900~\%{} pour une simple détention de l'Ethereum (\emph{buy-and-hold}), quand la stratégie finit autour de 450~\%. Le graphique, s'il est lu trop vite, flatte donc la stratégie.

\textsc{Question 3.} Éléments de réponse. La performance finale est inférieure à celle d'une détention simple de l'Ethereum. Les longs paliers horizontaux de la courbe rouge montrent que la stratégie est rarement en position: l'essentiel des gains se concentre sur quelques semaines (début 2018, fin 2021). En contrepartie, elle a préservé l'essentiel de ses gains pendant la chute du cours de 2018, ce que n'aurait pas fait une détention simple. Son \emph{drawdown} est en revanche très élevé (de plus de 400~points de pourcentage entre 2020 et le printemps 2021), bien au-delà du seuil de 20 à 30~\%{} toléré pour un \emph{trader} professionnel. La période de test (244~semaines) est enfin courte pour un \emph{timeframe} hebdomadaire: la stratégie sert d'exemple pour apprendre à construire et analyser un \emph{backtest}, pas de stratégie à mettre en œuvre.
\end{meth}
"""

EXO_TRADING_R_COMPLET = r"""perf <- as.data.frame(db_week_ts$cumul)
rownames(perf) <- seq(length = nrow(perf))
db_week$perf   <- perf$cumul
db_week$week   <- as.character(db_week$week)
db_week$week   <- as.Date(db_week$week)

pdf("plot.pdf")
plot(main = "Étude de la stratégie des trois soldats : \n l'exemple d'Ethereum (ETH)", db_week$week, db_week$Close, type = "l", 
     col = "blue", las = 1, xaxt = "n", xlab = "", yaxt = "n", ylab = "") 
axis(side = 2, col = "blue", col.axis = "blue", las = 1) 
axis.Date(side = 1, at = seq(min(db_week$week), max(db_week$week), by = "3 mon"), 
          format = "%b. %Y", las = 2) 
par(new = TRUE) 
plot(main = "", db_week$week, db_week$perf, type = "l", 
     col = "red",  axes = FALSE, xlab = "", ylab = "") 
axis(side = 4, col = "red", col.axis = "red", las = 1)
lnames <- c("Prix de clôture de l'Ethereum (en USDT)", "Performance cumulée de la stratégie (en %)")
legend("topleft", legend = lnames, col = c("blue", "red"), 
       lty = "solid",  cex = 0.85)
dev.off() """


def exercice_trading(pages):
    """Page 2.3 d'économétrie appliquée : le petit exercice de codage (coup de pouce, code à trous et
    graphique attendu) devient un exercice de fin de page, avec son corrigé ; la liste de questions
    « Avez-vous bien retenu l'essentiel ? » est remplacée par des questions de compréhension."""
    i = next(k for k, p in enumerate(pages) if p['num'] == 'B.9.3')
    q = pages[i]
    b = q['body']
    a = b.index('\\begin{pouce}\nPour vous guider dans la réalisation du petit exercice de codage')
    c0 = b.index('\\begin{code}\nCommençons tout d', a)
    z = b.index('\\end{code}', c0) + len('\\end{code}')
    bloc = b[c0:z]
    l0 = bloc.index('\\begin{lstlisting}[firstnumber = 141]\n') + len('\\begin{lstlisting}[firstnumber = 141]\n')
    code_trous = bloc[l0:bloc.index('\\end{lstlisting}', l0)].rstrip('\n')
    b = b[:a] + b[z:]
    r0 = b.index("\\textbf{Avez-vous bien retenu l'essentiel du cours d'introduction au \\emph{trading} algorithmique?}")
    r1 = b.index('\\end{itemize}', r0) + len('\\end{itemize}')
    b = b[:r0] + b[r1:]
    q['body'] = b
    corps = EXO_TRADING_ENONCE.replace('@@TROUS@@', code_trous).replace('@@COMPLET@@', EXO_TRADING_R_COMPLET)
    pages.insert(i + 1, dict(kind='sub', chap='B', num='B.9.3.1', title=EXO_TRADING_TITRE, short=None, body=corps,
                             course=q['course'], sec=q.get('sec', 'B.9'), file=q['file'], hote='B.9.3',
                             niv=None, aff='', achap=''))
    return pages


# numéros affichés des chapitres du cours d'intelligence artificielle (le chapitre 1 est l'ancien B.1)
CHAPITRES_IA = {'F': '2', '2': '3', '3': '4', 'R': '5', '4': '6', '5': '7'}


def renumeroter(pages):
    """Numérotation propre à chaque cours, distincte de celle du PDF.

    `num` reste l'identifiant de la page (numéro du PDF) : toutes les données annexes
    (programme, figures, questions…) y sont rattachées. `aff` est le numéro affiché,
    `niv` le niveau affiché (chapter, section, sub) et `achap` le chapitre affiché.
    - Économétrie : chapitres 1 à 5 inchangés ; l'annexe A (exercices) disparaît (voir
      curriculum.ANNEXE_REMPLACEE et ANNEXE_DEPLACEE) ; tables statistiques en annexe non numérotée.
    - Data mining : chaque section de l'ancienne annexe B devient un chapitre (B.3.1 -> 3.1).
    - Économétrie appliquée : chapitre 1 « Apprendre à coder en R » (ancien A.5),
      chapitre 2 « trading algorithmique » (ancien B.9), chapitre 3 « données de panel » (EA.3, rédigé pour le site).
    """
    import curriculum as CUR
    for p in pages:
        # le chapitre 1 de data mining (B.1) devient le chapitre 1 du cours d'intelligence artificielle
        if p['num'] == 'B.1' or p['num'].startswith('B.1.'):
            p['course'] = 'intelligence-artificielle'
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
        elif c == 'intelligence-artificielle':
            if n.startswith('B.'):
                # ancien chapitre 1 de data mining : chapitre 1 (B.1), pages 1.1 à 1.3
                p['aff'] = n[2:]
                p['achap'] = '1'
                p['niv'] = 'chapter' if p['kind'] == 'section' else 'section'
            else:
                # chapitres 2 à 7 : les fondements (IAF), IA2, IA3, l'IA responsable (IAR), IA4, IA5 (IA2.1.1 -> 3.1.1)
                m = re.match(r'IA([A-Z0-9])(.*)$', n)
                p['achap'] = CHAPITRES_IA[m.group(1)]
                p['aff'] = p['achap'] + m.group(2)
        elif c == 'data-mining':
            if n == 'B.8' or n.startswith('B.8.'):
                # annales supprimées : générateurs dans les pages, QCM découpé en trois exercices
                p['niv'], p['aff'] = None, ''
            elif p['kind'] == 'chapter':
                p['niv'], p['aff'], p['achap'] = None, '', ''
            else:
                # chapitres numérotés dans l'ordre (voir plus bas) : B.2 -> 1, B.2m -> 2, B.3 -> 3…
                p['niv'] = 'chapter' if p['kind'] == 'section' else 'section'
        else:
            if n.startswith('EA.'):
                # chapitres rédigés pour le site (pages_site.CHAPITRES) : EA.3 -> 3, EA.3.1 -> 3.1
                base = n.split('.')[1]
                p['aff'] = base + n[3 + len(base):]
            else:
                base = '1' if n.startswith('A.5') else '2'
                p['aff'] = base + n[3:]
            p['achap'] = base
            p['niv'] = 'chapter' if p['kind'] == 'section' else 'section'
    # économétrie : sous-sections numérotées dans l'ordre (compléments insérés au milieu d'une section)
    compte = {}
    for p in pages:
        if p['course'] == 'econometrie' and p['niv'] == 'sub' and p.get('sec') and p['aff']:
            compte[p['sec']] = compte.get(p['sec'], 0) + 1
            p['aff'] = '%s.%d' % (p['sec'], compte[p['sec']])
    # data mining : chapitres numérotés dans l'ordre (le chapitre 1 passé au cours d'intelligence artificielle, l'ancien
    # chapitre 2 coupé en deux, voir pages_site.SCISSIONS), pages rattachées au chapitre de leur section
    chapitres, k = {}, 0
    for p in pages:
        if p['course'] == 'data-mining' and p['niv'] == 'chapter' and p['kind'] == 'section':
            k += 1
            chapitres[p['num']] = p['aff'] = p['achap'] = str(k)
    for p in pages:
        if p['course'] == 'data-mining' and p['niv'] == 'section' and p.get('sec') in chapitres:
            p['achap'] = chapitres[p['sec']]
            p['aff'] = p['achap']
    # data mining : pages numérotées dans l'ordre (pages rédigées pour le site insérées au milieu d'un chapitre)
    compte = {}
    for p in pages:
        if p['course'] == 'data-mining' and p['niv'] == 'section' and p.get('sec') and p['aff']:
            compte[p['sec']] = compte.get(p['sec'], 0) + 1
            p['aff'] = '%s.%d' % (p['achap'], compte[p['sec']])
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
        if fname.startswith('ia:'):
            src = IA.chapitre(fname[3:])
        elif fname == 'site:ts':
            # chapitre 6 (séries temporelles), rédigé pour le site : ts/ts1.tex à ts/ts4.tex
            src = T.strip_comments(''.join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ts', 'ts%d.tex' % k), encoding='utf-8').read() + '\n'
                                           for k in range(1, 5)))
        elif fname == 'site:cp':
            # chapitre 7 (compléments), rédigé pour le site : cp/cp7.tex
            src = T.strip_comments(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cp', 'cp7.tex'), encoding='utf-8').read())
        else:
            src = T.load_chapter(fname)
        # liens personnels (stockage en ligne) du LaTeX : neutralisés avant les retouches, qui les remplacent
        src = re.sub(r'\\url\{https://1drv\.ms/[^}]*\}', r'\\url{LIEN-PERSONNEL}', src)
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
        # notations communes à tous les cours (après les retouches, qui citent le LaTeX d'origine)
        for f_, pat, rep in RS.NOTATIONS:
            if f_ in (fname, '*'):
                src = re.sub(pat, rep, src)
        if fname == 'chap98_intro_ia.tex':
            src = IA._B1.traiter(src)
        # chemins de travail personnels dans les codes : remplacés par un dossier neutre
        src = re.sub(r'~/[^/\s"]+/Documents/[^"\n]*', '~/Documents/donnees', src)
        tree = T.split_structure(src)
        # conclusions des chapitres 2 à 4 : fiches de révision rédigées pour le site (fiches/ficheK.tex)
        if key in ('2', '3', '4'):
            fiche = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fiches', 'fiche%s.tex' % key)
            secs = [s_ for s_ in tree['sections'] if s_['title'].startswith('Conclusion')]
            assert len(secs) == 1 and not secs[0]['subs'], 'conclusion du chapitre %s introuvable' % key
            secs[0]['body'] = '\n\n' + T.strip_comments(open(fiche, encoding='utf-8').read()) + '\n'
        # data mining : page « Quelques mots sur les k-means » rédigée pour le site (dm/kmeans.tex), après la CAH
        if key == 'B':
            secs = [s_ for s_ in tree['sections'] if s_['title'].startswith(('Introduction à la classification non-supervisée', 'Introduction à la classification non supervisée'))]
            assert len(secs) == 1, 'chapitre de la CAH introuvable'
            km = T.strip_comments(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dm', 'kmeans.tex'), encoding='utf-8').read())
            secs[0]['subs'].append(T.split_structure('\\chapter{X}\n\\section{X}\n' + km)['sections'][0]['subs'][0])
        chap = dict(key=key, title=tree['title'], pages=[])
        appendix = key.isalpha()

        def course_of(sec_idx):
            if key.startswith('IA'):
                return 'intelligence-artificielle'
            if key == 'B':
                return 'econometrie-appliquee' if 'trading' in tree['sections'][sec_idx]['title'] else 'data-mining'
            return 'econometrie'

        # page de chapitre
        pages.append(dict(kind='chapter', chap=key, num=key, title=tree['title'], body=tree['body'],
                          course='data-mining' if key == 'B' else 'intelligence-artificielle' if key.startswith('IA') else 'econometrie', file=fname))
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
    inserer_pages_site(pages)
    pages = eclater_qcm(pages)
    pages = renumeroter(pages)
    pages = exercice_trading(pages)
    # appels bibliographiques des autres cours : liens « Auteur (année) » (biblio_cours)
    for p in pages:
        if p.get('course') != 'intelligence-artificielle' and p.get('body'):
            p['body'] = IA._BC.traiter(p['body'])
    # cours d'intelligence artificielle : parties numérotées et paragraphes plus courts (ia_parties.py)
    import ia_parties as IAP
    for p in pages:
        if p.get('course') == 'intelligence-artificielle' and p.get('body') and p.get('num'):
            p['body'] = IAP.restructurer(p['num'], p['body'])
    # cours de data mining : parties numérotées dans chaque page (dm_parties.py)
    import dm_parties as DMP
    for p in pages:
        if p.get('course') == 'data-mining' and p.get('body') and p.get('num') in set(DMP.TITRES) | set(DMP.RENOMMER):
            p['body'] = DMP.restructurer(p['num'], p['body'])
    # cours d'économétrie : parties numérotées dans les pages longues (eco_parties.py)
    import eco_parties as ECP
    for p in pages:
        if p.get('course') == 'econometrie' and p.get('body') and p.get('num') in ECP.TITRES:
            p['body'] = ECP.restructurer(p['num'], p['body'])
    # pages trop longues découpées en plusieurs pages (eclatements.py)
    import eclatements as ECL
    pages, _ecl = ECL.eclater(pages)
    # économétrie : le chapitre 3 du LaTeX devient les chapitres 3 et 4 (scission_ch3.py)
    import scission_ch3 as SC3
    pages = SC3.appliquer(pages)
    with open(os.path.join(WORK, 'eclatements.json'), 'w', encoding='utf-8') as fh:
        json.dump(_ecl, fh, ensure_ascii=False, indent=1)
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
