"""Produit une copie corrigée du LaTeX : python3 appliquer_corrections.py SOURCE DESTINATION
SOURCE et DESTINATION sont des dossiers contenant 05_chapitres/. Écrit aussi DESTINATION/CORRECTIONS.md."""
import os, shutil, sys, importlib
import corrections
importlib.reload(corrections)

def appliquer(src, dst, verifier_seulement=False):
    chap = os.path.join(src, '05_chapitres')
    fichiers = sorted(f for f in os.listdir(chap) if f.endswith('.tex'))
    textes = {f: open(os.path.join(chap, f), encoding='utf-8').read() for f in fichiers}
    journal, erreurs = [], []
    for ancien, nouveau, motif in corrections.C:
        n = 0
        for f in fichiers:
            k = textes[f].count(ancien)
            if k:
                textes[f] = textes[f].replace(ancien, nouveau)
                n += k
                journal.append((f, ancien, nouveau, motif, k))
        if n == 0:
            erreurs.append(ancien)
    if erreurs:
        print('INTROUVABLES :')
        for e in erreurs:
            print('   ', e[:120])
    if verifier_seulement:
        return journal, erreurs
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns('__MACOSX'))
    for f in fichiers:
        open(os.path.join(dst, '05_chapitres', f), 'w', encoding='utf-8').write(textes[f])
    with open(os.path.join(dst, 'CORRECTIONS.md'), 'w', encoding='utf-8') as fh:
        fh.write('# Corrections apportées au LaTeX\n\n| Fichier | Avant | Après | Motif |\n|---|---|---|---|\n')
        for f, a, b, m, k in journal:
            esc = lambda s: s.replace('|', '\\|').replace('\n', ' ')
            fh.write('| %s | %s | %s | %s |\n' % (f, esc(a), esc(b), m + (' (×%d)' % k if k > 1 else '')))
    return journal, erreurs

if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == '--verifier':
        from config import SRC
        j, e = appliquer(SRC, None, True)
        print(len(j), 'remplacements,', len(e), 'introuvables')
    else:
        j, e = appliquer(sys.argv[1], sys.argv[2])
        print(len(j), 'remplacements,', len(e), 'introuvables')
