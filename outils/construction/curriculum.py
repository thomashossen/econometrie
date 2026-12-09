"""Programme, générateurs, exercices flash et figures : tout ce qui ne vient pas du LaTeX."""

COURSES = {
    'econometrie': dict(titre='Économétrie', dossier='econometrie',
                        desc='Régression linéaire simple et multiple, moindres carrés, tests statistiques. Rappels mathématiques au chapitre 1, cœur du programme aux chapitres 2 à 5, théorie asymptotique, séries temporelles et compléments de niveau M1 aux chapitres 6 à 8.'),
    'intelligence-artificielle': dict(titre='Intelligence artificielle', dossier='intelligence-artificielle',
                                      desc='Ce que recouvre l’IA, puis l’IA générative en pratique : choisir un modèle, en maîtriser le coût et la gouvernance, l’exécuter en local, rédiger ses invites, bâtir une application en Python et concevoir des agents.'),
    'data-mining': dict(titre='Data mining', dossier='data-mining',
                        desc='Apprentissage supervisé (préparation et évaluation, régularisation, boosting, k plus proches voisins, analyse discriminante, Bayes naïf, arbres de décision, forêts aléatoires, machines à support vectoriel, réseaux de neurones), analyse de la variance, puis méthodes d’analyse des données : ACP, AFC, ACM et classification non supervisée (CAH, k-means, DBSCAN).'),
    'econometrie-appliquee': dict(titre='Économétrie appliquée', dossier='econometrie-appliquee',
                                  desc='Programmer en R et en Python pour l’économétrie (prise en main, régressions, étude complète), application de l’intelligence artificielle à la bourse, puis données de panel et évaluation des politiques : effets fixes, effets aléatoires, doubles différences, variables instrumentales, régression sur discontinuité, appariement et contrôle synthétique.'),
}

# Chapitres hors programme de L3 (affichés en gris dans le plan, avec la mention « M1 »)
HORS_PROGRAMME = {'5', '6', '7'}

# Ancienne annexe A (exercices) : supprimée.
# - Les exercices qui existent aussi sur le site d'exercices sont remplacés par le générateur
#   correspondant, intégré à la page de cours pertinente (renvois du LaTeX redirigés vers lui).
# - Les autres sont placés à la fin de la page de cours dont ils relèvent.
ANNEXE_REMPLACEE = {'A.1.1': 'econ1', 'A.1.2': 'econ9', 'A.1.3': 'econ4', 'A.1.4': 'econ5',
                    'A.2.4': 'econ13', 'A.2.5': 'econ10', 'A.3.1': 'econ3', 'A.3.2': 'econ2', 'A.3.3': 'econ2',
                    'A.3.4': 'econ15', 'A.3.5': 'econ14', 'A.3.6': 'econ11', 'A.4.1': 'econ6', 'A.4.2': 'econ6',
                    'A.4.3': 'econ8', 'A.4.4': 'econ12', 'A.4.5': 'econ7', 'A.4.6': 'econ7'}
# (A.1.1 à A.1.3 sont des énoncés des générateurs du CC1 : engrais -> econ1, revenu et consommation ->
#  econ9, magnétoscopes -> econ4 ; les renvois du chapitre 3 et du chapitre de R mènent au générateur.)
# Le QCM de révision de data mining (B.8.8) est éclaté en questions de compréhension (comprehension.py).
ANNEXE_DEPLACEE = {'A.2.1': '3.1.3', 'A.2.2': '3.7.3', 'A.2.3': '3.7.2'}
# Renvoi vers un exercice remplacé par un générateur : seed qui reproduit l'énoncé d'origine
# (A.1.1, ventes d'engrais : seed 1 du générateur econ1)
GRAINE_RENVOI = {'A.1.1': 1}
# Exercices déplacés présentés comme plusieurs exercices, un par intertitre
ECLATER = {'A.2.2'}
ACQUIS = {'1'}

# ---------------------------------------------------------------------------
# Générateurs du site d'exercices (copiés dans generateurs/)
# page : numéro de la page de cours où le générateur est intégré en entier
# ---------------------------------------------------------------------------
GENERATEURS = {
    'econ9': dict(titre='Ajustement linéaire simple sur petit échantillon', cours='econometrie', chap='2', page='2.5.1',
                  epreuves=['CC1'], notions='Corrélation linéaire, estimateurs des MCO, résidus, analyse de la variance, R², estimateur de σ²'),
    'econ1': dict(titre='Modèle de régression linéaire simple', cours='econometrie', chap='2', page='2.6.3',
                  epreuves=['CC1'], notions='Estimateurs des MCO, R², variance estimée de b̂, prévision, modèle en logarithme'),
    'econ4': dict(titre='Le modèle logistique', cours='econometrie', chap='2', page='2.6.4',
                  epreuves=['CC1'], notions='Linéarisation, MCO sur la variable transformée, SCE et SCT, prévision'),
    'econ2': dict(titre='Modèle de régression linéaire multiple', cours='econometrie', chap='3', page='3.2.2', q='1-5',
                  epreuves=['CC1'], portee='Questions 1 à 5 au CC1', notions='Matrice XᵀX, corrélation entre régresseurs, moyenne de Y, SCE, SCT, R²'),
    'econ13': dict(titre='Données agrégées et hétéroscédasticité', cours='econometrie', chap='3', page='3.5.2',
                   epreuves=['CC2'], notions='Écriture matricielle, moindres carrés généralisés, moindres carrés pondérés, estimateur BLUE'),
    'econ3': dict(titre='Tests d’hypothèses', cours='econometrie', chap='4', page='4.2.2',
                  epreuves=['CC2'], notions='Tests de Student unilatéraux et bilatéraux, test d’une combinaison linéaire de coefficients'),
    'econ6': dict(titre='Commenter une table de régression', cours='econometrie', chap='4', page='4.2.5',
                  epreuves=['CC2'], notions='Hypothèses de Gauss-Markov, R² ajusté, test de Fisher global, intervalle de confiance, interaction'),
    'econ8': dict(titre='Comparaison de modèles emboîtés', cours='econometrie', chap='4', page='4.2.3',
                  epreuves=['CC2'], notions='Qualité de l’estimation, intervalle de confiance, test de Fisher sur un sous-ensemble, élasticité aux moyennes'),
    'econ7': dict(titre='Problème d’économétrie', cours='econometrie', chap='4', page='4.6',
                  epreuves=['Examen final'], notions='Forme matricielle, absence de biais, Fisher, Durbin-Watson, Chow, White, moindres carrés pondérés'),
    'econ10': dict(titre='Modèle logit et rapport de cotes', cours='econometrie', chap='3', page='3.9.1',
                   epreuves=[], notions='Modèle logit, rapport de cotes, effets marginaux'),
    'econ15': dict(titre='Test de Chow de changement structurel', cours='econometrie', chap='4', page='4.2.4',
                   epreuves=[], notions='Test de Fisher, modèle contraint et non contraint, rupture structurelle'),
    'econ14': dict(titre='Régressions apparemment indépendantes (SUR)', cours='econometrie', chap='5', page='5.3.2c',
                   epreuves=[], notions='Moindres carrés généralisés, systèmes d’équations'),
    'econ11': dict(titre='Endogénéité et variables instrumentales', cours='econometrie', chap='5', page='5.2.2',
                   epreuves=[], notions='Endogénéité, variables instrumentales, doubles moindres carrés'),
    'econ5': dict(titre='Le modèle chain ladder', cours='econometrie', chap='3', page='3.7.1',
                  epreuves=[], notions='Triangle de liquidation, coefficients de développement, provisions'),
    'econ12': dict(titre='Problème d’économétrie appliquée avec R ou Python', cours='econometrie-appliquee', chap='A.5', page='A.5.4',
                   epreuves=[], notions='Lecture de sorties R ou Python, diagnostics, tests',
                   intro=["Cet exercice reprend toute la démarche de ce chapitre sur un jeu de données simulé : importation et description "
                          "des données, estimation d'un modèle linéaire par les moindres carrés ordinaires, vérification des hypothèses de "
                          "Gauss-Markov (normalité, autocorrélation et homoscédasticité des résidus, multicolinéarité), tests de "
                          "significativité, puis interprétation des coefficients et prévision.",
                          "Le corrigé peut être affiché en R ou en Python : l'énoncé et les données restent les mêmes, seul le code change. "
                          "Chaque énoncé est repéré par sa seed, inscrite dans l'adresse de la page : il suffit de la conserver pour "
                          "retrouver exactement les mêmes données."]),
    'econ16': dict(titre='Processus autorégressif d’ordre 2 : identification, estimation et prévision', cours='econometrie', chap='6', page='6.2.5',
                   epreuves=[], notions='Équations de Yule-Walker, autocorrélations simples et partielles, critères d’information, prévision'),
    'econ17': dict(titre='Racine unitaire, cointégration et modèle à correction d’erreur', cours='econometrie', chap='6', page='6.4.2',
                   epreuves=[], notions='Tests de Dickey-Fuller, régression fallacieuse, test d’Engle et Granger, modèle à correction d’erreur'),
    'econ18': dict(titre='Volatilité conditionnelle : modèles ARCH et GARCH, valeur en risque', cours='econometrie', chap='6', page='6.5.2',
                   epreuves=[], notions='Faits stylisés, modèles ARCH et GARCH, prévision de la volatilité, valeur en risque, contrôle a posteriori'),
    'ia1': dict(titre='Coût et dimensionnement d’un service d’IA générative', cours='intelligence-artificielle', chap='3', page='IA3.1.2',
                epreuves=[], notions='Tokens et tarification, mémoire d’un modèle quantifié, coût d’une solution locale, seuil de rentabilité, fiabilité d’une chaîne d’étapes'),
    'ia2': dict(titre='Qualifier un système d’IA, calculer une amende, mesurer l’équité', cours='intelligence-artificielle', chap='IAR', page='IAR.4',
                epreuves=[], notions='Niveaux de risque du règlement sur l’IA, fournisseur et déployeur, calendrier, plafonds des amendes, ratio d’impact disparate, égalité des chances et parité prédictive'),
    'econ19': dict(titre='Comptages, censure et choix discrets', cours='econometrie', chap='7', page='7.5',
                   epreuves=[], notions='Régression de Poisson et surdispersion, modèle Tobit, logit ordonné, logit multinomial et indépendance des alternatives non pertinentes'),
    'ea1': dict(titre='Évaluer une politique publique', cours='econometrie-appliquee', chap='EA.4', page='EA.4.5',
                epreuves=[], notions='Doubles différences, effets fixes et différences premières, estimateur de Wald, régression sur discontinuité floue'),
    'dm6': dict(titre='Évaluer et comparer des méthodes de classement', cours='data-mining', chap='B', page='B.2.1a',
                epreuves=[], notions='Matrice de confusion, accuracy, precision, recall, specificity, AUC, k plus proches voisins, indice de Gini'),
    # le générateur de l'ANOVA (dm1.html) sert deux problèmes : type 1 (un facteur) et type 2 (deux facteurs),
    # chacun en fin de sa section ; pages_common.py écrit generateurs/dm1b.html à partir de dm1.html
    'dm1': dict(titre='Analyse de la variance à un facteur', cours='data-mining', chap='B', page='B.3.1', type=1,
                epreuves=[], notions='ANOVA à un facteur, Levene, Shapiro-Wilk, Tukey'),
    'dm1b': dict(titre='Analyse de la variance à deux facteurs', cours='data-mining', chap='B', page='B.3.2', source='dm1', type=2,
                 epreuves=['Data mining (années paires)'], notions='ANOVA à deux facteurs, effets principaux et interaction'),
    'dm2': dict(titre='Analyse en composantes principales (ACP)', cours='data-mining', chap='B', page='B.4.5',
                epreuves=['Data mining (années paires)'], notions='Centrage et réduction, diagonalisation, composantes principales, projection'),
    'dm4': dict(titre='Analyse factorielle des correspondances (AFC)', cours='data-mining', chap='B', page='B.5.5',
                epreuves=['Data mining (années impaires)'], notions='Profils, distance du χ², valeurs propres, relations de transition, contributions, cos²'),
    'dm3': dict(titre='Classification ascendante hiérarchique (CAH)', cours='data-mining', chap='B', page='B.7.3',
                epreuves=['Data mining (années impaires)'], notions='Distance de Ward, inertie inter-classes, dendrogramme'),
    'dm5': dict(titre='Analyse des correspondances multiples (ACM)', cours='data-mining', chap='B', page='B.6.5',
                epreuves=[], notions='Tableau disjonctif complet, tableau de Burt, corrections de Benzécri'),
}

# Pages du cours -> exercices d'examen qui mobilisent la notion (colonne de droite)
DANS_LES_SUJETS = {
    '2.2.2': ['econ9', 'econ1', 'econ4'],
    '2.2.3': ['econ9', 'econ1'],
    '2.3.2': ['econ9', 'econ4', 'econ2'],
    '2.3.3': ['econ9', 'econ1'],
    '2.4.2': ['econ7'],
    '2.5.1': ['econ9', 'econ1'],
    '2.5.2': ['econ1'],
    '2.6.2': ['A.2.3'],
    '2.6.3': ['econ1', 'econ4'],
    '2.6.4': ['econ4'],
    '3.7.4': ['econ8'],
    '3.9.1': ['econ10'], '3.9.3': ['econ10'], '3.9.4': ['econ10'],
    '3.2.1': ['econ2', 'econ7'],
    '3.2.2': ['econ2', 'econ7'],
    '3.3.1': ['econ7'],
    '3.3.2': ['econ7'],
    '3.4.1': ['econ7', 'econ2'],
    '3.5.1': ['econ13', 'econ7'],
    '3.5.2': ['econ13', 'econ7'],
    '3.5.3': ['econ7'],
    '3.7.2': ['econ6', 'econ8'],
    '3.7.3': ['econ6', 'econ8'],
    '3.8.1': ['econ6'],
    '4.1.2': ['econ6', 'econ3'],
    '4.2.2': ['econ3', 'econ6', 'econ8', 'econ7'],
    '4.2.3': ['econ6', 'econ8', 'econ7', 'econ2'],
    '4.2.4': ['econ15', 'econ7'],
    '4.4.4': ['econ7'],
    '4.3.1': ['econ7'],
    '4.4.3': ['econ7'],
    'B.3.1': ['dm1'], 'B.3.2': ['dm1b'],
    'B.4.1': ['dm2'], 'B.4.2': ['dm2'], 'B.4.3': ['dm2'], 'B.4.4': ['dm2'], 'B.4.4p1': ['dm2'], 'B.4.4p2': ['dm2'], 'B.4.4p3': ['dm2'],
    'B.5.1': ['dm4'], 'B.5.2': ['dm4'], 'B.5.3': ['dm4'], 'B.5.4': ['dm4'],
    'B.6.4': ['dm5'],
    'B.7.2': ['dm3'], 'B.7.3': ['dm3'],
}

# Exercices flash (moteur assets/js/flash.js) placés en fin de page
FLASH = {
    '1.2.1': ['produit-matrices', 'inverse-2x2', 'determinant-3x3'],
    '1.2.2': ['valeurs-propres-sym', 'vecteur-propre-sym'],
    '1.3.2': ['derivees-partielles'],
    '1.3.3': ['optimum-quadratique'],
    '1.4.2': ['esperance-variance-lineaire', 'koenig-huygens'],
    '2.2.1': ['moments-empiriques'],
    '2.2.2': ['mco-moments', 'mco-sommes'],
    '2.3.2': ['r2-sce-sct'],
    '2.3.3': ['r2-correlation'],
    '2.5.1': ['sigma2-chapeau'],
    '2.5.2': ['variance-b'],
    '2.6.2': ['changement-unites'],
    '2.6.3': ['elasticite-loglog', 'semi-elasticite'],
    '3.2.1': ['xtx-petit'],
    '3.7.2': ['effet-marginal-quadratique'],
    '3.7.3': ['r2-ajuste'],
    '4.2.2': ['student-decision', 'intervalle-confiance'],
    '4.2.3': ['fisher-r2', 'fisher-scr'],
    '4.3.1': ['durbin-watson'],
    'B.4.1': ['centrer-reduire'],
    'B.5.1': ['chi2-independance'],
    'B.7.2': ['distance-ward'],
    '6.1.4': ['ljung-box'],
    '6.2.1': ['ma1-acf'],
    '6.2.2': ['ar1-moments', 'yule-walker-ar2'],
    '6.2.3': ['arma11-moments'],
    '6.2.5': ['prevision-ar1'],
    '6.3.2': ['dickey-fuller'],
    '6.3.3': ['prevision-marche'],
    '6.4.2': ['demi-vie-mce'],
    '6.5.1': ['arch1-kurtosis'],
    '6.5.2': ['garch-variance'],
    'B.2.0': ['imputation-tukey'],
    'B.2.1a': ['matrice-confusion'],
    'B.2.1b': ['adaboost-poids'],
    'B.2.2': ['gini-decoupage'],
    'B.2.1kp1': ['knn-vote'],
    'B.7.4a': ['support-lift', 'silhouette'],
    'B.4.2': ['acp-inertie'],
    '7.1.1': ['poisson-taux'],
    '7.1.2': ['tobit-effet'],
    'EA.3.3': ['doubles-differences'],
    'EA.3.2': ['hausman-simple'],
    'EA.5.2': ['glissement-annuel'],
    'EA.5.3': ['spread-carnet'],
    'EA.4.1': ['wald-late'],
    'EA.4.4': ['synthetique-poids'],
    'IA2.2.1': ['cout-requete'],
    'IA3.1.3': ['memoire-poids'],
    'IA2.3.1': ['softmax-temp'],
    'IA4.3.1': ['fiabilite-etapes'],
    'IA3.3.1': ['cosinus-vecteurs'],
    'IA5.1.2': ['minutes-actions'],
    '4.1.3': ['jarque-bera'],
    # data mining : ANOVA, AFC et ACM (décembre 2026)
    'B.3.1p2': ['anova-simple'], 'B.3.1p3': ['anova-tableau'], 'B.3.2p2': ['anova-deux-facteurs'],
    'B.5.1p3': ['v-cramer'], 'B.5.2p1': ['profil-ligne'], 'B.5.2p2': ['distance-khi2'], 'B.5.2p4': ['inertie-afc'],
    'B.5.4p1': ['contribution-afc'], 'B.6.2': ['acm-inertie'], 'B.6.3': ['benzecri'], 'B.6.4p1': ['acm-eta2'],
    'IAF.2.1': ['attention-poids'],
    'IAF.2.2': ['parametres-transformer'],
    'IAF.3.1': ['perplexite'],
    'IAF.3.3': ['softmax-temp'],
    'IAR.1.2': ['equite-metriques'],
    '5.1.1': ['erreur-mesure'], '5.1.4': ['biais-omission'], '5.2.2b': ['estimateur-vi'], '5.2.2c': ['premier-etage'],
    '5.3.1': ['mv-bernoulli'], '5.3.2c': ['wald-egalite'],
    'A.5.1p3': ['stats-descriptives'], 'A.5.2p1': ['lecture-sortie'], 'A.5.2p4': ['rendements-log'],
    'B.9.1p1': ['bandes-bollinger'], 'B.9.1p3': ['rsi'], 'B.9.2p2': ['break-even-frais'], 'B.9.3p1': ['var-gaussienne'],
    'IAR.2.4': ['amende-ai-act'],
    '3.6.3': ['lasso-seuil'],
    '7.1.4': ['logit-ordonne'],
    'B.2.1l': ['bayes-naif'],
    'B.7.4b': ['dbscan-points'],
}

# Figures interactives (assets/js/figures.js)
FIGURES = {
    'B.2.4i': ['dependance-partielle'],
    '1.2.1': ['matrice-aire'],
    '1.3.1b': ['derivee-tangente'],
    '1.4.2a': ['lois-usuelles'],
    '5.2.1': ['mco-convergence'],
    '5.2.2': ['vi-biais'],
    '7.1.1': ['poisson-surdispersion'],
    '7.1.2': ['tobit-censure'],
    '7.1.3': ['heckman-selection'],
    '7.1.4': ['logit-ordonne-seuils'],
    '7.2.1': ['perte-quantile', 'quantile-droites'],
    '7.2.2': ['bootstrap-tirages'],
    'B.2.1kp2': ['knn-frontiere'],
    'B.2.2': ['arbre-decoupage'],
    'B.2.3': ['svm-marge'],
    'B.2.4': ['neurone'],
    'B.5.1': ['afc-ecart'],
    'B.6.1': ['acm-disjonctif'],
    'EA.3.1': ['panel-heterogeneite'],
    'EA.3.2': ['panel-quasi-centrage'],
    'EA.3.3': ['tendances-paralleles'],
    'EA.3.4': ['etude-evenement'],
    'EA.4.1': ['complieurs'],
    'EA.4.2': ['rdd-fenetre'],
    'EA.4.3': ['score-propension'],
    'EA.4.4': ['controle-synthetique'],
    'IA4.3.1': ['agent-fiabilite'],
    'IA2.1.2': ['fenetre-contexte'],
    'IA5.1.3': ['deploiement'],
    'IAF.2.1': ['attention'],
    'IAF.1.2': ['plongements'],
    'B.2.1rp2': ['penalisation'],
    'B.7.4b': ['dbscan'],
    '1.4.3': ['tlc'],
    '2.2.2': ['mco-carres'],
    '2.2.3': ['point-influent'],
    '2.3.3': ['r2-nuage'],
    '2.4.3': ['gauss-markov'],
    '3.1.1': ['biais-omission'],
    '2.3.1': ['projection'],
    '3.5.2': ['mcp'],
    '2.1.3': ['hetero-3d'],
    '3.5.3': ['autocorrelation', 'formes-series'],
    '3.6.1': ['multicolinearite'],
    '3.6.3': ['ridge'],
    '3.7.3': ['r2-ajuste'],
    '3.1.2': ['plan-regression'],
    'IAR.1.2': ['equite-seuils'], 'IAR.2.1': ['calendrier-ai-act'], 'IAR.2.3': ['seuil-calcul'],
    'B.3.2p1': ['anova-interaction'], 'B.4.4p1': ['acp-eboulis'], 'B.5.2p1': ['afc-triangle'], 'B.6.3': ['acm-valeurs-propres'], '3.2.3': ['levier-mahalanobis'], '3.7.2': ['frisch-waugh'], '3.7.4': ['criteres-information'],
    '3.8.2': ['diff-in-diff'],
    '3.8.3': ['logit-mpl'],
    '4.1.1': ['loi-normale'],
    '4.1.2': ['ic-couverture'],
    '4.2.2': ['test-student'],
    '4.2.3': ['test-fisher'],
    '4.3.1': ['ar1', 'dw-zones'],
    '4.4.2': ['heteroscedasticite'],
    'B.3.1': ['anova'],
    'B.4.2': ['acp-rotation'],
    'B.7.3': ['cah'],
    'B.7.4': ['kmeans'],
    'B.2.1a': ['biais-variance', 'roc'],
    'IA2.2.1': ['cout-api'],
    'IA2.3.1': ['softmax-temperature'],
    'IA3.1.3': ['memoire-quantification'],
    'IA3.3.1': ['rag-cosinus'],
    'B.9.1': ['bollinger'],
    'B.9.3': ['drawdown'],
    '2.6.4': ['logistique'],
    '4.2.4': ['chow', 'cusum'],
    '4.2.5': ['prevision'],
    '6.1.1': ['stationnarite'],
    '6.1.3': ['reponse-choc'],
    '6.1.4': ['bandes-bartlett'],
    '6.2.1': ['ma1-inversibilite'],
    '6.2.2': ['triangle-ar2'],
    '6.4.1': ['irf-var'],
    '6.4.2': ['cointegration'],
    '6.5.1': ['arch-queues'],
    '6.2.3': ['acf-pacf'],
    '6.2.5': ['prevision-ar'],
    '6.3.1': ['regression-fallacieuse'],
    '6.3.2': ['dickey-fuller'],
    '6.5.2': ['garch'],
}

# Programme des épreuves (page Révisions)
EPREUVES = [
    dict(id='cc1', titre='CC1', cours='econometrie', sous_titre='Deux exercices tirés au sort parmi quatre',
         format='Le sujet reprend deux des quatre générateurs ci-dessous, avec des données nouvelles.',
         tirage=0, exos=['econ9', 'econ1', 'econ4', 'econ2'],
         sections=['2.1', '2.2', '2.3', '2.4', '2.5', '2.6', '3.1', '3.2'],
         refaire=['2.2.2', '2.2.3', '2.3.2', '2.4.1', '2.4.2', '2.5.1'],
         flash=['mco-moments', 'mco-sommes', 'r2-sce-sct', 'sigma2-chapeau', 'variance-b', 'xtx-petit']),
    dict(id='cc2', titre='CC2', cours='econometrie', sous_titre='Deux exercices tirés au sort parmi quatre',
         format='Même principe que le CC1, sur la fin du chapitre 3 et les chapitres 4 et 5.',
         tirage=0, exos=['econ13', 'econ3', 'econ6', 'econ8'],
         sections=['3.3', '3.4', '3.5', '3.7', '3.8', '4.1', '4.2', '4.3', '4.4'],
         refaire=['3.3.1', '3.3.2', '3.4.1', '3.5.1', '4.1.2', '4.2.2', '4.2.3'],
         flash=['student-decision', 'intervalle-confiance', 'fisher-r2', 'fisher-scr', 'r2-ajuste', 'effet-marginal-quadratique']),
    dict(id='final', titre='Examen final', cours='econometrie', sous_titre='Un problème complet sur les chapitres 2 à 5',
         format='Le sujet est un problème du type « Problème d’économétrie » : écriture matricielle, propriétés des MCO, tests, autocorrélation, changement structurel, hétéroscédasticité. Les chapitres 6 à 8 sont hors programme ; le chapitre 1 est supposé acquis.',
         tirage=0, exos=['econ7', 'econ6', 'econ3'],
         sections=['2', '3', '3bis', '4'],
         refaire=['2.2.2', '2.4.1', '2.4.2', '2.4.3', '3.2.1', '3.3.1', '3.3.2', '3.3.3', '3.5.1', '4.2.3'],
         flash=['fisher-r2', 'durbin-watson', 'student-decision', 'xtx-petit']),
    dict(id='dm', titre='Data mining', cours='data-mining', sous_titre='', alternance=True,
         format='Les années impaires, l’examen porte sur l’AFC et la CAH ; les années paires, sur l’ANOVA à deux facteurs et l’ACP.',
         tirage=0, exos_impaires=['dm4', 'dm3'], exos_paires=['dm1b', 'dm2'],
         sections=['B.2', 'B.2m', 'B.3', 'B.4', 'B.5', 'B.6', 'B.7'],
         refaire=[],
         flash=['chi2-independance', 'distance-ward', 'centrer-reduire', 'valeurs-propres-sym', 'anova-deux-facteurs', 'contribution-afc'],
         # pastilles « DM paire » (ANOVA, ACP) et « DM impaire » (AFC, CAH) de la page Exercices
         flash_paires=['centrer-reduire', 'valeurs-propres-sym', 'anova-deux-facteurs'], flash_impaires=['chi2-independance', 'distance-ward', 'contribution-afc'],
         chapitres_paires=['B.3', 'B.4'], chapitres_impaires=['B.5', 'B.7']),
    dict(id='appliquee', titre='Économétrie appliquée', cours='econometrie-appliquee', sous_titre='Programmer en R et en Python, le trading algorithmique, les données de panel, l’évaluation des politiques',
         format='Le chapitre 1 (apprendre à coder en R et en Python, étude complète), le chapitre 2 (application de l’intelligence artificielle à la bourse), le chapitre 3 (données de panel et évaluation des politiques) et le chapitre 4 (méthodes quasi expérimentales).',
         tirage=0, exos=['econ12', 'ea1'], sections=['A.5', 'B.9', 'EA.3', 'EA.4'], refaire=[], flash=[]),
]


# Renvois « Pour aller plus loin » (inutilisés : les compléments sont intégrés aux chapitres)
COMPLEMENTS = {}

# ---------------------------------------------------------------------------
# Introductions des pages de chapitre qui n'en ont pas dans le LaTeX
# (clé : identifiant de la page, c'est-à-dire son numéro dans le PDF)
# ---------------------------------------------------------------------------
INTROS = {
    '1': [
        "Ce chapitre présente l'économétrie, ses objectifs et les différents types de données qu'elle mobilise, "
        "puis rassemble les outils mathématiques dont le reste du cours a besoin : calcul matriciel et algèbre linéaire, "
        "analyse et optimisation, probabilités.",
        "Ces rappels sont supposés acquis. Chacun est suivi d'un court exercice corrigé, pour vérifier qu'on le maîtrise "
        "avant d'aborder les démonstrations des chapitres suivants.",
    ],
    '3': [
        "Le modèle linéaire simple n'explique une variable que par une seule autre : dès qu'un facteur omis est corrélé au régresseur, l'estimation de son effet est biaisée. Ce chapitre généralise donc la régression à plusieurs variables explicatives.",
        "L'écriture matricielle donne les estimateurs des moindres carrés ordinaires et permet d'établir le théorème de Gauss-Markov, puis d'estimer la variance des perturbations et les erreurs-types des coefficients. Le chapitre se termine par l'interprétation des modèles : modèles sans constante, effets marginaux, limites du coefficient de détermination, R² ajusté et critères d'information.",
    ],
    '3bis': [
        "Le chapitre précédent a établi les propriétés des moindres carrés ordinaires sous les hypothèses de Gauss-Markov. Celui-ci en prolonge l'usage : que faire lorsque ces hypothèses ne tiennent pas ou que les régresseurs sont presque colinéaires, et comment introduire ou expliquer une variable qualitative.",
        "On étudie d'abord les moindres carrés généralisés, qui traitent l'hétéroscédasticité et l'autocorrélation des perturbations, puis la quasi-multicolinéarité et les moyens d'y remédier : moindres carrés sous contrainte, régressions ridge et lasso. On passe ensuite aux variables dichotomiques, aux doubles différences et au modèle de probabilité linéaire, jusqu'aux modèles logit et probit.",
    ],
    '5': [
        "Les chapitres précédents supposaient les régresseurs exogènes et les perturbations gaussiennes. Ce chapitre lève ces deux hypothèses.",
        "Lorsqu'une variable explicative est corrélée aux perturbations (erreur de mesure, variable omise, simultanéité), "
        "les moindres carrés ordinaires ne sont plus convergents : on présente alors la méthode des variables instrumentales "
        "et les doubles moindres carrés. Sans l'hypothèse de normalité, l'inférence repose sur des résultats asymptotiques : "
        "maximum de vraisemblance, tests de Student et de Fisher généralisés, test de Wald.",
    ],
    '6': [
        "Les données des chapitres précédents étaient des observations indépendantes les unes des autres. Une série temporelle, "
        "au contraire, garde la mémoire de son passé : c'est cette dépendance que ce chapitre apprend à décrire, à tester et à "
        "exploiter pour prévoir.",
        "On définit d'abord la stationnarité et les fonctions d'autocorrélation, puis on étudie les processus ARMA et la démarche "
        "de Box et Jenkins. On traite ensuite les séries non stationnaires (racine unitaire, régression fallacieuse, cointégration), "
        "les modèles à plusieurs séries (VAR, causalité au sens de Granger) et la modélisation de la volatilité (ARCH, GARCH).",
    ],
    'A': [
        "Cette annexe rassemble les exercices corrigés du cours, classés comme les chapitres : régression linéaire simple, "
        "régression multiple, tests statistiques, puis interprétation de sorties de régression.",
        "Le petit guide qui l'ouvre indique par quels exercices commencer selon l'épreuve préparée. Les corrigés sont repliés : "
        "on gagne à chercher chaque question avant de les déplier.",
    ],
    'C': [
        "Ces tables donnent les quantiles des lois de l'inférence statistique (loi normale centrée réduite, lois de Student, "
        "de Fisher et du χ²) ainsi que les valeurs critiques du test de Durbin-Watson.",
        "Ce sont elles qu'on utilise pour mener un test à la main, comme dans les exercices corrigés : on y lit la valeur "
        "critique, que l'on compare à la statistique de test calculée.",
    ],
    'B.8': [
        "Ce chapitre rassemble des sujets d'examen de data mining, avec leurs corrigés : ANOVA à un et à deux facteurs, "
        "ACP non normée et normée, AFC, ACM et CAH, puis un QCM de révision.",
        "Chaque sujet reprend la démarche complète d'une méthode, du calcul à l'interprétation : c'est le meilleur entraînement "
        "avant l'épreuve.",
    ],
}

# Pages fusionnées (pages_site.FUSIONS) : les données de la page absorbée rejoignent la page conservée
from pages_site import fusionner as _fusionner  # noqa: E402
for _d in (GENERATEURS if isinstance(GENERATEURS, dict) and all(isinstance(v, list) for v in GENERATEURS.values()) else {}, DANS_LES_SUJETS, FLASH, FIGURES):
    _fusionner(_d)
