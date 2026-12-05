"""Cours de data mining : données des pages rédigées pour le site (page « Évaluer un modèle », fiches de
révision), en français et en anglais, structures parallèles : points à retenir et questions (P), questions
complémentaires (R, Q), encart « En pratique » (EP), exercices de fin de page (FIN, TITRES), glossaire (GL).
Les traductions sont écrites par dm/gen_trad.py dans i18n/en/donnees-dm.txt."""

P, P_EN = {}, {}
R, Q, R_EN, Q_EN = {}, {}, {}, {}
EP, EP_EN = {}, {}
FIN, FIN_EN, TITRES, TITRES_EN = {}, {}, {}, {}
VF = ['Vrai', 'Faux']
VF_EN = ['True', 'False']

# ---------------------------------------------------------------------------- évaluer un modèle (B.2.1a)
P['B.2.1a'] = dict(
    retenir=['L’erreur de prédiction se décompose en erreur irréductible, biais au carré et variance : un modèle trop simple est biaisé, un modèle trop souple est variable.',
             'Quand la complexité augmente, l’erreur d’entraînement baisse toujours, l’erreur de test décroît puis remonte : on choisit la complexité qui la minimise.',
             'La validation croisée à \\(K\\) blocs estime l’erreur de généralisation sur le seul jeu d’entraînement ; le jeu de test ne sert qu’une fois, à la fin.',
             'La courbe ROC trace le taux de vrais positifs en fonction du taux de faux positifs quand le seuil varie ; l’AUC est la probabilité qu’un individu de la classe 1 ait un score plus élevé qu’un individu de la classe 0.'],
    qcm=[('Un arbre de décision très profond obtient une erreur nulle sur le jeu d’entraînement et une erreur élevée sur le jeu de test. Il souffre :', ['d’un biais élevé', 'd’une variance élevée', 'd’une erreur irréductible élevée', 'd’un jeu de test trop grand'], 1,
          'Il épouse le bruit du jeu d’entraînement : c’est le surapprentissage, qui se traduit par une forte variance.'),
         ('Dans une validation croisée à 10 blocs, chaque observation sert à l’évaluation :', ['jamais', 'une seule fois', 'dix fois', 'neuf fois'], 1,
          'Chaque observation appartient à un bloc, qui sert une fois à l’évaluation et neuf fois à l’entraînement.'),
         ('Un classifieur dont les scores sont tirés au hasard a une AUC de :', ['0', '0,5', '1', 'cela dépend du seuil'], 1,
          'Sa courbe ROC est la diagonale : un individu de la classe 1 a une chance sur deux d’avoir un score plus élevé qu’un individu de la classe 0.'),
         ('On peut centrer et réduire les variables sur l’ensemble des données avant de lancer une validation croisée, sans conséquence sur l’estimation de l’erreur.', VF, 1,
          'C’est une fuite d’information : les moyennes et écarts-types doivent être calculés sur les seules données d’entraînement de chaque bloc.')])
P_EN['B.2.1a'] = dict(
    retenir=['The prediction error breaks down into irreducible error, squared bias and variance: a model that is too simple is biased, a model that is too flexible is variable.',
             'As complexity increases, the training error always falls, while the test error decreases then rises again: one chooses the complexity that minimises it.',
             '\\(K\\)-fold cross-validation estimates the generalisation error on the training set alone; the test set is used only once, at the end.',
             'The ROC curve plots the true positive rate against the false positive rate as the threshold varies; the AUC is the probability that an individual of class 1 has a higher score than an individual of class 0.'],
    qcm=[('A very deep decision tree achieves zero error on the training set and a high error on the test set. It suffers from:', ['high bias', 'high variance', 'high irreducible error', 'a test set that is too large'], 1,
          'It fits the noise of the training set: this is overfitting, which shows up as high variance.'),
         ('In 10-fold cross-validation, each observation is used for evaluation:', ['never', 'exactly once', 'ten times', 'nine times'], 1,
          'Each observation belongs to one fold, which is used once for evaluation and nine times for training.'),
         ('A classifier whose scores are drawn at random has an AUC of:', ['0', '0.5', '1', 'it depends on the threshold'], 1,
          'Its ROC curve is the diagonal: an individual of class 1 has one chance in two of having a higher score than an individual of class 0.'),
         ('One can centre and standardise the variables on the whole dataset before running a cross-validation, with no consequence for the error estimate.', VF_EN, 1,
          'This is information leakage: the means and standard deviations must be computed on the training data of each fold only.')])

R['B.2.1a'] = ['L’AUC ne dépend d’aucun seuil : elle mesure la qualité du classement des individus par le score ; le choix du seuil, qui fixe la matrice de confusion, se fait ensuite selon le coût relatif des deux erreurs.']
R_EN['B.2.1a'] = ['The AUC does not depend on any threshold: it measures how well the score ranks the individuals; the choice of the threshold, which fixes the confusion matrix, is made afterwards according to the relative cost of the two errors.']
Q['B.2.1a'] = [('Abaisser le seuil de décision d’un classifieur :', ['diminue le taux de vrais positifs', 'augmente à la fois le taux de vrais positifs et le taux de faux positifs', 'ne change pas la courbe ROC', 'augmente l’AUC'], 1,
                'On prédit 1 plus souvent : on détecte davantage de vrais 1, au prix de davantage de fausses alertes ; on se déplace le long de la même courbe ROC.')]
Q_EN['B.2.1a'] = [('Lowering a classifier’s decision threshold:', ['decreases the true positive rate', 'increases both the true positive rate and the false positive rate', 'does not change the ROC curve', 'increases the AUC'], 1,
                   'One predicts 1 more often: more true 1s are detected, at the cost of more false alarms; one moves along the same ROC curve.')]

EP['B.2.1a'] = (['Avant de mettre un modèle de score en production, une banque ou un assureur le valide sur des données qu’il n’a jamais vues : l’AUC, ou l’indice de Gini qui s’en déduit (\\(2\\,\\text{AUC}-1\\)), est l’indicateur de référence des modèles d’octroi de crédit et de détection de fraude. Le seuil, lui, est fixé par le métier, selon le coût d’un mauvais payeur accepté et celui d’un bon client refusé.'],
                'Banque (risque de crédit), assurance, détection de fraude')
EP_EN['B.2.1a'] = (['Before putting a scoring model into production, a bank or an insurer validates it on data it has never seen: the AUC, or the Gini index derived from it (\\(2\\,\\text{AUC}-1\\)), is the reference indicator for credit approval and fraud detection models. The threshold, for its part, is set by the business, according to the cost of an accepted bad payer and that of a rejected good customer.'],
                   'Banking (credit risk), insurance, fraud detection')

FIN['B.2.1a'] = [(r"""Un classifieur attribue les scores suivants à huit individus, dont la classe réelle est indiquée entre parenthèses : 0,9 (1) ; 0,8 (1) ; 0,7 (0) ; 0,6 (1) ; 0,5 (0) ; 0,4 (1) ; 0,3 (0) ; 0,2 (0).

(a) Pour le seuil \(c=0{,}55\), donner la matrice de confusion, puis le taux de vrais positifs et le taux de faux positifs.

(b) Calculer l'AUC en comptant les couples (individu de la classe 1, individu de la classe 0) correctement rangés par le score.

(c) Un analyste propose de choisir le seuil qui maximise l'accuracy sur le jeu de test, puis d'annoncer cette accuracy comme performance du modèle. Qu'en penser ?""",
                  r"""(a) On prédit 1 pour les scores 0,9, 0,8, 0,7 et 0,6. Parmi eux, trois sont réellement de classe 1 (\(t_1=3\)) et un de classe 0 (\(f_1=1\)) ; parmi les quatre autres, un est de classe 1 (\(f_0=1\)) et trois de classe 0 (\(t_0=3\)). D'où \(\text{TPR}=3/4=0{,}75\) et \(\text{FPR}=1/4=0{,}25\).

(b) Il y a \(4\times 4=16\) couples. Les scores de la classe 1 sont 0,9, 0,8, 0,6 et 0,4 ; ceux de la classe 0 sont 0,7, 0,5, 0,3 et 0,2. Le score 0,9 dépasse les quatre scores de la classe 0, de même que 0,8 ; 0,6 en dépasse trois (0,5, 0,3, 0,2) ; 0,4 en dépasse deux (0,3, 0,2). Soit \(4+4+3+2=13\) couples bien rangés : \(\text{AUC}=13/16\approx 0{,}81\).

(c) Le seuil serait choisi sur le jeu de test lui-même : celui-ci n'est plus inédit, et l'accuracy annoncée est optimiste. Il faut choisir le seuil sur le jeu d'entraînement, par validation croisée, puis mesurer une seule fois la performance sur le jeu de test.""")]
FIN_EN['B.2.1a'] = [(r"""A classifier assigns the following scores to eight individuals, whose actual class is given in brackets: 0.9 (1); 0.8 (1); 0.7 (0); 0.6 (1); 0.5 (0); 0.4 (1); 0.3 (0); 0.2 (0).

(a) For the threshold \(c=0.55\), give the confusion matrix, then the true positive rate and the false positive rate.

(b) Compute the AUC by counting the pairs (individual of class 1, individual of class 0) correctly ranked by the score.

(c) An analyst proposes to choose the threshold that maximises accuracy on the test set, then to report this accuracy as the model's performance. What do you think?""",
                     r"""(a) One predicts 1 for the scores 0.9, 0.8, 0.7 and 0.6. Among them, three are actually of class 1 (\(t_1=3\)) and one of class 0 (\(f_1=1\)); among the other four, one is of class 1 (\(f_0=1\)) and three of class 0 (\(t_0=3\)). Hence \(\text{TPR}=3/4=0.75\) and \(\text{FPR}=1/4=0.25\).

(b) There are \(4\times 4=16\) pairs. The scores of class 1 are 0.9, 0.8, 0.6 and 0.4; those of class 0 are 0.7, 0.5, 0.3 and 0.2. The score 0.9 exceeds the four scores of class 0, as does 0.8; 0.6 exceeds three of them (0.5, 0.3, 0.2); 0.4 exceeds two (0.3, 0.2). That is \(4+4+3+2=13\) correctly ranked pairs: \(\text{AUC}=13/16\approx 0.81\).

(c) The threshold would be chosen on the test set itself: it is no longer unseen, and the reported accuracy is optimistic. The threshold must be chosen on the training set, by cross-validation, then the performance measured only once on the test set.""")]
TITRES['B.2.1a'] = ['matrice de confusion, courbe ROC et AUC à la main']
TITRES_EN['B.2.1a'] = ['confusion matrix, ROC curve and AUC by hand']

GL = [
    ('compromis-biais-variance', 'Compromis biais-variance', 'bias-variance trade-off', ['compromis biais-variance'], 'B.2.1a',
     'Décomposition de l’erreur de prédiction en erreur irréductible, biais au carré et variance. Un modèle trop simple a un biais élevé (sous-apprentissage), un modèle trop souple une variance élevée (surapprentissage) ; la meilleure complexité minimise l’erreur de test.'),
    ('validation-croisee', 'Validation croisée', 'cross-validation', ['validation croisée'], 'B.2.1a',
     'Méthode d’estimation de l’erreur de généralisation : on partage le jeu d’entraînement en \\(K\\) blocs, on entraîne le modèle sur \\(K-1\\) d’entre eux et on l’évalue sur le dernier, à tour de rôle, puis on moyenne les \\(K\\) erreurs. Elle sert à choisir un modèle ou ses hyperparamètres sans toucher au jeu de test.'),
    ('courbe-roc', 'Courbe ROC', 'ROC curve', ['courbe ROC', 'courbes ROC'], 'B.2.1a',
     'Courbe qui trace le taux de vrais positifs d’un classifieur en fonction de son taux de faux positifs quand le seuil de décision varie. Elle va de \\((0,0)\\) à \\((1,1)\\) ; la diagonale correspond à un score aléatoire.'),
    ('auc', 'AUC (aire sous la courbe ROC)', 'AUC (area under the ROC curve)', ['AUC'], 'B.2.1a',
     'Aire sous la courbe ROC, comprise entre 0 et 1 : 1 pour un classifieur parfait, 1/2 pour un score aléatoire. C’est la probabilité qu’un individu de la classe 1 obtienne un score plus élevé qu’un individu de la classe 0.'),
    ('hyperparametre', 'Hyperparamètre', 'hyperparameter', ['hyperparamètre', 'hyperparamètres'], 'B.2.1a',
     'Réglage d’un modèle qui n’est pas appris à partir des données mais fixé avant l’entraînement, comme la profondeur d’un arbre ou le nombre de variables tirées à chaque nœud d’une forêt aléatoire. On le choisit par validation croisée.'),
]
GL_EN = [
    ('compromis-biais-variance', 'Bias-variance trade-off', 'bias-variance trade-off', ['bias-variance trade-off'], 'B.2.1a',
     'Decomposition of the prediction error into irreducible error, squared bias and variance. A model that is too simple has high bias (underfitting), a model that is too flexible high variance (overfitting); the best complexity minimises the test error.'),
    ('validation-croisee', 'Cross-validation', 'cross-validation', ['cross-validation'], 'B.2.1a',
     'Method for estimating the generalisation error: the training set is split into \\(K\\) folds, the model is trained on \\(K-1\\) of them and evaluated on the last one, in turn, then the \\(K\\) errors are averaged. It is used to choose a model or its hyperparameters without touching the test set.'),
    ('courbe-roc', 'ROC curve', 'ROC curve', ['ROC curve', 'ROC curves'], 'B.2.1a',
     'Curve that plots a classifier’s true positive rate against its false positive rate as the decision threshold varies. It runs from \\((0,0)\\) to \\((1,1)\\); the diagonal corresponds to a random score.'),
    ('auc', 'AUC (area under the ROC curve)', 'AUC (area under the ROC curve)', ['AUC'], 'B.2.1a',
     'Area under the ROC curve, between 0 and 1: 1 for a perfect classifier, 1/2 for a random score. It is the probability that an individual of class 1 obtains a higher score than an individual of class 0.'),
    ('hyperparametre', 'Hyperparameter', 'hyperparameter', ['hyperparameter', 'hyperparameters'], 'B.2.1a',
     'Setting of a model that is not learnt from the data but fixed before training, such as the depth of a tree or the number of variables drawn at each node of a random forest. It is chosen by cross-validation.'),
]

# codes Python des encadrés « Application informatique » (dans l'ordre des listings de la page)
PY = {}
PY['B.2.1a'] = [
    '''import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, RocCurveDisplay
iris = load_iris(as_frame=True)
donnees = iris.frame[iris.frame["target"] != 0]            # versicolor et virginica
X = donnees[["sepal length (cm)", "sepal width (cm)"]]
y = (donnees["target"] == 2).astype(int)                   # 1 pour virginica
X_app, X_test, y_app, y_test = train_test_split(X, y, test_size=30, random_state=1, stratify=y)  # 30 fleurs mises de côté
logit = LogisticRegression(C=np.inf).fit(X_app, y_app)     # régression logistique sans pénalisation
score = logit.predict_proba(X_test)[:, 1]                  # probabilités prédites
print(roc_auc_score(y_test, score))                        # AUC sur le jeu de test
RocCurveDisplay.from_predictions(y_test, score)            # courbe ROC sur le jeu de test''',
    '''from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
plis = StratifiedKFold(n_splits=10, shuffle=True, random_state=1)                     # 10 blocs stratifiés
auc_logit = cross_val_score(LogisticRegression(C=np.inf), X, y, cv=plis, scoring="roc_auc")
auc_foret = cross_val_score(RandomForestClassifier(n_estimators=500, random_state=1), X, y, cv=plis, scoring="roc_auc")
print(auc_logit.mean(), auc_logit.std())   # AUC moyenne et écart-type sur les 10 blocs
print(auc_foret.mean(), auc_foret.std())''',
]

# ------------------------------------------------------------------ 6.4 indice de silhouette et règles d'association
P['B.7.4a'] = dict(
    retenir=['L’indice de silhouette d’un individu compare la distance moyenne à sa classe à la distance moyenne à la classe voisine ; il est compris entre −1 et 1.',
             'On retient le nombre de classes qui rend la silhouette moyenne la plus grande ; une silhouette moyenne inférieure à 0,25 signale une structure peu marquée.',
             'Une règle d’association A ⇒ B se juge par son support, sa confiance et son lift ; un lift supérieur à 1 signale une association positive.',
             'D’après le principe d’Apriori, un ensemble d’articles ne peut pas être plus fréquent que l’un de ses sous-ensembles, ce qui permet d’écarter des candidats sans les compter.'],
    qcm=[('Un individu a un indice de silhouette négatif. Cela signifie qu’il est :', ['parfaitement classé', 'en moyenne plus proche d’une autre classe que de la sienne', 'seul dans sa classe', 'au centre de sa classe'], 1,
          'On a alors \\(b(i)<a(i)\\) : l’individu est probablement mal classé.'),
         ('Pour choisir le nombre de classes avec l’indice de silhouette, on retient le nombre qui :', ['minimise la silhouette moyenne', 'maximise la silhouette moyenne', 'donne une silhouette moyenne nulle', 'maximise l’inertie intra-classe'], 1,
          'Une silhouette moyenne élevée traduit des classes à la fois homogènes et bien séparées.'),
         ('Une règle A ⇒ B a une confiance de 0,9 et un lift de 1. On en conclut que :', ['A et B sont fortement associés', 'acheter A ne change pas la probabilité d’acheter B', 'B est rare', 'la règle est fausse'], 1,
          'Un lift de 1 signifie que la confiance est égale au support de B : la règle ne fait que refléter la fréquence de B.'),
         ('Si l’ensemble {pain, beurre} n’est pas fréquent, l’ensemble {pain, beurre, lait} :', ['peut être fréquent', 'n’est pas fréquent non plus', 'a un support supérieur', 'a un lift supérieur à 1'], 1,
          'C’est le principe d’Apriori : le support d’un ensemble ne dépasse jamais celui de ses sous-ensembles.')])
P_EN['B.7.4a'] = dict(
    retenir=['The silhouette index of an individual compares the mean distance to its cluster with the mean distance to the neighbouring cluster; it lies between −1 and 1.',
             'The number of clusters that makes the mean silhouette largest is kept; a mean silhouette below 0.25 signals a weak structure.',
             'An association rule A ⇒ B is judged by its support, its confidence and its lift; a lift greater than 1 signals a positive association.',
             'By the Apriori principle, a set of items cannot be more frequent than any of its subsets, which makes it possible to discard candidates without counting them.'],
    qcm=[('An individual has a negative silhouette index. This means that it is:', ['perfectly classified', 'on average closer to another cluster than to its own', 'alone in its cluster', 'at the centre of its cluster'], 1,
          'We then have \\(b(i)<a(i)\\): the individual is probably misclassified.'),
         ('To choose the number of clusters with the silhouette index, one keeps the number that:', ['minimises the mean silhouette', 'maximises the mean silhouette', 'gives a zero mean silhouette', 'maximises the within-cluster inertia'], 1,
          'A high mean silhouette reflects clusters that are both homogeneous and well separated.'),
         ('A rule A ⇒ B has a confidence of 0.9 and a lift of 1. One concludes that:', ['A and B are strongly associated', 'buying A does not change the probability of buying B', 'B is rare', 'the rule is false'], 1,
          'A lift of 1 means that the confidence equals the support of B: the rule merely reflects the frequency of B.'),
         ('If the set {bread, butter} is not frequent, the set {bread, butter, milk}:', ['may be frequent', 'is not frequent either', 'has a higher support', 'has a lift greater than 1'], 1,
          'This is the Apriori principle: the support of a set never exceeds that of its subsets.')])

FIN['B.7.4a'] = [(r"""Une enseigne observe 200 tickets de caisse : 80 contiennent des pâtes, 50 de la sauce tomate, 40 à la fois des pâtes et de la sauce tomate, et 30 du parmesan, dont 20 avec des pâtes.

(a) Calculer le support, la confiance et le lift des règles « pâtes \(\Rightarrow\) sauce tomate » et « sauce tomate \(\Rightarrow\) pâtes ». Commenter.

(b) Mêmes questions pour la règle « parmesan \(\Rightarrow\) pâtes ».

(c) Avec des seuils de support de 0,15 et de confiance de 0,6, quelles règles retient-on ? Laquelle est la plus intéressante pour placer les produits en rayon ?

(d) Combien de tickets contenant à la fois des pâtes, de la sauce tomate et du parmesan peut-il y avoir au plus ? Quelle propriété cela illustre-t-il ?""",
                  r"""(a) Le support de la règle est \(s(\text{pâtes}\cup\text{sauce})=40/200=0{,}2\). La règle « pâtes \(\Rightarrow\) sauce » a une confiance de \(0{,}2/0{,}4=0{,}5\) et un lift de \(0{,}5/0{,}25=2\) ; la règle « sauce \(\Rightarrow\) pâtes » a une confiance de \(0{,}2/0{,}25=0{,}8\) et le même lift, 2, puisque le lift est symétrique. Les deux produits sont achetés ensemble deux fois plus souvent que s’ils étaient indépendants ; mais la confiance dépend du sens de la règle : 80 % des acheteurs de sauce prennent des pâtes, la moitié seulement des acheteurs de pâtes prennent de la sauce.

(b) Le support vaut \(20/200=0{,}1\), la confiance \(0{,}1/0{,}15\approx 0{,}67\) et le lift \(0{,}67/0{,}4\approx 1{,}67\).

(c) La règle « pâtes \(\Rightarrow\) sauce » a une confiance trop faible (0,5) et la règle « parmesan \(\Rightarrow\) pâtes » un support trop faible (0,1) : seule « sauce tomate \(\Rightarrow\) pâtes » est retenue. Avec un lift de 2 et une confiance de 0,8, elle justifie de placer les pâtes près de la sauce tomate.

(d) Au plus 20, puisque ces tickets font partie des 20 tickets qui contiennent à la fois des pâtes et du parmesan : le support d’un ensemble ne dépasse jamais celui de ses sous-ensembles. C’est le principe d’Apriori.""")]
FIN_EN['B.7.4a'] = [(r"""A retailer observes 200 till receipts: 80 contain pasta, 50 tomato sauce, 40 both pasta and tomato sauce, and 30 parmesan, 20 of which also contain pasta.

(a) Compute the support, the confidence and the lift of the rules “pasta \(\Rightarrow\) tomato sauce” and “tomato sauce \(\Rightarrow\) pasta”. Comment.

(b) Same questions for the rule “parmesan \(\Rightarrow\) pasta”.

(c) With a support threshold of 0.15 and a confidence threshold of 0.6, which rules are kept? Which is the most useful for placing products on the shelves?

(d) At most how many receipts can contain pasta, tomato sauce and parmesan all at once? What property does this illustrate?""",
                     r"""(a) The support of the rule is \(s(\text{pasta}\cup\text{sauce})=40/200=0.2\). The rule “pasta \(\Rightarrow\) sauce” has a confidence of \(0.2/0.4=0.5\) and a lift of \(0.5/0.25=2\); the rule “sauce \(\Rightarrow\) pasta” has a confidence of \(0.2/0.25=0.8\) and the same lift, 2, since the lift is symmetric. The two products are bought together twice as often as if they were independent; but the confidence depends on the direction of the rule: 80% of sauce buyers take pasta, only half of pasta buyers take sauce.

(b) The support is \(20/200=0.1\), the confidence \(0.1/0.15\approx 0.67\) and the lift \(0.67/0.4\approx 1.67\).

(c) The rule “pasta \(\Rightarrow\) sauce” has too low a confidence (0.5) and the rule “parmesan \(\Rightarrow\) pasta” too low a support (0.1): only “tomato sauce \(\Rightarrow\) pasta” is kept. With a lift of 2 and a confidence of 0.8, it justifies placing pasta near the tomato sauce.

(d) At most 20, since these receipts are among the 20 receipts that contain both pasta and parmesan: the support of a set never exceeds that of its subsets. This is the Apriori principle.""")]
TITRES['B.7.4a'] = ['support, confiance et lift d’un panier']
TITRES_EN['B.7.4a'] = ['support, confidence and lift of a basket']

GL += [
    ('indice-silhouette', 'Indice de silhouette', 'silhouette index', ['indice de silhouette', 'silhouette moyenne'], 'B.7.4a',
     'Indice compris entre −1 et 1 qui compare, pour un individu, la distance moyenne aux autres membres de sa classe et la distance moyenne à la classe voisine. La silhouette moyenne d’une partition sert à choisir le nombre de classes.'),
    ('regle-association', 'Règle d’association', 'association rule', ['règle d’association', 'règles d’association'], 'B.7.4a',
     'Règle de la forme A ⇒ B entre deux ensembles d’articles d’une base de transactions, jugée par son support, sa confiance et son lift. Elle sert notamment à l’analyse du panier de la ménagère.'),
    ('lift', 'Lift', 'lift', ['lift'], 'B.7.4a',
     'Rapport entre la confiance d’une règle d’association A ⇒ B et le support de B. Un lift supérieur à 1 signale que A et B sont achetés ensemble plus souvent que s’ils étaient indépendants.'),
]
GL_EN += [
    ('indice-silhouette', 'Silhouette index', 'silhouette index', ['silhouette index', 'mean silhouette'], 'B.7.4a',
     'Index between −1 and 1 that compares, for an individual, the mean distance to the other members of its cluster and the mean distance to the neighbouring cluster. The mean silhouette of a partition is used to choose the number of clusters.'),
    ('regle-association', 'Association rule', 'association rule', ['association rule', 'association rules'], 'B.7.4a',
     'Rule of the form A ⇒ B between two sets of items in a transaction database, judged by its support, its confidence and its lift. It is used in particular for market basket analysis.'),
    ('lift', 'Lift', 'lift', ['lift'], 'B.7.4a',
     'Ratio between the confidence of an association rule A ⇒ B and the support of B. A lift greater than 1 signals that A and B are bought together more often than if they were independent.'),
]

PY['B.7.4a'] = ['from sklearn.metrics import silhouette_samples, silhouette_score\ns = silhouette_samples(coord, km.labels_)  # Indice de silhouette de chaque athlète\nprint(pd.Series(s.round(2), index=db_active.index))\nprint(s.mean())  # Silhouette moyenne de la partition en trois classes\nfor k in range(2, 7):  # Silhouette moyenne pour k = 2, ..., 6\n    cl = KMeans(n_clusters=k, n_init=25, random_state=1).fit_predict(coord)\n    print(k, round(silhouette_score(coord, cl), 3))', 'import pandas as pd\npaniers = [["pain", "beurre", "confiture"], ["pain", "beurre"], ["pain", "lait"], ["croissant", "café"],\n           ["pain", "beurre", "lait"], ["croissant", "café", "lait"], ["pain", "beurre", "confiture", "café"],\n           ["croissant", "café"], ["pain", "confiture"], ["pain", "beurre", "café"]]\nproduits = sorted({p for panier in paniers for p in panier})\nX = pd.DataFrame([[int(p in panier) for p in produits] for panier in paniers], columns=produits)  # Un ticket par ligne\nsupport = X.mean()  # Support de chaque produit\nregles = pd.DataFrame([(a, b) for a in produits for b in produits if a != b], columns=["A", "B"])  # Règles A => B\nregles["support"] = [(X[a] * X[b]).mean() for a, b in zip(regles["A"], regles["B"])]\nregles["confiance"] = regles["support"] / support[regles["A"]].values\nregles["lift"] = regles["confiance"] / support[regles["B"]].values\nretenues = regles[(regles["support"] >= 0.3) & (regles["confiance"] >= 0.6)]  # Seuils de support et de confiance\nprint(retenues.sort_values("lift", ascending=False))']

# ------------------------------------------------------------------ 1.1 préparation des données
P['B.2.0'] = dict(
    retenir=['Une variable manque complètement au hasard (MCAR), au hasard (MAR) ou de façon non aléatoire (MNAR) ; dans ce dernier cas, aucune méthode simple ne suffit.',
             'Remplacer les valeurs manquantes par la moyenne multiplie la variance empirique par la part \\(n_1/n\\) des valeurs observées.',
             'La règle de Tukey signale les observations extérieures à \\([Q_1-1{,}5\\,\\text{EI}\\,;\\,Q_3+1{,}5\\,\\text{EI}]\\) : elle repère des valeurs à examiner, non à supprimer.',
             'Une variable qualitative à \\(m\\) modalités s’encode en indicatrices ; avec une constante, on en garde \\(m-1\\). Imputations, bornes et encodages se calculent sur le seul jeu d’entraînement.'],
    qcm=[('Dans une enquête, les personnes aux revenus élevés refusent plus souvent de déclarer leur revenu. Ces données manquantes sont :', ['MCAR', 'MAR', 'MNAR', 'sans conséquence'], 2,
          'Le fait que le revenu manque dépend de la valeur du revenu lui-même.'),
         ('On impute 20 valeurs manquantes sur 100 par la moyenne des 80 valeurs observées, de variance empirique 50. La variance empirique de la série complétée vaut :', ['50', '40', '62,5', '10'], 1,
          'Elle vaut \\((n_1/n)\\,s_1^2=0{,}8\\times 50=40\\).'),
         ('Avec \\(Q_1=10\\) et \\(Q_3=20\\), la règle de Tukey déclare aberrante une valeur supérieure à :', ['25', '30', '35', '40'], 2,
          'L’écart interquartile vaut 10, et la borne supérieure \\(20+1{,}5\\times 10=35\\).'),
         ('Dans une régression avec constante, on peut introduire les cinq indicatrices d’une variable à cinq modalités.', VF, 1,
          'Leur somme est égale à la colonne de la constante : la matrice des variables explicatives n’est pas de rang plein.')])
P_EN['B.2.0'] = dict(
    retenir=['A variable is missing completely at random (MCAR), at random (MAR) or not at random (MNAR); in the latter case, no simple method is enough.',
             'Replacing missing values by the mean multiplies the empirical variance by the share \\(n_1/n\\) of observed values.',
             'Tukey’s rule flags the observations outside \\([Q_1-1.5\\,\\text{IQR}\\,;\\,Q_3+1.5\\,\\text{IQR}]\\): it spots values to examine, not to delete.',
             'A qualitative variable with \\(m\\) categories is encoded as indicators; with an intercept, \\(m-1\\) of them are kept. Imputations, bounds and encodings are computed on the training set only.'],
    qcm=[('In a survey, high earners refuse more often to report their income. These missing data are:', ['MCAR', 'MAR', 'MNAR', 'without consequence'], 2,
          'Whether income is missing depends on the value of income itself.'),
         ('20 missing values out of 100 are imputed by the mean of the 80 observed values, whose empirical variance is 50. The empirical variance of the completed series is:', ['50', '40', '62.5', '10'], 1,
          'It is \\((n_1/n)\\,s_1^2=0.8\\times 50=40\\).'),
         ('With \\(Q_1=10\\) and \\(Q_3=20\\), Tukey’s rule declares as an outlier a value greater than:', ['25', '30', '35', '40'], 2,
          'The interquartile range is 10, and the upper bound \\(20+1.5\\times 10=35\\).'),
         ('In a regression with an intercept, the five indicators of a variable with five categories can all be included.', VF_EN, 1,
          'Their sum equals the intercept column: the matrix of explanatory variables is not of full rank.')])
FIN['B.2.0'] = [(r"""On dispose des dix valeurs suivantes d'une variable, dont deux manquent : \(4\), \(7\), \(5\), NA, \(6\), \(8\), \(5\), NA, \(30\), \(6\).

(a) Calculer la moyenne et la variance empirique des huit valeurs observées.

(b) On impute les deux valeurs manquantes par la moyenne. Calculer la moyenne et la variance empirique de la série complétée, et vérifier la formule du cours.

(c) Calculer les quartiles des huit valeurs observées (on prendra pour \(Q_1\) la moyenne des deuxième et troisième valeurs ordonnées, et pour \(Q_3\) celle des sixième et septième), puis appliquer la règle de Tukey. Que faire de la valeur signalée ?

(d) Reprendre la question (b) avec une imputation par la médiane des valeurs observées. Pourquoi la médiane est-elle ici préférable ?""",
                 r"""(a) La somme vaut \(4+7+5+6+8+5+30+6=71\), d'où \(\overline{x}=71/8=8{,}875\). La somme des carrés vaut \(16+49+25+36+64+25+900+36=1\,151\), d'où \(s_1^2=1\,151/8-8{,}875^2\approx 143{,}875-78{,}77=65{,}11\).

(b) La moyenne reste \(8{,}875\). Les valeurs imputées n'ajoutent rien à la somme des carrés des écarts : \(s^2=8\times 65{,}11/10\approx 52{,}09=(8/10)\,s_1^2\).

(c) Les valeurs ordonnées sont \(4, 5, 5, 6, 6, 7, 8, 30\) : \(Q_1=5\), \(Q_3=7{,}5\), \(\text{EI}=2{,}5\). L'intervalle de Tukey est \([1{,}25\,;\,11{,}25]\) : la valeur 30 est signalée. On vérifie d'abord s'il s'agit d'une erreur de saisie (un 3 suivi d'un 0 parasite, par exemple) ; si c'est une valeur réelle, on la garde, en le signalant.

(d) La médiane des valeurs observées vaut 6. La série complétée a pour moyenne \((71+12)/10=8{,}3\). La médiane n'est pas tirée vers le haut par la valeur 30, alors que la moyenne, 8,875, dépasse sept des huit valeurs observées : elle représente mal une valeur typique.""")]
FIN_EN['B.2.0'] = [(r"""We have the following ten values of a variable, two of which are missing: \(4\), \(7\), \(5\), NA, \(6\), \(8\), \(5\), NA, \(30\), \(6\).

(a) Compute the mean and the empirical variance of the eight observed values.

(b) The two missing values are imputed by the mean. Compute the mean and the empirical variance of the completed series, and check the formula of the course.

(c) Compute the quartiles of the eight observed values (take for \(Q_1\) the mean of the second and third ordered values, and for \(Q_3\) that of the sixth and seventh), then apply Tukey's rule. What should be done with the flagged value?

(d) Redo question (b) with imputation by the median of the observed values. Why is the median preferable here?""",
                    r"""(a) The sum is \(4+7+5+6+8+5+30+6=71\), hence \(\overline{x}=71/8=8.875\). The sum of squares is \(16+49+25+36+64+25+900+36=1,151\), hence \(s_1^2=1,151/8-8.875^2\approx 143.875-78.77=65.11\).

(b) The mean remains \(8.875\). The imputed values add nothing to the sum of squared deviations: \(s^2=8\times 65.11/10\approx 52.09=(8/10)\,s_1^2\).

(c) The ordered values are \(4, 5, 5, 6, 6, 7, 8, 30\): \(Q_1=5\), \(Q_3=7.5\), \(\text{IQR}=2.5\). Tukey's interval is \([1.25\,;\,11.25]\): the value 30 is flagged. One first checks whether it is a data entry error (a 3 followed by a stray 0, for example); if it is a real value, it is kept, and this is reported.

(d) The median of the observed values is 6. The completed series has mean \((71+12)/10=8.3\). The median is not pulled upwards by the value 30, whereas the mean, 8.875, exceeds seven of the eight observed values: it poorly represents a typical value.""")]
TITRES['B.2.0'] = ['imputation, variance et règle de Tukey']
TITRES_EN['B.2.0'] = ['imputation, variance and Tukey’s rule']

# ------------------------------------------------------------------ 1.4 boosting
P['B.2.1b'] = dict(
    retenir=['Le boosting construit des apprenants faibles l’un après l’autre, chacun se concentrant sur les erreurs des précédents ; il réduit surtout le biais, là où une forêt réduit la variance.',
             'AdaBoost donne à un apprenant d’erreur pondérée \\(\\varepsilon_t\\) le poids \\(\\alpha_t=\\frac{1}{2}\\ln((1-\\varepsilon_t)/\\varepsilon_t)\\), qui minimise la perte exponentielle.',
             'Le gradient boosting ajuste chaque arbre aux pseudo-résidus, opposés de la dérivée de la perte : les résidus pour la perte quadratique, \\(y_i-p_i\\) pour la perte logistique.',
             'Le nombre d’arbres, le taux d’apprentissage et la profondeur se règlent par validation croisée : le boosting surapprend quand le nombre d’arbres devient trop grand.'],
    qcm=[('Un apprenant faible a une erreur pondérée de 0,2. Son poids dans AdaBoost vaut :', ['\\(\\ln 2\\approx 0{,}69\\)', '\\(\\ln 4\\approx 1{,}39\\)', '0,8', '0,2'], 0,
          '\\(\\alpha=\\frac{1}{2}\\ln(0{,}8/0{,}2)=\\frac{1}{2}\\ln 4=\\ln 2\\).'),
         ('Après la mise à jour des poids d’AdaBoost, l’erreur pondérée de l’apprenant qui vient d’être ajouté vaut :', ['0', '\\(\\varepsilon_t\\)', '1/2', '1'], 2,
          'Les observations bien et mal classées ont alors le même poids total, \\(\\sqrt{\\varepsilon_t(1-\\varepsilon_t)}\\).'),
         ('En gradient boosting avec la perte quadratique, chaque arbre est ajusté :', ['aux valeurs \\(y_i\\)', 'aux résidus du modèle courant', 'aux poids des observations', 'aux probabilités prédites'], 1,
          'L’opposé de la dérivée de \\(\\frac{1}{2}(y-F)^2\\) par rapport à \\(F\\) est le résidu \\(y-F\\).'),
         ('Comme une forêt aléatoire, le boosting ne surapprend pas quand on augmente le nombre d’arbres.', VF, 1,
          'Chaque arbre corrige les erreurs restantes, bruit compris : au-delà d’un certain nombre d’arbres, l’erreur de validation remonte.')])
P_EN['B.2.1b'] = dict(
    retenir=['Boosting builds weak learners one after the other, each focusing on the errors of the previous ones; it mainly reduces bias, whereas a forest reduces variance.',
             'AdaBoost gives a learner with weighted error \\(\\varepsilon_t\\) the weight \\(\\alpha_t=\\frac{1}{2}\\ln((1-\\varepsilon_t)/\\varepsilon_t)\\), which minimises the exponential loss.',
             'Gradient boosting fits each tree to the pseudo-residuals, the opposites of the derivative of the loss: the residuals for the squared loss, \\(y_i-p_i\\) for the logistic loss.',
             'The number of trees, the learning rate and the depth are tuned by cross-validation: boosting overfits when the number of trees becomes too large.'],
    qcm=[('A weak learner has a weighted error of 0.2. Its weight in AdaBoost is:', ['\\(\\ln 2\\approx 0.69\\)', '\\(\\ln 4\\approx 1.39\\)', '0.8', '0.2'], 0,
          '\\(\\alpha=\\frac{1}{2}\\ln(0.8/0.2)=\\frac{1}{2}\\ln 4=\\ln 2\\).'),
         ('After AdaBoost’s weight update, the weighted error of the learner that has just been added is:', ['0', '\\(\\varepsilon_t\\)', '1/2', '1'], 2,
          'Correctly and incorrectly classified observations then have the same total weight, \\(\\sqrt{\\varepsilon_t(1-\\varepsilon_t)}\\).'),
         ('In gradient boosting with the squared loss, each tree is fitted:', ['to the values \\(y_i\\)', 'to the residuals of the current model', 'to the weights of the observations', 'to the predicted probabilities'], 1,
          'The opposite of the derivative of \\(\\frac{1}{2}(y-F)^2\\) with respect to \\(F\\) is the residual \\(y-F\\).'),
         ('Like a random forest, boosting does not overfit when the number of trees increases.', VF_EN, 1,
          'Each tree corrects the remaining errors, noise included: beyond a certain number of trees, the validation error rises again.')])
FIN['B.2.1b'] = [(r"""On applique AdaBoost à cinq observations, d'étiquettes \(y=(1, 1, -1, -1, 1)\), de poids initiaux égaux à \(1/5\). Le premier apprenant faible prédit \(h_1=(1, 1, -1, 1, -1)\).

(a) Calculer l'erreur pondérée \(\varepsilon_1\) et le poids \(\alpha_1\) de cet apprenant.

(b) Calculer les nouveaux poids, puis les normaliser pour que leur somme vaille 1.

(c) Vérifier que l'erreur pondérée de \(h_1\) avec les nouveaux poids vaut 1/2.

(d) Le second apprenant prédit \(h_2=(1, 1, -1, -1, -1)\). Calculer son erreur pondérée avec les nouveaux poids et son poids \(\alpha_2\). Quelle est la prédiction du classifieur \(\text{signe}(\alpha_1h_1+\alpha_2h_2)\) pour chaque observation ?""",
                 r"""(a) \(h_1\) se trompe sur les observations 4 et 5 : \(\varepsilon_1=2/5=0{,}4\), et \(\alpha_1=\frac{1}{2}\ln(0{,}6/0{,}4)=\frac{1}{2}\ln 1{,}5\approx 0{,}203\).

(b) Les poids des observations bien classées sont multipliés par \(\mathrm{e}^{-\alpha_1}=\sqrt{0{,}4/0{,}6}\approx 0{,}816\), ceux des mal classées par \(\mathrm{e}^{\alpha_1}\approx 1{,}225\) : on obtient \(0{,}163\) pour les observations 1 à 3 et \(0{,}245\) pour les observations 4 et 5. Leur somme vaut \(3\times 0{,}163+2\times 0{,}245\approx 0{,}980\) ; après normalisation : \(1/6\approx 0{,}167\) pour les trois premières, \(1/4=0{,}25\) pour les deux dernières.

(c) L'erreur pondérée de \(h_1\) est le poids des observations 4 et 5 : \(0{,}25+0{,}25=0{,}5\).

(d) \(h_2\) ne se trompe que sur l'observation 5 : \(\varepsilon_2=0{,}25\), et \(\alpha_2=\frac{1}{2}\ln 3\approx 0{,}549\). On a \(F=\alpha_1h_1+\alpha_2h_2=(0{,}752\,;\,0{,}752\,;\,-0{,}752\,;\,-0{,}346\,;\,-0{,}752)\), d'où les prédictions \((1, 1, -1, -1, -1)\) : seule l'observation 5 reste mal classée.""")]
FIN_EN['B.2.1b'] = [(r"""AdaBoost is applied to five observations, with labels \(y=(1, 1, -1, -1, 1)\) and initial weights equal to \(1/5\). The first weak learner predicts \(h_1=(1, 1, -1, 1, -1)\).

(a) Compute the weighted error \(\varepsilon_1\) and the weight \(\alpha_1\) of this learner.

(b) Compute the new weights, then normalise them so that they sum to 1.

(c) Check that the weighted error of \(h_1\) with the new weights is 1/2.

(d) The second learner predicts \(h_2=(1, 1, -1, -1, -1)\). Compute its weighted error with the new weights and its weight \(\alpha_2\). What is the prediction of the classifier \(\text{sign}(\alpha_1h_1+\alpha_2h_2)\) for each observation?""",
                    r"""(a) \(h_1\) is wrong on observations 4 and 5: \(\varepsilon_1=2/5=0.4\), and \(\alpha_1=\frac{1}{2}\ln(0.6/0.4)=\frac{1}{2}\ln 1.5\approx 0.203\).

(b) The weights of the correctly classified observations are multiplied by \(\mathrm{e}^{-\alpha_1}=\sqrt{0.4/0.6}\approx 0.816\), those of the misclassified ones by \(\mathrm{e}^{\alpha_1}\approx 1.225\): we obtain \(0.163\) for observations 1 to 3 and \(0.245\) for observations 4 and 5. Their sum is \(3\times 0.163+2\times 0.245\approx 0.980\); after normalisation: \(1/6\approx 0.167\) for the first three, \(1/4=0.25\) for the last two.

(c) The weighted error of \(h_1\) is the weight of observations 4 and 5: \(0.25+0.25=0.5\).

(d) \(h_2\) is wrong only on observation 5: \(\varepsilon_2=0.25\), and \(\alpha_2=\frac{1}{2}\ln 3\approx 0.549\). We have \(F=\alpha_1h_1+\alpha_2h_2=(0.752\,;\,0.752\,;\,-0.752\,;\,-0.346\,;\,-0.752)\), hence the predictions \((1, 1, -1, -1, -1)\): only observation 5 remains misclassified.""")]
TITRES['B.2.1b'] = ['deux étapes d’AdaBoost à la main']
TITRES_EN['B.2.1b'] = ['two steps of AdaBoost by hand']

# ------------------------------------------------------------------ 2.1 k plus proches voisins
P['B.2.1k'] = dict(
    retenir=['Les \\(k\\) plus proches voisins prédisent la classe majoritaire, ou la moyenne, des \\(k\\) observations d’entraînement les plus proches ; la méthode n’estime aucun paramètre.',
             'Les variables doivent être réduites, avec les moyennes et écarts-types du jeu d’entraînement, pour qu’aucune n’écrase les autres dans la distance.',
             'Un petit \\(k\\) donne un faible biais et une forte variance, un grand \\(k\\) l’inverse ; on choisit \\(k\\) par validation croisée, l’erreur d’entraînement de \\(k=1\\) étant toujours nulle.',
             'En grande dimension, les voisins ne sont plus proches : un hypercube qui contient une proportion \\(r\\) des observations a un côté \\(r^{1/p}\\).'],
    qcm=[('Avec \\(k=1\\) et des observations distinctes, l’erreur d’entraînement des plus proches voisins vaut :', ['0', '1/2', 'l’erreur de Bayes', 'l’erreur de validation croisée'], 0,
          'Chaque observation d’entraînement est sa propre plus proche voisine.'),
         ('Quand \\(k\\) augmente, la règle des \\(k\\) plus proches voisins :', ['voit sa variance augmenter', 'voit son biais augmenter et sa variance diminuer', 'surapprend davantage', 'ne change pas'], 1,
          'La prédiction devient plus lisse : à la limite \\(k=n\\), elle est constante.'),
         ('Avec dix variables uniformes, le côté d’un hypercube qui contient en moyenne 1 % des observations vaut environ :', ['0,01', '0,1', '0,63', '0,99'], 2,
          '\\(0{,}01^{1/10}=10^{-0{,}2}\\approx 0{,}63\\).'),
         ('Il est inutile de réduire les variables avant d’appliquer les plus proches voisins, puisque la méthode n’estime aucun paramètre.', VF, 1,
          'La distance euclidienne est dominée par les variables de grande variance : sans réduction, elles décident seules des voisins.')])
P_EN['B.2.1k'] = dict(
    retenir=['The \\(k\\) nearest neighbours predict the majority class, or the mean, of the \\(k\\) closest training observations; the method estimates no parameter.',
             'The variables must be scaled, with the means and standard deviations of the training set, so that none crushes the others in the distance.',
             'A small \\(k\\) gives low bias and high variance, a large \\(k\\) the opposite; \\(k\\) is chosen by cross-validation, the training error of \\(k=1\\) being always zero.',
             'In high dimension, the neighbours are no longer close: a hypercube containing a proportion \\(r\\) of the observations has side \\(r^{1/p}\\).'],
    qcm=[('With \\(k=1\\) and distinct observations, the training error of the nearest neighbours is:', ['0', '1/2', 'the Bayes error', 'the cross-validation error'], 0,
          'Each training observation is its own nearest neighbour.'),
         ('As \\(k\\) increases, the \\(k\\) nearest neighbours rule:', ['sees its variance increase', 'sees its bias increase and its variance decrease', 'overfits more', 'does not change'], 1,
          'The prediction becomes smoother: in the limit \\(k=n\\), it is constant.'),
         ('With ten uniform variables, the side of a hypercube containing on average 1% of the observations is about:', ['0.01', '0.1', '0.63', '0.99'], 2,
          '\\(0.01^{1/10}=10^{-0.2}\\approx 0.63\\).'),
         ('There is no need to scale the variables before applying nearest neighbours, since the method estimates no parameter.', VF_EN, 1,
          'The Euclidean distance is dominated by the variables with large variance: without scaling, they alone decide the neighbours.')])
FIN['B.2.1k'] = [(r"""Le jeu d'entraînement contient six points du plan, avec leur classe : \(A=(1,1)\) et \(B=(2,1)\) de classe 0, \(C=(1,3)\) de classe 1, \(D=(4,4)\) et \(E=(5,3)\) de classe 1, \(F=(3,1)\) de classe 0. On classe le point \(\textbf{x}=(3,3)\) avec la distance euclidienne.

(a) Calculer les distances de \(\textbf{x}\) aux six points et les ranger par ordre croissant.

(b) Classer \(\textbf{x}\) par la règle des \(k\) plus proches voisins pour \(k=1\), \(k=3\) et \(k=5\).

(c) On multiplie la seconde coordonnée de tous les points par 10, comme si elle était exprimée dans une unité dix fois plus petite. Quel est alors le plus proche voisin de \(\textbf{x}=(3,30)\) ? Que faut-il en conclure ?""",
                 r"""(a) \(d(\textbf{x},C)=2\), \(d(\textbf{x},D)=\sqrt{2}\approx 1{,}41\), \(d(\textbf{x},E)=2\), \(d(\textbf{x},F)=2\), \(d(\textbf{x},B)=\sqrt{5}\approx 2{,}24\), \(d(\textbf{x},A)=\sqrt{8}\approx 2{,}83\). Par ordre croissant : \(D\), puis \(C\), \(E\) et \(F\) à égalité, puis \(B\) et \(A\).

(b) Pour \(k=1\), le plus proche voisin est \(D\), de classe 1. Pour \(k=3\), il faut départager trois points à la distance 2 ; quels que soient les deux retenus avec \(D\), au moins un est de classe 1 (\(C\) ou \(E\)), donc au moins deux voisins sur trois sont de classe 1 : \(\textbf{x}\) est classé 1. Pour \(k=5\), les voisins sont \(D, C, E, F, B\) : trois de classe 1, deux de classe 0, et \(\textbf{x}\) est classé 1.

(c) Les points deviennent \(A=(1,10)\), \(B=(2,10)\), \(C=(1,30)\), \(D=(4,40)\), \(E=(5,30)\), \(F=(3,10)\). Le plus proche voisin de \((3,30)\) est maintenant \(C\) ou \(E\), à la distance 2, alors que \(D\) est à la distance \(\sqrt{1+100}\approx 10{,}05\) : la seconde coordonnée domine la distance. Le résultat dépend des unités : il faut réduire les variables avant d'appliquer la méthode.""")]
FIN_EN['B.2.1k'] = [(r"""The training set contains six points of the plane, with their class: \(A=(1,1)\) and \(B=(2,1)\) of class 0, \(C=(1,3)\) of class 1, \(D=(4,4)\) and \(E=(5,3)\) of class 1, \(F=(3,1)\) of class 0. The point \(\textbf{x}=(3,3)\) is classified with the Euclidean distance.

(a) Compute the distances from \(\textbf{x}\) to the six points and sort them in increasing order.

(b) Classify \(\textbf{x}\) with the \(k\) nearest neighbours rule for \(k=1\), \(k=3\) and \(k=5\).

(c) The second coordinate of all the points is multiplied by 10, as if it were expressed in a unit ten times smaller. What is then the nearest neighbour of \(\textbf{x}=(3,30)\)? What should be concluded?""",
                    r"""(a) \(d(\textbf{x},C)=2\), \(d(\textbf{x},D)=\sqrt{2}\approx 1.41\), \(d(\textbf{x},E)=2\), \(d(\textbf{x},F)=2\), \(d(\textbf{x},B)=\sqrt{5}\approx 2.24\), \(d(\textbf{x},A)=\sqrt{8}\approx 2.83\). In increasing order: \(D\), then \(C\), \(E\) and \(F\) tied, then \(B\) and \(A\).

(b) For \(k=1\), the nearest neighbour is \(D\), of class 1. For \(k=3\), three points at distance 2 must be separated; whichever two are kept with \(D\), at least one is of class 1 (\(C\) or \(E\)), so at least two neighbours out of three are of class 1: \(\textbf{x}\) is classified 1. For \(k=5\), the neighbours are \(D, C, E, F, B\): three of class 1, two of class 0, and \(\textbf{x}\) is classified 1.

(c) The points become \(A=(1,10)\), \(B=(2,10)\), \(C=(1,30)\), \(D=(4,40)\), \(E=(5,30)\), \(F=(3,10)\). The nearest neighbour of \((3,30)\) is now \(C\) or \(E\), at distance 2, whereas \(D\) is at distance \(\sqrt{1+100}\approx 10.05\): the second coordinate dominates the distance. The result depends on the units: the variables must be scaled before applying the method.""")]
TITRES['B.2.1k'] = ['classer un point à la main et effet des unités']
TITRES_EN['B.2.1k'] = ['classifying a point by hand and the effect of units']

GL += [
    ('donnees-manquantes', 'Données manquantes', 'missing data', ['valeurs manquantes', 'valeur manquante', 'données manquantes'], 'B.2.0',
     'Valeurs absentes d’une base. Elles manquent complètement au hasard (MCAR), au hasard (MAR) ou de façon non aléatoire (MNAR), ce qui détermine le traitement : suppression, imputation ou modélisation du mécanisme.'),
    ('imputation', 'Imputation', 'imputation', ['imputation', 'imputer'], 'B.2.0',
     'Remplacement d’une valeur manquante par une valeur estimée : moyenne, médiane, prédiction par un modèle. L’imputation par la moyenne réduit artificiellement la variance.'),
    ('encodage-disjonctif', 'Encodage disjonctif', 'one-hot encoding', ['encodage disjonctif', 'one-hot encoding'], 'B.2.0',
     'Transformation d’une variable qualitative à \\(m\\) modalités en \\(m\\) indicatrices. Dans un modèle avec constante, on retire celle de la modalité de référence.'),
    ('boosting', 'Boosting', 'boosting', ['boosting', 'gradient boosting'], 'B.2.1b',
     'Méthode d’ensemble qui construit des apprenants faibles l’un après l’autre, chacun se concentrant sur les erreurs des précédents : AdaBoost repondère les observations, le gradient boosting ajuste chaque arbre aux pseudo-résidus.'),
    ('k-plus-proches-voisins', '\\(k\\) plus proches voisins', 'k nearest neighbours', ['plus proches voisins'], 'B.2.1k',
     'Méthode qui prédit la classe majoritaire, ou la moyenne, des \\(k\\) observations d’entraînement les plus proches du point à classer, après réduction des variables.'),
    ('fleau-dimension', 'Fléau de la dimension', 'curse of dimensionality', ['fléau de la dimension'], 'B.2.1k',
     'Ensemble des difficultés qui apparaissent quand le nombre de variables augmente : les observations deviennent rares dans l’espace, et les distances entre points deviennent presque toutes égales.'),
]
GL_EN += [
    ('donnees-manquantes', 'Missing data', 'missing data', ['missing values', 'missing value', 'missing data'], 'B.2.0',
     'Values absent from a database. They are missing completely at random (MCAR), at random (MAR) or not at random (MNAR), which determines the treatment: deletion, imputation or modelling of the mechanism.'),
    ('imputation', 'Imputation', 'imputation', ['imputation', 'impute'], 'B.2.0',
     'Replacement of a missing value by an estimated value: mean, median, prediction by a model. Mean imputation artificially reduces the variance.'),
    ('encodage-disjonctif', 'One-hot encoding', 'one-hot encoding', ['disjunctive encoding', 'one-hot encoding'], 'B.2.0',
     'Transformation of a qualitative variable with \\(m\\) categories into \\(m\\) indicators. In a model with an intercept, that of the reference category is removed.'),
    ('boosting', 'Boosting', 'boosting', ['boosting', 'gradient boosting'], 'B.2.1b',
     'Ensemble method that builds weak learners one after the other, each focusing on the errors of the previous ones: AdaBoost reweights the observations, gradient boosting fits each tree to the pseudo-residuals.'),
    ('k-plus-proches-voisins', '\\(k\\) nearest neighbours', 'k nearest neighbours', ['nearest neighbours'], 'B.2.1k',
     'Method that predicts the majority class, or the mean, of the \\(k\\) training observations closest to the point to be classified, after scaling the variables.'),
    ('fleau-dimension', 'Curse of dimensionality', 'curse of dimensionality', ['curse of dimensionality'], 'B.2.1k',
     'Set of difficulties that appear as the number of variables increases: observations become sparse in space, and the distances between points become almost all equal.'),
]

PY['B.2.0'] = ['import numpy as np\nimport statsmodels.api as sm\naq = sm.datasets.get_rdataset("airquality").data  # Qualité de l\'air à New York, de mai à septembre 1973 (153 jours)\nprint(aq.isna().sum())  # Nombre de valeurs manquantes par variable\nprint(aq.notna().all(axis=1).mean())  # Part des jours sans valeur manquante\nrng = np.random.default_rng(1)\ntrain = rng.choice(len(aq), 115, replace=False)  # Jeu d\'entraînement : 75 % des jours (tirage différent de celui de R)\noz = aq["Ozone"]\nmed = oz.iloc[train].median()  # Médiane calculée sur le seul jeu d\'entraînement\noz_imp = oz.fillna(med)  # Imputation par la médiane\nprint(med, oz.std(), oz_imp.std())  # L\'imputation réduit la dispersion\nq1, q3 = oz.iloc[train].quantile([0.25, 0.75])\nbornes = (q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1))  # Règle de Tukey\nprint(bornes)\nprint(oz[(oz < bornes[0]) | (oz > bornes[1])])  # Valeurs aberrantes au sens de cette règle', 'import pandas as pd\nimport statsmodels.formula.api as smf\nmois = ["mai", "juin", "juillet", "août", "septembre"]\naq["Mois"] = pd.Categorical(aq["Month"].map(dict(zip(range(5, 10), mois))), categories=mois)\nprint(pd.get_dummies(aq["Mois"], prefix="Mois", drop_first=True, dtype=int).head(3))  # Quatre indicatrices : mai est la référence\nonehot = pd.get_dummies(aq["Mois"], prefix="Mois", dtype=int)  # Cinq indicatrices (encodage one-hot)\nprint(onehot.sum())\nm = smf.ols("Ozone ~ Temp + Mois", data=aq).fit()  # Les jours où l\'ozone manque sont écartés\nprint(m.params.round(2))']
PY['B.2.1b'] = ['import numpy as np\nimport statsmodels.api as sm\nfrom sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import GridSearchCV\nfrom sklearn.metrics import roc_auc_score\ntrain = sm.datasets.get_rdataset("Pima.tr", "MASS").data\ntest = sm.datasets.get_rdataset("Pima.te", "MASS").data\nx = ["npreg", "glu", "bp", "skin", "bmi", "ped", "age"]\ny_train, y_test = (train["type"] == "Yes").astype(int), (test["type"] == "Yes").astype(int)\ngrille = GridSearchCV(GradientBoostingClassifier(learning_rate=0.01, max_depth=2, random_state=1),\n                      {"n_estimators": [100, 200, 300, 500, 1000, 2000]}, cv=5, scoring="neg_log_loss")\ngrille.fit(train[x], y_train)  # Nombre d\'arbres choisi par validation croisée\nprint(grille.best_params_)\np_gb = grille.predict_proba(test[x])[:, 1]\np_rf = RandomForestClassifier(n_estimators=500, random_state=1).fit(train[x], y_train).predict_proba(test[x])[:, 1]\np_lg = LogisticRegression(C=np.inf, max_iter=1000).fit(train[x], y_train).predict_proba(test[x])[:, 1]\nprint([round(roc_auc_score(y_test, p), 3) for p in (p_gb, p_rf, p_lg)])  # AUC sur le jeu de test\nprint(dict(zip(x, grille.best_estimator_.feature_importances_.round(3))))  # Importance des variables']
PY['B.2.1k'] = ["import numpy as np\nfrom sklearn.datasets import load_iris\nfrom sklearn.model_selection import train_test_split, cross_val_score, LeaveOneOut\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.metrics import confusion_matrix\niris = load_iris(as_frame=True)\nX_app, X_test, y_app, y_test = train_test_split(iris.data, iris.target, test_size=30, random_state=1,\n                                                stratify=iris.target)  # Partage différent de celui de R\nreduc = StandardScaler().fit(X_app)  # Moyennes et écarts-types du seul jeu d'entraînement\nZ_app, Z_test = reduc.transform(X_app), reduc.transform(X_test)\nerreur = [1 - cross_val_score(KNeighborsClassifier(n_neighbors=k), Z_app, y_app, cv=LeaveOneOut()).mean()\n          for k in range(1, 26)]\nprint(np.round(erreur, 3))  # Erreur de validation croisée « un contre tous » pour k = 1, ..., 25\nk = int(np.argmin(erreur)) + 1\nknn = KNeighborsClassifier(n_neighbors=k).fit(Z_app, y_app)\nprint(k, confusion_matrix(y_test, knn.predict(Z_test)), knn.score(Z_test, y_test))\nprint(KNeighborsClassifier(n_neighbors=1).fit(Z_app, y_app).score(Z_app, y_app))  # 1 plus proche voisin : aucune erreur"]
