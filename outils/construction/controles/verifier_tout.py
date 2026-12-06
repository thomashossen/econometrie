"""Lance tous les contrôles du site et affiche un bilan.

Usage (depuis n'importe quel dossier) :
  python3 outils/construction/controles/verifier_tout.py            tous les contrôles
  python3 outils/construction/controles/verifier_tout.py --rapide   sans ceux qui demandent un navigateur
  python3 outils/construction/controles/verifier_tout.py liens traductions   seulement ceux-là

Code de sortie : 0 si tous les contrôles lancés sont bons, 1 sinon. Un contrôle impossible (outil absent)
est signalé sans faire échouer le bilan."""
import os
import subprocess
import sys
import time

from commun import ICI, SITE

# (nom, script, arguments, demande un navigateur, ce qui est vérifié)
CONTROLES = [
    ('liens', 'liens.py', [], False, 'liens internes et ancres'),
    ('francais', 'francais_restant.py', [], False, 'texte français resté dans la version anglaise'),
    ('traductions', 'traductions.py', [], False, 'traductions manquantes (figures, entraînements, cours, données)'),
    ('formules', 'formules_katex.py', [], False, 'formules des données compilées par KaTeX'),
    ('style', 'style_donnees.py', [], False, 'règles de rédaction des données'),
    ('entrainements', 'entrainements.py', [], False, 'entraînements tirés sur 200 graines, en français et en anglais'),
    ('debordements', 'debordements.py', [], True, 'débordement horizontal sur téléphone (390 px)'),
    ('ponctuation', 'ponctuation.py', [], True, 'ponctuation isolée en début de ligne après une formule (390 px)'),
    ('progression', 'progression.py', [], True, 'report de la progression et page 404 après les changements d’adresse'),
]
LIBELLES = {0: 'bon', 1: 'PROBLÈMES', 2: 'impossible'}


def main():
    args = sys.argv[1:]
    rapide = '--rapide' in args
    choisis = [a for a in args if not a.startswith('--')]
    inconnus = set(choisis) - {c[0] for c in CONTROLES}
    if inconnus:
        print('contrôles inconnus :', ', '.join(sorted(inconnus)), '— disponibles :', ', '.join(c[0] for c in CONTROLES))
        return 2
    print('Site contrôlé :', SITE)
    bilan = []
    for nom, script, extra, navigateur, quoi in CONTROLES:
        if choisis and nom not in choisis:
            continue
        if rapide and navigateur:
            bilan.append((nom, None, 0, quoi))
            continue
        print('\n=== %s : %s' % (nom, quoi), flush=True)
        t0 = time.time()
        r = subprocess.run([sys.executable, os.path.join(ICI, script)] + extra)
        bilan.append((nom, r.returncode, time.time() - t0, quoi))
    print('\n=== Bilan')
    echec = False
    for nom, code, duree, quoi in bilan:
        if code is None:
            etat = 'non lancé (--rapide)'
        else:
            etat = LIBELLES.get(code, 'erreur %d' % code)
            echec = echec or code not in (0, 2)
        print('  %-14s %-22s %6.0f s   %s' % (nom, etat, duree, quoi))
    return 1 if echec else 0


if __name__ == '__main__':
    sys.exit(main())
