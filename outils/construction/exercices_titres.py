"""Titres des exercices rédigés pour le site (exercices_cours.RAPPELS puis exercices_fin.FIN, dans
l'ordre où ils apparaissent en bas de page) : « Exercice 2 : produits matriciels »."""

TITRES = {
    '1.1.1': ["naissance et usages de l'économétrie"],
    '1.1.2': ["variables d'un modèle de consommation"],
    '1.1.3': ['coupe transversale, série temporelle ou panel'],
    '1.1.4': ['à quoi servent les outils du chapitre 1'],
    '1.2.1': ['dimensions, transposée et trace', 'matrices diagonales, triangulaires et symétriques', 'somme de matrices et multiplication par un scalaire', 'produits matriciels', "matrice identité et puissances d'une matrice", 'vérifier et calculer un inverse'],
    '1.2.2': ['une matrice déjà diagonalisée', "valeurs propres et vecteurs propres d'une matrice d'ordre 2", "diagonaliser une matrice d'ordre 3"],
    '1.2.3': ['noyau et inversibilité', 'espace vectoriel engendré par deux vecteurs', "rang d'une matrice", 'produit scalaire et norme', 'projection orthogonale sur la droite des constantes', 'diagonaliser une matrice symétrique'],
    '1.3.1': ['ensemble de définition, image et antécédent', 'injectivité et surjectivité de la fonction carré', 'retrouver une fonction affine', "étude d'un trinôme du second degré", 'exponentielle et logarithme'],
    '1.3.2': ['la fonction de production de Cobb-Douglas', 'dérivées partielles premières', 'dérivées partielles secondes et matrice hessienne', 'convexité de la fonction carré et du logarithme'],
    '1.3.3': ['boule ouverte et boule fermée', "extrema de trois fonctions d'une variable", 'signe de deux formes quadratiques', "point critique d'une fonction de trois variables", 'points critiques et point selle', 'maximiser un produit sous contrainte'],
    '1.3.4': ['minimiser une distance sous une contrainte', "minimiser sous deux contraintes d'égalité", "minimiser sous une contrainte d'inégalité"],
    '1.4.1': ["deux lancers d'une pièce", 'une première variable aléatoire', 'loi discrète et densité', "indépendance d'événements au lancer de dé", 'pièces défectueuses et probabilités totales'],
    '1.4.2': ['espérance et linéarité', "variance d'une transformation affine", 'probabilités conditionnelles au lancer de dé', 'covariance nulle sans indépendance', "matrice de variance-covariance d'un vecteur aléatoire"],
    '1.4.3': ['convergence de la moyenne empirique', 'convergence en loi vers une loi uniforme'],
    '2.1.1': ['salaire et années de scolarité'],
    '2.1.2': ['pourquoi minimiser la somme des carrés des écarts'],
    '2.1.3': ['quelle hypothèse de Gauss-Markov est menacée'],
    '2.2.1': ['moyennes, variance et covariance empiriques'],
    '2.2.2': ['calcul des estimateurs des moindres carrés ordinaires'],
    '2.2.3': ['point moyen et poids des observations'],
    '2.3.1': ['valeurs ajustées et orthogonalité des résidus'],
    '2.3.2': ['analyse de la variance et coefficient de détermination'],
    '2.3.3': ['corrélation linéaire et coefficient de détermination'],
    '2.4.1': ['absence de biais de la pente'],
    '2.4.2': ['variance des estimateurs et dispersion du régresseur'],
    '2.4.3': ['un estimateur naïf de la pente'],
    '2.5.1': ['estimer la variance des perturbations'],
    '2.5.2': ['erreurs-types de la pente et de la constante'],
    '2.5.3': ['variance des résidus selon la position du point'],
    '2.6.1': ['régression sans constante'],
    '2.6.2': ['salaire exprimé dans une autre unité'],
    '2.6.3': ['interpréter la pente de modèles en logarithmes'],
    '2.6.4': ["saturation et point d'inflexion d'une courbe logistique", "linéariser et prévoir un taux d'équipement"],
    '3.1.1': ["biais d'omission d'une variable"],
    '3.1.2': ['écriture matricielle et hypothèses du modèle'],
    '3.1.3': ['le piège des indicatrices', 'rang de X, de XᵀX et matrice des corrélations'],
    '3.2.1': ['calcul matriciel des estimateurs'],
    '3.2.2': ['résidus et coefficient de détermination'],
    '3.2.3': ['matrice de projection et leviers'],
    '3.3.1': ['absence de biais en écriture matricielle'],
    '3.3.2': ['matrice de variance-covariance des estimateurs'],
    '3.3.3': ['un estimateur linéaire sans biais moins précis'],
    '3.4.1': ['variance des perturbations et degrés de liberté'],
    '3.4.2': ['erreurs-types des trois coefficients'],
    '3.4.3': ['variance et corrélation des résidus'],
    '3.5.1': ['moindres carrés généralisés dans un modèle hétéroscédastique'],
    '3.5.2': ['étapes des moindres carrés quasi-généralisés'],
    '3.5.3': ["perturbations autorégressives d'ordre 1"],
    '3.6.1': ['variance des estimateurs et quasi-multicolinéarité'],
    '3.6.2': ["imposer des rendements d'échelle constants"],
    '3.6.3': ['rétrécissement des coefficients par la régression ridge'],
    '3.7.1': ['somme des résidus et R² sans constante'],
    '3.7.2': ["effets marginaux d'un terme quadratique et d'une interaction"],
    '3.7.3': ["ajout d'un régresseur et R² ajusté"],
    '3.7.4': ["comparer deux modèles par l'AIC et le BIC"],
    '3.8.1': ['écart de salaire et interaction'],
    '3.8.2': ["effet d'une aide à l'embauche en doubles différences"],
    '3.8.3': ['probabilités prédites hors de [0,1]'],
    '3.8.4': ['du modèle à variable latente au logit'],
    '3.9.1': ["probabilités et rapport de cotes d'un logit"],
    '3.9.2': ['probabilités prédites par un probit'],
    '3.9.3': ['effets marginaux du logit et du probit'],
    '3.9.4': ['test du rapport de vraisemblance et pseudo-R²'],
    '4.1.1': ['calculs de probabilités avec la loi normale'],
    '4.1.2': ['lois des estimateurs sous normalité'],
    '4.1.3': ['lire un test de normalité des résidus'],
    '4.2.1': ['loi du khi-deux et variance estimée'],
    '4.2.2': ['test de Student sur la pente'],
    '4.2.3': ['test de Fisher de significativité globale'],
    '4.2.4': ['détecter une rupture après une crise', 'test de Chow avec une indicatrice'],
    '4.2.5': ['prévision ponctuelle et intervalle de prévision'],
    '4.3.1': ['lire une statistique de Durbin-Watson'],
    '4.3.2': ['tests de Box-Pierce et de Ljung-Box'],
    '4.3.3': ["test de Fisher d'autocorrélation d'ordre 2"],
    '4.4.1': ['test de Goldfeld-Quandt'],
    '4.4.2': ['test de Breusch-Pagan'],
    '4.4.3': ['test de White'],
    '4.4.4': ['erreur-type de White sur trois observations'],
    '4.5.1': ['lire une matrice des corrélations'],
    '4.5.2': ['test de Farrar-Glauber à deux régresseurs'],
    '4.5.3': ['indice de conditionnement'],
    '5.1.1': ["biais d'atténuation dû aux erreurs de mesure"],
    '5.1.2': ['loi conjointe et lois marginales'],
    '5.1.3': ["espérance et variance totales d'un revenu par groupe"],
    '5.1.4': ["situations d'endogénéité"],
    '5.2.1': ['estimateurs sans biais et estimateurs convergents'],
    '5.2.2': ['estimateur par variable instrumentale'],
    '5.2.3': ['offre, demande et identification'],
    '5.3.1': ["maximum de vraisemblance d'une loi de Bernoulli"],
    '5.3.2': ['test de Wald sur deux coefficients'],
    'B.1.1': ['test de Turing et développement du langage'],
    'B.1.2': ['informatique affective et intelligence artificielle forte'],
    'B.2.1': ["prédire la résiliation d'un abonnement"],
    'B.2.2': ["indice de Gini d'un nœud"],
    'B.2.3': ['distance à un hyperplan séparateur'],
    'B.2.4': ["sortie d'un neurone"],
    'B.3.1': ['ANOVA à un facteur sur trois groupes'],
    'B.3.2': ['effet principal dans une ANOVA à deux facteurs'],
    'B.3.3': ["l'ANOVA comme régression sur indicatrices"],
    'B.4.1': ['centrer et réduire avant une ACP'],
    'B.4.2': ['valeurs propres et inertie expliquée'],
    'B.4.3': ["qualité de représentation d'une variable"],
    'B.4.4': ["lire l'ACP du décathlon"],
    'B.5.1': ["tableau de contingence et écart à l'indépendance"],
    'B.5.2': ['profils-lignes et profils-colonnes'],
    'B.5.3': ["nombre d'axes et valeurs propres d'une AFC"],
    'B.5.4': ["contribution et qualité de représentation d'une modalité"],
    'B.6.1': ['tableau disjonctif complet et tableau de Burt'],
    'B.6.2': ["inertie totale d'une ACM"],
    'B.6.3': ['corrections de Benzécri'],
    'B.6.4': ['rapports de corrélation et première valeur propre'],
    'B.7.1': ["premières agrégations d'une CAH"],
    'B.7.2': ['inertie inter-classe et inertie intra-classe'],
    'B.7.3': ['où couper un dendrogramme'],
    'B.7.4': ["dérouler l'algorithme des k-means"],
    'A.5.1': ['prévoir le résultat de commandes R et Python'],
    'A.5.2': ['estimer une élasticité en R et en Python'],
    'A.5.3': ['expliquer les médailles olympiques'],
    'B.9.1': ['bandes de Bollinger, MACD et RSI'],
    'B.9.2': ['découpage chronologique, anticipation et surapprentissage'],
    'B.9.3': ['drawdown, effet de levier et buy-and-hold'],
}

from ia_exercices import TITRES as _T_IA  # noqa: E402
for _k, _v in _T_IA.items():
    TITRES.setdefault(_k, []).extend(_v)

# Intelligence artificielle, chapitres 2 à 5 (ia5/ia_exos_plus2.py)
from ia5.ia_exos_plus2 import TITRES as _T_IAP2  # noqa: E402
TITRES.update(_T_IAP2)

# Chapitre 6 (séries temporelles) : ts/ts_exos.py
from ts.ts_exos import TFR as _TS_T  # noqa: E402
TITRES.update(_TS_T)

# Intelligence artificielle, chapitre 5 (déployer un site via GitHub et Render) : ia5/ia5_misc.py
from ia5.ia5_misc import TITRES as _T_IA5  # noqa: E402
TITRES.update(_T_IA5)

# Intelligence artificielle, chapitres 1 à 3 : exercices corrigés ajoutés pour le site (ia5/ia_exos_plus.py)
from ia5.ia_exos_plus import TITRES as _T_IAP  # noqa: E402
for _k, _v in _T_IAP.items():
    TITRES.setdefault(_k, []).extend(_v)

# Data mining : pages rédigées pour le site (dm/dm_donnees.py)
from dm.dm_donnees import TITRES as _T_DM  # noqa: E402
TITRES.update(_T_DM)

# Économétrie appliquée, chapitre 3 (données de panel et évaluation des politiques) : ea/ea_donnees.py
from ea.ea_donnees import TITRES as _T_EA  # noqa: E402
TITRES.update(_T_EA)

# Économétrie, chapitre 7 (compléments) : cp/cp_donnees.py
from cp.cp_donnees import TITRES as _T_CP  # noqa: E402
TITRES.update(_T_CP)

# Ajouts rédigés pour le site dans des pages existantes (plus/plus_donnees.py)
from plus.plus_donnees import TITRES as _T_PL  # noqa: E402
for _k, _v in _T_PL.items():
    TITRES.setdefault(_k, []).extend(_v)

# Pages fusionnées (pages_site.FUSIONS) : les données de la page absorbée rejoignent la page conservée
from pages_site import fusionner as _fusionner  # noqa: E402
_fusionner(TITRES)
