"""Outils de lecture du LaTeX du cours : inclusion des \\input, commentaires,
accolades équilibrées et découpage en chapitres, sections et sous-sections."""
import os
import re

from config import SRC as ROOT

VERBATIM_ENVS = ('lstlisting', 'verbatim')


def read_file(rel):
    p = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
    if not os.path.exists(p) and os.path.exists(p + '.tex'):
        p = p + '.tex'
    with open(p, encoding='utf-8') as fh:
        return fh.read()


def strip_comments(src):
    """Retire les commentaires %, sauf dans lstlisting/verbatim et sauf \\%."""
    out = []
    in_verb = None
    for line in src.split('\n'):
        if in_verb:
            out.append(line)
            if re.search(r'\\end\{' + in_verb + r'\}', line):
                in_verb = None
            continue
        m = re.search(r'\\begin\{(' + '|'.join(VERBATIM_ENVS) + r')\}', line)
        if m and not re.search(r'\\end\{' + m.group(1) + r'\}', line):
            # partie avant le begin peut porter un commentaire
            head = line[:m.start()]
            head = re.sub(r'(?<!\\)%.*$', '', head)
            out.append(head + line[m.start():])
            in_verb = m.group(1)
            continue
        # commentaire : % non précédé d'un antislash
        idx = None
        i = 0
        while i < len(line):
            c = line[i]
            if c == '\\':
                i += 2
                continue
            if c == '%':
                idx = i
                break
            i += 1
        if idx is not None:
            line = line[:idx]
            # un % en fin de ligne colle la ligne suivante en LaTeX ; on garde simple
        out.append(line)
    return '\n'.join(out)


def inline_inputs(src, depth=0):
    def rep(m):
        name = m.group(1).strip()
        try:
            sub = read_file(name)
        except FileNotFoundError:
            return ''
        sub = strip_comments(sub)
        return inline_inputs(sub, depth + 1) if depth < 4 else sub
    return re.sub(r'\\input\{([^}]*)\}', rep, src)


def load_chapter(fname):
    src = read_file(os.path.join('05_chapitres', fname))
    src = strip_comments(src)
    src = inline_inputs(src)
    return src


def read_group(s, i, open_ch='{', close_ch='}'):
    """s[i] doit être open_ch ; renvoie (contenu, indice après le groupe)."""
    assert s[i] == open_ch, (s[i:i + 30])
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError('groupe non fermé : ' + s[i:i + 60])


def read_optional(s, i):
    """Lit un argument optionnel [..] (en tenant compte des accolades)."""
    j = i
    while j < len(s) and s[j] in ' \t':
        j += 1
    if j < len(s) and s[j] == '[':
        depth = 0
        k = j
        brace = 0
        while k < len(s):
            c = s[k]
            if c == '\\':
                k += 2
                continue
            if c == '{':
                brace += 1
            elif c == '}':
                brace -= 1
            elif c == '[' and brace == 0:
                depth += 1
            elif c == ']' and brace == 0:
                depth -= 1
                if depth == 0:
                    return s[j + 1:k], k + 1
            k += 1
    return None, i


SECT_RE = re.compile(r'\\(chapter|section|subsection)(\*?)')


def find_sectioning(src):
    """Liste des commandes de sectionnement : (niveau, étoile, titre, court, début, fin)."""
    res = []
    for m in SECT_RE.finditer(src):
        j = m.end()
        short, j = read_optional(src, j)
        while j < len(src) and src[j] in ' \t\n':
            j += 1
        if j >= len(src) or src[j] != '{':
            continue
        title, j = read_group(src, j)
        res.append(dict(level=m.group(1), star=bool(m.group(2)), title=title,
                        short=short, start=m.start(), end=j))
    return res


def split_structure(src):
    """Découpe un fichier de chapitre en arbre chapitre > sections > sous-sections."""
    cmds = find_sectioning(src)
    chap = None
    for idx, c in enumerate(cmds):
        nxt = cmds[idx + 1]['start'] if idx + 1 < len(cmds) else len(src)
        c['body'] = src[c['end']:nxt]
    tree = None
    for c in cmds:
        if c['level'] == 'chapter':
            tree = dict(title=c['title'], body=c['body'], sections=[])
        elif c['level'] == 'section':
            tree['sections'].append(dict(title=c['title'], short=c['short'], star=c['star'],
                                         body=c['body'], subs=[]))
        else:
            tree['sections'][-1]['subs'].append(dict(title=c['title'], short=c['short'],
                                                     star=c['star'], body=c['body']))
    return tree
