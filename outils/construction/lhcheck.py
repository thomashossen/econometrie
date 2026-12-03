import json,sys
from playwright.sync_api import sync_playwright
from config import WORK, OUT
i=json.load(open(WORK+'/math_in.json'));o=json.load(open(WORK+'/math_out.json'))
idx=[k for k,(t,d) in enumerate(i) if not d and 'html' in o[k]]
site=OUT+'/assets'
html=f'<html><head><link rel="stylesheet" href="file://{site}/vendor/katex/katex.min.css"><link rel="stylesheet" href="file://{site}/css/site.css"></head><body><div class="prose" style="width:3000px">'
for k in idx: html+=f'<p id="m{k}">Ab {o[k]["html"]} cd</p>'
html+='</div></body></html>'
open(WORK+'/lh.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file://'+WORK+'/lh.html');pg.wait_for_timeout(1500)
    hs=pg.evaluate("[...document.querySelectorAll('p')].map(e=>[e.id,e.getBoundingClientRect().height])")
    b.close()
bad=[(int(id[1:]),h) for id,h in hs if h>32.5]
json.dump([k for k,_ in bad],open(WORK+'/promote.json','w'))
print('inline',len(idx),'trop hautes',len(bad))
for k,h in sorted(bad,key=lambda x:-x[1])[:25]: print(round(h,1), i[k][0][:110].replace('\n',' '))
