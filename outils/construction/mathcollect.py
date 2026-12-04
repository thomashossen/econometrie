import json,re,html,subprocess
from config import WORK
d=json.load(open(WORK+'/pages.json'))
SPAN=re.compile(r'<span class="math (inline|display)">(.*?)</span>',re.S)
def _accolade_fermante(t, i):
    """Indice de l'accolade fermante qui répond à l'accolade ouvrante t[i]."""
    d = 0
    j = i
    while j < len(t):
        c = t[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            d += 1
        elif c == '}':
            d -= 1
            if d == 0:
                return j
        j += 1
    return -1


def coupable(tex):
    """Formule en ligne : autorise les retours à la ligne, pour éviter les grands blancs du texte justifié.
    - les accolades qui enveloppent toute la formule (utiles dans le PDF pour interdire la coupure) sont retirées ;
    - une coupure est permise après chaque virgule hors accolades et hors intervalles d'entiers
      dans les formules longues, par exemple entre les termes d'une liste d'observations."""
    t = tex.strip()
    while t.startswith('{') and _accolade_fermante(t, 0) == len(t) - 1 and not re.search(r'\\(over|choose|atop|above)(?![a-zA-Z])', t):
        t = t[1:-1].strip()
    if len(t) < 28 or '\\begin' in t:
        return t
    out, d, par, j = [], 0, 0, 0
    while j < len(t):
        c = t[j]
        if c == '\\':
            m = re.match(r'\\([a-zA-Z]+|.)', t[j:])
            cmd = m.group(0)
            if cmd in ('\\llbracket', '\\langle', '\\lbrace', '\\{'):
                par += 1
            elif cmd in ('\\rrbracket', '\\rangle', '\\rbrace', '\\}'):
                par -= 1
            out.append(cmd)
            j += len(cmd)
            continue
        if c == '{':
            d += 1
        elif c == '}':
            d -= 1
        out.append(c)
        if c == ',' and d == 0 and par <= 0 and j + 1 < len(t):
            out.append('\\allowbreak ')
        j += 1
    return ''.join(out)


def clean(tex,disp):
    tex=re.sub(r'ZZLABEL\w+ZZ','',tex)
    tex=tex.replace('@{}','')
    # espaces négatives héritées de la mise en page du PDF (\!\!\!…, \hspace{-…}) : sur le site, elles
    # décalent la formule vers la gauche et en masquent le début
    tex=re.sub(r'(?:\\!\s*){2,}','',tex)
    if disp:
        tex=re.sub(r'^\s*\\!','',tex)
        tex=re.sub(r'\\hspace\*?\{\s*-[^}]*\}|\\kern\s*-[\d.]+\s*(?:em|ex|pt|mu)|\\mkern\s*-[\d.]+\s*mu|\\mspace\{-[^}]*\}','',tex)
    tex=re.sub(r'\\color\{([a-z]+)![^}]*\}',lambda m:'\\color{'+{'green':'#3d7a4a','red':'#b3261e','blue':'#2448c7','orange':'#c46a00','black':'#555555'}.get(m.group(1),'#555555')+'}',tex)
    if disp and re.search(r'\\dfrac|\\displaystyle\s*\\sum|\\displaystyle\s*\\prod|\\displaystyle\s*\\int', tex) and re.search(r'\\begin\{(cases|aligned|array|pmatrix)\}', tex):
        tex = re.sub(r'\\\\(?!\s*\[)', r'\\\\[5pt]', tex)
    if not disp:
        tex=tex.replace('\\displaystyle','').replace('\\limits','').replace('\\dfrac','\\frac').replace('\\tfrac','\\frac')
        tex=re.sub(r'\\left\s*\\?([(\[\]|.]|\\\{|\\lVert|\\Vert|\\langle|\\lbrace)', lambda m: '' if m.group(1)=='.' else ('\\{' if m.group(1) in ('\\{','\\lbrace') else m.group(1).replace('\\lVert','\\Vert')), tex)
        tex=re.sub(r'\\right\s*\\?([)\]\[|.]|\\\}|\\rVert|\\Vert|\\rangle|\\rbrace)', lambda m: '' if m.group(1)=='.' else ('\\}' if m.group(1) in ('\\}','\\rbrace') else m.group(1).replace('\\rVert','\\Vert')), tex)
        tex=coupable(tex)
    return tex.strip()
items={}
for p in d['pages']:
    for kind,inner in SPAN.findall(p['html']):
        tex=html.unescape(inner)
        tex=re.sub(r'^\\\(|\\\)$','',tex) if kind=='inline' else re.sub(r'^\\\[|\\\]$','',tex)
        k=(clean(tex,kind=='display'),kind=='display')
        items[k]=1
lst=[list(k) for k in items]
json.dump(lst,open(WORK+'/math_in.json','w'))
print(len(lst))
