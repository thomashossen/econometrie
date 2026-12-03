import json,re,html,subprocess
from config import WORK
d=json.load(open(WORK+'/pages.json'))
SPAN=re.compile(r'<span class="math (inline|display)">(.*?)</span>',re.S)
def clean(tex,disp):
    tex=re.sub(r'ZZLABEL\w+ZZ','',tex)
    tex=tex.replace('@{}','')
    tex=re.sub(r'\\color\{([a-z]+)![^}]*\}',lambda m:'\\color{'+{'green':'#3d7a4a','red':'#b3261e','blue':'#2448c7','orange':'#c46a00','black':'#555555'}.get(m.group(1),'#555555')+'}',tex)
    if disp and re.search(r'\\dfrac|\\displaystyle\s*\\sum|\\displaystyle\s*\\prod|\\displaystyle\s*\\int', tex) and re.search(r'\\begin\{(cases|aligned|array|pmatrix)\}', tex):
        tex = re.sub(r'\\\\(?!\s*\[)', r'\\\\[5pt]', tex)
    if not disp:
        tex=tex.replace('\\displaystyle','').replace('\\limits','').replace('\\dfrac','\\frac').replace('\\tfrac','\\frac')
        tex=re.sub(r'\\left\s*\\?([(\[\]|.]|\\\{|\\lVert|\\Vert|\\langle|\\lbrace)', lambda m: '' if m.group(1)=='.' else ('\\{' if m.group(1) in ('\\{','\\lbrace') else m.group(1).replace('\\lVert','\\Vert')), tex)
        tex=re.sub(r'\\right\s*\\?([)\]\[|.]|\\\}|\\rVert|\\Vert|\\rangle|\\rbrace)', lambda m: '' if m.group(1)=='.' else ('\\}' if m.group(1) in ('\\}','\\rbrace') else m.group(1).replace('\\rVert','\\Vert')), tex)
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
