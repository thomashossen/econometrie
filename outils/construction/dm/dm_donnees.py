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
             r"""Cross-validation with \(K\) folds estimates the generalisation error on the training set alone; the test set is used only once, at the end.""",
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
                 r"""(a) La somme vaut \(4+7+5+6+8+5+30+6=71\), d'où \(\overline{\textbf{x}}=71/8=8{,}875\). La somme des carrés vaut \(16+49+25+36+64+25+900+36=1\,151\), d'où \(s_1^2=1\,151/8-8{,}875^2\approx 143{,}875-78{,}77=65{,}11\).

(b) La moyenne reste \(8{,}875\). Les valeurs imputées n'ajoutent rien à la somme des carrés des écarts : \(s^2=8\times 65{,}11/10\approx 52{,}09=(8/10)\,s_1^2\).

(c) Les valeurs ordonnées sont \(4, 5, 5, 6, 6, 7, 8, 30\) : \(Q_1=5\), \(Q_3=7{,}5\), \(\text{EI}=2{,}5\). L'intervalle de Tukey est \([1{,}25\,;\,11{,}25]\) : la valeur 30 est signalée. On vérifie d'abord s'il s'agit d'une erreur de saisie (un 3 suivi d'un 0 parasite, par exemple) ; si c'est une valeur réelle, on la garde, en le signalant.

(d) La médiane des valeurs observées vaut 6. La série complétée a pour moyenne \((71+12)/10=8{,}3\). La médiane n'est pas tirée vers le haut par la valeur 30, alors que la moyenne, 8,875, dépasse sept des huit valeurs observées : elle représente mal une valeur typique.""")]
FIN_EN['B.2.0'] = [(r"""We have the following ten values of a variable, two of which are missing: \(4\), \(7\), \(5\), NA, \(6\), \(8\), \(5\), NA, \(30\), \(6\).

(a) Compute the mean and the empirical variance of the eight observed values.

(b) The two missing values are imputed by the mean. Compute the mean and the empirical variance of the completed series, and check the formula of the course.

(c) Compute the quartiles of the eight observed values (take for \(Q_1\) the mean of the second and third ordered values, and for \(Q_3\) that of the sixth and seventh), then apply Tukey's rule. What should be done with the flagged value?

(d) Redo question (b) with imputation by the median of the observed values. Why is the median preferable here?""",
                    r"""(a) The sum is \(4+7+5+6+8+5+30+6=71\), hence \(\overline{\textbf{x}}=71/8=8.875\). The sum of squares is \(16+49+25+36+64+25+900+36=1,151\), hence \(s_1^2=1,151/8-8.875^2\approx 143.875-78.77=65.11\).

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
          'Le poids vaut \\(\\alpha=\\frac{1}{2}\\ln(0{,}8/0{,}2)=\\frac{1}{2}\\ln 4=\\ln 2\\).'),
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
          'The weight is \\(\\alpha=\\frac{1}{2}\\ln(0.8/0.2)=\\frac{1}{2}\\ln 4=\\ln 2\\).'),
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
                 r"""(a) On remarque que \(h_1\) se trompe sur les observations 4 et 5 : \(\varepsilon_1=2/5=0{,}4\), et \(\alpha_1=\frac{1}{2}\ln(0{,}6/0{,}4)=\frac{1}{2}\ln 1{,}5\approx 0{,}203\).

(b) Les poids des observations bien classées sont multipliés par \(\mathrm{e}^{-\alpha_1}=\sqrt{0{,}4/0{,}6}\approx 0{,}816\), ceux des mal classées par \(\mathrm{e}^{\alpha_1}\approx 1{,}225\) : on obtient \(0{,}163\) pour les observations 1 à 3 et \(0{,}245\) pour les observations 4 et 5. Leur somme vaut \(3\times 0{,}163+2\times 0{,}245\approx 0{,}980\) ; après normalisation : \(1/6\approx 0{,}167\) pour les trois premières, \(1/4=0{,}25\) pour les deux dernières.

(c) L'erreur pondérée de \(h_1\) est le poids des observations 4 et 5 : \(0{,}25+0{,}25=0{,}5\).

(d) On remarque que \(h_2\) ne se trompe que sur l'observation 5 : \(\varepsilon_2=0{,}25\), et \(\alpha_2=\frac{1}{2}\ln 3\approx 0{,}549\). On a \(F=\alpha_1h_1+\alpha_2h_2=(0{,}752\,;\,0{,}752\,;\,-0{,}752\,;\,-0{,}346\,;\,-0{,}752)\), d'où les prédictions \((1, 1, -1, -1, -1)\) : seule l'observation 5 reste mal classée.""")]
FIN_EN['B.2.1b'] = [(r"""AdaBoost is applied to five observations, with labels \(y=(1, 1, -1, -1, 1)\) and initial weights equal to \(1/5\). The first weak learner predicts \(h_1=(1, 1, -1, 1, -1)\).

(a) Compute the weighted error \(\varepsilon_1\) and the weight \(\alpha_1\) of this learner.

(b) Compute the new weights, then normalise them so that they sum to 1.

(c) Check that the weighted error of \(h_1\) with the new weights is 1/2.

(d) The second learner predicts \(h_2=(1, 1, -1, -1, -1)\). Compute its weighted error with the new weights and its weight \(\alpha_2\). What is the prediction of the classifier \(\text{sign}(\alpha_1h_1+\alpha_2h_2)\) for each observation?""",
                    r"""(a) Note that \(h_1\) is wrong on observations 4 and 5: \(\varepsilon_1=2/5=0.4\), and \(\alpha_1=\frac{1}{2}\ln(0.6/0.4)=\frac{1}{2}\ln 1.5\approx 0.203\).

(b) The weights of the correctly classified observations are multiplied by \(\mathrm{e}^{-\alpha_1}=\sqrt{0.4/0.6}\approx 0.816\), those of the misclassified ones by \(\mathrm{e}^{\alpha_1}\approx 1.225\): we obtain \(0.163\) for observations 1 to 3 and \(0.245\) for observations 4 and 5. Their sum is \(3\times 0.163+2\times 0.245\approx 0.980\); after normalisation: \(1/6\approx 0.167\) for the first three, \(1/4=0.25\) for the last two.

(c) The weighted error of \(h_1\) is the weight of observations 4 and 5: \(0.25+0.25=0.5\).

(d) Note that \(h_2\) is wrong only on observation 5: \(\varepsilon_2=0.25\), and \(\alpha_2=\frac{1}{2}\ln 3\approx 0.549\). We have \(F=\alpha_1h_1+\alpha_2h_2=(0.752\,;\,0.752\,;\,-0.752\,;\,-0.346\,;\,-0.752)\), hence the predictions \((1, 1, -1, -1, -1)\): only observation 5 remains misclassified.""")]
TITRES['B.2.1b'] = ['deux étapes d’AdaBoost à la main']
TITRES_EN['B.2.1b'] = ['two steps of AdaBoost by hand']

# ------------------------------------------------------------------ 2.1 k plus proches voisins
FIN['B.2.1kp1'] = [(r"""Le jeu d'entraînement contient six points du plan, avec leur classe : \(A=(1,1)\) et \(B=(2,1)\) de classe 0, \(C=(1,3)\) de classe 1, \(D=(4,4)\) et \(E=(5,3)\) de classe 1, \(F=(3,1)\) de classe 0. On classe le point \(\textbf{x}=(3,3)\) avec la distance euclidienne.

(a) Calculer les distances de \(\textbf{x}\) aux six points et les ranger par ordre croissant.

(b) Classer \(\textbf{x}\) par la règle des \(k\) plus proches voisins pour \(k=1\), \(k=3\) et \(k=5\).

(c) On multiplie la seconde coordonnée de tous les points par 10, comme si elle était exprimée dans une unité dix fois plus petite. Quel est alors le plus proche voisin de \(\textbf{x}=(3,30)\) ? Que faut-il en conclure ?""",
                 r"""(a) On a \(d(\textbf{x},C)=2\), \(d(\textbf{x},D)=\sqrt{2}\approx 1{,}41\), \(d(\textbf{x},E)=2\), \(d(\textbf{x},F)=2\), \(d(\textbf{x},B)=\sqrt{5}\approx 2{,}24\), \(d(\textbf{x},A)=\sqrt{8}\approx 2{,}83\). Par ordre croissant : \(D\), puis \(C\), \(E\) et \(F\) à égalité, puis \(B\) et \(A\).

(b) Pour \(k=1\), le plus proche voisin est \(D\), de classe 1. Pour \(k=3\), il faut départager trois points à la distance 2 ; quels que soient les deux retenus avec \(D\), au moins un est de classe 1 (\(C\) ou \(E\)), donc au moins deux voisins sur trois sont de classe 1 : \(\textbf{x}\) est classé 1. Pour \(k=5\), les voisins sont \(D, C, E, F, B\) : trois de classe 1, deux de classe 0, et \(\textbf{x}\) est classé 1.

(c) Les points deviennent \(A=(1,10)\), \(B=(2,10)\), \(C=(1,30)\), \(D=(4,40)\), \(E=(5,30)\), \(F=(3,10)\). Le plus proche voisin de \((3,30)\) est maintenant \(C\) ou \(E\), à la distance 2, alors que \(D\) est à la distance \(\sqrt{1+100}\approx 10{,}05\) : la seconde coordonnée domine la distance. Le résultat dépend des unités : il faut réduire les variables avant d'appliquer la méthode.""")]
FIN_EN['B.2.1kp1'] = [(r"""The training set contains six points of the plane, with their class: \(A=(1,1)\) and \(B=(2,1)\) of class 0, \(C=(1,3)\) of class 1, \(D=(4,4)\) and \(E=(5,3)\) of class 1, \(F=(3,1)\) of class 0. The point \(\textbf{x}=(3,3)\) is classified with the Euclidean distance.

(a) Compute the distances from \(\textbf{x}\) to the six points and sort them in increasing order.

(b) Classify \(\textbf{x}\) with the \(k\) nearest neighbours rule for \(k=1\), \(k=3\) and \(k=5\).

(c) The second coordinate of all the points is multiplied by 10, as if it were expressed in a unit ten times smaller. What is then the nearest neighbour of \(\textbf{x}=(3,30)\)? What should be concluded?""",
                    r"""(a) We have \(d(\textbf{x},C)=2\), \(d(\textbf{x},D)=\sqrt{2}\approx 1.41\), \(d(\textbf{x},E)=2\), \(d(\textbf{x},F)=2\), \(d(\textbf{x},B)=\sqrt{5}\approx 2.24\), \(d(\textbf{x},A)=\sqrt{8}\approx 2.83\). In increasing order: \(D\), then \(C\), \(E\) and \(F\) tied, then \(B\) and \(A\).

(b) For \(k=1\), the nearest neighbour is \(D\), of class 1. For \(k=3\), three points at distance 2 must be separated; whichever two are kept with \(D\), at least one is of class 1 (\(C\) or \(E\)), so at least two neighbours out of three are of class 1: \(\textbf{x}\) is classified 1. For \(k=5\), the neighbours are \(D, C, E, F, B\): three of class 1, two of class 0, and \(\textbf{x}\) is classified 1.

(c) The points become \(A=(1,10)\), \(B=(2,10)\), \(C=(1,30)\), \(D=(4,40)\), \(E=(5,30)\), \(F=(3,10)\). The nearest neighbour of \((3,30)\) is now \(C\) or \(E\), at distance 2, whereas \(D\) is at distance \(\sqrt{1+100}\approx 10.05\): the second coordinate dominates the distance. The result depends on the units: the variables must be scaled before applying the method.""")]
TITRES['B.2.1kp1'] = ['classer un point à la main et effet des unités']
TITRES_EN['B.2.1kp1'] = ['classifying a point by hand and the effect of units']
P['B.2.1kp1'] = dict(
    retenir=['Les \\(k\\) plus proches voisins prédisent la classe majoritaire, ou la moyenne, des \\(k\\) observations d’entraînement les plus proches ; la méthode n’estime aucun paramètre et ne suppose qu’une régularité locale de la fonction à prédire.',
             'Les voisins dépendent de la distance et des unités : on réduit les variables avec les moyennes et écarts-types du jeu d’entraînement, et chaque variable sans rapport avec la cible ajoute en moyenne 2 au carré de la distance, ce qui noie les vrais voisins.',
             'La part des voisins de la classe \\(c\\) estime la probabilité \\(\\mathbb{P}(Y=c\\,|\\,X=\\textbf{x})\\), par un multiple de \\(1/k\\) ; un vote pondéré par l’inverse des distances donne plus de poids aux voisins proches et rend la prédiction moins sensible à \\(k\\).'],
    qcm=[('Pour \\(\\textbf{x}=(0,0)\\), \\(A=(3,0)\\) et \\(B=(2,2)\\), le plus proche voisin de \\(\\textbf{x}\\) en distance de Manhattan est :', ['\\(A\\)', '\\(B\\)', '\\(A\\) et \\(B\\), à égalité', 'aucun des deux'], 0,
          'On a \\(d_1(\\textbf{x},A)=3\\) et \\(d_1(\\textbf{x},B)=2+2=4\\) ; en distance euclidienne, ce serait \\(B\\), à la distance \\(\\sqrt{8}\\approx 2{,}83\\).'),
         ('Avec \\(k=5\\), les probabilités estimées par les plus proches voisins peuvent prendre :', ['toutes les valeurs de \\([0,1]\\)', 'six valeurs : 0, 0,2, 0,4, 0,6, 0,8 et 1', 'deux valeurs : 0 et 1', 'cinq valeurs'], 1,
          'La probabilité estimée est le nombre de voisins de la classe, de 0 à 5, divisé par 5.'),
         ('Il est inutile de réduire les variables avant d’appliquer les plus proches voisins, puisque la méthode n’estime aucun paramètre.', VF, 1,
          'La distance euclidienne est dominée par les variables de grande variance : sans réduction, elles décident seules des voisins.')])
P_EN['B.2.1kp1'] = dict(
    retenir=['The \\(k\\) nearest neighbours predict the majority class, or the mean, of the \\(k\\) closest training observations; the method estimates no parameter and only assumes a local regularity of the function to be predicted.',
             'The neighbours depend on the distance and on the units: the variables are scaled with the means and standard deviations of the training set, and each variable unrelated to the target adds on average 2 to the squared distance, which drowns the true neighbours.',
             'The share of the neighbours of class \\(c\\) estimates the probability \\(\\mathbb{P}(Y=c\\,|\\,X=\\textbf{x})\\), by a multiple of \\(1/k\\); a vote weighted by the inverse of the distances gives more weight to close neighbours and makes the prediction less sensitive to \\(k\\).'],
    qcm=[('For \\(\\textbf{x}=(0,0)\\), \\(A=(3,0)\\) and \\(B=(2,2)\\), the nearest neighbour of \\(\\textbf{x}\\) with the Manhattan distance is:', ['\\(A\\)', '\\(B\\)', '\\(A\\) and \\(B\\), tied', 'neither of them'], 0,
          'We have \\(d_1(\\textbf{x},A)=3\\) and \\(d_1(\\textbf{x},B)=2+2=4\\); with the Euclidean distance, it would be \\(B\\), at distance \\(\\sqrt{8}\\approx 2.83\\).'),
         ('With \\(k=5\\), the probabilities estimated by the nearest neighbours can take:', ['all the values of \\([0,1]\\)', 'six values: 0, 0.2, 0.4, 0.6, 0.8 and 1', 'two values: 0 and 1', 'five values'], 1,
          'The estimated probability is the number of neighbours of the class, from 0 to 5, divided by 5.'),
         ('There is no need to scale the variables before applying nearest neighbours, since the method estimates no parameter.', VF_EN, 1,
          'The Euclidean distance is dominated by the variables with large variance: without scaling, they alone decide the neighbours.')])
P['B.2.1kp2'] = dict(
    retenir=['Un petit \\(k\\) donne un faible biais et une forte variance, un grand \\(k\\) l’inverse : en régression, la variance de la prédiction vaut \\(\\sigma^2/k\\). On choisit \\(k\\) par validation croisée, l’erreur d’entraînement de \\(k=1\\) étant toujours nulle.',
             'Avec beaucoup de données, l’erreur du plus proche voisin ne dépasse pas \\(2R^\\star(1-R^\\star)\\), où \\(R^\\star\\) est l’erreur de Bayes, à condition que les voisins soient vraiment proches.',
             'En grande dimension, les voisins ne sont plus proches : un hypercube qui contient une proportion \\(r\\) des observations a un côté \\(r^{1/p}\\), et les distances entre points deviennent presque toutes égales.'],
    qcm=[('Avec \\(k=1\\) et des observations distinctes, l’erreur d’entraînement des plus proches voisins vaut :', ['0', '1/2', 'l’erreur de Bayes', 'l’erreur de validation croisée'], 0,
          'Chaque observation d’entraînement est sa propre plus proche voisine.'),
         ('Quand \\(k\\) augmente, la règle des \\(k\\) plus proches voisins :', ['voit sa variance augmenter', 'voit son biais augmenter et sa variance diminuer', 'surapprend davantage', 'ne change pas'], 1,
          'La prédiction devient plus lisse : à la limite \\(k=n\\), elle est constante.'),
         ('Avec dix variables uniformes, le côté d’un hypercube qui contient en moyenne 1 % des observations vaut environ :', ['0,01', '0,1', '0,63', '0,99'], 2,
          'On a \\(0{,}01^{1/10}=10^{-0{,}2}\\approx 0{,}63\\).'),
         ('Si l’erreur de Bayes vaut 10 %, l’erreur asymptotique du plus proche voisin est au plus :', ['10 %', '18 %', '20 %', '50 %'], 1,
          'La borne de Cover et Hart donne \\(2\\times 0{,}1\\times 0{,}9=0{,}18\\).')])
P_EN['B.2.1kp2'] = dict(
    retenir=['A small \\(k\\) gives low bias and high variance, a large \\(k\\) the opposite: in regression, the variance of the prediction is \\(\\sigma^2/k\\). The value of \\(k\\) is chosen by cross-validation, the training error of \\(k=1\\) being always zero.',
             'With a lot of data, the error of the nearest neighbour does not exceed \\(2R^\\star(1-R^\\star)\\), where \\(R^\\star\\) is the Bayes error, provided the neighbours are really close.',
             'In high dimension, the neighbours are no longer close: a hypercube containing a proportion \\(r\\) of the observations has side \\(r^{1/p}\\), and the distances between points become almost all equal.'],
    qcm=[('With \\(k=1\\) and distinct observations, the training error of the nearest neighbours is:', ['0', '1/2', 'the Bayes error', 'the cross-validation error'], 0,
          'Each training observation is its own nearest neighbour.'),
         ('As \\(k\\) increases, the \\(k\\) nearest neighbours rule:', ['sees its variance increase', 'sees its bias increase and its variance decrease', 'overfits more', 'does not change'], 1,
          'The prediction becomes smoother: in the limit \\(k=n\\), it is constant.'),
         ('With ten uniform variables, the side of a hypercube containing on average 1% of the observations is about:', ['0.01', '0.1', '0.63', '0.99'], 2,
          'We have \\(0.01^{1/10}=10^{-0.2}\\approx 0.63\\).'),
         ('If the Bayes error is 10%, the asymptotic error of the nearest neighbour is at most:', ['10%', '18%', '20%', '50%'], 1,
          'The Cover and Hart bound gives \\(2\\times 0.1\\times 0.9=0.18\\).')])
FIN['B.2.1kp2'] = [(r"""Huit individus sont décrits par une seule variable \(x\) et une classe \(y\) : \((1\,;\,0)\), \((2\,;\,0)\), \((3{,}4\,;\,1)\), \((4{,}2\,;\,0)\), \((5{,}9\,;\,0)\), \((7{,}3\,;\,1)\), \((8\,;\,1)\) et \((9{,}7\,;\,1)\).

(a) Calculer l'erreur de validation croisée « un contre tous » de la règle du plus proche voisin (\(k=1\)).

(b) Même question pour \(k=3\).

(c) Quelle valeur de \(k\) retenir ? Pourquoi l'erreur d'entraînement de la règle du plus proche voisin n'aide-t-elle pas à choisir ?

(d) Les individus sont maintenant décrits par vingt variables uniformes sur \([0,1]\). Quel est le côté d'un hypercube qui contient en moyenne 1 % des observations ? Commenter.""",
r"""(a) On cherche, pour chaque individu, son plus proche voisin parmi les sept autres. L'individu en 1 a pour voisin celui en 2, de classe 0 : bien classé. Celui en 2 a pour voisin celui en 1 : bien classé. Celui en 3,4, de classe 1, a pour voisin celui en 4,2, de classe 0 : mal classé. Celui en 4,2, de classe 0, a pour voisin celui en 3,4, de classe 1 : mal classé. Celui en 5,9, de classe 0, a pour voisin celui en 7,3, de classe 1 : mal classé. Les individus en 7,3, 8 et 9,7 ont des voisins de classe 1 : bien classés. On compte trois erreurs sur huit, soit une erreur de validation croisée de 37,5 %.

(b) Avec trois voisins : l'individu en 1 a pour voisins ceux en 2, 3,4 et 4,2, de classes 0, 1 et 0, et reçoit la classe 0 ; celui en 2, les mêmes, classe 0 ; celui en 3,4, ceux en 4,2, 2 et 1, tous de classe 0, et est mal classé ; celui en 4,2, ceux en 3,4, 5,9 et 2, de classes 1, 0 et 0, classe 0 ; celui en 5,9, ceux en 7,3, 4,2 et 8, de classes 1, 0 et 1, et est mal classé ; ceux en 7,3, 8 et 9,7 ont au moins deux voisins de classe 1 et sont bien classés. On compte deux erreurs sur huit, soit 25 %.

(c) On retient \(k=3\), dont l'erreur de validation croisée est la plus faible. L'erreur d'entraînement de la règle du plus proche voisin est nulle, puisque chaque individu, dont les coordonnées sont distinctes de celles des autres, est son propre plus proche voisin : elle ne mesure rien de la qualité des prévisions.

(d) Le côté vaut \(0{,}01^{1/20}=10^{-0{,}1}\approx 0{,}79\). Pour réunir seulement 1 % des individus, il faut couvrir près de 80 % de l'étendue de chaque variable : les « plus proches » voisins ne sont plus proches, et la méthode perd son sens sans réduction préalable de la dimension.""")]
FIN_EN['B.2.1kp2'] = [(r"""Eight individuals are described by a single variable \(x\) and a class \(y\): \((1;\,0)\), \((2;\,0)\), \((3.4;\,1)\), \((4.2;\,0)\), \((5.9;\,0)\), \((7.3;\,1)\), \((8;\,1)\) and \((9.7;\,1)\).

(a) Compute the leave-one-out cross-validation error of the nearest neighbour rule (\(k=1\)).

(b) Same question for \(k=3\).

(c) Which value of \(k\) should be kept? Why does the training error of the nearest neighbour rule not help to choose?

(d) The individuals are now described by twenty uniform variables on \([0,1]\). What is the side of a hypercube containing on average 1% of the observations? Comment.""",
r"""(a) For each individual, its nearest neighbour among the seven others is sought. The individual at 1 has as neighbour the one at 2, of class 0: correctly classified. The one at 2 has as neighbour the one at 1: correctly classified. The one at 3.4, of class 1, has as neighbour the one at 4.2, of class 0: misclassified. The one at 4.2, of class 0, has as neighbour the one at 3.4, of class 1: misclassified. The one at 5.9, of class 0, has as neighbour the one at 7.3, of class 1: misclassified. The individuals at 7.3, 8 and 9.7 have neighbours of class 1: correctly classified. There are three errors out of eight, a cross-validation error of 37.5%.

(b) With three neighbours: the individual at 1 has as neighbours those at 2, 3.4 and 4.2, of classes 0, 1 and 0, and receives class 0; the one at 2, the same ones, class 0; the one at 3.4, those at 4.2, 2 and 1, all of class 0, and is misclassified; the one at 4.2, those at 3.4, 5.9 and 2, of classes 1, 0 and 0, class 0; the one at 5.9, those at 7.3, 4.2 and 8, of classes 1, 0 and 1, and is misclassified; those at 7.3, 8 and 9.7 have at least two neighbours of class 1 and are correctly classified. There are two errors out of eight, that is 25%.

(c) We keep \(k=3\), whose cross-validation error is the lowest. The training error of the nearest neighbour rule is zero, since each individual, whose coordinates differ from those of the others, is its own nearest neighbour: it measures nothing of the quality of the predictions.

(d) The side is \(0.01^{1/20}=10^{-0.1}\approx 0.79\). To gather only 1% of the individuals, nearly 80% of the range of each variable must be covered: the “nearest” neighbours are no longer close, and the method loses its meaning without first reducing the dimension.""")]
TITRES['B.2.1kp2'] = ['choisir le nombre de voisins par validation croisée à la main']
TITRES_EN['B.2.1kp2'] = ['choosing the number of neighbours by cross-validation by hand']


GL += [
    ('donnees-manquantes', 'Données manquantes', 'missing data', ['valeurs manquantes', 'valeur manquante', 'données manquantes'], 'B.2.0',
     'Valeurs absentes d’une base. Elles manquent complètement au hasard (MCAR), au hasard (MAR) ou de façon non aléatoire (MNAR), ce qui détermine le traitement : suppression, imputation ou modélisation du mécanisme.'),
    ('imputation', 'Imputation', 'imputation', ['imputation', 'imputer'], 'B.2.0',
     'Remplacement d’une valeur manquante par une valeur estimée : moyenne, médiane, prédiction par un modèle. L’imputation par la moyenne réduit artificiellement la variance.'),
    ('encodage-disjonctif', 'Encodage disjonctif', 'one-hot encoding', ['encodage disjonctif', 'one-hot encoding'], 'B.2.0',
     'Transformation d’une variable qualitative à \\(m\\) modalités en \\(m\\) indicatrices. Dans un modèle avec constante, on retire celle de la modalité de référence.'),
    ('boosting', 'Boosting', 'boosting', ['boosting', 'gradient boosting'], 'B.2.1b',
     'Méthode d’ensemble qui construit des apprenants faibles l’un après l’autre, chacun se concentrant sur les erreurs des précédents : AdaBoost repondère les observations, le gradient boosting ajuste chaque arbre aux pseudo-résidus.'),
    ('k-plus-proches-voisins', '\\(k\\) plus proches voisins', 'k nearest neighbours', ['plus proches voisins'], 'B.2.1kp1',
     'Méthode qui prédit la classe majoritaire, ou la moyenne, des \\(k\\) observations d’entraînement les plus proches du point à classer, après réduction des variables.'),
    ('fleau-dimension', 'Fléau de la dimension', 'curse of dimensionality', ['fléau de la dimension'], 'B.2.1kp2',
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
    ('k-plus-proches-voisins', '\\(k\\) nearest neighbours', 'k nearest neighbours', ['nearest neighbours'], 'B.2.1kp1',
     'Method that predicts the majority class, or the mean, of the \\(k\\) training observations closest to the point to be classified, after scaling the variables.'),
    ('fleau-dimension', 'Curse of dimensionality', 'curse of dimensionality', ['curse of dimensionality'], 'B.2.1kp2',
     'Set of difficulties that appear as the number of variables increases: observations become sparse in space, and the distances between points become almost all equal.'),
]

PY['B.2.0'] = ['import numpy as np\nimport statsmodels.api as sm\naq = sm.datasets.get_rdataset("airquality").data  # Qualité de l\'air à New York, de mai à septembre 1973 (153 jours)\nprint(aq.isna().sum())  # Nombre de valeurs manquantes par variable\nprint(aq.notna().all(axis=1).mean())  # Part des jours sans valeur manquante\nrng = np.random.default_rng(1)\ntrain = rng.choice(len(aq), 115, replace=False)  # Jeu d\'entraînement : 75 % des jours (tirage différent de celui de R)\noz = aq["Ozone"]\nmed = oz.iloc[train].median()  # Médiane calculée sur le seul jeu d\'entraînement\noz_imp = oz.fillna(med)  # Imputation par la médiane\nprint(med, oz.std(), oz_imp.std())  # L\'imputation réduit la dispersion\nq1, q3 = oz.iloc[train].quantile([0.25, 0.75])\nbornes = (q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1))  # Règle de Tukey\nprint(bornes)\nprint(oz[(oz < bornes[0]) | (oz > bornes[1])])  # Valeurs aberrantes au sens de cette règle', 'import pandas as pd\nimport statsmodels.formula.api as smf\nmois = ["mai", "juin", "juillet", "août", "septembre"]\naq["Mois"] = pd.Categorical(aq["Month"].map(dict(zip(range(5, 10), mois))), categories=mois)\nprint(pd.get_dummies(aq["Mois"], prefix="Mois", drop_first=True, dtype=int).head(3))  # Quatre indicatrices : mai est la référence\nonehot = pd.get_dummies(aq["Mois"], prefix="Mois", dtype=int)  # Cinq indicatrices (encodage one-hot)\nprint(onehot.sum())\nm = smf.ols("Ozone ~ Temp + Mois", data=aq).fit()  # Les jours où l\'ozone manque sont écartés\nprint(m.params.round(2))']
PY['B.2.1b'] = ['import numpy as np\nimport statsmodels.api as sm\nfrom sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import GridSearchCV\nfrom sklearn.metrics import roc_auc_score\ntrain = sm.datasets.get_rdataset("Pima.tr", "MASS").data\ntest = sm.datasets.get_rdataset("Pima.te", "MASS").data\nx = ["npreg", "glu", "bp", "skin", "bmi", "ped", "age"]\ny_train, y_test = (train["type"] == "Yes").astype(int), (test["type"] == "Yes").astype(int)\ngrille = GridSearchCV(GradientBoostingClassifier(learning_rate=0.01, max_depth=2, random_state=1),\n                      {"n_estimators": [100, 200, 300, 500, 1000, 2000]}, cv=5, scoring="neg_log_loss")\ngrille.fit(train[x], y_train)  # Nombre d\'arbres choisi par validation croisée\nprint(grille.best_params_)\np_gb = grille.predict_proba(test[x])[:, 1]\np_rf = RandomForestClassifier(n_estimators=500, random_state=1).fit(train[x], y_train).predict_proba(test[x])[:, 1]\np_lg = LogisticRegression(C=np.inf, max_iter=1000).fit(train[x], y_train).predict_proba(test[x])[:, 1]\nprint([round(roc_auc_score(y_test, p), 3) for p in (p_gb, p_rf, p_lg)])  # AUC sur le jeu de test\nprint(dict(zip(x, grille.best_estimator_.feature_importances_.round(3))))  # Importance des variables']
PY['B.2.1k'] = ['import numpy as np\nimport statsmodels.api as sm\nfrom sklearn.neighbors import KNeighborsRegressor\nfrom sklearn.model_selection import cross_val_predict, LeaveOneOut\nmc = sm.datasets.get_rdataset("mcycle", "MASS").data  # Données mcycle\nx, y = mc[["times"]].to_numpy(), mc["accel"].to_numpy()\neqm = [np.mean((y - cross_val_predict(KNeighborsRegressor(n_neighbors=k), x, y, cv=LeaveOneOut())) ** 2)\n       for k in range(1, 41)]  # Validation croisée « un contre tous » (égalités de distances départagées autrement qu\'en R)\nk = int(np.argmin(eqm)) + 1\nprint(k, np.sqrt(np.array(eqm)[[0, 4, k - 1, 39]]).round(1))  # Racine de l\'erreur quadratique moyenne de prévision\nprint(round(y.std(ddof=1), 1))\ngrille = np.arange(2.4, 57.61, 0.2).reshape(-1, 1)  # Instants auxquels on prédit l\'accélération\najust = KNeighborsRegressor(n_neighbors=k).fit(x, y).predict(grille)\nprint(ajust.min().round(1), ajust.max().round(1))  # Fonction en escalier', "import numpy as np\nfrom sklearn.datasets import load_iris\nfrom sklearn.model_selection import train_test_split, cross_val_score, LeaveOneOut\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.metrics import confusion_matrix\niris = load_iris(as_frame=True)\nX_app, X_test, y_app, y_test = train_test_split(iris.data, iris.target, test_size=30, random_state=1,\n                                                stratify=iris.target)  # Partage différent de celui de R\nreduc = StandardScaler().fit(X_app)  # Moyennes et écarts-types du seul jeu d'entraînement\nZ_app, Z_test = reduc.transform(X_app), reduc.transform(X_test)\nerreur = [1 - cross_val_score(KNeighborsClassifier(n_neighbors=k), Z_app, y_app, cv=LeaveOneOut()).mean()\n          for k in range(1, 26)]\nprint(np.round(erreur, 3))  # Erreur de validation croisée « un contre tous » pour k = 1, ..., 25\nk = int(np.argmin(erreur)) + 1\nknn = KNeighborsClassifier(n_neighbors=k).fit(Z_app, y_app)\nprint(k, confusion_matrix(y_test, knn.predict(Z_test)), knn.score(Z_test, y_test))\nprint(KNeighborsClassifier(n_neighbors=1).fit(Z_app, y_app).score(Z_app, y_app))  # 1 plus proche voisin : aucune erreur"]


# ---------------------------------------------------------------------------- décembre 2026 : régularisation (B.2.1r),
# analyse discriminante et classifieur bayésien naïf (B.2.1l), DBSCAN (B.7.4b)
FIN['B.2.1rp2'] = [(r"""On dispose de trois variables explicatives centrées et réduites, orthonormées, et d'une variable à prédire centrée. On a calculé \(\textbf{X}_1^T\textbf{Y}=4\), \(\textbf{X}_2^T\textbf{Y}=-1{,}5\) et \(\textbf{X}_3^T\textbf{Y}=0{,}6\) ; ce sont aussi les coefficients des moindres carrés.

(a) Calculer \(\lambda_{\max}\), la plus petite valeur de \(\lambda\) pour laquelle le lasso n'en retient aucune.

(b) Donner les coefficients du lasso pour \(\lambda=2\), puis pour \(\lambda=4\).

(c) Donner les coefficients de la régression ridge pour \(\lambda=2\). Quelle différence essentielle observe-t-on ?

(d) Comment choisirait-on \(\lambda\) en pratique ?""",
r"""(a) On a \(\lambda_{\max}=2\max_j|\textbf{X}_j^T\textbf{Y}|=2\times 4=8\).

(b) Le lasso retranche \(\lambda/2\) aux valeurs absolues et remplace les résultats négatifs par 0. Pour \(\lambda=2\) (seuil 1) : \((3\,;\,-0{,}5\,;\,0)\). Pour \(\lambda=4\) (seuil 2) : \((2\,;\,0\,;\,0)\).

(c) La régression ridge divise par \(1+\lambda=3\) : \((1{,}33\,;\,-0{,}5\,;\,0{,}2)\). Elle réduit tous les coefficients sans en annuler aucun, alors que le lasso annule les plus petits et sélectionne les variables.

(d) Par validation croisée à \(K\) blocs sur le jeu d'entraînement : on retient la valeur qui minimise l'erreur de validation croisée, ou la plus grande valeur dont l'erreur reste à moins d'un écart-type de ce minimum.""")]
FIN_EN['B.2.1rp2'] = [(r"""We have three centred, scaled and orthonormal explanatory variables, and a centred variable to predict. We have computed \(\textbf{X}_1^T\textbf{Y}=4\), \(\textbf{X}_2^T\textbf{Y}=-1.5\) and \(\textbf{X}_3^T\textbf{Y}=0.6\); these are also the least squares coefficients.

(a) Compute \(\lambda_{\max}\), the smallest value of \(\lambda\) for which the lasso keeps none of them.

(b) Give the lasso coefficients for \(\lambda=2\), then for \(\lambda=4\).

(c) Give the ridge regression coefficients for \(\lambda=2\). What essential difference is observed?

(d) How would \(\lambda\) be chosen in practice?""",
r"""(a) We have \(\lambda_{\max}=2\max_j|\textbf{X}_j^T\textbf{Y}|=2\times 4=8\).

(b) The lasso subtracts \(\lambda/2\) from the absolute values and replaces negative results by 0. For \(\lambda=2\) (threshold 1): \((3,\,-0.5,\,0)\). For \(\lambda=4\) (threshold 2): \((2,\,0,\,0)\).

(c) Ridge regression divides by \(1+\lambda=3\): \((1.33,\,-0.5,\,0.2)\). It shrinks all the coefficients without setting any to zero, whereas the lasso sets the smallest to zero and selects variables.

(d) By \(K\)-fold cross-validation on the training set: the value that minimises the cross-validation error is kept, or the largest value whose error remains within one standard error of this minimum.""")]
TITRES['B.2.1rp2'] = ['lasso et ridge à la main']
TITRES_EN['B.2.1rp2'] = ['lasso and ridge by hand']
# ------------------------------------------------------------------ 1.4 régularisation (deux pages depuis le 6 décembre 2026)
P['B.2.1rp1'] = dict(
    retenir=['La régularisation ajoute à la somme des carrés des résidus une pénalité \\(\\lambda\\,\\text{pen}(\\textbf{b})\\), sur des variables réduites, la constante n’étant pas pénalisée ; elle corrige l’optimisme des moindres carrés, dont l’erreur sur de nouvelles observations dépasse l’erreur d’entraînement de \\(2\\sigma^2p/n\\).',
             'La régression ridge a pour solution \\(\\left(\\textbf{X}^T\\textbf{X}+\\lambda\\textbf{I}_p\\right)^{-1}\\textbf{X}^T\\textbf{Y}\\), définie même si \\(p>n\\) ; avec des variables orthonormées, elle divise chaque coefficient des moindres carrés par \\(1+\\lambda\\), et une valeur bien choisie de \\(\\lambda\\) réduit l’erreur quadratique moyenne.',
             'La régression ridge réduit surtout les directions principales de faible variance, où les moindres carrés sont instables ; ses degrés de liberté effectifs \\(\\sum_jd_j/(d_j+\\lambda)\\) décroissent de \\(p\\) à 0.'],
    qcm=[('Avant d’estimer une régression ridge ou un lasso, on réduit les variables explicatives :', ['pour que la pénalité traite toutes les variables de la même façon', 'pour que les résidus soient normaux', 'pour supprimer la constante', 'pour réduire le nombre de variables'], 0,
          'Sans réduction, la pénalité dépendrait des unités : un coefficient exprimé dans une petite unité serait davantage pénalisé.'),
         ('Avec \\(n=100\\) observations et \\(p=50\\) variables, l’erreur quadratique moyenne des moindres carrés sur de nouvelles observations prises aux mêmes points vaut, en espérance :', ['\\(0{,}5\\,\\sigma^2\\)', '\\(\\sigma^2\\)', '\\(1{,}5\\,\\sigma^2\\)', '\\(2\\,\\sigma^2\\)'], 2,
          'Elle vaut \\(\\sigma^2(1+p/n)=1{,}5\\,\\sigma^2\\), trois fois l’erreur d’entraînement, \\(\\sigma^2(1-p/n)=0{,}5\\,\\sigma^2\\).'),
         ('Pour \\(\\lambda>0\\), la matrice \\(\\textbf{X}^T\\textbf{X}+\\lambda\\textbf{I}_p\\) de la régression ridge :', ['peut ne pas être inversible si \\(p>n\\)', 'est toujours inversible', 'n’est inversible que si les variables sont orthonormées', 'est la matrice de variance des coefficients'], 1,
          'Elle est définie positive : \\(\\textbf{v}^T(\\textbf{X}^T\\textbf{X}+\\lambda\\textbf{I}_p)\\textbf{v}=\\Vert\\textbf{X}\\textbf{v}\\Vert^2+\\lambda\\Vert\\textbf{v}\\Vert^2>0\\) pour tout \\(\\textbf{v}\\) non nul.')])
P_EN['B.2.1rp1'] = dict(
    retenir=['Regularisation adds to the residual sum of squares a penalty \\(\\lambda\\,\\text{pen}(\\textbf{b})\\), on scaled variables, the intercept not being penalised; it corrects the optimism of least squares, whose error on new observations exceeds the training error by \\(2\\sigma^2p/n\\).',
             'Ridge regression has solution \\(\\left(\\textbf{X}^T\\textbf{X}+\\lambda\\textbf{I}_p\\right)^{-1}\\textbf{X}^T\\textbf{Y}\\), defined even if \\(p>n\\); with orthonormal variables, it divides each least squares coefficient by \\(1+\\lambda\\), and a well-chosen value of \\(\\lambda\\) reduces the mean squared error.',
             'Ridge regression mostly shrinks the principal directions of low variance, where least squares are unstable; its effective degrees of freedom \\(\\sum_jd_j/(d_j+\\lambda)\\) decrease from \\(p\\) to 0.'],
    qcm=[('Before estimating a ridge regression or a lasso, the explanatory variables are scaled:', ['so that the penalty treats all variables in the same way', 'so that the residuals are normal', 'to remove the intercept', 'to reduce the number of variables'], 0,
          'Without scaling, the penalty would depend on the units: a coefficient expressed in a small unit would be penalised more.'),
         ('With \\(n=100\\) observations and \\(p=50\\) variables, the mean squared error of least squares on new observations taken at the same points equals, in expectation:', ['\\(0.5\\,\\sigma^2\\)', '\\(\\sigma^2\\)', '\\(1.5\\,\\sigma^2\\)', '\\(2\\,\\sigma^2\\)'], 2,
          'It equals \\(\\sigma^2(1+p/n)=1.5\\,\\sigma^2\\), three times the training error, \\(\\sigma^2(1-p/n)=0.5\\,\\sigma^2\\).'),
         ('For \\(\\lambda>0\\), the matrix \\(\\textbf{X}^T\\textbf{X}+\\lambda\\textbf{I}_p\\) of ridge regression:', ['may not be invertible if \\(p>n\\)', 'is always invertible', 'is invertible only if the variables are orthonormal', 'is the variance matrix of the coefficients'], 1,
          'It is positive definite: \\(\\textbf{v}^T(\\textbf{X}^T\\textbf{X}+\\lambda\\textbf{I}_p)\\textbf{v}=\\Vert\\textbf{X}\\textbf{v}\\Vert^2+\\lambda\\Vert\\textbf{v}\\Vert^2>0\\) for every non-zero \\(\\textbf{v}\\).')])
FIN['B.2.1rp1'] = [(r"""Deux variables explicatives centrées et de norme 1 ont une corrélation de 0,8, et la variable à prédire est centrée. On a calculé \(\textbf{X}^T\textbf{Y}=(0{,}9\,;\,0{,}7)^T\) et :
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}1&0{,}8\\0{,}8&1\end{pmatrix}\]

(a) Calculer les coefficients des moindres carrés.

(b) Calculer les coefficients de la régression ridge pour \(\lambda=0{,}2\). Que remarque-t-on sur le second coefficient ?

(c) Les valeurs propres de \(\textbf{X}^T\textbf{X}\) valent 1,8, pour la direction \((1,1)/\sqrt{2}\), et 0,2, pour la direction \((1,-1)/\sqrt{2}\). Par quel facteur la régression ridge multiplie-t-elle la coordonnée des coefficients sur chacune de ces directions ? Le vérifier sur les résultats de (a) et (b), puis calculer les degrés de liberté effectifs.

(d) Comparer, sur chacune des deux directions, la variance de la coordonnée des moindres carrés et celle de la régression ridge, en fonction de \(\sigma^2\).""",
r"""(a) Le déterminant de \(\textbf{X}^T\textbf{X}\) vaut \(1-0{,}64=0{,}36\), d'où :
\[\widehat{\textbf{b}}=\dfrac{1}{0{,}36}\begin{pmatrix}1&-0{,}8\\-0{,}8&1\end{pmatrix}\begin{pmatrix}0{,}9\\0{,}7\end{pmatrix}=\dfrac{1}{0{,}36}\begin{pmatrix}0{,}34\\-0{,}02\end{pmatrix}\approx\begin{pmatrix}0{,}944\\-0{,}056\end{pmatrix}\]

(b) La matrice \(\textbf{X}^T\textbf{X}+0{,}2\,\textbf{I}_2\) a pour diagonale 1,2 et pour déterminant \(1{,}44-0{,}64=0{,}8\), d'où :
\[\widehat{\textbf{b}}_{0{,}2}=\dfrac{1}{0{,}8}\begin{pmatrix}1{,}2&-0{,}8\\-0{,}8&1{,}2\end{pmatrix}\begin{pmatrix}0{,}9\\0{,}7\end{pmatrix}=\dfrac{1}{0{,}8}\begin{pmatrix}0{,}52\\0{,}12\end{pmatrix}=\begin{pmatrix}0{,}65\\0{,}15\end{pmatrix}\]
Le second coefficient, légèrement négatif pour les moindres carrés, devient positif : les deux variables, très corrélées, se partagent l'effet commun, au lieu que la première le prenne presque entièrement.

(c) Les facteurs valent \(d_j/(d_j+\lambda)\), soit \(1{,}8/2=0{,}9\) et \(0{,}2/0{,}4=0{,}5\). Sur la direction \((1,1)/\sqrt{2}\), la coordonnée est proportionnelle à la somme des coefficients : elle passe de \(0{,}944-0{,}056=0{,}889\) à \(0{,}65+0{,}15=0{,}8\), et l'on a bien \(0{,}9\times 0{,}889=0{,}8\). Sur la direction \((1,-1)/\sqrt{2}\), elle est proportionnelle à leur différence, qui passe de \(0{,}944+0{,}056=1\) à \(0{,}65-0{,}15=0{,}5\), soit un facteur 0,5. Les degrés de liberté effectifs valent \(0{,}9+0{,}5=1{,}4\).

(d) La variance de la coordonnée des moindres carrés vaut \(\sigma^2/d_j\), soit \(\sigma^2/1{,}8\approx 0{,}56\,\sigma^2\) et \(\sigma^2/0{,}2=5\,\sigma^2\). Celle de la régression ridge vaut \(d_j\sigma^2/(d_j+\lambda)^2\), soit \(1{,}8\,\sigma^2/4=0{,}45\,\sigma^2\) et \(0{,}2\,\sigma^2/0{,}16=1{,}25\,\sigma^2\). La variance de la différence est divisée par 4, au prix d'un biais : c'est dans cette direction, mal estimée par les moindres carrés, que la régularisation est la plus utile.""")]
FIN_EN['B.2.1rp1'] = [(r"""Two centred explanatory variables of norm 1 have a correlation of 0.8, and the variable to predict is centred. We have computed \(\textbf{X}^T\textbf{Y}=(0.9;\,0.7)^T\) and:
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}1&0.8\\0.8&1\end{pmatrix}\]

(a) Compute the least squares coefficients.

(b) Compute the ridge regression coefficients for \(\lambda=0.2\). What can be noticed about the second coefficient?

(c) The eigenvalues of \(\textbf{X}^T\textbf{X}\) are 1.8, for the direction \((1,1)/\sqrt{2}\), and 0.2, for the direction \((1,-1)/\sqrt{2}\). By what factor does ridge regression multiply the coordinate of the coefficients on each of these directions? Check it on the results of (a) and (b), then compute the effective degrees of freedom.

(d) Compare, on each of the two directions, the variance of the least squares coordinate and that of ridge regression, as a function of \(\sigma^2\).""",
r"""(a) The determinant of \(\textbf{X}^T\textbf{X}\) is \(1-0.64=0.36\), hence:
\[\widehat{\textbf{b}}=\dfrac{1}{0.36}\begin{pmatrix}1&-0.8\\-0.8&1\end{pmatrix}\begin{pmatrix}0.9\\0.7\end{pmatrix}=\dfrac{1}{0.36}\begin{pmatrix}0.34\\-0.02\end{pmatrix}\approx\begin{pmatrix}0.944\\-0.056\end{pmatrix}\]

(b) The matrix \(\textbf{X}^T\textbf{X}+0.2\,\textbf{I}_2\) has diagonal 1.2 and determinant \(1.44-0.64=0.8\), hence:
\[\widehat{\textbf{b}}_{0.2}=\dfrac{1}{0.8}\begin{pmatrix}1.2&-0.8\\-0.8&1.2\end{pmatrix}\begin{pmatrix}0.9\\0.7\end{pmatrix}=\dfrac{1}{0.8}\begin{pmatrix}0.52\\0.12\end{pmatrix}=\begin{pmatrix}0.65\\0.15\end{pmatrix}\]
The second coefficient, slightly negative for least squares, becomes positive: the two highly correlated variables share the common effect, instead of the first one taking almost all of it.

(c) The factors are \(d_j/(d_j+\lambda)\), that is \(1.8/2=0.9\) and \(0.2/0.4=0.5\). On the direction \((1,1)/\sqrt{2}\), the coordinate is proportional to the sum of the coefficients: it goes from \(0.944-0.056=0.889\) to \(0.65+0.15=0.8\), and indeed \(0.9\times 0.889=0.8\). On the direction \((1,-1)/\sqrt{2}\), it is proportional to their difference, which goes from \(0.944+0.056=1\) to \(0.65-0.15=0.5\), a factor of 0.5. The effective degrees of freedom are \(0.9+0.5=1.4\).

(d) The variance of the least squares coordinate is \(\sigma^2/d_j\), that is \(\sigma^2/1.8\approx 0.56\,\sigma^2\) and \(\sigma^2/0.2=5\,\sigma^2\). That of ridge regression is \(d_j\sigma^2/(d_j+\lambda)^2\), that is \(1.8\,\sigma^2/4=0.45\,\sigma^2\) and \(0.2\,\sigma^2/0.16=1.25\,\sigma^2\). The variance of the difference is divided by 4, at the cost of a bias: it is in this direction, poorly estimated by least squares, that regularisation is most useful.""")]
TITRES['B.2.1rp1'] = ['régression ridge à la main avec deux variables corrélées']
TITRES_EN['B.2.1rp1'] = ['ridge regression by hand with two correlated variables']
P['B.2.1rp2'] = dict(
    retenir=['Avec des variables orthonormées, le lasso retranche \\(\\lambda/2\\) aux valeurs absolues des coefficients des moindres carrés et annule ceux qui deviendraient négatifs : il sélectionne les variables, et n’en retient aucune dès que \\(\\lambda\\geq 2\\max_j|\\textbf{X}_j^T\\textbf{Y}|\\).',
             'L’elastic net seuille comme un lasso, puis rétrécit comme une régression ridge ; sa part ridge, strictement convexe, attribue des coefficients voisins à des variables très corrélées, que le lasso départage arbitrairement.',
             'On choisit \\(\\lambda\\) par validation croisée, en retenant le minimum de l’erreur ou la règle d’un écart-type ; les coefficients régularisés sont biaisés et servent à prévoir, non à interpréter.'],
    qcm=[('Quand \\(\\lambda\\) augmente, les coefficients d’un lasso :', ['augmentent', 'se rapprochent de 0, certains devenant exactement nuls', 'ne changent pas', 'deviennent tous égaux'], 1,
          'La pénalité tire les coefficients vers 0 ; la valeur absolue, non dérivable en 0, en annule certains exactement.'),
         ('Avec des variables orthonormées, un coefficient des moindres carrés égal à 0,8 et \\(\\lambda=2\\), le coefficient du lasso vaut :', ['0', '0,4', '0,8', '\\(-0{,}2\\)'], 0,
          'Le seuil vaut \\(\\lambda/2=1\\), supérieur à 0,8 : le coefficient est annulé.'),
         ('Avec des variables très corrélées, il vaut mieux utiliser :', ['le lasso seul, qui garde toutes ces variables', 'l’elastic net, qui tend à garder ensemble les variables corrélées', 'les moindres carrés sans pénalité', 'une valeur de \\(\\lambda\\) nulle'], 1,
          'Le lasso en retient une presque au hasard ; l’elastic net, grâce à sa part de pénalité ridge, les garde ensemble.'),
         ('Les écarts-types usuels des coefficients d’un lasso permettent de tester leur significativité.', VF, 1,
          'Les coefficients régularisés sont biaisés vers 0 et choisis par les données : les tests usuels ne s’appliquent pas.')])
P_EN['B.2.1rp2'] = dict(
    retenir=['With orthonormal variables, the lasso subtracts \\(\\lambda/2\\) from the absolute values of the least squares coefficients and sets to zero those that would become negative: it selects variables, and keeps none as soon as \\(\\lambda\\geq 2\\max_j|\\textbf{X}_j^T\\textbf{Y}|\\).',
             'The elastic net thresholds like a lasso, then shrinks like a ridge regression; its strictly convex ridge part gives close coefficients to highly correlated variables, which the lasso separates arbitrarily.',
             'The value of \\(\\lambda\\) is chosen by cross-validation, keeping the minimum of the error or the one-standard-error rule; regularised coefficients are biased and serve to predict, not to interpret.'],
    qcm=[('As \\(\\lambda\\) increases, the coefficients of a lasso:', ['increase', 'move towards 0, some becoming exactly zero', 'do not change', 'all become equal'], 1,
          'The penalty pulls the coefficients towards 0; the absolute value, not differentiable at 0, sets some of them exactly to zero.'),
         ('With orthonormal variables, a least squares coefficient equal to 0.8 and \\(\\lambda=2\\), the lasso coefficient equals:', ['0', '0.4', '0.8', '\\(-0.2\\)'], 0,
          'The threshold is \\(\\lambda/2=1\\), greater than 0.8: the coefficient is set to zero.'),
         ('With highly correlated variables, it is better to use:', ['the lasso alone, which keeps all these variables', 'the elastic net, which tends to keep correlated variables together', 'least squares without a penalty', 'a zero value of \\(\\lambda\\)'], 1,
          'The lasso keeps one of them almost at random; the elastic net, thanks to its ridge part, keeps them together.'),
         ('The usual standard errors of the coefficients of a lasso make it possible to test their significance.', VF_EN, 1,
          'Regularised coefficients are biased towards 0 and chosen by the data: the usual tests do not apply.')])

P['B.2.1l'] = dict(
    retenir=['La règle de Bayes affecte un individu à la classe qui maximise \\(\\pi_kf_k(\\textbf{x})\\) : c’est la règle de plus petite probabilité d’erreur.',
             'L’analyse discriminante linéaire suppose des lois normales de même matrice de variance dans chaque classe ; les frontières entre classes sont alors des hyperplans.',
             'Le classifieur bayésien naïf suppose les variables indépendantes dans chaque classe ; malgré cette hypothèse irréaliste, il classe souvent bien, surtout avec de très nombreuses variables.'],
    qcm=[('La règle de Bayes affecte \\(\\textbf{x}\\) à la classe qui maximise :', ['\\(f_k(\\textbf{x})\\) seulement', '\\(\\pi_kf_k(\\textbf{x})\\)', '\\(\\pi_k\\) seulement', 'la distance à la moyenne de la classe'], 1,
          'La probabilité a posteriori est proportionnelle à \\(\\pi_kf_k(\\textbf{x})\\), le dénominateur de la formule de Bayes ne dépendant pas de \\(k\\).'),
         ('Dans l’analyse discriminante linéaire, les frontières entre classes sont linéaires parce que :', ['les variables sont indépendantes', 'les classes ont la même matrice de variance', 'les classes ont la même moyenne', 'les probabilités a priori sont égales'], 1,
          'Avec une matrice de variance commune, le terme quadratique \\(\\textbf{x}^T\\bm{\\Omega}^{-1}\\textbf{x}\\) est le même pour toutes les classes et s’élimine.'),
         ('Dans un classifieur bayésien naïf, un mot jamais observé dans une classe rend nulle la probabilité de cette classe, sauf si l’on applique :', ['une réduction des variables', 'un lissage de Laplace', 'une validation croisée', 'une analyse discriminante'], 1,
          'Le lissage ajoute une petite quantité à tous les effectifs, ce qui évite les fréquences estimées nulles.'),
         ('Avec \\(K\\) classes, l’analyse discriminante fournit au plus \\(K-1\\) axes discriminants.', VF, 0,
          'Les moyennes des \\(K\\) classes engendrent un espace de dimension au plus \\(K-1\\) une fois centrées.')])
P_EN['B.2.1l'] = dict(
    retenir=['Bayes’ rule assigns an individual to the class that maximises \\(\\pi_kf_k(\\textbf{x})\\): it is the rule with the smallest probability of error.',
             'Linear discriminant analysis assumes normal distributions with the same variance matrix in each class; the boundaries between classes are then hyperplanes.',
             'The naive Bayes classifier assumes the variables independent within each class; despite this unrealistic assumption, it often classifies well, especially with very many variables.'],
    qcm=[('Bayes’ rule assigns \\(\\textbf{x}\\) to the class that maximises:', ['\\(f_k(\\textbf{x})\\) only', '\\(\\pi_kf_k(\\textbf{x})\\)', '\\(\\pi_k\\) only', 'the distance to the mean of the class'], 1,
          'The posterior probability is proportional to \\(\\pi_kf_k(\\textbf{x})\\), the denominator of Bayes’ formula not depending on \\(k\\).'),
         ('In linear discriminant analysis, the boundaries between classes are linear because:', ['the variables are independent', 'the classes have the same variance matrix', 'the classes have the same mean', 'the prior probabilities are equal'], 1,
          'With a common variance matrix, the quadratic term \\(\\textbf{x}^T\\bm{\\Omega}^{-1}\\textbf{x}\\) is the same for all classes and cancels out.'),
         ('In a naive Bayes classifier, a word never observed in a class makes the probability of this class zero, unless one applies:', ['a scaling of the variables', 'Laplace smoothing', 'cross-validation', 'a discriminant analysis'], 1,
          'Smoothing adds a small quantity to all counts, which avoids zero estimated frequencies.'),
         ('With \\(K\\) classes, discriminant analysis provides at most \\(K-1\\) discriminant axes.', VF_EN, 0,
          'Once centred, the means of the \\(K\\) classes span a space of dimension at most \\(K-1\\).')])
FIN['B.2.1l'] = [(r"""Une banque classe les demandes de crédit en deux classes, défaut (D) et remboursement (R), à partir d'une seule variable, le taux d'endettement \(x\), en pour cent. Dans chaque classe, \(x\) suit une loi normale d'écart-type 10 : de moyenne 50 pour la classe D et de moyenne 30 pour la classe R. La proportion de défauts est de 10 %.

(a) Montrer que la règle de Bayes classe en défaut les demandes pour lesquelles \(x\) dépasse un seuil, et calculer ce seuil.

(b) Que devient ce seuil si les deux classes étaient également probables ?

(c) Pour une demande avec \(x=48\), calculer la probabilité a posteriori de défaut. On donne \(\ln 9\approx 2{,}197\) et \(\mathrm{e}^{0{,}597}\approx 1{,}82\).""",
r"""(a) On compare \(\pi_Df_D(x)\) et \(\pi_Rf_R(x)\), soit, en logarithme et après simplification des constantes communes : \(\ln 0{,}1-\frac{(x-50)^2}{200}\) et \(\ln 0{,}9-\frac{(x-30)^2}{200}\). La différence vaut \(\frac{(x-30)^2-(x-50)^2}{200}+\ln\frac{0{,}1}{0{,}9}=\frac{40x-1\,600}{200}-\ln 9=0{,}2x-8-\ln 9\). Elle est positive si, et seulement si, \(x>(8+\ln 9)/0{,}2\approx(8+2{,}197)/0{,}2\approx 51{,}0\) : on classe en défaut au-delà de 51 % d'endettement.

(b) Avec \(\pi_D=\pi_R\), le terme \(\ln 9\) disparaît et le seuil vaut \(8/0{,}2=40\), le milieu des deux moyennes. La rareté des défauts déplace le seuil vers la classe D.

(c) Pour \(x=48\), la différence des logarithmes vaut \(0{,}2\times 48-8-\ln 9=1{,}6-2{,}197\approx-0{,}597\). La probabilité a posteriori de défaut est donc \(1/(1+\mathrm{e}^{0{,}597})\approx 1/(1+1{,}82)\approx 0{,}35\) : la demande est classée en remboursement, bien qu'elle soit plus proche de la moyenne des défauts.""")]
FIN_EN['B.2.1l'] = [(r"""A bank classifies credit applications into two classes, default (D) and repayment (R), from a single variable, the debt ratio \(x\), in percent. In each class, \(x\) follows a normal distribution with standard deviation 10: with mean 50 for class D and mean 30 for class R. The proportion of defaults is 10%.

(a) Show that Bayes’ rule classifies as default the applications for which \(x\) exceeds a threshold, and compute this threshold.

(b) What would this threshold become if the two classes were equally likely?

(c) For an application with \(x=48\), compute the posterior probability of default. We give \(\ln 9\approx 2.197\) and \(\mathrm{e}^{0.597}\approx 1.82\).""",
r"""(a) We compare \(\pi_Df_D(x)\) and \(\pi_Rf_R(x)\), that is, in logarithms and after cancelling the common constants: \(\ln 0.1-\frac{(x-50)^2}{200}\) and \(\ln 0.9-\frac{(x-30)^2}{200}\). The difference equals \(\frac{(x-30)^2-(x-50)^2}{200}+\ln\frac{0.1}{0.9}=\frac{40x-1600}{200}-\ln 9=0.2x-8-\ln 9\). It is positive if, and only if, \(x>(8+\ln 9)/0.2\approx(8+2.197)/0.2\approx 51.0\): applications are classified as default beyond a 51% debt ratio.

(b) With \(\pi_D=\pi_R\), the term \(\ln 9\) disappears and the threshold is \(8/0.2=40\), the midpoint of the two means. The rarity of defaults shifts the threshold towards class D.

(c) For \(x=48\), the difference of the logarithms equals \(0.2\times 48-8-\ln 9=1.6-2.197\approx-0.597\). The posterior probability of default is therefore \(1/(1+\mathrm{e}^{0.597})\approx 1/(1+1.82)\approx 0.35\): the application is classified as repayment, even though it is closer to the mean of the defaults.""")]
TITRES['B.2.1l'] = ['seuil de Bayes avec des classes déséquilibrées']
TITRES_EN['B.2.1l'] = ['Bayes threshold with unbalanced classes']

P['B.7.4b'] = dict(
    retenir=['Pour DBSCAN, un point est central si son \\(\\varepsilon\\)-voisinage compte au moins \\(m\\) points ; une classe réunit des points centraux reliés de proche en proche et leurs points de bord.',
             'Les points qui ne sont ni centraux ni dans le voisinage d’un point central forment le bruit ; le nombre de classes n’est pas fixé à l’avance.',
             'On choisit \\(\\varepsilon\\) au coude de la courbe triée des distances au \\((m-1)\\)-ème plus proche voisin ; un seul couple \\((\\varepsilon,m)\\) ne convient pas à des classes de densités très différentes.'],
    qcm=[('Un point dont le \\(\\varepsilon\\)-voisinage compte moins de \\(m\\) points mais qui appartient au voisinage d’un point central est :', ['un point central', 'un point de bord', 'du bruit', 'le centre d’une nouvelle classe'], 1,
          'Il n’est pas assez entouré pour être central, mais il est atteint par une classe : c’est un point de bord.'),
         ('Contrairement aux \\(k\\)-means, DBSCAN :', ['exige de fixer le nombre de classes', 'peut trouver des classes de forme courbe et isoler des points de bruit', 'donne toujours des classes sphériques', 'ne dépend d’aucun paramètre'], 1,
          'Une classe y est une région dense de forme quelconque, et les points isolés ne sont affectés à aucune classe.'),
         ('Si \\(\\varepsilon\\) est choisi trop grand :', ['les classes sont morcelées et le bruit augmente', 'des classes distinctes fusionnent', 'il n’y a plus aucun point central', 'le résultat ne change pas'], 1,
          'Les voisinages s’étendent et relient des régions denses distinctes ; un \\(\\varepsilon\\) trop petit, à l’inverse, morcelle les classes.'),
         ('Deux points centraux situés à une distance inférieure à \\(\\varepsilon\\) l’un de l’autre peuvent appartenir à deux classes différentes.', VF, 1,
          'Ils sont reliés, et la classe qui contient l’un s’étend à l’autre : ils sont toujours dans la même classe.')])
P_EN['B.7.4b'] = dict(
    retenir=['For DBSCAN, a point is a core point if its \\(\\varepsilon\\)-neighbourhood contains at least \\(m\\) points; a cluster gathers core points linked step by step and their border points.',
             'The points that are neither core points nor in the neighbourhood of a core point form the noise; the number of clusters is not fixed in advance.',
             r"""Note that \(\varepsilon\) is chosen at the elbow of the sorted curve of the distances to the \((m-1)\)-th nearest neighbour; a single pair \((\varepsilon,m)\) does not suit clusters of very different densities."""],
    qcm=[('A point whose \\(\\varepsilon\\)-neighbourhood contains fewer than \\(m\\) points but which belongs to the neighbourhood of a core point is:', ['a core point', 'a border point', 'noise', 'the centre of a new cluster'], 1,
          'It is not surrounded enough to be a core point, but it is reached by a cluster: it is a border point.'),
         ('Unlike \\(k\\)-means, DBSCAN:', ['requires the number of clusters to be fixed', 'can find curved clusters and isolate noise points', 'always gives spherical clusters', 'depends on no parameter'], 1,
          'A cluster there is a dense region of any shape, and isolated points are assigned to no cluster.'),
         ('If \\(\\varepsilon\\) is chosen too large:', ['the clusters are fragmented and the noise increases', 'distinct clusters merge', 'there is no longer any core point', 'the result does not change'], 1,
          'The neighbourhoods widen and link distinct dense regions; too small an \\(\\varepsilon\\), conversely, fragments the clusters.'),
         ('Two core points located at a distance less than \\(\\varepsilon\\) from each other can belong to two different clusters.', VF_EN, 1,
          'They are linked, and the cluster that contains one extends to the other: they are always in the same cluster.')])
FIN['B.7.4b'] = [(r"""On applique DBSCAN avec \(\varepsilon=1{,}5\) et \(m=3\) (le point lui-même compris), et la distance euclidienne, aux huit points du plan suivants : \(A=(0,0)\), \(B=(1,0)\), \(C=(2,0)\), \(D=(3,0)\), \(E=(4{,}2\,,\,0)\), \(F=(8,0)\), \(G=(9,0)\) et \(H=(9,1)\).

(a) Déterminer le \(\varepsilon\)-voisinage de chaque point et la liste des points centraux.

(b) En déduire les classes, les points de bord et le bruit.

(c) Que donneraient les \(k\)-means avec deux classes ? Commenter.""",
r"""(a) Voisinages (point compris) : \(A:\{A,B\}\) ; \(B:\{A,B,C\}\) ; \(C:\{B,C,D\}\) ; \(D:\{C,D,E\}\), car \(d(D,E)=1{,}2\) ; \(E:\{D,E\}\) ; et, comme \(d(F,G)=d(G,H)=1\) et \(d(F,H)=\sqrt{2}\approx 1{,}41\leq 1{,}5\), \(F\), \(G\) et \(H\) ont chacun pour voisinage \(\{F,G,H\}\). Les points centraux sont ceux dont le voisinage compte au moins 3 points : \(B\), \(C\), \(D\), \(F\), \(G\) et \(H\).

(b) On remarque que \(B\), \(C\) et \(D\) sont reliés de proche en proche : ils forment une classe, à laquelle s'ajoutent les points de bord \(A\) (voisin de \(B\)) et \(E\) (voisin de \(D\)). Les points \(F\), \(G\) et \(H\), centraux et voisins deux à deux, forment une seconde classe. Aucun point n'est du bruit.

(c) Les \(k\)-means à deux classes séparent aussi \(\{A,B,C,D,E\}\) et \(\{F,G,H\}\), car les deux groupes sont compacts et bien séparés. Les deux méthodes s'accordent ici ; elles divergent lorsque les classes ont des formes allongées ou courbes, ou en présence de points isolés, que DBSCAN classe comme bruit.""")]
FIN_EN['B.7.4b'] = [(r"""DBSCAN is applied with \(\varepsilon=1.5\) and \(m=3\) (the point itself included), and the Euclidean distance, to the following eight points of the plane: \(A=(0,0)\), \(B=(1,0)\), \(C=(2,0)\), \(D=(3,0)\), \(E=(4.2,\,0)\), \(F=(8,0)\), \(G=(9,0)\) and \(H=(9,1)\).

(a) Determine the \(\varepsilon\)-neighbourhood of each point and the list of core points.

(b) Deduce the clusters, the border points and the noise.

(c) What would two-cluster \(k\)-means give? Comment.""",
r"""(a) Neighbourhoods (point included): \(A:\{A,B\}\); \(B:\{A,B,C\}\); \(C:\{B,C,D\}\); \(D:\{C,D,E\}\), since \(d(D,E)=1.2\); \(E:\{D,E\}\); and, since \(d(F,G)=d(G,H)=1\) and \(d(F,H)=\sqrt{2}\approx 1.41\leq 1.5\), \(F\), \(G\) and \(H\) each have the neighbourhood \(\{F,G,H\}\). The core points are those whose neighbourhood contains at least 3 points: \(B\), \(C\), \(D\), \(F\), \(G\) and \(H\).

(b) Note that \(B\), \(C\) and \(D\) are linked step by step: they form a cluster, to which the border points \(A\) (neighbour of \(B\)) and \(E\) (neighbour of \(D\)) are added. The points \(F\), \(G\) and \(H\), core points and pairwise neighbours, form a second cluster. No point is noise.

(c) Two-cluster \(k\)-means also separate \(\{A,B,C,D,E\}\) and \(\{F,G,H\}\), because the two groups are compact and well separated. The two methods agree here; they diverge when the clusters have elongated or curved shapes, or in the presence of isolated points, which DBSCAN classifies as noise.""")]
TITRES['B.7.4b'] = ['DBSCAN à la main sur huit points']
TITRES_EN['B.7.4b'] = ['DBSCAN by hand on eight points']

GL += [
    ('regularisation', 'Régularisation', 'regularisation', ['régularisation'], 'B.2.1rp1',
     'Technique qui limite la complexité d’un modèle en pénalisant la taille de ses coefficients, comme la régression ridge, le lasso ou l’elastic net ; le poids de la pénalité se choisit par validation croisée.'),
    ('elastic-net', 'Elastic net', 'elastic net', ['elastic net'], 'B.2.1rp2',
     'Régression pénalisée par une combinaison des pénalités ridge et lasso : elle sélectionne des variables tout en gardant ensemble les variables très corrélées.'),
    ('analyse-discriminante', 'Analyse discriminante linéaire', 'linear discriminant analysis', ['analyse discriminante linéaire', 'analyse discriminante'], 'B.2.1l',
     'Méthode de classement qui suppose, dans chaque classe, une loi normale de même matrice de variance et applique la règle de Bayes ; les frontières entre classes sont des hyperplans.'),
    ('bayes-naif', 'Classifieur bayésien naïf', 'naive Bayes classifier', ['classifieur bayésien naïf', 'Bayes naïf'], 'B.2.1l',
     'Méthode de classement qui suppose les variables indépendantes dans chaque classe, estime la loi de chacune séparément et applique la règle de Bayes.'),
    ('dbscan', 'DBSCAN', 'DBSCAN', ['DBSCAN'], 'B.7.4b',
     'Méthode de classification qui définit une classe comme une région dense, réunissant des points centraux, dont le \\(\\varepsilon\\)-voisinage compte au moins \\(m\\) points, et leurs points de bord ; les points isolés forment le bruit.'),
]
GL_EN += [
    ('regularisation', 'Regularisation', 'regularisation', ['regularisation'], 'B.2.1rp1',
     'Technique that limits the complexity of a model by penalising the size of its coefficients, like ridge regression, the lasso or the elastic net; the weight of the penalty is chosen by cross-validation.'),
    ('elastic-net', 'Elastic net', 'elastic net', ['elastic net'], 'B.2.1rp2',
     'Regression penalised by a combination of the ridge and lasso penalties: it selects variables while keeping highly correlated variables together.'),
    ('analyse-discriminante', 'Linear discriminant analysis', 'linear discriminant analysis', ['linear discriminant analysis', 'discriminant analysis'], 'B.2.1l',
     'Classification method that assumes, in each class, a normal distribution with the same variance matrix and applies Bayes’ rule; the boundaries between classes are hyperplanes.'),
    ('bayes-naif', 'Naive Bayes classifier', 'naive Bayes classifier', ['naive Bayes classifier', 'naive Bayes'], 'B.2.1l',
     'Classification method that assumes the variables independent within each class, estimates the distribution of each separately and applies Bayes’ rule.'),
    ('dbscan', 'DBSCAN', 'DBSCAN', ['DBSCAN'], 'B.7.4b',
     'Clustering method that defines a cluster as a dense region, gathering core points, whose \\(\\varepsilon\\)-neighbourhood contains at least \\(m\\) points, and their border points; isolated points form the noise.'),
]

PY['B.2.1r'] = ['import numpy as np\nimport pandas as pd\nimport statsmodels.api as sm\nhp = sm.datasets.get_rdataset("HousePrices", "AER").data\ny = np.log(hp["price"]).to_numpy()\nbase = pd.get_dummies(hp.drop(columns="price"), drop_first=True).astype(float)\nX = ((base - base.mean()) / base.std()).to_numpy()  # Onze variables explicatives réduites\nyc = y - y.mean()  # La constante, égale à la moyenne, n\'est pas pénalisée\nridge = lambda l: np.linalg.solve(X.T @ X + l * np.eye(X.shape[1]), X.T @ yc)  # Solution explicite\nb = pd.DataFrame({f"l={l}": ridge(l) for l in [0, 100, 1000, 10000]}, index=base.columns)\nprint(b.round(3))\nd = np.linalg.eigvalsh(X.T @ X)[::-1]  # Valeurs propres de X\'X\nprint(d.round(1))\nprint([round(float(np.sum(d / (d + l))), 2) for l in [0, 100, 1000, 10000]])  # Degrés de liberté effectifs\nprint(np.sqrt((b ** 2).sum()).round(3))  # Norme du vecteur des coefficients', 'import numpy as np\nimport pandas as pd\nfrom sklearn.preprocessing import PolynomialFeatures, StandardScaler\nfrom sklearn.linear_model import LinearRegression, RidgeCV, LassoCV, ElasticNetCV\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.pipeline import make_pipeline\nimport statsmodels.api as sm\nhp = sm.datasets.get_rdataset("HousePrices", "AER").data\ny = np.log(hp["price"])\nbase = pd.get_dummies(hp.drop(columns="price"), drop_first=True).astype(float)\nX = PolynomialFeatures(degree=2, interaction_only=True, include_bias=False).fit_transform(base)  # Variables et interactions deux à deux\nprint(X.shape)\nX_app, X_test, y_app, y_test = train_test_split(X, y, train_size=400, random_state=1)  # Partage différent de celui de R\neqm = lambda m: np.mean((y_test - m.fit(X_app, y_app).predict(X_test)) ** 2)  # Erreur quadratique moyenne sur le jeu de test\nmco = LinearRegression()\nridge = make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-3, 4, 100)))  # Ridge, lambda choisi par validation croisée\nlasso = make_pipeline(StandardScaler(), LassoCV(cv=10, random_state=1, max_iter=50000))  # Lasso, lambda choisi par validation croisée à 10 blocs\nelastic = make_pipeline(StandardScaler(), ElasticNetCV(l1_ratio=0.5, cv=10, random_state=1, max_iter=50000))  # Elastic net, moitié lasso, moitié ridge\nprint(round(eqm(mco), 4), round(eqm(ridge), 4), round(eqm(lasso), 4), round(eqm(elastic), 4))\nprint((lasso[-1].coef_ != 0).sum(), (elastic[-1].coef_ != 0).sum())  # Nombre de variables retenues par le lasso et l\'elastic net']
PY['B.2.1l'] = ['import numpy as np\nfrom sklearn.datasets import load_iris\nfrom sklearn.model_selection import train_test_split, cross_val_score, LeaveOneOut\nfrom sklearn.discriminant_analysis import LinearDiscriminantAnalysis\nfrom sklearn.naive_bayes import GaussianNB\nfrom sklearn.metrics import confusion_matrix\niris = load_iris(as_frame=True)\nX_app, X_test, y_app, y_test = train_test_split(iris.data, iris.target, test_size=30, random_state=1,\n                                                stratify=iris.target)  # Partage différent de celui de R\nadl = LinearDiscriminantAnalysis().fit(X_app, y_app)\nprint(adl.means_.round(2))  # Moyennes des variables dans chaque classe\nprint(confusion_matrix(y_test, adl.predict(X_test)), adl.score(X_test, y_test))\nprint(adl.explained_variance_ratio_.round(3))  # Part de la séparation portée par chaque axe discriminant\nnb = GaussianNB().fit(X_app, y_app)\nprint(confusion_matrix(y_test, nb.predict(X_test)), nb.score(X_test, y_test))\nprint(cross_val_score(LinearDiscriminantAnalysis(), iris.data, iris.target, cv=LeaveOneOut()).mean())  # Validation croisée « un contre tous »']
PY['B.7.4b'] = ['import numpy as np\nimport pandas as pd\nfrom sklearn.cluster import DBSCAN, KMeans\nfrom sklearn.neighbors import NearestNeighbors\nt = np.linspace(0, np.pi, 100)\nbruit = lambda u, a: 0.06 * np.sin(a * u)  # Perturbation déterministe : mêmes données en R et en Python\nlune1 = np.column_stack([np.cos(t) + bruit(t, 37), np.sin(t) + bruit(t, 53)])\nlune2 = np.column_stack([1 - np.cos(t) + bruit(t, 41), 0.5 - np.sin(t) + bruit(t, 29)])\nisoles = np.column_stack([[-1.2, 2.3, 0.5, 1.6, -0.6, 2.4], [-0.8, 1.1, 1.6, -0.9, 0.6, -0.2]])\nx = np.vstack([lune1, lune2, isoles])  # 206 points : deux demi-lunes et six points isolés\ngroupe = np.repeat(["lune 1", "lune 2", "isolé"], [100, 100, 6])\ndist, _ = NearestNeighbors(n_neighbors=5).fit(x).kneighbors(x)\nd4 = np.sort(dist[:, 4])  # Distance au 4e plus proche voisin (la colonne 0 est le point lui-même)\nprint(np.quantile(d4, [0.5, 0.9, 0.97, 0.99]).round(3))\ndb = DBSCAN(eps=0.2, min_samples=5).fit(x)  # min_samples compte le point lui-même, comme minPts\nprint(pd.crosstab(db.labels_, groupe))  # Classe -1 : bruit\nkm = KMeans(n_clusters=2, n_init=25, random_state=1).fit(x)\nprint(pd.crosstab(km.labels_, groupe))']

# ---------------------------------------------------------------------------- interpréter un modèle (B.2.4i)
P['B.2.4i'] = dict(
    retenir=['L’importance par permutation d’une variable est la dégradation de l’erreur sur le jeu de test lorsque l’on permute ses valeurs entre les individus : elle mesure l’usage que le modèle fait de la variable, non son effet causal.',
             'La dépendance partielle d’une variable est la moyenne des courbes individuelles \\(z\\mapsto\\widehat{f}(z,\\textbf{x}_{i,-j})\\) ; des courbes individuelles non parallèles signalent une interaction que la moyenne peut masquer.',
             'Les valeurs de Shapley répartissent l’écart entre une prédiction et la prédiction moyenne entre les variables : chacune est la contribution marginale moyenne de la variable sur tous les ordres de révélation, et leur somme est exactement cet écart.'],
    qcm=[('L’importance par permutation d’une variable se calcule de préférence :', ['sur le jeu d’entraînement', 'sur le jeu de test', 'sur les coefficients du modèle', 'sans le modèle'], 1,
          'Sur le jeu d’entraînement, elle récompenserait les variables dont le modèle s’est servi pour apprendre le bruit.'),
         ('Si les courbes individuelles d’une variable sont toutes parallèles :', ['la variable n’a aucun effet', 'le modèle est additif en cette variable, sans interaction avec les autres', 'la dépendance partielle est plate', 'la variable est corrélée avec les autres'], 1,
          'Les courbes ne diffèrent alors que par une constante, qui dépend des autres variables de l’individu.'),
         ('Pour un modèle linéaire \\(b_0+\\sum_kb_kx_k\\), la valeur de Shapley de la variable \\(j\\) pour l’individu \\(\\textbf{x}\\) vaut :', ['\\(b_j\\)', '\\(b_jx_j\\)', '\\(b_j(x_j-\\overline{\\textbf{x}}_j)\\)', '\\(x_j-\\overline{\\textbf{x}}_j\\)'], 2,
          'La contribution marginale de la variable est la même pour toute partie \\(S\\), et vaut \\(b_j(x_j-\\overline{\\textbf{x}}_j)\\).'),
         ('Une forte valeur de Shapley de la glycémie pour une patiente montre qu’une baisse de sa glycémie réduirait son risque.', VF, 1,
          'Elle montre seulement que le modèle s’appuie sur la glycémie pour prédire le risque de cette patiente : c’est une explication du modèle, non un effet causal.')])
P_EN['B.2.4i'] = dict(
    retenir=['The permutation importance of a variable is the deterioration of the error on the test set when its values are permuted among the individuals: it measures the use the model makes of the variable, not its causal effect.',
             'The partial dependence of a variable is the mean of the individual curves \\(z\\mapsto\\widehat{f}(z,\\textbf{x}_{i,-j})\\); non-parallel individual curves signal an interaction that the mean can hide.',
             'Shapley values share the gap between a prediction and the average prediction among the variables: each is the average marginal contribution of the variable over all orders of revelation, and their sum is exactly this gap.'],
    qcm=[('The permutation importance of a variable is preferably computed:', ['on the training set', 'on the test set', 'on the coefficients of the model', 'without the model'], 1,
          'On the training set, it would reward the variables the model used to learn noise.'),
         ('If the individual curves of a variable are all parallel:', ['the variable has no effect', 'the model is additive in this variable, with no interaction with the others', 'the partial dependence is flat', 'the variable is correlated with the others'], 1,
          'The curves then differ only by a constant, which depends on the other variables of the individual.'),
         ('For a linear model \\(b_0+\\sum_kb_kx_k\\), the Shapley value of variable \\(j\\) for individual \\(\\textbf{x}\\) equals:', ['\\(b_j\\)', '\\(b_jx_j\\)', '\\(b_j(x_j-\\overline{\\textbf{x}}_j)\\)', '\\(x_j-\\overline{\\textbf{x}}_j\\)'], 2,
          'The marginal contribution of the variable is the same for every subset \\(S\\), and equals \\(b_j(x_j-\\overline{\\textbf{x}}_j)\\).'),
         ('A large Shapley value of glucose for a patient shows that lowering her glucose would reduce her risk.', VF_EN, 1,
          'It only shows that the model relies on glucose to predict this patient’s risk: it is an explanation of the model, not a causal effect.')])
FIN['B.2.4i'] = [(r"""Un modèle de scoring prédit la probabilité de défaut d'un emprunteur à partir de deux variables, le revenu et l'endettement. La prédiction moyenne sur les individus de référence vaut 0,10. Pour un emprunteur donné, on obtient 0,16 en fixant son seul revenu, 0,22 en fixant son seul endettement, et sa prédiction, en fixant les deux, vaut 0,34.

(a) Calculer les valeurs de Shapley du revenu et de l'endettement pour cet emprunteur, et vérifier leur somme.

(b) Le modèle comporte-t-il une interaction entre les deux variables ? Comment les valeurs de Shapley la répartissent-elles ?

(c) Sur le jeu de test, l'erreur du modèle vaut 0,080 ; elle vaut 0,081 lorsque l'on permute le revenu et 0,112 lorsque l'on permute l'endettement. Que peut-on en conclure ?""",
r"""(a) Chaque ordre de révélation a le poids \(1/2\). Le revenu apporte \(0{,}16-0{,}10=0{,}06\) s'il est révélé en premier et \(0{,}34-0{,}22=0{,}12\) s'il l'est en second : \(\varphi_{\text{revenu}}=(0{,}06+0{,}12)/2=0{,}09\). L'endettement apporte \(0{,}12\) en premier et \(0{,}34-0{,}16=0{,}18\) en second : \(\varphi_{\text{endettement}}=0{,}15\). La somme, 0,24, est bien l'écart entre la prédiction, 0,34, et la prédiction moyenne, 0,10.

(b) Sans interaction, la contribution d'une variable ne dépendrait pas de l'ordre. Ici, elle augmente de 0,06 quand l'autre variable est déjà révélée : l'interaction vaut \(0{,}34-0{,}16-0{,}22+0{,}10=0{,}06\), et elle est partagée à égalité, 0,03 pour chaque variable.

(c) Les importances par permutation valent 0,001 pour le revenu et 0,032 pour l'endettement : le modèle s'appuie surtout sur l'endettement, et presque pas sur le revenu à l'échelle de l'ensemble du jeu de test. Cela n'empêche pas le revenu de contribuer pour cet emprunteur ; l'importance par permutation est globale, la valeur de Shapley locale. Aucune de ces mesures ne dit qu'une baisse de l'endettement réduirait le risque de défaut.""")]
FIN_EN['B.2.4i'] = [(r"""A scoring model predicts the probability of default of a borrower from two variables, income and debt. The average prediction over the reference individuals is 0.10. For a given borrower, one obtains 0.16 by fixing only their income, 0.22 by fixing only their debt, and their prediction, fixing both, is 0.34.

(a) Compute the Shapley values of income and debt for this borrower, and check their sum.

(b) Does the model include an interaction between the two variables? How do the Shapley values share it?

(c) On the test set, the error of the model is 0.080; it is 0.081 when income is permuted and 0.112 when debt is permuted. What can be concluded?""",
r"""(a) Each order of revelation has weight \(1/2\). Income contributes \(0.16-0.10=0.06\) if it is revealed first and \(0.34-0.22=0.12\) if it is revealed second: \(\varphi_{\text{income}}=(0.06+0.12)/2=0.09\). Debt contributes \(0.12\) first and \(0.34-0.16=0.18\) second: \(\varphi_{\text{debt}}=0.15\). The sum, 0.24, is indeed the gap between the prediction, 0.34, and the average prediction, 0.10.

(b) Without interaction, the contribution of a variable would not depend on the order. Here, it increases by 0.06 when the other variable is already revealed: the interaction equals \(0.34-0.16-0.22+0.10=0.06\), and it is shared equally, 0.03 for each variable.

(c) The permutation importances are 0.001 for income and 0.032 for debt: the model relies mainly on debt, and hardly at all on income over the whole test set. This does not prevent income from contributing for this borrower; permutation importance is global, the Shapley value local. Neither of these measures says that lowering debt would reduce the risk of default.""")]
TITRES['B.2.4i'] = ['valeurs de Shapley à la main']
TITRES_EN['B.2.4i'] = ['Shapley values by hand']
GL += [
    ('importance-permutation', 'Importance par permutation', 'permutation importance', ['importance par permutation'], 'B.2.4i',
     'Mesure de l’importance d’une variable pour un modèle quelconque : la dégradation de son erreur sur un jeu de test lorsque l’on permute aléatoirement les valeurs de cette variable entre les individus. Elle ne demande aucun nouvel entraînement, mais décrit l’usage que le modèle fait de la variable, non son effet causal, et se trouble lorsque des variables sont fortement corrélées.'),
    ('dependance-partielle', 'Dépendance partielle', 'partial dependence', ['dépendance partielle'], 'B.2.4i',
     'Fonction qui donne la prédiction moyenne d’un modèle lorsque l’on fixe une variable à une valeur \\(z\\), les autres gardant leurs valeurs observées : c’est la moyenne des courbes individuelles \\(z\\mapsto\\widehat{f}(z,\\textbf{x}_{i,-j})\\). Elle montre le sens et la forme de l’effet d’une variable dans une boîte noire ; des courbes individuelles non parallèles révèlent des interactions qu’elle masque.'),
    ('valeurs-shapley', 'Valeurs de Shapley', 'Shapley values', ['valeurs de Shapley', 'valeur de Shapley', 'SHAP'], 'B.2.4i',
     'Répartition de l’écart entre une prédiction et la prédiction moyenne entre les variables d’un modèle, issue de la théorie des jeux coopératifs : la valeur de chaque variable est sa contribution marginale moyenne sur tous les ordres dans lesquels on peut révéler les variables. Leur somme est exactement cet écart ; pour un modèle linéaire, la valeur de la variable \\(j\\) vaut \\(b_j(x_j-\\overline{\\textbf{x}}_j)\\). Elles expliquent le modèle, non le phénomène.'),
]
GL_EN += [
    ('importance-permutation', 'Permutation importance', 'permutation importance', ['permutation importance'], 'B.2.4i',
     'Measure of the importance of a variable for any model: the deterioration of its error on a test set when the values of this variable are randomly permuted among the individuals. It requires no new training, but describes the use the model makes of the variable, not its causal effect, and becomes unreliable when variables are strongly correlated.'),
    ('dependance-partielle', 'Partial dependence', 'partial dependence', ['partial dependence'], 'B.2.4i',
     'Function giving the average prediction of a model when a variable is fixed at a value \\(z\\), the others keeping their observed values: it is the mean of the individual curves \\(z\\mapsto\\widehat{f}(z,\\textbf{x}_{i,-j})\\). It shows the direction and shape of the effect of a variable in a black box; non-parallel individual curves reveal interactions that it hides.'),
    ('valeurs-shapley', 'Shapley values', 'Shapley values', ['Shapley values', 'Shapley value', 'SHAP'], 'B.2.4i',
     'Sharing of the gap between a prediction and the average prediction among the variables of a model, taken from cooperative game theory: the value of each variable is its average marginal contribution over all the orders in which the variables can be revealed. Their sum is exactly this gap; for a linear model, the value of variable \\(j\\) equals \\(b_j(x_j-\\overline{\\textbf{x}}_j)\\). They explain the model, not the phenomenon.'),
]
PY['B.2.4i'] = ['import itertools, math\nimport numpy as np\nimport statsmodels.api as sm\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.inspection import permutation_importance\ntrain = sm.datasets.get_rdataset("Pima.tr", "MASS").data\ntest = sm.datasets.get_rdataset("Pima.te", "MASS").data\nx = ["npreg", "glu", "bp", "skin", "bmi", "ped", "age"]\ny_train, y_test = (train["type"] == "Yes").astype(int), (test["type"] == "Yes").astype(int)\nrf = RandomForestClassifier(n_estimators=500, random_state=1).fit(train[x], y_train)  # Modèle de forêt aléatoire, comme en R (résultats différents)\nimp = permutation_importance(rf, test[x], y_test, scoring="neg_brier_score", n_repeats=20, random_state=2)\nprint(dict(zip(x, imp.importances_mean.round(4))))  # Importance par permutation (moyenne de 20 permutations)\nprint(dict(zip(x, rf.feature_importances_.round(3))))  # Importance fondée sur l\'impureté (indice de Gini)\ndef dp(v, z):\n    return [rf.predict_proba(train[x].assign(**{v: a}))[:, 1].mean() for a in z]\nprint(np.round(dp("glu", [80, 100, 120, 140, 160, 180]), 3))  # Dépendance partielle à la glycémie\nprint(np.round(dp("age", [25, 35, 45, 55]), 3))  # Dépendance partielle à l\'âge\nx1 = test[x].iloc[0]  # Femme dont on explique la prédiction\ndef v(S):\n    d = train[x].copy()\n    for j in S:\n        d[j] = x1[j]\n    return rf.predict_proba(d)[:, 1].mean()\np = len(x); phi = dict.fromkeys(x, 0.0)\nfor m in range(p):\n    for S in itertools.combinations(x, m):  # Toutes les parties S de taille m\n        w = math.factorial(m) * math.factorial(p - m - 1) / math.factorial(p); vS = v(S)\n        for j in set(x) - set(S):\n            phi[j] += w * (v(S + (j,)) - vS)\nprint({j: round(f, 3) for j, f in phi.items()})  # Valeurs de Shapley\nprint(v(()), rf.predict_proba(test[x].iloc[[0]])[0, 1], sum(phi.values()))']

# ------------------------------------------------------------------ 4.4 mise en pratique de l'ACP (trois pages depuis le 6 décembre 2026)
# les points, questions et exercices de l'ancienne page B.4.4 sont répartis par eclatements.REPARTITION_FORCEE
P['B.4.4p1'] = dict(
    retenir=['Avec des variables centrées et réduites, l’inertie totale vaut le nombre de variables et la valeur propre moyenne vaut 1 : la règle de Kaiser retient les axes de valeur propre supérieure à 1, et l’on regarde aussi la part d’inertie cumulée.'],
    qcm=[('Dans l’ACP normée du décathlon, à dix variables, les deux premières valeurs propres valent 3,10 et 2,29. Ensemble, les deux premiers axes expliquent environ :', ['5,4 %', '31 %', '54 %', '100 %'], 2,
          'L’inertie totale vaut 10 : \\((3{,}10+2{,}29)/10\\approx 0{,}54\\).')])
P_EN['B.4.4p1'] = dict(
    retenir=['With centred and scaled variables, the total inertia equals the number of variables and the mean eigenvalue is 1: the Kaiser criterion keeps the axes with an eigenvalue greater than 1, and the cumulative share of inertia is also examined.'],
    qcm=[('In the normed PCA of the decathlon, with ten variables, the first two eigenvalues are 3.10 and 2.29. Together, the first two axes explain about:', ['5.4%', '31%', '54%', '100%'], 2,
          'The total inertia is 10: \\((3.10+2.29)/10\\approx 0.54\\).')])
FIN['B.4.4p1'] = [(r"""Une ACP normée porte sur dix variables. Ses valeurs propres valent 3,099 ; 2,292 ; 1,484 ; 1,352 ; 0,917 ; 0,530 ; 0,185 ; 0,115 ; 0,026 et 0,000 : ce sont celles de l'ACP du décathlon.

(a) Vérifier que l'inertie totale vaut 10. Calculer la part d'inertie expliquée par chacun des quatre premiers axes, puis la part cumulée.

(b) Combien d'axes la règle de Kaiser retient-elle ? Justifier cette règle.

(c) On représente les données sur le premier plan factoriel. Quelle part de l'inertie perd-on ? Que faut-il vérifier avant d'interpréter la position d'un individu sur ce plan ?""",
r"""(a) La somme des valeurs propres vaut 10, le nombre de variables : la matrice des corrélations a des 1 sur sa diagonale, et sa trace, égale à 10, est la somme de ses valeurs propres. Les quatre premiers axes expliquent 31,0 %, 22,9 %, 14,8 % et 13,5 % de l'inertie, soit, en cumulé, 31,0 %, 53,9 %, 68,7 % et 82,3 %.

(b) La valeur propre moyenne vaut \(10/10=1\) : un axe dont la valeur propre dépasse 1 résume plus d'inertie qu'une variable initiale réduite, dont la variance vaut 1. La règle retient donc les quatre premiers axes, puisque \(1{,}352>1>0{,}917\).

(c) Le premier plan explique 53,9 % de l'inertie : on en perd 46,1 %, dont 28,4 % sur les axes 3 et 4. Avant d'interpréter la position d'un individu, on vérifie qu'il est bien représenté sur le plan, c'est-à-dire que la somme de ses cosinus carrés sur les deux premiers axes est élevée ; sinon, sa position tient surtout aux axes suivants.""")]
FIN_EN['B.4.4p1'] = [(r"""A normed PCA deals with ten variables. Its eigenvalues are 3.099; 2.292; 1.484; 1.352; 0.917; 0.530; 0.185; 0.115; 0.026 and 0.000: they are those of the decathlon PCA.

(a) Check that the total inertia is 10. Compute the share of inertia explained by each of the first four axes, then the cumulative share.

(b) How many axes does the Kaiser criterion keep? Justify this criterion.

(c) The data are represented on the first factorial plane. Which share of the inertia is lost? What must be checked before interpreting the position of an individual on this plane?""",
r"""(a) The sum of the eigenvalues is 10, the number of variables: the correlation matrix has 1s on its diagonal, and its trace, equal to 10, is the sum of its eigenvalues. The first four axes explain 31.0%, 22.9%, 14.8% and 13.5% of the inertia, that is, cumulatively, 31.0%, 53.9%, 68.7% and 82.3%.

(b) The mean eigenvalue is \(10/10=1\): an axis whose eigenvalue exceeds 1 summarises more inertia than an initial scaled variable, whose variance is 1. The criterion therefore keeps the first four axes, since \(1.352>1>0.917\).

(c) The first plane explains 53.9% of the inertia: 46.1% of it is lost, of which 28.4% on axes 3 and 4. Before interpreting the position of an individual, one checks that it is well represented on the plane, that is, that the sum of its squared cosines on the first two axes is high; otherwise, its position mainly reflects the following axes.""")]
TITRES['B.4.4p1'] = ['choisir le nombre d’axes d’une ACP']
TITRES_EN['B.4.4p1'] = ['choosing the number of axes of a PCA']
P['B.4.4p2'] = dict(
    retenir=['Sur le cercle des corrélations, une variable a pour coordonnées ses corrélations avec les deux axes : proche du cercle, elle est bien représentée, et l’angle entre deux variables bien représentées traduit leur corrélation.',
             'Sur le biplot, un individu se place du côté des variables pour lesquelles il prend de fortes valeurs ; pour une épreuve chronométrée, une forte valeur est une mauvaise performance.'],
    qcm=[('Dans l’ACP du décathlon, le temps au 100 m a une corrélation de \\(-0{,}88\\) avec le premier axe, et la longueur du saut en longueur de \\(0{,}74\\). Un athlète situé très à droite sur le premier axe :', ['court vite et saute loin', 'court lentement et saute loin', 'court vite et saute court', 'est forcément mal représenté'], 0,
          'À droite, le temps au 100 m est faible et la longueur du saut élevée : les deux performances sont bonnes.'),
         ('Sur le cercle des corrélations, le saut en hauteur a pour coordonnées \\((0{,}28\\,;\\,-0{,}41)\\). Il est :', ['bien représenté sur le premier plan', 'mal représenté sur le premier plan', 'non corrélé aux autres variables', 'la variable qui contribue le plus aux axes'], 1,
          'Le carré de la longueur de sa flèche vaut \\(0{,}28^2+0{,}41^2\\approx 0{,}25\\) : l’essentiel de son information est sur d’autres axes.')])
P_EN['B.4.4p2'] = dict(
    retenir=['On the correlation circle, a variable has as coordinates its correlations with the two axes: close to the circle, it is well represented, and the angle between two well-represented variables reflects their correlation.',
             'On the biplot, an individual lies on the side of the variables for which it takes high values; for a timed event, a high value is a poor performance.'],
    qcm=[('In the decathlon PCA, the 100 m time has a correlation of \\(-0.88\\) with the first axis, and the long jump length of \\(0.74\\). An athlete located far to the right on the first axis:', ['runs fast and jumps far', 'runs slowly and jumps far', 'runs fast and jumps short', 'is necessarily poorly represented'], 0,
          'On the right, the 100 m time is low and the jump length high: both performances are good.'),
         ('On the correlation circle, the high jump has coordinates \\((0.28;\\,-0.41)\\). It is:', ['well represented on the first plane', 'poorly represented on the first plane', 'uncorrelated with the other variables', 'the variable that contributes most to the axes'], 1,
          'The squared length of its arrow is \\(0.28^2+0.41^2\\approx 0.25\\): most of its information lies on other axes.')])
P['B.4.4p3'] = dict(
    retenir=['La contribution d’un individu à un axe vaut \\(\\psi_{i,s}^2/(n\\lambda_s)\\), celle d’une variable \\(r_{j,s}^2/\\lambda_s=F_{j,s}^2\\) en ACP normée : on interprète un axe par les éléments dont la contribution dépasse la moyenne, \\(1/n\\) ou \\(1/k\\), en se méfiant d’un individu qui le construit à lui seul.',
             'Le cosinus carré mesure la qualité de représentation d’un point sur un axe, et ses valeurs sur tous les axes ont pour somme 1 ; on ne lit la proximité de deux individus sur un plan que s’ils y sont bien représentés.',
             'Les individus et les variables supplémentaires sont projetés sur les axes sans participer à leur calcul : une variable supplémentaire très corrélée à un axe en confirme l’interprétation.'],
    qcm=[('Dans une ACP normée à dix variables, la contribution moyenne d’une variable à un axe vaut :', ['1 %', '10 %', '\\(1/\\lambda_s\\)', '50 %'], 1,
          'Les contributions des dix variables à un axe ont pour somme 100 % : leur moyenne vaut 10 %.'),
         ('Deux individus proches sur le premier plan, de cosinus carrés 0,32 et 0,12 dans ce plan :', ['ont nécessairement le même profil', 'peuvent être éloignés dans l’espace de toutes les variables', 'contribuent fortement aux deux axes', 'sont des individus supplémentaires'], 1,
          'Le plan ne montre qu’une petite part de leurs écarts à l’individu moyen : leur proximité peut n’être qu’un effet de projection.'),
         ('Un individu supplémentaire :', ['modifie les valeurs propres', 'est projeté sur les axes sans participer à leur calcul', 'a une contribution égale à la moyenne', 'a un cosinus carré nul'], 1,
          'Ses données sont centrées et réduites avec les moyennes et les écarts-types des individus actifs, puis projetées sur les axes.')])
P_EN['B.4.4p3'] = dict(
    retenir=['The contribution of an individual to an axis is \\(\\psi_{i,s}^2/(n\\lambda_s)\\), that of a variable \\(r_{j,s}^2/\\lambda_s=F_{j,s}^2\\) in normed PCA: an axis is interpreted through the elements whose contribution exceeds the mean, \\(1/n\\) or \\(1/k\\), being wary of an individual that builds it on its own.',
             'The squared cosine measures the quality of representation of a point on an axis, and its values on all the axes add up to 1; the proximity of two individuals on a plane is read only if they are well represented on it.',
             'Supplementary individuals and variables are projected onto the axes without taking part in their computation: a supplementary variable highly correlated with an axis confirms its interpretation.'],
    qcm=[('In a normed PCA with ten variables, the mean contribution of a variable to an axis is:', ['1%', '10%', '\\(1/\\lambda_s\\)', '50%'], 1,
          'The contributions of the ten variables to an axis add up to 100%: their mean is 10%.'),
         ('Two individuals close on the first plane, with squared cosines 0.32 and 0.12 in this plane:', ['necessarily have the same profile', 'may be far apart in the space of all the variables', 'contribute strongly to both axes', 'are supplementary individuals'], 1,
          'The plane shows only a small part of their deviations from the mean individual: their proximity may be only an effect of projection.'),
         ('A supplementary individual:', ['changes the eigenvalues', 'is projected onto the axes without taking part in their computation', 'has a contribution equal to the mean', 'has a zero squared cosine'], 1,
          'Its data are centred and scaled with the means and standard deviations of the active individuals, then projected onto the axes.')])
FIN['B.4.4p3'] = [(r"""Une ACP normée porte sur trois variables mesurées sur cinq individus. La première valeur propre vaut \(\lambda_1=2\), et le vecteur propre normé correspondant vaut \(\textbf{F}_1=(0{,}6\,;\,0{,}48\,;\,0{,}64)\). Les coordonnées des cinq individus sur le premier axe valent 2, 1, 0, \(-1\) et \(-2\), et les carrés des normes de leurs vecteurs de données centrées réduites valent 5, 1,25, 2, 1,5 et 5,25.

(a) Vérifier que \(\lambda_1\) est la variance de la première composante principale, et que la somme des carrés des normes vaut \(n\) fois l'inertie totale.

(b) Calculer la contribution de chaque individu au premier axe. Quels individus font l'axe ?

(c) Calculer les cosinus carrés des individus 1, 2 et 3 sur le premier axe. Commenter.

(d) Calculer les corrélations des trois variables avec la première composante principale et leurs contributions. Vérifier que la somme des carrés des corrélations vaut \(\lambda_1\).""",
r"""(a) Les coordonnées sont centrées, et leur variance vaut \((4+1+0+1+4)/5=2=\lambda_1\). La somme des carrés des normes vaut \(5+1{,}25+2+1{,}5+5{,}25=15\), soit \(n=5\) fois l'inertie totale, égale au nombre de variables, 3.

(b) La contribution vaut \(\psi_{i,1}^2/(n\lambda_1)=\psi_{i,1}^2/10\) : 40 %, 10 %, 0 %, 10 % et 40 %. La contribution moyenne vaut \(1/5\), soit 20 % : les individus 1 et 5 font l'axe, et en fournissent à eux deux 80 % de l'inertie.

(c) On a \(\cos^2_1(1)=4/5=0{,}8\), \(\cos^2_1(2)=1/1{,}25=0{,}8\) et \(\cos^2_1(3)=0/2=0\). Les individus 1 et 2 sont aussi bien représentés l'un que l'autre, alors que le premier contribue quatre fois plus : la contribution dépend de la distance au centre le long de l'axe, le cosinus carré seulement de l'angle avec l'axe. L'individu 3, au centre sur cet axe, ne contribue pas et n'est pas représenté : son écart à l'individu moyen se trouve entièrement sur les autres axes.

(d) Les corrélations valent \(r_{j,1}=\sqrt{2}\,F_{j,1}\), soit environ 0,849, 0,679 et 0,905. Les contributions valent \(F_{j,1}^2\), soit 36 %, 23 % et 41 %. La somme des carrés des corrélations vaut \(2\times(0{,}36+0{,}2304+0{,}4096)=2=\lambda_1\).""")]
FIN_EN['B.4.4p3'] = [(r"""A normed PCA deals with three variables measured on five individuals. The first eigenvalue is \(\lambda_1=2\), and the corresponding normed eigenvector is \(\textbf{F}_1=(0.6;\,0.48;\,0.64)\). The coordinates of the five individuals on the first axis are 2, 1, 0, \(-1\) and \(-2\), and the squared norms of their vectors of centred and scaled data are 5, 1.25, 2, 1.5 and 5.25.

(a) Check that \(\lambda_1\) is the variance of the first principal component, and that the sum of the squared norms is \(n\) times the total inertia.

(b) Compute the contribution of each individual to the first axis. Which individuals make the axis?

(c) Compute the squared cosines of individuals 1, 2 and 3 on the first axis. Comment.

(d) Compute the correlations of the three variables with the first principal component and their contributions. Check that the sum of the squared correlations is \(\lambda_1\).""",
r"""(a) The coordinates are centred, and their variance is \((4+1+0+1+4)/5=2=\lambda_1\). The sum of the squared norms is \(5+1.25+2+1.5+5.25=15\), that is \(n=5\) times the total inertia, equal to the number of variables, 3.

(b) The contribution is \(\psi_{i,1}^2/(n\lambda_1)=\psi_{i,1}^2/10\): 40%, 10%, 0%, 10% and 40%. The mean contribution is \(1/5\), that is 20%: individuals 1 and 5 make the axis, and together they provide 80% of its inertia.

(c) We have \(\cos^2_1(1)=4/5=0.8\), \(\cos^2_1(2)=1/1.25=0.8\) and \(\cos^2_1(3)=0/2=0\). Individuals 1 and 2 are equally well represented, although the first contributes four times more: the contribution depends on the distance from the centre along the axis, the squared cosine only on the angle with the axis. Individual 3, at the centre on this axis, does not contribute and is not represented: its deviation from the mean individual lies entirely on the other axes.

(d) The correlations are \(r_{j,1}=\sqrt{2}\,F_{j,1}\), that is about 0.849, 0.679 and 0.905. The contributions are \(F_{j,1}^2\), that is 36%, 23% and 41%. The sum of the squared correlations is \(2\times(0.36+0.2304+0.4096)=2=\lambda_1\).""")]
TITRES['B.4.4p3'] = ['contributions et cosinus carrés à la main']
TITRES_EN['B.4.4p3'] = ['contributions and squared cosines by hand']
