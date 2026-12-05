"""Questions des fiches de révision rédigées pour le site : économétrie, chapitre 5 (5.4), et data mining
(conclusions des chapitres 1 à 6). Même format que complements.Q : (question, propositions, indice de la
bonne réponse, explication). Les traductions sont écrites par fiches/gen_trad.py."""

Q, Q_EN = {}, {}

Q['5.4'] = [
    ('Dans un modèle où un régresseur est mesuré avec erreur, augmenter la taille de l’échantillon :',
     ['supprime le biais des MCO', 'ne supprime pas le biais : les MCO restent non convergents', 'rend les MCO sans biais mais non convergents', 'rend inutile tout instrument'], 1,
     'Le biais d’endogénéité ne disparaît pas avec \\(n\\) : l’estimateur converge vers une valeur différente de \\(b\\).'),
    ('Un bon instrument d’un régresseur endogène doit être :',
     ['corrélé à la perturbation et au régresseur', 'non corrélé à la perturbation et corrélé au régresseur', 'non corrélé au régresseur', 'égal à la variable expliquée retardée'], 1,
     'Ce sont les conditions d’exogénéité et de pertinence.'),
    ('Le test de Durbin-Wu-Hausman compare :',
     ['les MCO et les MCG', 'les MCO et les doubles moindres carrés', 'deux spécifications emboîtées par un test de Fisher', 'les résidus à une loi normale'], 1,
     'Sous l’hypothèse d’exogénéité, les deux estimateurs sont convergents : un écart important conduit à la rejeter.'),
]
Q_EN['5.4'] = [
    ('In a model where a regressor is measured with error, increasing the sample size:',
     ['removes the OLS bias', 'does not remove the bias: OLS remain inconsistent', 'makes OLS unbiased but inconsistent', 'makes any instrument unnecessary'], 1,
     'The endogeneity bias does not vanish with \\(n\\): the estimator converges to a value different from \\(b\\).'),
    ('A good instrument for an endogenous regressor must be:',
     ['correlated with the disturbance and with the regressor', 'uncorrelated with the disturbance and correlated with the regressor', 'uncorrelated with the regressor', 'equal to the lagged dependent variable'], 1,
     'These are the exogeneity and relevance conditions.'),
    ('The Durbin-Wu-Hausman test compares:',
     ['OLS and GLS', 'OLS and two-stage least squares', 'two nested specifications with a Fisher test', 'the residuals with a normal distribution'], 1,
     'Under the exogeneity hypothesis, both estimators are consistent: a large gap leads to rejecting it.'),
]

Q['B.2.5'] = [
    ('Pour choisir la profondeur d’un arbre de décision, on utilise :',
     ['le jeu de test', 'la validation croisée sur le jeu d’entraînement', 'l’accuracy sur le jeu d’entraînement', 'la profondeur maximale possible'], 1,
     'Le jeu de test ne doit servir qu’une fois, pour évaluer le modèle retenu.'),
    ('Sur un jeu de test comptant 95 % de 0, un modèle qui prédit toujours 0 a :',
     ['une accuracy de 95 % et un recall nul', 'une accuracy de 5 %', 'un recall de 95 %', 'une AUC de 1'], 0,
     'Il ne détecte aucun 1 : l’accuracy seule est trompeuse pour des classes déséquilibrées.'),
    ('Une forêt aléatoire est plus stable qu’un arbre de décision parce que :',
     ['ses arbres sont plus profonds', 'elle agrège les votes de nombreux arbres entraînés sur des échantillons différents', 'elle utilise un noyau', 'elle n’a pas d’hyperparamètre'], 1,
     'L’agrégation réduit la variance du prédicteur.'),
]
Q_EN['B.2.5'] = [
    ('To choose the depth of a decision tree, one uses:',
     ['the test set', 'cross-validation on the training set', 'accuracy on the training set', 'the maximum possible depth'], 1,
     'The test set must be used only once, to evaluate the selected model.'),
    ('On a test set with 95 % of 0s, a model that always predicts 0 has:',
     ['an accuracy of 95 % and a zero recall', 'an accuracy of 5 %', 'a recall of 95 %', 'an AUC of 1'], 0,
     'It detects no 1: accuracy alone is misleading for imbalanced classes.'),
    ('A random forest is more stable than a decision tree because:',
     ['its trees are deeper', 'it aggregates the votes of many trees trained on different samples', 'it uses a kernel', 'it has no hyperparameter'], 1,
     'Aggregation reduces the variance of the predictor.'),
]

Q['B.3.3'] = [
    ('Dans une ANOVA à un facteur à \\(k\\) groupes et \\(n\\) observations, la statistique de Fisher a pour degrés de liberté :',
     ['\\(k\\) et \\(n\\)', '\\(k-1\\) et \\(n-k\\)', '\\(n-1\\) et \\(k-1\\)', '\\(1\\) et \\(n-2\\)'], 1,
     'On teste \\(k-1\\) contraintes dans un modèle à \\(k\\) paramètres.'),
    ('Dans une ANOVA à deux facteurs, l’interaction est significative. On :',
     ['interprète chaque effet principal isolément', 'lit l’effet d’un facteur modalité par modalité de l’autre', 'supprime l’un des deux facteurs', 'refait une ANOVA à un facteur'], 1,
     'L’effet d’un facteur dépend alors du niveau de l’autre.'),
]
Q_EN['B.3.3'] = [
    ('In a one-way ANOVA with \\(k\\) groups and \\(n\\) observations, the Fisher statistic has degrees of freedom:',
     ['\\(k\\) and \\(n\\)', '\\(k-1\\) and \\(n-k\\)', '\\(n-1\\) and \\(k-1\\)', '\\(1\\) and \\(n-2\\)'], 1,
     r"""In a model with \(k\) parameters, \(k-1\) restrictions are tested."""),
    ('In a two-way ANOVA, the interaction is significant. One:',
     ['interprets each main effect on its own', 'reads the effect of one factor level by level of the other', 'removes one of the two factors', 'runs a one-way ANOVA again'], 1,
     'The effect of one factor then depends on the level of the other.'),
]

Q['B.4.5'] = [
    ('Dans une ACP normée sur 8 variables, l’inertie totale vaut :',
     ['1', '8', 'la somme des variances des variables brutes', '0'], 1,
     'Chaque variable réduite a une variance égale à 1.'),
    ('Sur le cercle des corrélations, deux variables bien représentées qui forment un angle droit sont :',
     ['fortement corrélées positivement', 'fortement corrélées négativement', 'peu corrélées', 'identiques'], 2,
     'Le cosinus de l’angle approche leur coefficient de corrélation.'),
    ('Avant de commenter la position d’un individu sur un plan factoriel, on vérifie :',
     ['sa contribution', 'son cosinus carré sur ce plan', 'sa distance à l’origine', 'la valeur propre du troisième axe'], 1,
     'Un individu mal représenté peut paraître proche d’un autre sans l’être.'),
]
Q_EN['B.4.5'] = [
    ('In a standardised PCA on 8 variables, the total inertia equals:',
     ['1', '8', 'the sum of the variances of the raw variables', '0'], 1,
     'Each standardised variable has a variance equal to 1.'),
    ('On the correlation circle, two well-represented variables that form a right angle are:',
     ['strongly positively correlated', 'strongly negatively correlated', 'weakly correlated', 'identical'], 2,
     'The cosine of the angle approximates their correlation coefficient.'),
    ('Before commenting on the position of an individual on a factorial plane, one checks:',
     ['its contribution', 'its squared cosine on that plane', 'its distance to the origin', 'the eigenvalue of the third axis'], 1,
     'A poorly represented individual may look close to another one without being so.'),
]

Q['B.5.5'] = [
    ('Un tableau de contingence a 4 lignes et 6 colonnes. Le nombre maximal d’axes non triviaux de l’AFC est :',
     ['3', '4', '5', '24'], 0,
     'Il vaut \\(\\min(p,q)-1=3\\).'),
    ('L’inertie totale du nuage des profils-lignes est égale à :',
     ['1', '\\(\\phi^2=D^2/n\\)', '\\(D^2\\)', 'le nombre de lignes'], 1,
     'L’AFC décompose l’écart à l’indépendance.'),
    ('Pour mesurer l’intensité d’une liaison entre deux variables qualitatives, on utilise :',
     ['la \\(p\\)-value du test du \\(\\chi^2\\)', 'le \\(V\\) de Cramér', 'le nombre de cases', 'la valeur propre triviale'], 1,
     'La \\(p\\)-value dépend surtout de la taille de l’échantillon.'),
]
Q_EN['B.5.5'] = [
    ('A contingency table has 4 rows and 6 columns. The maximum number of non-trivial axes of the CA is:',
     ['3', '4', '5', '24'], 0,
     'It equals \\(\\min(p,q)-1=3\\).'),
    ('The total inertia of the cloud of row profiles equals:',
     ['1', '\\(\\phi^2=D^2/n\\)', '\\(D^2\\)', 'the number of rows'], 1,
     'CA breaks down the departure from independence.'),
    ('To measure the strength of a link between two qualitative variables, one uses:',
     ['the \\(p\\)-value of the \\(\\chi^2\\) test', 'Cramér’s \\(V\\)', 'the number of cells', 'the trivial eigenvalue'], 1,
     'The \\(p\\)-value mostly depends on the sample size.'),
]

Q['B.6.5'] = [
    ('Une ACM porte sur 5 variables totalisant 17 modalités. L’inertie totale vaut :',
     ['\\(2{,}4\\)', '\\(3{,}4\\)', '\\(12\\)', '\\(17/5\\)'], 0,
     'On a \\(I_T=J/s-1=17/5-1=2{,}4\\).'),
    ('Dans une ACM, une modalité rare :',
     ['apporte peu d’inertie', 'apporte beaucoup d’inertie', 'n’apporte aucune inertie', 'a la même inertie que les autres'], 1,
     'Son inertie vaut \\((1-f_k)/s\\), d’autant plus grande que \\(f_k\\) est petite.'),
    ('La correction de Benzécri ne retient que les valeurs propres :',
     ['supérieures à 1', 'supérieures à \\(1/s\\)', 'inférieures à \\(1/s\\)', 'non nulles'], 1,
     r"""Ici, \(1/s\) est la valeur propre moyenne de l’ACM."""),
]
Q_EN['B.6.5'] = [
    ('An MCA covers 5 variables with 17 categories in all. The total inertia equals:',
     ['\\(2.4\\)', '\\(3.4\\)', '\\(12\\)', '\\(17/5\\)'], 0,
     'We have \\(I_T=J/s-1=17/5-1=2.4\\).'),
    ('In an MCA, a rare category:',
     ['brings little inertia', 'brings a lot of inertia', 'brings no inertia', 'has the same inertia as the others'], 1,
     'Its inertia equals \\((1-f_k)/s\\), which is larger the smaller \\(f_k\\) is.'),
    ('Benzécri’s correction keeps only the eigenvalues:',
     ['greater than 1', 'greater than \\(1/s\\)', 'smaller than \\(1/s\\)', 'that are non-zero'], 1,
     r"""Here, \(1/s\) is the average eigenvalue of the MCA."""),
]

Q['B.7.5'] = [
    ('D’après le théorème de Huygens, minimiser l’inertie intra-classe revient à :',
     ['minimiser l’inertie totale', 'maximiser l’inertie inter-classes', 'maximiser le nombre de classes', 'minimiser l’inertie inter-classes'], 1,
     'L’inertie totale \\(I_T=I_B+I_W\\) ne dépend pas de la partition.'),
    ('Deux lancements des \\(k\\)-means sur les mêmes données donnent des partitions différentes parce que :',
     ['l’algorithme ne converge pas', 'il converge vers un minimum local qui dépend des centres de départ', 'l’inertie intra-classe augmente', 'le nombre de classes change'], 1,
     'On multiplie donc les initialisations, ou l’on part des barycentres d’une CAH.'),
    ('On coupe le dendrogramme d’une CAH :',
     ['à mi-hauteur', 'juste avant un saut important de la hauteur des fusions', 'au niveau qui donne le plus de classes', 'au niveau de la première fusion'], 1,
     'Au-delà du saut, on regrouperait des classes très différentes.'),
]
Q_EN['B.7.5'] = [
    ('By Huygens’ theorem, minimising the within-class inertia amounts to:',
     ['minimising the total inertia', 'maximising the between-class inertia', 'maximising the number of classes', 'minimising the between-class inertia'], 1,
     'The total inertia \\(I_T=I_B+I_W\\) does not depend on the partition.'),
    ('Two runs of \\(k\\)-means on the same data give different partitions because:',
     ['the algorithm does not converge', 'it converges to a local minimum that depends on the starting centres', 'the within-class inertia increases', 'the number of classes changes'], 1,
     'Several initialisations are therefore run, or one starts from the barycentres of a HAC.'),
    ('The dendrogram of a HAC is cut:',
     ['at mid-height', 'just before a large jump in the height of the merges', 'at the level that gives the most classes', 'at the level of the first merge'], 1,
     'Beyond the jump, very different classes would be grouped together.'),
]
