import json,re,os,subprocess,hashlib,glob
from config import SRC, WORK, OUT as REPO
OUT=REPO+'/assets/img/cours'
os.makedirs(OUT,exist_ok=True)
allfiles={}
for f in glob.glob(SRC+'/**/*',recursive=True):
    if '__MACOSX' in f or os.path.isdir(f): continue
    allfiles.setdefault(os.path.relpath(f,SRC).lower(),f)
def resolve(ref):
    r=ref.lower()
    if r in allfiles and os.path.splitext(r)[1]: return allfiles[r]
    for ext in ['.pdf','.png','.jpg','.jpeg']:
        if r+ext in allfiles: return allfiles[r+ext]
    return None
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def convert(ref):
    f=resolve(ref)
    if not f: return None
    base=slug(os.path.splitext(os.path.relpath(f,SRC))[0])
    ext=os.path.splitext(f)[1].lower()
    if ext in ('.png','.jpg','.jpeg'):
        dst=f'{OUT}/{base}{ext}'
        if not os.path.exists(dst):
            # réduit les très grandes images
            subprocess.run(['convert',f,'-resize','1600x1600>','-strip',dst])
        return os.path.basename(dst)
    if ext=='.pdf':
        dst=f'{OUT}/{base}.svg'
        if not os.path.exists(dst):
            subprocess.run(['pdftocairo','-svg','-f','1','-l','1',f,dst])
            if os.path.getsize(dst)>350_000:
                os.remove(dst); dst=f'{OUT}/{base}.png'
                subprocess.run(['pdftocairo','-png','-singlefile','-r','160','-f','1','-l','1',f,dst[:-4]])
        return os.path.basename(dst)
    return None
if __name__=='__main__':
    d=json.load(open(WORK+'/pages.json'))
    refs=set()
    for p in d['pages']:
        refs.update(re.findall(r'<(?:img|embed)[^>]*src="([^"]+)"',p['html']))
    mp={}
    for r in sorted(refs):
        if r.startswith('ZZLATEX'): continue
        out=convert(r)
        if not out: print('INTROUVABLE',r)
        mp[r]=out
    json.dump(mp,open(WORK+'/images.json','w'),ensure_ascii=False)
    print(len(mp))
