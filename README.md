# Économétrie, intelligence artificielle, data mining, économétrie appliquée — site de cours

Site statique : il fonctionne tel quel sur GitHub Pages, sans étape de compilation côté serveur. Il existe en français et en anglais : le bouton FR / EN en haut de chaque page passe à la même page dans l’autre langue.

## Mise en ligne sur GitHub Pages

1. Créez un dépôt (par exemple `econometrie`) et déposez-y **le contenu** de ce dossier, à la racine.
2. Dans le dépôt : **Settings > Pages > Build and deployment > Source : Deploy from a branch**, branche `main`, dossier `/ (root)`, puis **Save**.
3. Après une à deux minutes, le site est en ligne à l’adresse `https://<votre-compte>.github.io/econometrie/`.

Le fichier `.nojekyll` est nécessaire (il empêche GitHub d’ignorer certains fichiers) : gardez-le.

Le dossier `outils/construction/work` et le dossier `outils/construction/node_modules` ne sont pas utiles en ligne ; ils sont recréés par la construction.

## Organisation

```
index.html                      accueil (choix du cours)
en/                             version anglaise : mêmes noms de pages qu’en français (en/index.html, en/econometrie/…)
econometrie/                    une page par sous-section : chapitres 1 à 7, puis les tables statistiques en annexe
intelligence-artificielle/      chapitre 1 : ancienne partie B.1 du PDF ; chapitres 2 à 4 : LaTeX « Introduction à l’IA »
data-mining/                    chapitres 1 à 7 (parties B.2 à B.7 du PDF, la partie B.2 formant les chapitres 1 et 2)
econometrie-appliquee/          chapitre 1 : coder en R ou en Python (partie A.5 du PDF) ; chapitre 2 : trading algorithmique (partie B.9) ; chapitres 3 et 4 rédigés pour le site
exercices.html                  catalogue filtrable de tous les exercices (générateurs, entraînements, corrigés)
revisions.html                  programme du CC1, du CC2, de l’examen final, du data mining et de l’économétrie appliquée
glossaire.html                  glossaire FR / EN
generateurs/                    copie des générateurs econ1–econ19, dm1–dm6, ia1 et ea1 (avec le socle kit2 mis à jour)
assets/css/site.css             feuille de style unique
assets/donnees/                 bases de données des exemples (ozone.txt, BTCUSDT_1h.csv, jeux-olympiques-2020.csv)
assets/css/generateur-theme.css habillage des générateurs aux couleurs du site (ajouté aux copies de generateurs/)
assets/js/site.js               menu, démonstrations, glossaire en infobulle, générateurs intégrés, recherche (Ctrl K), défilement des formules trop larges sur téléphone
assets/js/stats.js              graine pseudo-aléatoire, lois de Student et de Fisher, formatage à la française
assets/js/flash.js              exercices d’entraînement à graine (66 types)
assets/js/figures.js            figures interactives
assets/js/donnees.js            données générées : générateurs, épreuves, entraînements (ne pas modifier à la main)
assets/js/glossaire-donnees.js  glossaire généré (ne pas modifier à la main)
assets/js/recherche-index.js    index de recherche généré
en/assets/js/                   données, entraînements et figures de la version anglaise (générés)
assets/img/latex-en/            dessins TikZ et tableaux compilés de la version anglaise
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

1. `convert.py` découpe le LaTeX en pages (une par sous-section, plus les pages « Présentation » de `apropos.py`) et le convertit avec pandoc ; théorèmes, propositions, démonstrations et corrigés sont repérés et numérotés à la suite, compléments de cours compris. Chaque cours a sa propre numérotation (voir « Numérotation » ci-dessous).
2. `mathcollect.py`, `katex_batch.js` : toutes les formules sont rendues à la construction par KaTeX.
3. `lhcheck.py` : **contrôle de l’interligne**. Chaque formule placée dans le texte est mesurée ; celles qui agrandiraient la ligne restent dans le texte, leur léger débordement étant neutralisé ; les très rares formules trop hautes (trois aujourd’hui) passent sur une ligne à part, annoncée par deux points. Une ponctuation qui suivrait une ligne mathématique est supprimée. Les formules des exercices ajoutés pour le site sont mesurées de la même façon pendant `build.py`. L’interligne du texte reste ainsi toujours de 32 px.
4. `images.py`, `latex_imgs.py` : figures du cours (PDF en SVG) ; les dessins TikZ et les tableaux `blockarray` sont compilés avec `pdflatex`.
5. `build.py` écrit les pages, le plan, les sommaires, les pages communes, les données JS et copie les générateurs ; `typo_final.py` passe enfin sur toutes les pages pour l’espace insécable avant « : ; ! ? ». Une formule courte et la ponctuation qui la suit sont réunies dans un bloc insécable (`span.colle`), si bien qu’une virgule ou un point ne commence jamais une ligne.
6. `construire_en.sh` refait les étapes 1 à 5 en anglais (`ECO_LANG=en`, dans `work_en`), puis `assembler_en.py` place le résultat dans `en/` (voir « Version anglaise »).

### Ce qui ne vient pas du LaTeX

- `outils/construction/curriculum.py` : programme des épreuves (CC1, CC2, examen final, data mining, économétrie appliquée), place des générateurs dans le cours, entraînements et figures de chaque page, colonne « Dans les exercices d’examen ».
- `outils/construction/glossaire.py` : définitions du glossaire et formes reconnues dans le texte. Sur chaque page, la première occurrence de chaque terme est soulignée en pointillés : sa définition s’affiche au survol, et un lien ouvre l’entrée du glossaire (il n’y a plus de section « Vocabulaire de la page »).
- `outils/construction/comprehension.py` : les points « À retenir » et les questions de compréhension de chaque page (question, options, numéro de la bonne réponse, explication).
- `outils/construction/complements.py` : points à retenir et questions de compréhension supplémentaires (même format), fusionnés avec ceux de `comprehension.py`.
- `outils/construction/en_pratique.py` : les encarts « En pratique » placés en tête de page (à quoi sert la notion, métiers concernés).
- `outils/construction/glossaire_plus.py` : termes ajoutés au glossaire, exemples d’usage et renvois « Voir aussi ».
- `outils/construction/complements_cours.tex` : compléments de cours rédigés pour le site en LaTeX (modèle logistique en 2.6.4–2.6.5, critères d’information en 3.7.4, modèles logit et probit en 3.8.4–3.8.8, test de Chow et prévision en 4.2.4–4.2.6, erreurs-types robustes en 4.4.4). Chaque bloc `\apres{2.6.3}` est inséré après la sous-section indiquée ; ses énoncés sont numérotés avec ceux du cours, si bien que la numérotation du site s’écarte de celle du PDF à partir de la définition 20 (sous-section 2.6.4). Règle de rédaction : une ligne mathématique est annoncée par deux points et ne contient jamais de ponctuation.
- `outils/construction/apropos.py` : les pages « Présentation du cours », rédigées pour le site ; elles remplacent l’avant-propos du PDF. Chacune se termine par la liste des références citées dans le cours. `\lien{2.5}` y crée un lien vers la page dont le numéro **dans le PDF** est 2.5 (le lien affiche le numéro du site).
- `outils/construction/exercices_cours.py` : un court exercice corrigé après chaque rappel du chapitre 1 (liste `RAPPELS`, dans l’ordre des titres numérotés de chaque page).
- `outils/construction/exercices_fin.py` : les exercices corrigés de fin de page, qui reprennent toutes les notions de la page (dictionnaire `FIN`, indexé par le numéro de la page dans le PDF). Les énoncés sont écrits en LaTeX léger : `\(…\)` pour une formule dans le texte, `\[…\]` pour une ligne mathématique, une ligne vide entre deux paragraphes.
- `outils/construction/python_r.py` : l’équivalent Python (pandas, statsmodels, scipy, matplotlib) de chaque code R du chapitre « Apprendre à coder », dans l’ordre des encadrés ; un bouton R / Python dans l’encadré bascule de l’un à l’autre, et le choix est mémorisé d’une page à l’autre.
- `outils/construction/curriculum.py`, `INTROS` : la courte introduction des pages de chapitre ; `ANNEXE_REMPLACEE` et `ANNEXE_DEPLACEE` : ce que sont devenus les exercices de l’ancienne annexe A (voir ci-dessous).
- `outils/construction/convert.py`, liste `RETOUCHES` : passages du LaTeX retirés du site (aujourd’hui, une phrase de B.9.3 sur la notation du projet) ; `retouches_site.py` : remplacements littéraux appliqués au LaTeX pour le site seulement (titres de sous-sections, notes retirées, titre « Étude des Jeux olympiques de Tokyo de 2020 »)
- `outils/construction/ia_source.py` : lecture du LaTeX du cours d’intelligence artificielle (`ia/Introduction_IA.tex`) ; `RETOUCHES` applique les remarques de relecture, les encadrés sont convertis vers ceux du site, les QCM, les mises en pratique (`ia_exercices.py`, devenues exercices corrigés) et le glossaire (`glossaire_ia.py`) en sont extraits.
- Bibliographie : `BIBLIO` (`ia_source.py`), `biblio_ia1.py` (chapitre 1 de l’IA et étude des Jeux olympiques) et `biblio_cours.py` (économétrie, data mining) donnent, pour chaque référence, l’auteur cité, l’année, l’adresse de la source (DOI de préférence ; aucune pour un ouvrage sans source en ligne) et la référence complète. Dans le texte, `\citet{clé}` s’affiche « Auteur (année) » et `\citep{clé}` « (Auteur, année) », liés à la source ; `\citeforme{clé}{Durbin-Watson}` garde le nom d’un test (« Durbin-Watson (1950) ») et le lie à l’article d’origine. `biblio_cours.traiter` convertit les appels écrits en clair dans le LaTeX (« Durbin \& Watson (1950) », « test de White (1980) »), hors titres, codes et formules.
- `outils/construction/glossaire_enrichi.py` : définitions développées du glossaire (économétrie, data mining, économétrie appliquée), d’une longueur comparable à celles du cours d’intelligence artificielle ; elles remplacent les définitions courtes de `glossaire.py`. Sur une page d’IA, le glossaire en infobulle ne propose que les termes de l’IA et du data mining ; ailleurs, les termes de l’IA sont exclus.
- `outils/construction/ts/` : le chapitre 6 d’économétrie (séries temporelles, niveau M1), rédigé pour le site : `ts1.tex` à `ts4.tex` (lus par `convert.py` comme un chapitre du LaTeX), leur version anglaise `en/ts1.tex`… de même structure (`ts/aligner.py` en tire `i18n/en/eco-6.txt`), les points à retenir et questions (`ts_qcm.py`), les exercices de fin de page (`ts_exos.py`), les encarts, le glossaire et les titres des générateurs (`ts_misc.py`, traduits par `ts/gen_trad.py`). `python_ts.py` donne l’équivalent Python de ses codes R.
- `outils/construction/fiches/` : les conclusions des chapitres 2, 3 et 4, réécrites en fiches de révision (parties numérotées, tableaux des hypothèses et des tests, méthodes types, erreurs fréquentes) ; `convert.py` remplace le texte de la section « Conclusion » du LaTeX par `ficheK.tex`. La fiche du chapitre 5 (`fiche5.tex`) forme une section à part entière (5.4), insérée par `pages_site.py` ; celle du chapitre 6 est la section 6.6 de `ts/ts4.tex`. Version anglaise : `fiches/en/`, alignée par `fiches/aligner.py` (qui écrit `i18n/en/fiches.txt`) ; questions des fiches : `fiches/fiches_qcm.py`, traduites par `fiches/gen_trad.py`.
- `outils/construction/pages_site.py` : pages et chapitres rédigés pour le site et insérés dans les cours tirés du LaTeX (`convert.inserer_pages_site`). `AJOUTS` place une page après une page existante (identifiant à lettre ou à numéro libre, le numéro affiché étant recalculé) ; `FINS` ajoute un texte à la fin d’une page (la fiche de révision du chapitre 2 de data mining complète sa conclusion) ; `AJOUTS` accepte aussi le niveau `'section'`, qui crée une page de chapitre (B.2m, chapitre 2 de data mining) ; `SCISSIONS` rattache à cette nouvelle section les sous-sections qui la suivent ; `CHAPITRES` ajoute un chapitre entier (chapitres 3 et 4 d’économétrie appliquée).
- Cours d’intelligence artificielle : les encadrés « Ce qu’il faut retenir » du LaTeX quittent le fil du texte et deviennent la section « À retenir » en bas de page, une phrase par point, comme dans les autres cours (`render.synthese_vers_retenir`).
- `outils/construction/ia5/` : le chapitre 5 du cours d’intelligence artificielle (« Déployer un site via GitHub et Render »), rédigé pour le site aux niveaux de titre du site (`ch5.tex`, lu par `ia_source.chapitre('IA5')`, qui y ajoute la conclusion du cours, devenue la section 5.5) ; version anglaise `ia5/en/ch5.tex`, alignée par `ia5/aligner.py` (qui écrit `i18n/en/ia-5.txt`) ; questions de compréhension (`ia5_qcm.py`), glossaire et mises en pratique (`ia5_misc.py`), points « À retenir » des pages d’IA sans encadré de synthèse (`ia_retenir.py`), traduits par `ia5/gen_trad.py` (`i18n/en/donnees-ia5.txt`).
- `outils/construction/eco_parties.py` : les parties numérotées des pages longues du cours d’économétrie (chapitres 1 à 5), même principe que `dm_parties.py` ; `python3 eco_parties.py` écrit les traductions des titres (`i18n/en/eco-parties.txt`).
- `outils/construction/dm_parties.py` : les parties numérotées des pages du cours de data mining, placées avant les paragraphes repérés par leur début (`TITRES`, titres existants renommés dans `RENOMMER`) ; la construction s'arrête si une partie tombait dans un encadré, un énoncé ou une démonstration. `python3 dm_parties.py` écrit les traductions des titres (`i18n/en/dm-parties.txt`).
- `outils/construction/dm/` : les pages du cours de data mining rédigées pour le site : 1.1 « Préparation des données » (`preparation.tex`), 1.3 « Évaluer un modèle » (`evaluation.tex`), 1.4 « Régularisation : ridge, lasso et elastic net » (`regularisation.tex`), 1.5 « Le boosting » (`boosting.tex`), la page du chapitre 2 (`modeles.tex`), 2.1 « Les k plus proches voisins » (`knn.tex`), 2.2 « Analyse discriminante et classifieur bayésien naïf » (`discriminante.tex`), 7.5 « DBSCAN » (`dbscan.tex`), 7.3 « Quelques mots sur les k-means » (`kmeans.tex`, ajoutée par `convert.py` au chapitre de la classification), 7.4 « Indice de silhouette et règles d’association » (`silhouette.tex`) et les fiches de révision qui concluent chaque chapitre (`fiche0.tex` à `fiche6.tex`) ; versions anglaises dans `dm/en/`, alignées par `dm/aligner.py` (qui écrit `i18n/en/dm-site.txt`) ; données (questions, exercices, glossaire, codes Python) dans `dm_donnees.py`, traduites par `dm/gen_trad.py`.
- `outils/construction/ea/` : les chapitres 3 (« Données de panel et évaluation des politiques ») et 4 (« Méthodes quasi expérimentales », identifiants EA.4 et EA.4.1 à EA.4.5) du cours d’économétrie appliquée, rédigés pour le site (`ea3.tex` et `ea4.tex`, insérés par `pages_site.CHAPITRES`), leurs versions anglaises dans `ea/en/` (alignée par `ea/aligner.py`, qui écrit `i18n/en/ea-site.txt`), et ses données (`ea_donnees.py` : points à retenir, questions, exercices, glossaire et codes Python, traduits par `ea/gen_trad.py`). Les résultats cités viennent de R (packages AER, plm, lmtest, sandwich, MatchIt, quadprog) ; les codes Python utilisent statsmodels et linearmodels.
- `outils/construction/cp/` : le chapitre 7 d’économétrie (« Compléments » : régression de Poisson, modèles Tobit et de Heckman, logit multinomial et ordonné, régression quantile, bootstrap), rédigé pour le site (`cp7.tex`, lu par `convert.py` comme un chapitre du LaTeX), sa version anglaise `cp/en/cp7.tex` (alignée par `cp/aligner.py`, qui écrit `i18n/en/eco-7.txt`) et ses données (`cp_donnees.py`, traduites par `cp/gen_trad.py`).
- `outils/construction/plus/` : les ajouts rédigés pour des pages existantes ou insérés comme pages (distance de Cook en 3.2.3 : `cook.tex` ; méthode des moments généralisés, page 5.2.4 : `gmm.tex` ; fiches de révision des chapitres 1 à 4 de l’intelligence artificielle, `fiche_ia1.tex` à `fiche_ia4.tex`, et des chapitres 1 et 2 de l’économétrie appliquée, `fiche_ea1.tex` et `fiche_ea2.tex`), alignés par `plus/aligner.py`, et leurs données (`plus_donnees.py` : points à retenir, questions, exercices, glossaire et codes Python, traduits par `plus/gen_trad.py`). Les tests de Jarque-Bera (4.1.3) et RESET (4.2.3) et la régression lasso (3.6.3) sont insérés dans le texte du LaTeX par `retouches_site.py`.
- Fiches de révision : chaque chapitre de chaque cours se conclut par une fiche (« À retenir » en tête, notions, méthode type, erreurs fréquentes) ; celle du chapitre 3 d’économétrie appliquée est la dernière sous-section de `ea/ea3.tex`, celle du chapitre 7 d’économétrie la section 7.3 de `cp/cp7.tex`. La fiche 1.4 d’économétrie appliquée reprend, en méthode type en douze étapes, l’encadré « Ce qu’il faut retenir du chapitre » de la page 1.3, que `convert.RETOUCHES` retire du LaTeX.
- `outils/construction/ia5/ia_exos_plus2.py` : exercices corrigés supplémentaires du cours d’intelligence artificielle (un ou deux par page des chapitres 1 à 5).
- Cours d’intelligence artificielle, chapitres 1 à 4 : questions ajoutées (`ia5/ia_qcm_plus.py`) et exercices corrigés (`ia5/ia_exos_plus.py`), traduits par `ia5/gen_trad.py`.
- `outils/construction/ia_parties.py` : les parties numérotées (`\subsubsection`) ajoutées dans les pages du cours d’intelligence artificielle, placées avant les paragraphes repérés par leur début (`TITRES`), et la coupure des paragraphes trop longs entre deux phrases. Les coupures et leurs traductions sont calculées une fois pour toutes par `ia_parties_trad.py` (fichiers `ia_parties.json` et `i18n/en/ia-parties.txt`), à relancer seulement si le LaTeX de l’IA change, sur une construction faite sans `ia_parties.json`.
- `outils/construction/ia_qcm.py` : répartition des QCM du cours d’intelligence artificielle, placés en fin de section dans le LaTeX, entre les pages de la section selon la notion interrogée.
- Typologie des exercices (page Exercices) : « Problème » (générateur d’énoncés tirés au hasard), « Entraînement », « Compréhension » et « Exercices » (exercices corrigés).
- `assets/js/flash.js` : les exercices d’entraînement ; pour en ajouter un, copiez un bloc `T['…'] = { titre, gen }` et ajoutez son identifiant dans `FLASH` de `curriculum.py`.
- `assets/js/figures.js` : les figures interactives. Elles sont placées dans le fil du texte : `FIG_PLACE` (dans `render.py`) indique, pour chaque page et chaque figure, après quel paragraphe (`('p', 3)` : après le troisième paragraphe), quelle liste, quel énoncé (`'div.enonce'`) ou quelle démonstration (`'details'`) elle vient ; sans règle, la figure se place à la fin du texte du cours. Une règle à trois éléments, `('p', 2, 'apres-formule')`, place la figure juste après la formule centrée qui ouvre le paragraphe, coupé en deux. Le repérage est structurel, donc le même en français et en anglais.
- Ponctuation : une virgule, un point, un point-virgule ou une parenthèse ne commence jamais une ligne après une formule en ligne, et une parenthèse ouvrante ne reste jamais seule en fin de ligne avant une formule (`render.colle_ponctuation` pour les pages, `ECO.tex` dans `stats.js` pour les entraînements). `Var` et `Cov` s’écrivent toujours en gras (`\text{\textbf{Var}}` sur le site, `\textbf{Var}` dans les générateurs).
- Lecture sur téléphone : aucune page ne déborde horizontalement. Les formules en ligne trop larges pour la colonne reçoivent la classe `trop-large` (`site.js`) et défilent dans leur propre bande ; les formules centrées et les tableaux défilent dans leur cadre ; les adresses et les codes longs se coupent (`site.css`).
- `assets/js/tables-stat.js` : lecture des tables statistiques de l’annexe au clic sur une cellule (une paire de cellules d_L, d_U pour Durbin-Watson) ; la phrase de lecture s’affiche sous la table et reste visible en bas de l’écran pendant qu’on parcourt la table.
- `outils/construction/render.py`, `criteres_backtest` : la grille d’évaluation d’un backtest (Économétrie appliquée 2.3.3) est présentée en tables, une par catégorie, avec la cotation (+++ … −−−) en pastilles de couleur et une légende ; le LaTeX n’est pas modifié.

Après chaque construction, `versionner_assets.py` ajoute aux feuilles de style et aux scripts une empreinte de leur contenu (`site.css?v=…`) : après une mise à jour, le navigateur recharge les fichiers modifiés au lieu de garder l’ancienne version en cache.

Après une modification de ces fichiers Python, relancez simplement `python3 build.py` dans `outils/construction` (les étapes 1 à 4 ne sont nécessaires que si le LaTeX a changé).

## Corrections du LaTeX

Le site est construit à partir d’une copie corrigée du LaTeX. Les 321 corrections (coquilles, accords, indices de sommation, hypothèses, formules, codes R et conclusions inexactes, ainsi que la table de Durbin-Watson au niveau de 10 %) sont listées dans `outils/construction/corrections.py`, chacune avec son motif ; le détail lisible est dans `CORRECTIONS.md`, livré avec le dossier `05_chapitres` corrigé.

- Si vous remplacez votre dossier `05_chapitres` par la version corrigée, il n’y a plus rien à faire : la construction lit directement vos fichiers.
- Si vous préférez garder vos fichiers d’origine, `python3 appliquer_corrections.py SOURCE DESTINATION` (dans `outils/construction`) en produit une copie corrigée, avec `CORRECTIONS.md` ; indiquez alors `DESTINATION` comme `SRC` dans `config.py`. `python3 appliquer_corrections.py --verifier` dit si chaque correction trouve encore son texte dans `SRC` (sur un LaTeX déjà corrigé, toutes sont « introuvables », ce qui est normal).

## Version anglaise

La version anglaise est construite à partir du même LaTeX : chaque paragraphe est remplacé par sa traduction au moment de la conversion. Tout se trouve dans `outils/construction/i18n/` :

- `en/*.txt` : les traductions du cours (une entrée `@@ clé` par paragraphe, la clé étant l’empreinte du paragraphe français ; les formules et les commandes sont masquées par des jetons `⟨1⟩`, `⟨2⟩`… à recopier tels quels) et des données (`en/donnees-*.txt` : points à retenir, questions, glossaire, exercices, programme) ;
- `en/ui.dico` (interface), `en/maths.dico` (textes des formules), `en/code.dico` (commentaires et libellés des codes R et Python), `en/dessins.dico` (étiquettes des dessins TikZ), `en/js.dico` (textes des entraînements et des figures interactives) : une entrée `français ⟶ anglais` par ligne ;
- `decoupe.py` (découpage en paragraphes), `traduire.py` (traduction des pages), `donnees.py` (traduction des données), `js_en.py` (version anglaise de `flash.js` et `figures.js`).

Si le LaTeX change, un paragraphe modifié n’a plus de traduction : il reste en français dans la version anglaise et apparaît dans `work_en/traductions_manquantes.txt`. Pour compléter :

```
cd outils/construction
python3 i18n/extraire.py             # écrit i18n/source/<lot>.txt : les paragraphes sans traduction
python3 i18n/extraire_donnees.py     # idem pour les données
python3 i18n/verifier.py             # contrôle les traductions (jetons, commandes, nombres)
```

Ajoutez les traductions dans un fichier `i18n/en/<nom>.txt`, au même format, puis relancez `sh construire_en.sh`. Dans les traductions du cours, les nombres sont recopiés à la française (`0,5`, `10~000`) : la conversion en écriture anglaise est automatique.

Les générateurs d’exercices sont communs aux deux langues : la version anglaise les ouvre avec `?lang=en`. Les générateurs du chapitre 6 (`econ16` à `econ18`) reprennent la structure d’`econ15` : un énoncé en trois questions, chacune divisée en sous-questions, et un corrigé complet dans les deux langues. Le générateur `ia1` (coût et dimensionnement d’un service d’IA générative : tokens, mémoire d’un modèle quantifié, seuil de rentabilité d’une solution locale, fiabilité d’une chaîne d’étapes) est rattaché à la page 3.1.2 du cours d’intelligence artificielle (identifiant IA3.1.2). Trois générateurs suivent la même structure : `econ19` (choisir et interpréter un modèle du chapitre 7 : comptage, censure, sélection, choix multinomial ou ordonné ; page 7.3), `ea1` (données de panel et méthodes quasi expérimentales : effets fixes, doubles différences, estimateur de Wald, discontinuité ; page 4.5 d’économétrie appliquée) et `dm6` (apprentissage supervisé : matrice de confusion, k plus proches voisins, classifieur bayésien naïf, régularisation ; page 1.3 de data mining). Leurs sources sont dans `generateurs-src/site/`.

## Numérotation

- **Économétrie** : chapitres 1 à 5, sections et sous-sections comme dans le PDF, puis les chapitres 6 (séries temporelles) et 7 (compléments) rédigés pour le site ; les titres de paragraphe non numérotés du LaTeX sont numérotés à la suite (1.2.1.1, 1.2.1.2…). Les énoncés (définitions, théorèmes, propositions…) sont numérotés de 1 à 90 sur l’ensemble du cours. Les tables statistiques (annexe C du PDF) forment une annexe sans numéro.
- **Intelligence artificielle** : la partie B.1 du PDF devient le chapitre 1 (avec l’avant-propos du LaTeX de l’IA en 1.3) ; les trois sections du LaTeX « Introduction à l’IA » deviennent les chapitres 2 à 4 (identifiants internes IA2, IA3, IA4).
- **Data mining** : les parties B.2 à B.7 du PDF deviennent les chapitres 1 à 7 ; la partie B.2 est coupée en deux chapitres, « Fondements du machine learning supervisé » (B.2) et « Les principaux modèles de machine learning supervisés » (B.2m), et les chapitres sont numérotés dans l’ordre de leurs pages ; énoncés numérotés à la suite.
- **Économétrie appliquée** : la partie A.5 du PDF (apprendre à coder) devient le chapitre 1, augmenté d’un exercice complet en R ou en Python (1.4) ; la partie B.9 (trading algorithmique) devient le chapitre 2 ; les chapitres 3 et 4, rédigés pour le site, ont pour identifiants internes EA.3, EA.3.1 à EA.3.4, EA.4 et EA.4.1 à EA.4.5.
- Partout, les numéros de page du PDF restent les identifiants internes (`curriculum.py`, `comprehension.py`, `exercices_fin.py`…) ; seul l’affichage change.
- Compléments de cours (`complements_cours.tex`) : un bloc `\apres{x.y.z}` insère ses sous-sections après la sous-section x.y.z. Placées en fin de section, elles prennent les numéros suivants (4.2.4…) ; placées au milieu d’une section, elles reçoivent un identifiant à lettre (1.3.1a, 1.3.1b…, ou 1.4.0a en tête de section) et toute la section est renumérotée à l’affichage. `\apres{3.9.0}` remplit une section créée par `retouches_site.py` (3.9 « Les modèles logit et probit » ; la conclusion du chapitre 3 devient 3.10).
- Chapitre 1 : notions ajoutées (suites et séries, étude de fonction, calcul différentiel et intégral, différentielle totale et statique comparative, statistiques descriptives, lois usuelles, statistiques inférentielles), plus des paragraphes insérés par `retouches_ch1.py` (limites et monotonie, théorème de convolution, conditionnement par une variable aléatoire, loi des grands nombres et théorème central limite).

## Ancienne annexe A

L’annexe A (exercices corrigés) n’existe plus en tant que telle. Les exercices déjà disponibles sous forme de générateur sont remplacés par ce générateur, placé en bas de la page du cours correspondante (`ANNEXE_REMPLACEE` : A.1.1 → econ1, A.1.2 → econ9, A.1.3 → econ4, A.1.4 → econ5, A.2.4 → econ13, A.2.5 → econ10, A.3.1 → econ3, A.3.2 et A.3.3 → econ2, A.3.4 → econ15, A.3.5 → econ14, A.3.6 → econ11, A.4.1 et A.4.2 → econ6, A.4.3 → econ8, A.4.4 → econ12, A.4.5 et A.4.6 → econ7) ; un renvoi peut fixer la seed qui reproduit l’énoncé d’origine (`GRAINE_RENVOI` : A.1.1 → seed 1, ventes d’engrais). Les exercices sans générateur sont placés, avec leur corrigé, dans la section « Exercices » en bas de la page dont ils mettent en œuvre les notions (`ANNEXE_DEPLACEE` : A.2.1 → 3.1.3, A.2.2 → 3.7.3, A.2.3 → 3.7.2) ; `ECLATER` présente A.2.2 comme deux exercices, un par intertitre. Au plus un générateur par page : chain ladder (econ5) en 3.7.1, données agrégées (econ13) en 3.5.2, commenter une table de régression (econ6) en 4.2.5.

## Points à reprendre dans le LaTeX

- Cinq figures de l’annexe B (AFC et ACM) manquaient dans l’archive et ne s’affichent pas non plus dans le PDF : `02_r/afc_scree`, `02_r/afc_biplot`, `02_r/acm_mod`, `02_r/acm_eta2`, `02_r/acm_ind`. Elles ont été produites en exécutant le code R du cours (FactoMineR, factoextra) ; les valeurs obtenues coïncident avec celles du texte. Les PDF sont dans `outils/figures-r/` : copiez-les dans votre dossier `02_r/` pour qu’ils apparaissent aussi dans le PDF du cours.

## Licences

Contenu pédagogique : tous droits réservés à l’auteur. KaTeX : MIT. Inter et Source Serif 4 : SIL Open Font License.
