import json,sys
from playwright.sync_api import sync_playwright
from config import WORK, OUT, REPO
i=json.load(open(WORK+'/math_in.json'));o=json.load(open(WORK+'/math_out.json'))
idx=[k for k,(t,d) in enumerate(i) if not d and 'html' in o[k]]
site=REPO+'/assets'
html=f'<html><head><link rel="stylesheet" href="file://{site}/vendor/katex/katex.min.css"><link rel="stylesheet" href="file://{site}/css/site.css"></head><body><div class="prose" style="width:3000px">'
html+='<p id="ref"><span class="r">Ab</span> cd</p>'
for k in idx: html+=f'<p id="m{k}"><span class="r">Ab</span> {o[k]["html"]} cd</p>'
html+='</div></body></html>'
open(WORK+'/lh.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file://'+WORK+'/lh.html');pg.wait_for_timeout(1500)
    hs=pg.evaluate("[...document.querySelectorAll('p')].map(e=>[e.id,e.getBoundingClientRect().height,e.querySelector('.r').getBoundingClientRect().top-e.getBoundingClientRect().top])")
    b.close()
ref=[h for h in hs if h[0]=='ref'][0]
LH=ref[1]; R0=ref[2]
# formule trop haute : on la laisse dans le texte en neutralisant son débordement par des marges négatives
# (au plus MAX px au-dessus et au-dessous) ; au-delà, elle passe sur une ligne à part.
MAX=10
tasse={}; promote=[]
for id_,h,rt in hs:
    if id_=='ref' or h<=LH+0.5: continue
    k=int(id_[1:]); a=max(rt-R0,0); bb=max(h-LH-a,0)
    if a<=MAX and bb<=MAX: tasse[k]=[round(a+0.5,1),round(bb+0.5,1)]
    else: promote.append(k)
json.dump(promote,open(WORK+'/promote.json','w'))
json.dump(tasse,open(WORK+'/tasse.json','w'))
print('inline',len(idx),'tassées',len(tasse),'sur une ligne à part',len(promote))
for k in promote: print('  à part :', i[k][0][:110].replace('\n',' '))
