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
