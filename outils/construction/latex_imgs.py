import json,subprocess,os,re,sys
from convert import PREAMBLE
from config import WORK, OUT as REPO
d=json.load(open(WORK+'/pages.json'))
imgs=d['latex_imgs']
pre=r"""\documentclass[11pt]{article}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}\usepackage{lmodern}
\usepackage{amsmath,amssymb,mathtools,bm,cancel}
\usepackage{xcolor}\usepackage{tikz}\usepackage{pgfplots}\pgfplotsset{compat=1.6}
\pgfplotsset{soldot/.style={only marks,mark=*}}\pgfplotsset{holdot/.style={fill=white,only marks,mark=*}}
\usetikzlibrary{calc,shapes.geometric,arrows,positioning}
\usepackage{blkarray}\usepackage{stmaryrd}
\tikzstyle{startstop} = [rectangle, rounded corners, minimum width=3cm, minimum height=1cm,text centered, draw=black]
\tikzstyle{io} = [rectangle, trapezium left angle=70, trapezium right angle=110, minimum width=3cm, minimum height=1cm, text centered, draw=black]
\tikzstyle{process} = [rectangle, minimum width=3cm, minimum height=1cm, text centered, draw=black]
\tikzstyle{decision} = [diamond, minimum width=3cm, minimum height=1cm, text centered, draw=black]
\tikzstyle{question} = [rectangle, rounded corners, minimum width=3cm, minimum height=1cm,text centered, draw=black]
\tikzstyle{action} = [rectangle, minimum width=3cm, minimum height=1cm, text centered, draw=black]
\tikzstyle{arrow} = [->,>=stealth]
\definecolor{chapa}{HTML}{2448C7}\definecolor{chapg}{HTML}{2448C7}
\definecolor{chapb}{HTML}{16181D}\definecolor{chaph}{HTML}{16181D}
\definecolor{chapc}{HTML}{B3261E}\definecolor{chapi}{HTML}{B3261E}
\definecolor{chapd}{HTML}{D98E04}\definecolor{chape}{HTML}{D98E04}\definecolor{chapf}{HTML}{D98E04}\definecolor{chapj}{HTML}{D98E04}
\definecolor{boxfocus}{HTML}{EEF2FD}\definecolor{boxfocusL}{HTML}{2448C7}
\definecolor{boxretenir}{HTML}{E9F5EE}\definecolor{boxretenirL}{HTML}{1F7A4D}
\definecolor{boxdebat}{HTML}{FBF3E2}\definecolor{boxdebatL}{HTML}{D98E04}
\definecolor{boxalerte}{HTML}{FBECEA}\definecolor{boxalerteL}{HTML}{B3261E}
\definecolor{codeback}{HTML}{F6F7F9}\definecolor{codeframe}{HTML}{8A8F9B}\definecolor{codenum}{HTML}{8A8F9B}
\usetikzlibrary{arrows.meta,fit,backgrounds}
\usepackage[active,tightpage]{preview}\setlength\PreviewBorder{2pt}
\PreviewEnvironment{tikzpicture}
"""+PREAMBLE.replace(r'\newcommand{\mathds}[1]{\mathbb{#1}}',r'\newcommand{\mathds}[1]{\mathbb{#1}}')+r"""
\newcommand{\encercle}[1]{(\textbf{\textsf{\scriptsize #1}})}
\newcommand{\og}{«~}\newcommand{\fg}{~»}
\begin{document}
"""
body=[]
for kind,src in imgs:
    if kind=='tikz': body.append(src+'\n\\clearpage\n' if False else src+'\n')
    else: body.append('\\begin{preview}$\\displaystyle '+src+'$\\end{preview}\n')
tex=pre+'\n'.join(body)+'\\end{document}\n'
os.makedirs(WORK+'/ltx',exist_ok=True); os.chdir(WORK+'/ltx'); open('imgs.tex','w').write(tex)
r=subprocess.run(['pdflatex','-interaction=nonstopmode','imgs.tex'],capture_output=True,text=True,errors='replace')
print('rc',r.returncode); print('\n'.join(l for l in r.stdout.split('\n') if l.startswith('!'))[:2000])
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo','imgs.pdf'],capture_output=True,text=True).stdout).group(1))
print('pages',n,'expected',len(imgs))
out=REPO+'/assets/img/latex'; os.makedirs(out,exist_ok=True)
for k in range(n):
    subprocess.run(['pdftocairo','-svg','-f',str(k+1),'-l',str(k+1),'imgs.pdf',f'{out}/latex-{k}.svg'])
