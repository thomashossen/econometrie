# Économétrie, data mining, économétrie appliquée — site de cours

Site statique : il fonctionne tel quel sur GitHub Pages, sans étape de compilation côté serveur.

## Mise en ligne sur GitHub Pages

1. Créez un dépôt (par exemple `econometrie`) et déposez-y **le contenu** de ce dossier, à la racine.
2. Dans le dépôt : **Settings > Pages > Build and deployment > Source : Deploy from a branch**, branche `main`, dossier `/ (root)`, puis **Save**.
3. Après une à deux minutes, le site est en ligne à l’adresse `https://<votre-compte>.github.io/econometrie/`.

Le fichier `.nojekyll` est nécessaire (il empêche GitHub d’ignorer certains fichiers) : gardez-le.

Le dossier `outils/construction/work` et le dossier `outils/construction/node_modules` ne sont pas utiles en ligne ; ils sont recréés par la construction.

## Organisation

```
index.html                      accueil (choix du cours)
econometrie/                    une page par sous-section : chapitres 1 à 5, annexe A (exercices corrigés), annexe C (tables)
data-mining/                    annexe B, parties B.1 à B.8
econometrie-appliquee/          annexe B, partie trading algorithmique
exercices.html                  catalogue filtrable de tous les exercices (générateurs, entraînements, corrigés)
revisions.html                  programme du CC1, du CC2, de l’examen final, du data mining et de l’économétrie appliquée
glossaire.html                  glossaire FR / EN
generateurs/                    copie des générateurs econ1–econ15 et dm1–dm5 (avec le socle kit2 mis à jour)
assets/css/site.css             feuille de style unique
assets/css/generateur-theme.css habillage des générateurs aux couleurs du site (ajouté aux copies de generateurs/)
assets/js/site.js               menu, démonstrations, glossaire en infobulle, générateurs intégrés, recherche (Ctrl K)
assets/js/stats.js              graine pseudo-aléatoire, lois de Student et de Fisher, formatage à la française
assets/js/flash.js              exercices d’entraînement à graine (30 types)
assets/js/figures.js            figures interactives
assets/js/donnees.js            données générées : générateurs, épreuves, entraînements (ne pas modifier à la main)
assets/js/glossaire-donnees.js  glossaire généré (ne pas modifier à la main)
assets/js/recherche-index.js    index de recherche généré
assets/vendor/katex/            KaTeX 0.16.11 (licence MIT)
assets/fonts/                   Inter et Source Serif 4 (licence SIL OFL), hébergées sur le site
outils/construction/            scripts qui produisent le site à partir du LaTeX
```

## Adresses à seed

- Générateur : `generateurs/econ9.html?seed=48213` régénère exactement le même énoncé ; après chaque génération, la seed active est recopiée dans l’adresse.
- `&q=2` met la question 2 en évidence ; `&q=1-5` n’affiche que les questions 1 à 5 (énoncé et corrigé).
- `&sol=1` ouvre directement le corrigé.
- Entraînement du cours : `econometrie/2-2-2-….html?flash=mco-moments&seed=48213#flash-mco-moments`.

## Modifier le cours

Le texte des pages vient **intégralement** du LaTeX. Pour une correction de texte, corrigez le `.tex`, puis reconstruisez :

```
cd outils/construction
ECO_LATEX=/chemin/vers/le/dossier/econometrie  ECO_GENERATEURS=/chemin/vers/Site_internet  sh construire.sh
```

Prérequis : Python 3 avec `beautifulsoup4` et `playwright` (`pip install beautifulsoup4 playwright` puis `playwright install chromium`), `pandoc`, Node.js, une distribution LaTeX (`pdflatex`, avec `tikz`, `pgfplots`, `blkarray`, `stmaryrd`, `preview`), `poppler-utils` (`pdftocairo`) et ImageMagick (`convert`).

Ce que fait la construction :

1. `convert.py` découpe le LaTeX en pages (une par sous-section, plus les pages « Présentation » tirées de l’avant-propos de `chap00_titlepage.tex`) et le convertit avec pandoc ; théorèmes, propositions, démonstrations et corrigés sont repérés et numérotés à la suite, compléments de cours compris (110 énoncés).
2. `mathcollect.py`, `katex_batch.js` : toutes les formules sont rendues à la construction par KaTeX.
3. `lhcheck.py` : **contrôle de l’interligne**. Chaque formule placée dans le texte est mesurée ; celles qui agrandiraient la ligne restent dans le texte, leur léger débordement étant neutralisé ; les très rares formules trop hautes (trois aujourd’hui) passent sur une ligne à part, annoncée par deux points. Une ponctuation qui suivrait une ligne mathématique est supprimée. L’interligne du texte reste ainsi toujours de 32 px.
4. `images.py`, `latex_imgs.py` : figures du cours (PDF en SVG) ; les dessins TikZ et les tableaux `blockarray` sont compilés avec `pdflatex`.
5. `build.py` écrit les pages, le plan, les sommaires, les pages communes, les données JS et copie les générateurs.

### Ce qui ne vient pas du LaTeX

- `outils/construction/curriculum.py` : programme des épreuves (CC1, CC2, examen final, data mining, économétrie appliquée), place des générateurs dans le cours, entraînements et figures de chaque page, colonne « Dans les exercices d’examen ».
- `outils/construction/glossaire.py` : définitions du glossaire et formes reconnues dans le texte. Sur chaque page, la première occurrence de chaque terme est soulignée en pointillés, et la section « Vocabulaire de la page » reprend tous les termes présents.
- `outils/construction/comprehension.py` : les points « À retenir » et les questions de compréhension de chaque page (question, options, numéro de la bonne réponse, explication).
- `outils/construction/complements.py` : points à retenir et questions de compréhension supplémentaires (même format), fusionnés avec ceux de `comprehension.py`.
- `outils/construction/en_pratique.py` : les encarts « En pratique » placés en tête de page (à quoi sert la notion, métiers concernés).
- `outils/construction/glossaire_plus.py` : termes ajoutés au glossaire, exemples d’usage et renvois « Voir aussi ».
- `outils/construction/complements_cours.tex` : compléments de cours rédigés pour le site en LaTeX (modèle logistique en 2.6.4–2.6.5, critères d’information en 3.7.4, modèles logit et probit en 3.8.4–3.8.8, test de Chow et prévision en 4.2.4–4.2.6, erreurs-types robustes en 4.4.4). Chaque bloc `\apres{2.6.3}` est inséré après la sous-section indiquée ; ses énoncés sont numérotés avec ceux du cours, si bien que la numérotation du site s’écarte de celle du PDF à partir de la définition 20 (sous-section 2.6.4). Règle de rédaction : une ligne mathématique est annoncée par deux points et ne contient jamais de ponctuation.
- `outils/construction/apropos.py` : les pages « Présentation du cours », rédigées pour le site ; elles remplacent l’avant-propos du PDF. `\lien{2.5}` y crée un lien vers la page 2.5.
- `outils/construction/convert.py`, liste `RETOUCHES` : passages du LaTeX retirés du site (aujourd’hui, une phrase de B.9.3 sur la notation du projet)
- `assets/js/flash.js` : les exercices d’entraînement ; pour en ajouter un, copiez un bloc `T['…'] = { titre, gen }` et ajoutez son identifiant dans `FLASH` de `curriculum.py`.
- `assets/js/figures.js` : les figures interactives.

Après une modification de ces fichiers Python, relancez simplement `python3 build.py` dans `outils/construction` (les étapes 1 à 4 ne sont nécessaires que si le LaTeX a changé).

## Corrections du LaTeX

Le site est construit à partir d’une copie corrigée du LaTeX. Les 281 corrections (coquilles, accords, indices de sommation, et 47 hypothèses, formules ou conclusions inexactes) sont listées dans `outils/construction/corrections.py`, chacune avec son motif ; le détail lisible est dans `CORRECTIONS.md`, livré avec le dossier `05_chapitres` corrigé.

- Si vous remplacez votre dossier `05_chapitres` par la version corrigée, il n’y a plus rien à faire : la construction lit directement vos fichiers.
- Si vous préférez garder vos fichiers d’origine, `python3 appliquer_corrections.py SOURCE DESTINATION` (dans `outils/construction`) en produit une copie corrigée, avec `CORRECTIONS.md` ; indiquez alors `DESTINATION` comme `SRC` dans `config.py`. `python3 appliquer_corrections.py --verifier` dit si chaque correction trouve encore son texte dans `SRC` (sur un LaTeX déjà corrigé, toutes sont « introuvables », ce qui est normal).

## Points à reprendre dans le LaTeX

- Cinq figures de l’annexe B (AFC et ACM) manquaient dans l’archive et ne s’affichent pas non plus dans le PDF : `02_r/afc_scree`, `02_r/afc_biplot`, `02_r/acm_mod`, `02_r/acm_eta2`, `02_r/acm_ind`. Elles ont été produites en exécutant le code R du cours (FactoMineR, factoextra) ; les valeurs obtenues coïncident avec celles du texte. Les PDF sont dans `outils/figures-r/` : copiez-les dans votre dossier `02_r/` pour qu’ils apparaissent aussi dans le PDF du cours.

## Licences

Contenu pédagogique : tous droits réservés à l’auteur. KaTeX : MIT. Inter et Source Serif 4 : SIL Open Font License.
