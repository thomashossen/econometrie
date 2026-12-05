"""Extrait les unités de texte à traduire de toutes les pages affichées (work/pages.json).

Écrit i18n/source/<lot>.txt : pour chaque page, ses titres et ses paragraphes masqués, chacun
précédé de « @@ clé ». Les traductions vont dans i18n/en/<lot>.txt, au même format (une clé déjà
traduite ailleurs n'est pas répétée). Affiche le nombre d'unités et de mots restant à traduire.
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decoupe as D  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get('ECO_WORK_FR', os.path.join(ICI, '..', 'work'))


def lire(fichier):
    """Fichier de traductions -> {clé: texte}."""
    out = {}
    if not os.path.exists(fichier):
        return out
    cle, buf = None, []
    for ligne in open(fichier, encoding='utf-8').read().split('\n'):
        m = re.match(r'^@@ (\w+)\s*$', ligne)
        if m:
            if cle:
                out[cle] = '\n'.join(buf).strip('\n')
            cle, buf = m.group(1), []
        elif ligne.startswith('### '):
            if cle:
                out[cle] = '\n'.join(buf).strip('\n')
            cle, buf = None, []
        elif cle is not None:
            buf.append(ligne)
    if cle:
        out[cle] = '\n'.join(buf).strip('\n')
    return out


def toutes_traductions(langue='en'):
    out = {}
    for f in sorted(glob.glob(os.path.join(ICI, langue, '*.txt'))):
        out.update(lire(f))
    return out


def lot(p):
    if p.get('apropos'):
        return '00-presentations'
    if p['course'] == 'intelligence-artificielle':
        return 'ia-%s' % (p['num'][2:].split('.')[0] if p['num'].startswith('IA') else '1')
    if p['course'] == 'data-mining':
        return 'dm-%s' % (p['num'].split('.')[1] if '.' in p['num'] else '0')
    if p['course'] == 'econometrie-appliquee':
        return 'appl-%s' % ('1' if p['num'].startswith('A.5') else '2')
    ch = p['chap']
    if p.get('hote'):
        ch = p['hote'].split('.')[0]
    return 'eco-%s' % ch


def pages_affichees():
    d = json.load(open(os.path.join(WORK, 'pages.json'), encoding='utf-8'))
    return [p for p in d['pages'] if p['niv'] in ('chapter', 'section', 'sub') or p.get('hote')]


if __name__ == '__main__':
    deja = toutes_traductions()
    os.makedirs(os.path.join(ICI, 'source'), exist_ok=True)
    lots = {}
    vus = set()
    mots = n = 0
    for p in pages_affichees():
        L = lots.setdefault(lot(p), [])
        L.append('### page %s %s' % (p['num'] or p.get('apropos'), p['title'][:60].replace('\n', ' ')))
        for t in (p['title'], p.get('short')):
            if not t:
                continue
            k = 'T' + D.cle(t)
            if k not in vus and k not in deja:
                vus.add(k)
                L.append('@@ %s\n%s' % (k, t))
                mots += len(t.split())
                n += 1
        for genre, t in D.unites(p['corps']):
            if genre != 'texte':
                continue
            m, _ = D.masquer(t)
            if m is None:
                continue
            k = D.cle(t)
            if k in vus or k in deja or any(x in deja for x in D.variantes(t)):
                continue
            vus.add(k)
            L.append('@@ %s\n%s' % (k, m.strip('\n')))
            mots += len(re.sub(r'⟨\d+⟩', '', m).split())
            n += 1
    for nom, L in lots.items():
        open(os.path.join(ICI, 'source', nom + '.txt'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('unités à traduire', n, 'mots', mots)
    for nom in sorted(lots):
        c = sum(1 for x in lots[nom] if x.startswith('@@'))
        w = sum(len(re.sub(r'⟨\d+⟩', '', x).split()) for x in lots[nom] if x.startswith('@@'))
        print('  ', nom, c, w)
