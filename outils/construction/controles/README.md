# Contrôles du site

Ces scripts vérifient le site construit (le dépôt `econometrie`) avant une mise en ligne. Ils se lancent
depuis n'importe quel dossier et trouvent seuls le site : c'est le dépôt qui contient
`outils/construction/controles/`. Pour contrôler un autre dossier, définir la variable d'environnement
`ECO_SITE`.

## Tout lancer

```
python3 outils/construction/controles/verifier_tout.py            # tous les contrôles (environ 20 minutes)
python3 outils/construction/controles/verifier_tout.py --rapide   # sans navigateur (environ 2 minutes)
python3 outils/construction/controles/verifier_tout.py liens style   # seulement certains contrôles
```

Le bilan final donne, pour chaque contrôle, « bon », « PROBLÈMES » ou « impossible » (outil absent).
Le code de sortie vaut 1 dès qu'un contrôle lancé trouve un problème.

## Prérequis

- Python 3 avec `beautifulsoup4` (`pip install beautifulsoup4`).
- Node.js, pour les formules et les entraînements (KaTeX est celui du site, `assets/vendor/katex`).
- Pour les contrôles dans un navigateur : `pip install playwright`, puis `python3 -m playwright install chromium`.

## Les contrôles

| Nom | Script | Ce qui est vérifié |
|---|---|---|
| liens | `liens.py` | chaque lien interne mène à un fichier existant, chaque ancre `#…` à un identifiant de la page visée |
| francais | `francais_restant.py` | aucun texte français dans la version anglaise (hors titres d'ouvrages cités, liste `ADMIS`) |
| traductions | `traductions.py` | textes des figures et entraînements sans entrée dans `i18n/en/js.dico` ; après une construction : unités du cours et données sans traduction, anomalies de `i18n/verifier.py`, unités non traduites des pages anglaises affichées |
| formules | `formules_katex.py` | chaque formule des exercices, questions, points à retenir et corrigés détaillés se compile avec KaTeX |
| style | `style_donnees.py` | règles de rédaction de ces données : pas de phrase qui commence par une formule, « clef », formule centrée annoncée par deux points et sans ponctuation, virgule décimale en français et point en anglais, guillemets, accolades équilibrées, aucune formule dans un titre d'exercice (les titres s'affichent sans rendu des formules) |
| entrainements | `entrainements.py` | chaque entraînement, tiré sur 200 graines en français et en anglais, ne produit ni réponse infinie ni « undefined », « NaN », « Infinity » |
| debordements | `debordements.py` | aucune page des cours ne déborde horizontalement à 390 pixels de large |
| ponctuation | `ponctuation.py` | après une formule, aucune ponctuation ne commence une ligne ; aucune parenthèse ouvrante ne reste seule en fin de ligne |
| progression | `progression.py` | la progression enregistrée sous d'anciennes adresses (tables `renommages/`) est reportée sur des pages existantes, et une ancienne adresse ouverte directement aboutit à une page existante par la page 404 |

Chaque script se lance aussi seul ; son mode d'emploi est en tête du fichier. Options utiles :

- `debordements.py [--fr] [largeur]` : pages françaises seulement, autre largeur ;
- `ponctuation.py [--fr] [--largeurs=390,1300] [page.html …]` : quelques pages, plusieurs largeurs ;
- `entrainements.py [graines]` : nombre de tirages par entraînement.

## Outil

`capture.py <page.html> [sélecteur CSS] [--largeur=1300] [--sortie=capture.png]` fait une capture d'écran
d'une page, ou d'un élément (une figure interactive par exemple), servie localement.

## Quand les lancer

Après chaque construction (`construire.sh`, puis `construire_en.sh`) et avant chaque envoi sur GitHub.
`verifier_tout.py --rapide` suffit pour une retouche de données ; le contrôle complet s'impose après un
changement de mise en page, de feuille de style ou de structure des pages.
