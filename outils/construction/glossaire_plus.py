"""Glossaire, compléments : nouveaux termes, exemples concrets et renvois.

NOUVEAUX : même format que glossaire.G.
EXEMPLES[id] : un exemple d'usage, affiché sous la définition (« Exemple : … »).
VOIR[id] : termes liés, affichés en « Voir aussi ».
"""

NOUVEAUX = [
    # --- Régression et interprétation -------------------------------------
    ('valeur-ajustee', 'Valeur ajustée', 'fitted value', ['valeur ajustée', 'valeurs ajustées'], '2.2.2',
     'Valeur de la variable expliquée prédite par le modèle estimé pour une observation : \\(\\widehat{Y}_i=\\widehat{a}+\\widehat{b}X_i\\). L’écart entre \\(Y_i\\) et \\(\\widehat{Y}_i\\) est le résidu.'),
    ('propension-marginale', 'Propension marginale à consommer', 'marginal propensity to consume', ['propension marginale à consommer'], '1.1.2',
     'Part d’un euro de revenu supplémentaire qui est consommée ; c’est la pente de la fonction de consommation keynésienne.'),
    ('elasticite-prix', 'Élasticité-prix', 'price elasticity', ['élasticité-prix', 'élasticités-prix'], '2.6.3',
     'Variation en pourcentage de la quantité demandée quand le prix augmente de 1 %. Elle se lit directement comme la pente d’un modèle log-log.'),
    ('toutes-choses-egales', 'Toutes choses égales par ailleurs', 'ceteris paribus', ['toutes choses égales par ailleurs', 'ceteris paribus'], '3.1.1',
     'Effet d’une variable lorsque toutes les autres variables du modèle sont maintenues fixes. C’est ainsi que s’interprète chaque coefficient d’un modèle multiple.'),
    ('effet-seuil', 'Effet de seuil', 'threshold effect', ['effet de seuil', 'effets de seuil', 'effet seuil'], '3.7.2',
     'Changement du sens ou de l’intensité de l’effet d’une variable au-delà d’une certaine valeur ; on le modélise par un terme quadratique (seuil estimé) ou par une indicatrice (seuil fixé a priori).'),
    ('modalite-reference', 'Modalité de référence', 'reference category', ['modalité de référence', 'catégorie de référence'], '3.8.1',
     'Modalité d’une variable qualitative qui n’a pas d’indicatrice dans le modèle ; les coefficients des autres modalités s’interprètent comme des écarts par rapport à elle.'),
    ('groupe-temoin', 'Groupe témoin', 'control group', ['groupe témoin', 'groupe de contrôle'], '3.8.2',
     'Groupe qui ne reçoit pas le traitement et sert de comparaison pour mesurer son effet.'),
    ('tendances-paralleles', 'Tendances parallèles', 'parallel trends', ['tendances parallèles', 'tendance commune'], '3.8.2',
     'Hypothèse du modèle de doubles différences : sans traitement, le groupe traité et le groupe témoin auraient évolué de la même façon.'),
    ('causalite', 'Effet causal', 'causal effect', ['effet causal', 'effets causaux', 'causalité'], '3.8.2',
     'Effet qu’aurait une modification de la variable explicative sur la variable expliquée, les autres facteurs restant inchangés. Une corrélation, même forte, ne suffit pas à l’établir.'),
    ('stationnarite', 'Stationnarité', 'stationarity', ['stationnaire', 'stationnaires', 'stationnarité'], '3.5.3',
     'Propriété d’une série temporelle dont l’espérance, la variance et les covariances entre dates ne dépendent que de l’écart entre ces dates, et non de la date elle-même.'),
    ('erreurs-robustes', 'Erreurs-types robustes', 'robust standard errors', ['erreurs-types robustes', 'écarts-types robustes'], '4.4.3',
     'Erreurs-types des MCO corrigées pour rester valables en présence d’hétéroscédasticité (correction de White) ; les coefficients sont inchangés.'),
    # --- Tests ------------------------------------------------------------
    ('risque-seconde-espece', 'Risque de seconde espèce', 'type II error', ['risque de deuxième espèce', 'risque de seconde espèce', 'erreur de deuxième espèce', 'erreur de seconde espèce'], '4.1.3',
     'Probabilité de ne pas rejeter l’hypothèse nulle alors qu’elle est fausse. Son complément à 1 est la puissance du test.'),
    ('puissance', 'Puissance d’un test', 'statistical power', ['puissance du test', 'puissance d’un test'], '4.1.3',
     'Probabilité de rejeter l’hypothèse nulle quand elle est fausse ; elle augmente avec la taille de l’échantillon.'),
    ('statistique-test', 'Statistique de test', 'test statistic', ['statistique de test'], '4.1.3',
     'Fonction de l’échantillon dont on connaît la loi sous l’hypothèse nulle ; on la compare à une valeur critique ou on en déduit une p-value.'),
    ('test-bilateral', 'Test bilatéral, test unilatéral', 'two-sided test, one-sided test', ['test bilatéral', 'tests bilatéraux', 'test unilatéral', 'tests unilatéraux'], '4.2.2',
     'Un test est bilatéral quand l’alternative autorise un écart dans les deux sens (\\(b\\neq b_0\\)) et unilatéral quand elle n’en autorise qu’un (\\(b>b_0\\) ou \\(b<b_0\\)).'),
    ('quantile', 'Quantile', 'quantile', ['quantile', 'quantiles'], '4.1.1',
     'Le quantile d’ordre \\(p\\) d’une loi est la valeur en dessous de laquelle se trouve une proportion \\(p\\) de la distribution ; les valeurs critiques des tests sont des quantiles.'),
    # --- Chapitre 5 -------------------------------------------------------
    ('esperance-conditionnelle', 'Espérance conditionnelle', 'conditional expectation', ['espérance conditionnelle', 'espérance conditionnée'], '5.1.3',
     'Espérance d’une variable aléatoire \\(X\\) sachant la valeur prise par une autre variable \\(Y\\) ; \\(\\mathbb{E}[X\\mid Y]\\) est elle-même une variable aléatoire, fonction de \\(Y\\).'),
    ('exogeneite', 'Exogénéité', 'exogeneity', ['exogène', 'exogènes', 'exogénéité'], '5.1.4',
     'Un régresseur est exogène s’il n’est pas corrélé aux perturbations du modèle. C’est la condition qui garantit que les MCO estiment bien l’effet recherché.'),
    ('biais-attenuation', 'Biais d’atténuation', 'attenuation bias', ['biais d’atténuation'], '5.1.1',
     'Biais vers zéro du coefficient d’une variable explicative mesurée avec erreur.'),
    ('estimateur-convergent', 'Estimateur convergent', 'consistent estimator', ['estimateur convergent', 'estimateurs convergents', 'estimateur consistant'], '5.2.1',
     'Estimateur qui se rapproche de la vraie valeur du paramètre quand la taille de l’échantillon tend vers l’infini.'),
    ('doubles-moindres-carres', 'Doubles moindres carrés', 'two-stage least squares', ['doubles moindres carrés'], '5.2.2',
     'Estimateur par variables instrumentales en deux étapes : on régresse le régresseur endogène sur les instruments, puis la variable expliquée sur la valeur ajustée obtenue.'),
    ('equations-simultanees', 'Équations simultanées', 'simultaneous equations', ['équations simultanées'], '5.2.3',
     'Système de plusieurs équations dans lequel une variable expliquée d’une équation est explicative dans une autre ; elle est alors endogène.'),
    ('vraisemblance', 'Maximum de vraisemblance', 'maximum likelihood', ['maximum de vraisemblance', 'vraisemblance'], '5.3.1',
     'Méthode d’estimation qui retient la valeur du paramètre rendant l’échantillon observé le plus probable.'),
    ('test-wald', 'Test de Wald', 'Wald test', ['test de Wald'], '5.3.2',
     'Test de contraintes sur les paramètres fondé sur l’écart entre les estimations et les contraintes, pondéré par la variance des estimateurs ; il suit asymptotiquement une loi du \\(\\chi^2\\).'),
    # --- Data mining ------------------------------------------------------
    ('ia-faible-forte', 'IA faible, IA forte', 'weak AI, strong AI', ['IA faible', 'IA forte', 'intelligence artificielle faible', 'intelligence artificielle forte'], 'B.1.2',
     'Une IA faible accomplit une tâche précise sans comprendre ce qu’elle fait ; une IA forte aurait une intelligence générale, voire une conscience, comparables à celles d’un humain. Toutes les IA existantes sont faibles.'),
    ('test-turing', 'Test de Turing', 'Turing test', ['test de Turing'], 'B.1.1',
     'Épreuve proposée par Alan Turing en 1950 : une machine le réussit si un interlocuteur humain ne parvient pas à la distinguer d’un humain au cours d’une conversation écrite.'),
    ('non-supervise', 'Apprentissage non supervisé', 'unsupervised learning', ['apprentissage non supervisé', 'classification non supervisée', 'classification non-supervisée'], 'B.7.1',
     'Méthodes qui cherchent une structure dans des données sans réponse connue à prédire : réduction de dimension (ACP, AFC), classification (CAH).'),
    ('echantillon-test', 'Échantillon d’apprentissage, échantillon de test', 'training set, test set', ['échantillon de test', 'échantillon d’apprentissage', 'données de test', 'données d’entraînement'], 'B.2.1',
     'Le modèle est ajusté sur l’échantillon d’apprentissage et évalué sur un échantillon de test qu’il n’a jamais vu, pour mesurer honnêtement sa capacité à prévoir.'),
    ('gini', 'Indice de Gini (impureté)', 'Gini impurity', ['indice de Gini', 'impureté de Gini'], 'B.2.2',
     'Mesure de l’hétérogénéité des classes dans un nœud d’un arbre de décision ; un nœud pur, ne contenant qu’une classe, a un indice nul.'),
    ('vecteurs-support', 'Vecteurs de support', 'support vectors', ['vecteurs de support', 'vecteurs supports', 'vecteur de support'], 'B.2.3',
     'Observations les plus proches de la frontière de séparation d’une SVM ; ce sont elles seules qui déterminent la position de l’hyperplan.'),
    ('fonction-activation', 'Fonction d’activation', 'activation function', ['fonction d’activation', 'fonctions d’activation'], 'B.2.4',
     'Fonction non linéaire appliquée par un neurone à la combinaison linéaire de ses entrées ; sans elle, un réseau de neurones se réduirait à un modèle linéaire.'),
    ('effet-principal', 'Effet principal', 'main effect', ['effet principal', 'effets principaux'], 'B.3.2',
     'Dans une ANOVA à plusieurs facteurs, effet moyen d’un facteur sur la variable étudiée, en moyenne sur les niveaux des autres facteurs.'),
    ('effet-interaction', 'Effet d’interaction', 'interaction effect', ['effet d’interaction', 'effets d’interaction'], 'B.3.2',
     'Situation où l’effet d’un facteur dépend du niveau d’un autre facteur.'),
    ('variable-qualitative', 'Variable qualitative', 'categorical variable', ['variable qualitative', 'variables qualitatives'], 'B.3.1',
     'Variable dont les valeurs sont des catégories (modalités) et non des nombres : secteur, diplôme, région.'),
    ('centree-reduite', 'Variable centrée réduite', 'standardized variable', ['centrée réduite', 'centrées réduites', 'centrer et réduire'], 'B.4.1',
     'Variable à laquelle on a retranché sa moyenne puis qu’on a divisée par son écart-type : elle a une moyenne nulle et une variance égale à 1, et ne dépend plus de son unité.'),
    ('plan-factoriel', 'Plan factoriel', 'factorial plane', ['plan factoriel', 'plans factoriels'], 'B.4.4p2',
     'Plan formé par deux axes d’une analyse factorielle, sur lequel on projette les individus ou les modalités pour les visualiser.'),
    ('kaiser', 'Règle de Kaiser', 'Kaiser criterion', ['règle de Kaiser', 'critère de Kaiser'], 'B.4.4p1',
     'En ACP normée, on retient les axes dont la valeur propre dépasse 1, c’est-à-dire qui résument plus d’information qu’une variable initiale.'),
    ('ecart-independance', 'Écart à l’indépendance', 'departure from independence', ['écart à l’indépendance'], 'B.5.1',
     'Différence entre les effectifs observés d’un tableau de contingence et ceux qu’on obtiendrait si les deux variables étaient indépendantes ; c’est ce que l’AFC décompose.'),
    ('v-cramer', 'V de Cramér', 'Cramér’s V', ['V de Cramér', 'V de Cramer'], 'B.5.4',
     'Mesure de l’intensité de la liaison entre deux variables qualitatives, comprise entre 0 (indépendance) et 1 (liaison parfaite).'),
    ('element-supplementaire', 'Élément supplémentaire', 'supplementary element', ['modalité supplémentaire', 'modalités supplémentaires', 'ligne supplémentaire', 'lignes supplémentaires', 'variable supplémentaire', 'variables supplémentaires', 'individu supplémentaire', 'individus supplémentaires'], 'B.4.4p3',
     'Ligne, colonne ou variable qui ne participe pas à la construction des axes mais qu’on projette ensuite pour la situer ; on dit aussi illustrative.'),
    ('rapport-correlation', 'Rapport de corrélation', 'correlation ratio', ['rapport de corrélation', 'rapports de corrélation'], 'B.6.4',
     'Part de la variance d’une variable quantitative (par exemple un axe factoriel) expliquée par une variable qualitative ; il est compris entre 0 et 1.'),
    ('effet-guttman', 'Effet Guttman', 'horseshoe effect', ['effet Guttman', 'effet de Guttman'], 'B.6.4',
     'Forme en arc (en U) du nuage sur le premier plan factoriel, signe d’une structure essentiellement unidimensionnelle : le deuxième axe n’est alors que la courbure du premier.'),
    ('benzecri', 'Corrections de Benzécri et de Greenacre', 'Benzécri and Greenacre corrections', ['correction de Benzécri', 'corrections de Benzécri', 'Greenacre'], 'B.6.3',
     'Corrections des valeurs propres d’une ACM qui retirent l’inertie artificielle due au codage disjonctif, pour obtenir des parts d’inertie interprétables.'),
    ('segmentation', 'Segmentation', 'segmentation', ['segmentation', 'segmentations'], 'B.7.1',
     'Partition d’une population (clients, salariés, produits) en groupes homogènes, qu’on peut ensuite traiter différemment ; la CAH en est l’outil classique.'),
    ('persona', 'Persona', 'persona', ['persona', 'personas'], 'B.7.1',
     'Portrait type d’un groupe de clients ou d’utilisateurs. Construit à partir d’une classification, il repose sur des données plutôt que sur des intuitions.'),
    # --- Économétrie appliquée --------------------------------------------
    ('bougie-japonaise', 'Bougie japonaise', 'candlestick', ['bougies japonaises', 'bougie japonaise'], 'B.9.1',
     'Représentation des cours sur une période (heure, jour, semaine) par un rectangle allant du cours d’ouverture au cours de clôture, prolongé par des mèches jusqu’au plus haut et au plus bas.'),
    ('bollinger', 'Bandes de Bollinger', 'Bollinger bands', ['bandes de Bollinger'], 'B.9.1',
     'Enveloppe tracée autour d’une moyenne mobile des cours, à plus ou moins un multiple de l’écart-type mobile ; elle s’élargit quand la volatilité augmente.'),
    ('vente-decouvert', 'Vente à découvert', 'short selling', ['vente à découvert', 'ventes à découvert'], 'B.9.1',
     'Vente d’un actif qu’on ne possède pas, en pariant sur sa baisse pour le racheter moins cher plus tard.'),
    ('effet-levier', 'Effet de levier', 'leverage', ['effet de levier'], 'B.9.1',
     'En bourse, prise de position supérieure au capital engagé, grâce à l’emprunt ; il multiplie les gains comme les pertes.'),
    ('ordre-limite', 'Ordre au marché, ordre à cours limité', 'market order, limit order', ['ordre au marché', 'ordres au marché', 'ordre limite', 'ordres limite', 'ordre à cours limité', 'ordres à cours limité'], 'B.9.2',
     'Un ordre au marché s’exécute immédiatement au meilleur prix disponible ; un ordre à cours limité ne s’exécute qu’au prix fixé ou à un prix plus favorable.'),
    ('run-up', 'Run-up', 'run-up', ['run-up'], 'B.9.3',
     'Plus forte hausse de la valeur d’une stratégie entre un creux et le sommet suivant ; c’est le symétrique du drawdown.'),
    # --- Compléments de cours (annexe D) ------------------------------------
    ('probit', 'Modèle probit', 'probit model', ['probit'], '3.9.2',
     'Modèle d’une variable binaire dans lequel \\(\\mathbb{P}(Y_i=1)=\\Phi(\\textbf{x}_i^T\\textbf{b})\\), où \\(\\Phi\\) est la fonction de répartition de la loi normale centrée réduite.'),
    ('modele-indice', 'Modèle à indice (variable latente)', 'index model, latent variable model', ['modèle à indice', 'modèles à indice', 'variable latente'], '3.8.4',
     'Modèle d’une variable binaire dans lequel la probabilité de l’événement est une fonction de répartition appliquée à une combinaison linéaire des régresseurs ; on peut le lire comme le signe d’une variable continue non observée.'),
    ('odds-ratio', 'Rapport des cotes (odds ratio)', 'odds ratio', ['rapport des cotes', 'odds ratio'], '3.9.1',
     'Facteur \\(\\mathrm{e}^{b_j}\\) par lequel est multipliée la cote \\(p/(1-p)\\) d’un événement dans un modèle logit quand la variable \\(X_j\\) augmente d’une unité.'),
    ('effet-marginal-moyen', 'Effet marginal moyen', 'average marginal effect', ['effet marginal moyen', 'effets marginaux moyens'], '3.9.3',
     'Moyenne sur l’échantillon des effets marginaux individuels \\(f(\\textbf{x}_i^T\\widehat{\\textbf{b}})\\,\\widehat{b}_j\\) d’un régresseur dans un modèle logit ou probit.'),
    ('pseudo-r2', 'Pseudo-R² de McFadden', 'McFadden pseudo R-squared', ['pseudo-R²', 'pseudo-R2', 'McFadden'], '3.9.4',
     'Mesure d’ajustement des modèles estimés par maximum de vraisemblance : \\(1-\\ln L/\\ln L_0\\), où \\(L_0\\) est la vraisemblance du modèle réduit à la constante.'),
    ('rapport-vraisemblance', 'Test du rapport de vraisemblance', 'likelihood ratio test', ['rapport de vraisemblance'], '3.9.4',
     'Test de contraintes fondé sur \\(LR=2(\\ln L_{\\text{nc}}-\\ln L_{\\text{c}})\\), qui suit asymptotiquement une loi du \\(\\chi^2\\) dont le nombre de degrés de liberté est le nombre de contraintes.'),
    ('courbe-logistique', 'Courbe logistique', 'logistic curve', ['courbe logistique', 'courbe en S'], '2.6.4',
     'Courbe \\(t\\mapsto a/(1+\\mathrm{e}^{-(b+ct)})\\), croissante de 0 vers un niveau de saturation \\(a\\), avec un point d’inflexion en \\(t=-b/c\\) ; elle décrit la diffusion d’une innovation.'),
    ('rupture-structurelle', 'Rupture structurelle', 'structural break', ['rupture structurelle', 'changement structurel', 'stabilité des coefficients'], '4.2.4',
     'Changement des coefficients d’un modèle entre deux périodes ou deux sous-populations ; le test de Chow permet de la détecter.'),
    ('hac', 'Erreurs-types HAC (Newey-West)', 'HAC standard errors', ['Newey-West', 'HAC'], '4.4.4',
     'Erreurs-types des MCO robustes à la fois à l’hétéroscédasticité et à l’autocorrélation des perturbations.'),
    ('intervalle-prevision', 'Intervalle de prévision', 'prediction interval', ['intervalle de prévision', 'intervalles de prévision'], '4.2.5',
     'Intervalle qui contient une nouvelle observation \\(Y_0\\) avec une probabilité donnée ; il est plus large que l’intervalle de confiance de la valeur moyenne, car il tient compte de l’aléa propre à cette observation.'),
    ('erreur-prevision', 'Erreur de prévision', 'forecast error', ['erreur de prévision', 'erreurs de prévision'], '4.2.5',
     'Écart \\(Y_0-\\widehat{Y}_0\\) entre la valeur réalisée et la prévision ; sa variance vaut \\(\\sigma^2\\big(1+\\textbf{x}_0^T(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{x}_0\\big)\\) dans le modèle linéaire.'),
    ('modeles-emboites', 'Modèles emboîtés', 'nested models', ['modèles emboîtés', 'modèle emboîté', 'non emboîtés'], '3.7.4',
     'Deux modèles sont emboîtés quand l’un s’obtient à partir de l’autre en imposant des contraintes sur ses coefficients ; on les compare par un test de Fisher.'),
    ('criteres-information', 'Critères d’information (AIC, BIC)', 'information criteria', ['critère d’information', 'critères d’information', 'AIC', 'BIC', 'critère d’Akaike', 'critère de Schwarz'], '3.7.4',
     'Critères \\(n\\ln(\\text{SCR}/n)+2K\\) (Akaike) et \\(n\\ln(\\text{SCR}/n)+K\\ln n\\) (Schwarz) qui arbitrent entre ajustement et nombre de coefficients ; on retient le modèle au critère le plus faible.'),
]

EXEMPLES = {
    'econometrie': 'Estimer de combien les ventes d’un produit baissent quand son prix augmente de 1 %.',
    'coupe-transversale': 'Le fichier des clients d’une enseigne extrait au 31 décembre.',
    'serie-temporelle': 'Le chiffre d’affaires mensuel d’un magasin depuis dix ans.',
    'donnees-de-panel': 'Les salaires des mêmes salariés, relevés chaque année dans le système d’information RH.',
    'valeur-propre': 'En ACP, la valeur propre d’un axe mesure la quantité d’information qu’il résume.',
    'esperance': 'Le rendement moyen attendu d’un placement.',
    'variance': 'Le risque d’un placement, ou la dispersion des salaires pour un même poste.',
    'correlation': 'Une corrélation de 0,8 entre budget publicitaire et ventes signale une forte relation linéaire, pas nécessairement un effet causal.',
    'variable-expliquee': 'Le chiffre d’affaires d’une agence, quand on cherche ce qui le fait varier.',
    'variable-explicative': 'Le prix, le budget publicitaire, l’effectif ou la saison.',
    'residu': 'L’écart entre les ventes réelles d’un magasin et celles que prévoit le modèle : un résidu très positif signale un magasin qui fait mieux que ce que ses caractéristiques laissent attendre.',
    'mco': 'C’est la méthode qu’utilise la courbe de tendance linéaire d’un tableur.',
    'r2': 'Un \\(R^2\\) de 0,6 : 60 % des écarts de ventes entre magasins vont de pair avec les variables du modèle.',
    'erreur-type': 'Un effet estimé à 3 avec une erreur-type de 0,5 est solide ; avec une erreur-type de 2,5, il pourrait être nul.',
    'heteroscedasticite': 'Les dépenses de loisirs varient bien plus d’un ménage à l’autre chez les ménages aisés que chez les ménages modestes.',
    'autocorrelation': 'Un bon mois de ventes est souvent suivi d’un autre bon mois.',
    'multicolinearite': 'Des budgets télévision et affichage qui augmentent toujours en même temps, lors des mêmes campagnes.',
    'biais-omission': 'Attribuer à la formation continue un écart de salaire qui vient en réalité du diplôme.',
    'elasticite': 'Une élasticité-prix de \\(-1{,}5\\) : une hausse de prix de 1 % réduit les volumes d’environ 1,5 %.',
    'semi-elasticite': 'Dans un modèle log-niveau du salaire, un coefficient de 0,03 sur l’expérience : une année de plus, environ 3 % de salaire en plus.',
    'effet-marginal': 'Le supplément de ventes apporté par le dernier millier d’euros de publicité.',
    'variable-dichotomique': 'Femme ou homme, client fidélisé ou non, produit en promotion ou non.',
    'interaction': 'Un écart de salaire entre femmes et hommes qui se creuse avec l’ancienneté.',
    'diff-in-diff': 'Comparer l’évolution des ventes dans les régions où une campagne a été lancée à celle des autres régions.',
    'mpl': 'Modéliser la probabilité qu’un client résilie son abonnement.',
    'logit': 'Les scores de crédit des banques et les scores d’attrition des opérateurs.',
    'hypothese-nulle': '« La campagne n’a eu aucun effet sur les ventes. »',
    'p-value': 'p = 0,02 : si la campagne n’avait eu aucun effet, on n’observerait un écart aussi grand que dans 2 % des cas.',
    'test-student': 'Tester si l’effet d’une prime sur la productivité est nul.',
    'test-fisher': 'Tester si l’ensemble des canaux digitaux a un effet sur les ventes.',
    'intervalle-confiance': 'Un euro de publicité rapporte entre 1,8 et 3,2 euros de ventes, avec 95 % de confiance.',
    'durbin-watson': 'Une statistique de 0,9 sur des ventes mensuelles signale une autocorrélation positive des erreurs.',
    'apprentissage-supervise': 'Prédire le départ d’un client à partir de clients passés dont on sait s’ils sont partis.',
    'arbre-decision': '« Client depuis moins de deux ans et sans contact depuis six mois : risque de départ élevé. »',
    'foret-aleatoire': 'Les modèles de détection de fraude à la carte bancaire.',
    'surapprentissage': 'Un modèle qui reproduit parfaitement les ventes passées et prévoit mal les ventes futures.',
    'anova': 'Comparer la satisfaction moyenne des clients de trois magasins.',
    'acp': 'Résumer un questionnaire de vingt questions de satisfaction en deux axes, prix et qualité perçue.',
    'afc': 'Croiser la marque préférée et la catégorie socioprofessionnelle pour cartographier le positionnement des marques.',
    'acm': 'Analyser un questionnaire d’habitudes de consommation à réponses qualitatives.',
    'cah': 'Construire des personas à partir des achats, de la fréquence de visite et du panier moyen des clients.',
    'dendrogramme': 'Choisir entre trois et cinq segments de clientèle.',
    'tableau-contingence': 'Le nombre de clients par magasin et par tranche d’âge.',
    'backtest': 'Rejouer une stratégie sur les cours de plusieurs années pour mesurer ce qu’elle aurait rapporté et risqué.',
    'var': 'Une VaR à 99 % sur un jour de 1 million d’euros : la perte ne devrait dépasser ce montant qu’un jour sur cent.',
    'drawdown': 'Un portefeuille passé de 120 à 90 avant de remonter a subi un drawdown de 25 %.',
    'segmentation': 'Distinguer les clients « fidèles à fort panier », « occasionnels sensibles aux promotions » et « nouveaux à fidéliser ».',
    'persona': '« Claire, 34 ans, cadre, achète en ligne le soir, sensible à la livraison rapide » : un persona tiré d’une classe de clients.',
    'elasticite-prix': 'Une élasticité de \\(-0{,}4\\) : la demande est peu sensible au prix, et une hausse de prix augmente le chiffre d’affaires.',
    'toutes-choses-egales': 'L’écart de salaire entre femmes et hommes à diplôme, ancienneté et poste identiques.',
    'groupe-temoin': 'Les agences où le nouveau mode d’organisation n’a pas été déployé.',
    'odds-ratio': 'Un rapport des cotes de 2 pour les clients sans contact depuis six mois : leur cote de résiliation est deux fois plus élevée que celle des autres.',
    'intervalle-prevision': 'Ventes du mois prochain comprises entre 950 et 1 050 unités avec 95 % de chances.',
    'courbe-logistique': 'L’équipement des ménages en téléphone portable, lent au début, rapide ensuite, puis plafonnant.',
    'criteres-information': 'Choisir entre un modèle de prévision des ventes à 3 variables et un modèle à 8 variables.',
    'causalite': 'Les ventes de glaces et les noyades sont corrélées, mais c’est la chaleur qui cause les deux.',
}

PAGES = {'logit': '3.9.1', 'logistique': '2.6.4', 'chow': '4.2.4', 'erreurs-robustes': '4.4.4'}
# AI Act : page de référence dans le chapitre de l'IA responsable (décembre 2026)
PAGES['ai-act'] = 'IAR.2.1'

VOIR = {
    'logit': ['probit', 'odds-ratio', 'mpl', 'vraisemblance'],
    'chow': ['rupture-structurelle', 'test-fisher', 'interaction'],
    'mco': ['residu', 'scr', 'equations-normales', 'gauss-markov'],
    'r2': ['r2-ajuste', 'sct', 'sce', 'scr', 'correlation'],
    'heteroscedasticite': ['homoscedasticite', 'test-white', 'breusch-pagan', 'mcp', 'erreurs-robustes'],
    'autocorrelation': ['durbin-watson', 'breusch-godfrey', 'ar1', 'mcqg'],
    'multicolinearite': ['indice-conditionnement', 'farrar-glauber', 'ridge', 'mcc'],
    'test-student': ['loi-student', 'p-value', 'intervalle-confiance', 'test-bilateral'],
    'test-fisher': ['loi-fisher', 'significativite-globale', 'contrainte-lineaire', 'chow'],
    'p-value': ['hypothese-nulle', 'risque-premiere-espece', 'region-rejet', 'valeur-critique'],
    'diff-in-diff': ['groupe-temoin', 'tendances-paralleles', 'interaction'],
    'endogeneite': ['exogeneite', 'variable-instrumentale', 'biais-omission', 'biais-attenuation'],
    'acp': ['composante-principale', 'cercle-correlations', 'eboulis', 'kaiser', 'centree-reduite'],
    'afc': ['tableau-contingence', 'profil-ligne', 'ecart-independance', 'v-cramer'],
    'acm': ['tableau-disjonctif', 'tableau-burt', 'benzecri', 'effet-guttman'],
    'cah': ['ward', 'dendrogramme', 'inertie-inter', 'inertie-intra', 'segmentation'],
    'apprentissage-supervise': ['non-supervise', 'echantillon-test', 'surapprentissage'],
    'anova': ['levene', 'tukey', 'effet-principal', 'effet-interaction'],
    'var': ['expected-shortfall', 'drawdown'],
}

# Chapitre 6 (séries temporelles) : ts/ts_misc.py
from ts.ts_misc import GL_FR as _TS_GL, PAGES as _TS_PAGES  # noqa: E402
NOUVEAUX.extend(_TS_GL)
PAGES.update(_TS_PAGES)

# Intelligence artificielle, chapitre 5 (déployer un site via GitHub et Render) : ia5/ia5_misc.py
from ia5.ia5_misc import GL_FR as _IA5_GL  # noqa: E402
NOUVEAUX.extend(_IA5_GL)

# Data mining : pages rédigées pour le site (dm/dm_donnees.py)
from dm.dm_donnees import GL as _DM_GL  # noqa: E402
NOUVEAUX.extend(_DM_GL)

# Économétrie appliquée, chapitre 3 (données de panel et évaluation des politiques) : ea/ea_donnees.py
from ea.ea_donnees import GL as _EA_GL  # noqa: E402
NOUVEAUX.extend(_EA_GL)

# Économétrie, chapitre 7 (compléments) : cp/cp_donnees.py
from cp.cp_donnees import GL as _CP_GL  # noqa: E402
NOUVEAUX.extend(_CP_GL)

# Ajouts rédigés pour le site dans des pages existantes (plus/plus_donnees.py)
from plus.plus_donnees import GL as _PL_GL  # noqa: E402
NOUVEAUX.extend(_PL_GL)

# Le chapitre des fondements de l'IA générative devient la page de référence de ces notions
PAGES.update({'attention': 'IAF.2.1', 'transformer': 'IAF.2.2', 'token': 'IAF.1.1', 'embedding': 'IAF.1.2', 'softmax': 'IAF.2.1'})
VOIR.setdefault('perplexite', []).extend(['pre-entrainement', 'softmax'])
VOIR.setdefault('rlhf', []).extend(['pre-entrainement', 'ajustement-fin'])
VOIR.setdefault('lois-echelle', []).extend(['pre-entrainement', 'perplexite'])
