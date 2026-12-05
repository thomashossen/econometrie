"""Découpage du LaTeX d'une page en unités de traduction.

Une page (corps LaTeX brut, avant le pré-traitement de convert.py) est découpée en unités :
- 'texte' : un paragraphe (séparé par une ligne vide) ; les formules en ligne et les commandes
  sans texte à traduire (\\label, \\ref, \\begin{...}, \\includegraphics...) y sont masquées par
  des jetons ⟨1⟩, ⟨2⟩... ; c'est ce texte masqué qu'on traduit ;
- 'math' : une formule centrée (ses \\text{...} sont traduits par le dictionnaire MATHS) ;
- 'code' : un bloc lstlisting ou verbatim (ses commentaires sont traduits par le dictionnaire CODE) ;
- 'dessin' : une figure tikzpicture (ses étiquettes sont traduites par le dictionnaire DESSINS).
La clé d'une unité de texte est l'empreinte (sha1, 10 caractères) de son texte brut.
"""
import hashlib
import re

PROTEGE = re.compile(
    r'\\begin\{(lstlisting|verbatim|tikzpicture|equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?|displaymath)\}.*?\\end\{\1\}'
    r'|\$\$.*?\$\$|(?<!\\)\\\[.*?\\\]', re.S)
GENRE = {'lstlisting': 'code', 'verbatim': 'code', 'tikzpicture': 'dessin'}

LISTES = 'itemize|enumerate|description|figure|table|center|minipage|wrapfigure|flushleft|flushright|multicols|tabular\\*?|tabularx|array|longtable'
MASQUES = re.compile(
    r'ZZ[\w-]+?ZZ'                                  # repères internes (liens vers une page)
    r'|(?<!\\)\$(?:[^$\\]|\\.)+?(?<!\\)\$'         # formule en ligne (hors « \$ » échappé)
    r'|\\\(.*?\\\)'                                # formule en ligne \( \)
    r'|\\(?:label|ref|eqref|pageref|lien|vspace\*?|hspace\*?|url|nocite)\{[^{}]*\}'
    r'|\\cite(?:\[[^\]]*\])?\{[^{}]*\}'
    r'|\\includegraphics(?:\[[^\]]*\])?\{[^{}]*\}'
    r'|\\href\{[^{}]*\}'                           # adresse d'un lien (le texte du lien reste à traduire)
    r'|\\begin\{(?:' + LISTES + r')\}(?:\[[^\]]*\])?(?:\{[^{}]*\})?(?:\{[^{}]*\})?'
    r'|\\begin\{[A-Za-z*]+\}'                      # autres environnements (titre optionnel laissé visible)
    r'|\\end\{[A-Za-z*]+\}'
    r'|\\(?:strut|noindent|newpage|clearpage|centering|hline|toprule|midrule|bottomrule|smallskip|medskip|bigskip|vfill|hfill|linebreak|pagebreak)(?![A-Za-z])'
    r'|\\(?:cline|cmidrule)\{[^{}]*\}'
    r'|\\multicolumn\{[^{}]*\}\{[^{}]*\}'
    r'|\\multirow\{[^{}]*\}\{[^{}]*\}'
    r'|\\setlength\{[^{}]*\}\{[^{}]*\}'
    r'|\\(?:small|footnotesize|scriptsize|tiny|large|Large|normalsize)(?![A-Za-z])',
    re.S)


def cle(texte):
    return hashlib.sha1(texte.encode('utf-8')).hexdigest()[:10]


def variantes(texte):
    """Clefs du même paragraphe aux blancs de début et de fin près (pages découpées : un paragraphe
    peut perdre ou gagner un retour à la ligne à la frontière d'une page)."""
    out = []
    coeur = texte.strip()
    for v in (texte, coeur, texte.lstrip(), texte.rstrip(), '\n' + coeur, coeur + '\n', '\n' + coeur + '\n',
              '\n\n' + coeur, coeur + '\n\n', '\n\n' + coeur + '\n\n', '\n' + coeur + '\n\n', '\n\n' + coeur + '\n',
              ' ' + coeur, coeur + ' ', '\n' + texte.lstrip(), texte.rstrip() + '\n'):
        k = cle(v)
        if k not in out:
            out.append(k)
    return out


# « $a$$b$ » : deux formules en ligne accolées (tables de régression), à ne pas prendre pour « $$ ».
ACCOLEES = re.compile(r'(?<![\$\\])\$[^$\n]{1,40}(\$\$)(?=[^$\n]{1,80}\$)')


def unites(corps):
    """Liste de (genre, texte) qui, mise bout à bout, redonne exactement le corps."""
    out = []
    pos = 0
    vue = corps
    for m in ACCOLEES.finditer(corps):
        vue = vue[:m.start(1)] + '\x02\x02' + vue[m.end(1):]
    for m in PROTEGE.finditer(vue):
        if m.start() > pos:
            out += _paragraphes(corps[pos:m.start()])
        env = m.group(1)
        out.append((GENRE.get(env, 'math'), corps[m.start():m.end()]))
        pos = m.end()
    if pos < len(corps):
        out += _paragraphes(corps[pos:])
    return out


def _paragraphes(s):
    out = []
    for morceau in re.split(r'(\n[ \t]*\n\s*)', s):
        if not morceau:
            continue
        if not morceau.strip():
            out.append(('blanc', morceau))
        else:
            out.append(('texte', morceau))
    return out


def masquer_brut(texte):
    jetons = []

    def rep(m):
        jetons.append(m.group(0))
        return '⟨%d⟩' % len(jetons)
    return MASQUES.sub(rep, texte), jetons


def masquer(texte):
    """Texte masqué et liste des jetons. Un texte sans rien à traduire donne masque=None."""
    m, jetons = masquer_brut(texte)
    reste = re.sub(r'⟨\d+⟩|\\[A-Za-z]+\*?', ' ', m)
    mots = [w for w in re.findall(r'[A-Za-zÀ-ÿœŒ]+', reste) if not re.fullmatch(r'[lcrpX]+', w)]
    if not any(len(w) >= 3 for w in mots) and len(mots) < 2:
        return None, jetons
    return m, jetons


def demasquer(trad, jetons):
    def rep(m):
        k = int(m.group(1))
        return jetons[k - 1]
    return re.sub(r'⟨(\d+)⟩', rep, trad)


def commandes(s):
    """Suite des commandes LaTeX d'un texte (pour vérifier qu'une traduction les conserve)."""
    c = re.findall(r'\\([A-Za-z]+)', s)
    return sorted(x for x in c if x not in ('og', 'fg', 'up', 'textit', 'emph', 'ldots', 'dots', 'xspace'))
