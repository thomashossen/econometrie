"""Pages trop longues découpées en plusieurs pages.

Deux formes de découpage, appliquées par convert.py après les parties numérotées (dm_parties.py,
eco_parties.py), donc sur des pages dont les parties (\\subsubsection) sont déjà en place :

- ENFANTS (data mining, économétrie appliquée) : la page devient une page de section, qui garde son
  introduction ; ses parties deviennent des pages de niveau inférieur (5.1 -> 5.1.1, 5.1.2…, identifiants B.5.1p1, B.5.1p2…). Chaque
  entrée de la liste ouvre une page à la partie indiquée ; les parties suivantes, jusqu'à l'entrée
  suivante, restent des parties de cette page. Sans titre propre, la page prend le titre de sa première
  partie, qui disparaît du texte ; avec un titre propre, la partie reste en tête de la page.
- FRERES (économétrie) : la page est coupée en plusieurs pages du même niveau, insérées à sa suite
  (identifiants 3.5.3b, 3.5.3c ; les numéros affichés des pages suivantes sont recalculés).

Les données attachées à la page d'origine (points à retenir, questions, entraînements, exercices,
générateurs) vont à la dernière des pages obtenues, l'encadré « En pratique » à la première page écrite ;
les figures vont où l'indique FIGURES (sinon à la première page). Les codes Python des encadrés R suivent
leur encadré (render.bascule_python). Le résumé du découpage est écrit dans work/eclatements.json.
"""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, 'i18n'))
from dm_parties import ouverts  # noqa: E402

# page -> [(partie qui ouvre la page, titre français ou None, titre anglais ou None)]
ENFANTS = {
    # data mining 4.4 (6 décembre 2026) : la mise en pratique de l'ACP en trois pages ; la troisième commence par des parties
    # rédigées pour le site (plus/ajout_dm_acp_aides.tex, « % page B.4.4p3 avant ») et se termine par « Quelle méthode… »
    'B.4.4': [('Les données du décathlon', "Les données du décathlon et le choix du nombre d'axes",
               'The decathlon data and the choice of the number of axes'),
              ('Le cercle des corrélations', 'Le cercle des corrélations et le plan des individus',
               'The correlation circle and the plane of individuals'),
              ('Quelle méthode pour quelles données', 'Contributions, qualité de représentation et éléments supplémentaires',
               'Contributions, quality of representation and supplementary elements')],
    # data mining 2.1 et 1.4 (décembre 2026) : pages étoffées, devenues des sections de deux pages ; l'introduction de
    # la section est un ajout (plus/ajout_intro_B21k.tex, ajout_intro_B21r.tex)
    'B.2.1k': [('Le principe', 'La règle des $k$ plus proches voisins', 'The $k$ nearest neighbours rule'),
               ('Le choix de $k$ et le compromis biais-variance', 'Le choix de $k$ et les limites de la méthode',
                'Choosing $k$ and the limits of the method')],
    'B.2.1r': [('Pourquoi régulariser', 'Pénaliser la taille des coefficients : la régression \\emph{ridge}',
                'Penalising the size of the coefficients: \\emph{ridge} regression'),
               ('Le \\emph{lasso} et la sélection de variables', 'Le \\emph{lasso}, l\'\\emph{elastic net} et le choix de $\\lambda$',
                'The \\emph{lasso}, the \\emph{elastic net} and the choice of $\\lambda$')],
    # data mining 2.5 (décembre 2026) : la page devient une section ; son contenu forme la sous-page 2.5.1, et la
    # sous-page 2.5.2 sur l'apprentissage des réseaux est une page nouvelle (NOUVELLES)
    'B.2.4': [("L'architecture d'un réseau de neurones", "Architecture et fonctionnement d'un réseau de neurones",
               'Architecture and functioning of a neural network')],
    # data mining 6.4 (décembre 2026) : la lecture d'une ACM, puis l'exemple, chacun sur sa page
    'B.6.4': [("Lire les graphiques d'une ACM", 'Lire une ACM : graphiques, valeurs propres et rapports de corrélation',
               'Reading an MCA: graphs, eigenvalues and correlation ratios'),
              ('Un exemple : une enquête', None, None)],
    # intelligence artificielle, chapitre 1 (décembre 2026) : la page « De l'intelligence artificielle à l'IA générative »
    # devient une section de deux pages
    'B.1.3': [("L'intelligence artificielle, un champ de recherche", 'Intelligence artificielle et apprentissage automatique',
               'Artificial intelligence and machine learning'),
              ('Le traitement automatique du langage', "Du traitement du langage à l'IA générative",
               'From language processing to generative AI')],
    'B.3.1': [("Cadre axiomatique de l'ANOVA et test de Levene d'homogénéité des variances", None, None),
              ("Test d'égalité des moyennes et tableau ANOVA", None, None),
              ("Exemple d'utilisation d'une ANOVA à un facteur", None, None)],
    'B.3.2': [("Cadre axiomatique de l'ANOVA à deux facteurs", None, None),
              ("Test d'égalité des moyennes et tableau ANOVA", None, None),
              ("Application de l'ANOVA à la psychologie cognitive", None, None)],
    'B.4.2': [('Le premier axe principal', None, None), ('Le deuxième axe principal', None, None),
              ("Les axes suivants et l'inertie expliquée", None, None)],
    'B.4.3': [('Le premier axe du nuage des variables', None, None), ('Les axes suivants', None, None),
              ('Les relations entre les deux nuages', None, None)],
    'B.5.1': [('Le tableau de contingence et ses marges', None, None), ("Le test d'indépendance du $\\chi^2$", None, None),
              ('Mise en œuvre et portée du test', 'Portée du test et intensité de la liaison', 'Scope of the test and strength of the association')],
    'B.5.2': [('Profils-lignes et profils-colonnes', None, None), ('La distance du $\\chi^2$', None, None),
              ("Le principe d'équivalence distributionnelle", None, None), ('Inertie du nuage des profils et lien avec le khi-deux', None, None)],
    'B.5.3': [('Réduction des dimensions du nuage des profils-lignes', None, None),
              ('Dualité entre le nuage des lignes et le nuage des colonnes', None, None),
              ("La valeur propre triviale et les bornes de l'inertie", None, None)],
    'B.5.4': [("Contributions, qualités de représentation et nombre d'axes", None, None),
              ("Les pièges de l'interprétation et les modalités supplémentaires", None, None),
              ('Un exemple : position professionnelle et diplôme', "Un exemple et l'apport de l'AFC", 'An example and what CA brings')],
    'B.6.1': [('Le tableau disjonctif complet', None, None), ('Le tableau de Burt', "Le tableau de Burt et le cas de deux variables", 'The Burt table and the case of two variables')],
    # Data mining, chapitres 1 et 2 : pages longues découpées (décembre 2026)
    'B.2.0': [('Les valeurs manquantes', None, None), ('Les valeurs aberrantes', None, None), ("L'encodage des variables qualitatives", None, None)],
    'B.2.1': [('Prédicteur, fonction de perte et risque', 'Prédicteur, risque et choix des variables', 'Predictor, risk and choice of variables'),
              ("Données d'entraînement et données de test", 'Données de test et mesure de la performance', 'Test data and performance measurement')],
    'B.2.1a': [('Le compromis biais-variance', 'Biais, variance et validation croisée', 'Bias, variance and cross-validation'),
               ("La courbe ROC et l'AUC", 'La courbe ROC et sa mise en pratique', 'The ROC curve in practice')],
    'B.2.1b': [("Le principe du boosting et l'algorithme AdaBoost", None, None),
               ('Le gradient boosting', 'Le gradient boosting et sa mise en pratique', 'Gradient boosting in practice')],
    'B.2.1l': [('La règle de Bayes', "La règle de Bayes et l'analyse discriminante linéaire", "Bayes' rule and linear discriminant analysis"),
               ('Le classifieur bayésien naïf', None, None)],
    'B.2.2': [('Le principe des arbres de décision', "Le principe et la construction d'un arbre", 'The principle and construction of a tree'),
              ('Les forêts aléatoires', 'Les forêts aléatoires et leur mise en pratique', 'Random forests in practice')],
    'B.2.3': [('Un hyperplan séparateur', 'Hyperplan séparateur et marge', 'Separating hyperplane and margin'),
              ("L'astuce du noyau", "L'astuce du noyau et une application", 'The kernel trick and an application')],
    'B.2.4i': [('Pourquoi et comment interpréter un modèle', "Pourquoi interpréter et l'importance des variables", 'Why interpret, and variable importance'),
               ('Dépendance partielle et courbes individuelles', None, None), ('Expliquer une prédiction : les valeurs de Shapley', None, None)],
    'A.5.1': [('Les différents types de variables', None, None), ('Introduction à la gestion des bases de données', None, None),
              ('Statistiques élémentaires avec R et Python', None, None)],
    'A.5.2': [('Estimation du lien entre revenu et consommation', 'Deux premières régressions', 'Two first regressions'),
              ('Modèle multiple et tests statistiques usuels', None, None),
              ('Quelques mots sur les séries temporelles', None, None),
              ('Stationnarité et application aux cours du Bitcoin', None, None)],
    'A.5.3': [('Quid des déterminants de la réussite des nations aux Jeux olympiques?', None, None),
              ("Conception d'un modèle économétrique", None, None), ('Discussion et amendement du modèle', None, None)],
    'B.9.1': [("Les indicateurs d'aide au \\emph{money management}", None, None),
              ('Les indicateurs de tendance', None, None), ("Les indicateurs d'intensité du marché", None, None)],
    'B.9.2': [('Le choix des \\emph{features}', None, None), ('La prise en compte des différents frais', None, None),
              ('Encoder et \\emph{backtester} la stratégie', None, None)],
    # Économétrie appliquée, chapitres 3 et 4 : pages développées et découpées (décembre 2026)
    'EA.3.1': [('Individus, dates et format long', 'La structure des données de panel', 'The structure of panel data'),
               ('Le modèle à effet individuel', "Le biais d'hétérogénéité inobservée", 'Unobserved heterogeneity bias'),
               ('Les données et les régressions en coupe', 'Un exemple : taxe sur la bière et mortalité routière',
                'An example: beer tax and road fatalities')],
    'EA.3.2': [('La transformation intra-individuelle', "L'estimateur à effets fixes", 'The fixed effects estimator'),
               ('Une perturbation composée', 'Le modèle à effets aléatoires', 'The random effects model'),
               ('Les erreurs-types groupées', 'Inférence et choix du modèle', 'Inference and model choice')],
    'EA.3.3': [("Le problème fondamental de l'inférence causale", 'Résultats potentiels et effet du traitement',
                'Potential outcomes and treatment effect'),
               ('Deux comparaisons imparfaites', "L'estimateur des doubles différences", 'The difference-in-differences estimator'),
               ('Le dispositif simulé', 'Une évaluation sur données simulées', 'An evaluation on simulated data')],
    'EA.3.4': [('Plusieurs groupes et plusieurs dates', 'Le modèle à double effet fixe', 'The two-way fixed effects model'),
               ('Un coefficient par date relative', "L'étude d'événement", 'The event study'),
               ('Adoptions échelonnées', 'Les limites du modèle à double effet fixe', 'The limits of the two-way fixed effects model')],
    'EA.4.1': [("Les sources d'endogénéité", 'Endogénéité et instruments', 'Endogeneity and instruments'),
               ('Première et seconde étape', 'Les doubles moindres carrés', 'Two-stage least squares'),
               ("Quatre types d'individus", "L'effet local du traitement", 'The local treatment effect')],
    'EA.4.2': [('Le principe de la méthode', "Identification au voisinage d'un seuil", 'Identification near a threshold'),
               ('La régression linéaire locale', 'Estimation et validation', 'Estimation and validation')],
    'EA.4.3': [('Sélection sur les observables', 'Indépendance conditionnelle et score de propension',
                'Conditional independence and propensity score'),
               ('Estimer le score et apparier', 'Mise en œuvre et limites', 'Implementation and limits')],
    'EA.4.4': [("Le problème d'une unité traitée unique", 'Une unité témoin construite sur mesure', 'A tailor-made control unit'),
               ("Les placebos dans l'espace", 'Estimation et inférence par placebo', 'Estimation and placebo inference')],
    # Économétrie appliquée, chapitre 5 : les données publiques (9 décembre 2026)
    'EA.5.1': [("Ce qu'est une requête HTTP", 'Requêtes, formats et bonnes pratiques', 'Requests, formats and good practice'),
               ('Les catalogues de données', "Les grandes familles d'API", 'The main families of APIs'),
               ('Quand faut-il moissonner une page ?', "Extraire des données d'une page web", 'Extracting data from a web page')],
    'EA.5.2': [('Ce que contient DVF', 'DVF : les ventes immobilières', 'DVF: property sales'),
               ('La base des DPE', 'DPE et BDNB : la performance énergétique des logements',
                'DPE and BDNB: the energy performance of housing'),
               ("L'encadrement des loyers à Paris", 'Loyers et indices de prix', 'Rents and price indices'),
               ('Géocoder des adresses', 'Adresses, risques naturels et permis de construire',
                'Addresses, natural hazards and building permits')],
    'EA.5.3': [('Ce que fournit Yahoo Finance', 'Yahoo Finance : des cours gratuits à manier avec précaution',
                'Yahoo Finance: free prices to be handled with care'),
               ("Les points d'accès publics de Binance", "Binance : l'API publique des cryptoactifs", "Binance: the public crypto-asset API"),
               ('La Banque centrale européenne', 'Taux, change et marchés : les sources officielles',
                'Rates, exchange and markets: the official sources'),
               ('Les comptes des sociétés américaines', 'Comptes et annonces légales des entreprises',
                'Company accounts and legal notices')],
    'EA.5.4': [('La Banque de données macroéconomiques', "L'INSEE : séries, bases et répertoires", 'INSEE: series, databases and registers'),
               ('Eurostat', 'Les institutions internationales', 'International institutions'),
               ('La Ville de Paris', 'Données locales et thématiques', 'Local and thematic data'),
               ('Les accidents de la route', 'Accidents, bases mondiales et attention',
                'Accidents, global databases and attention')],
    'B.9.3': [('\\emph{Value at risk}', 'Mesurer le risque : VaR, expected shortfall et drawdown', 'Measuring risk: VaR, expected shortfall and drawdown'),
              ("Les critères d'évaluation d'un bon \\emph{backtest}", None, None), ("Exemple d'analyse d'un \\emph{backtest}", None, None)],
}

# page -> dict(titre=(fr, en) pour renommer la première page, coupes=[(partie, titre fr ou None, titre en ou None)])
FRERES = {
    '3.5.3': dict(coupes=[("Des erreurs autorégressives d'ordre 1", 'Autocorrélation des erreurs et moindres carrés généralisés',
                           'Error autocorrelation and generalised least squares')]),
    '3.6.2': dict(coupes=[("Estimer la variance de l'aléa", "La variance de l'aléa sous contrainte", 'The error variance under restrictions')]),
    '3.7.2': dict(coupes=[('Lien avec la dérivation', 'Effets marginaux et dérivation', 'Marginal effects and differentiation')]),
    '5.2.2': dict(coupes=[("L'estimateur des variables instrumentales", None, None), ('Les doubles moindres carrés', None, None)]),
    '5.3.1': dict(titre=('Le maximum de vraisemblance', 'Maximum likelihood'),
                  coupes=[('Distribution des estimateurs des moindres carrés', 'Distribution asymptotique des estimateurs des moindres carrés',
                           'Asymptotic distribution of the least squares estimators')]),
    '5.3.2': dict(titre=('Le test de Student généralisé', 'The generalised Student test'),
                  coupes=[('Test de Fisher généralisé', 'Le test de Fisher généralisé', 'The generalised Fisher test'),
                          ('Tests non linéaires asymptotiques', 'Le test de Wald', 'The Wald test')]),
    # pages longues découpées à la demande de l'auteur (décembre 2026)
    '2.1.3': dict(coupes=[("L'absence de corrélation entre les erreurs", None, None), ("L'homoscédasticité", None, None)]),
    '4.1.3': dict(titre=("Le principe d'un test statistique", 'The principle of a statistical test'),
                  coupes=[('Tests de Shapiro-Wilk et de Kolmogorov-Smirnov', 'Tester la normalité des perturbations',
                           'Testing the normality of the disturbances')]),
    '4.2.3': dict(coupes=[('La significativité globale', 'Significativité globale et test RESET', 'Overall significance and the RESET test')]),
    'B.1.2': dict(coupes=[('De la difficulté de mimer la conscience phénoménale', 'Mimer la conscience phénoménale',
                           'Mimicking phenomenal consciousness'),
                          ('Comment doter une machine', 'Émotions et empathie artificielles', 'Artificial emotions and empathy')]),
    'IA2.1.2': dict(titre=('Rédaction, raisonnement et recherche d’information', 'Writing, reasoning and information retrieval'),
                    coupes=[("Le traitement de l'image", "Le traitement de l'image et les tokens", 'Image processing and tokens')]),
    'B.1.1': dict(coupes=[('Des maximes de la conversation', 'La conversation, un défi pour la machine', 'Conversation, a challenge for machines')]),
    'IA2.2.3': dict(coupes=[('Une grille de décision', 'Une grille de décision pour choisir un modèle', 'A decision grid for choosing a model')]),
    'IA2.3.1': dict(titre=('La température et le top-p', 'Temperature and top-p'),
                    coupes=[('Le calcul des probabilités', 'Le calcul des probabilités : softmax et logits',
                             'Computing the probabilities: softmax and logits'),
                            ('Les autres paramètres', 'Les autres paramètres de génération', 'Other generation parameters')]),
}

# page -> [(début du paragraphe, titre français, titre anglais)] : parties insérées avant l'éclatement d'une page ENFANTS,
# pour qu'une page obtenue puisse commencer au milieu d'une partie du LaTeX (la partie insérée donne son titre à la page)
PRE_COUPES = {
    'A.5.2': [('Comme nous l’avons mentionné, les modèles AR', 'Stationnarité et application aux cours du Bitcoin',
               'Stationarity and application to Bitcoin prices')],
}

# (page d'origine, figure) -> (page d'arrivée, règle de placement dans render.FIG_PLACE ou None)
FIGURES = {
    ('5.2.2', 'vi-biais'): ('5.2.2b', ('apres-texte', 'est un estimateur convergent de')),
    ('B.3.1', 'anova'): ('B.3.1p2', ('div.tableau', 1)),
    ('B.5.1', 'afc-ecart'): ('B.5.1p3', ('apres-texte', 'Il est enfin très commode de réécrire')),
    ('B.6.1', 'acm-disjonctif'): ('B.6.1p2', ('apres-texte', 'Sur l’exemple précédent, on obtient ainsi')),
    ('B.9.1', 'bollinger'): ('B.9.1p1', ('apres-texte', 'Un autre enseignement des bandes de Bollinger')),
    ('B.9.3', 'drawdown'): ('B.9.3p1', ('apres-texte', 'ont été conçus')),
    ('B.2.1a', 'biais-variance'): ('B.2.1ap1', ('apres-texte', 'elles en réduisent la variance')),
    ('B.2.1a', 'roc'): ('B.2.1ap2', ('apres-texte', 'la courbe précision-rappel')),
    ('B.2.2', 'arbre-decoupage'): ('B.2.2p1', ('apres-texte', 'nombre maximal d')),
    ('B.2.3', 'svm-marge'): ('B.2.3p1', ('apres-texte', 'soient ou non linéairement séparables')),
    ('B.2.4i', 'dependance-partielle'): ('B.2.4ip2', ('apres-texte', 'La figure suivante le montre sur un modèle simulé')),
    ('EA.3.1', 'panel-heterogeneite'): ('EA.3.1p2', ('apres-texte', 'de sorte que le nuage d’ensemble est croissant')),
    ('EA.3.2', 'panel-quasi-centrage'): ('EA.3.2p2', ('apres-texte', 'passe continûment des moindres carrés empilés aux effets fixes')),
    ('EA.3.3', 'tendances-paralleles'): ('EA.3.3p2', ('apres-texte', 'L’hypothèse des tendances parallèles autorise les deux groupes')),
    ('EA.3.4', 'etude-evenement'): ('EA.3.4p2', ('apres-texte', 'La figure suivante présente ces situations sur des données simulées')),
    ('EA.4.1', 'complieurs'): ('EA.4.1p3', ('apres-texte', 'quels que soient les effets sur les autres types')),
    ('EA.4.2', 'rdd-fenetre'): ('EA.4.2p2', ('apres-texte', 'On présente donc les estimations pour plusieurs fenêtres')),
    ('EA.4.3', 'score-propension'): ('EA.4.3p2', ('apres-texte', 'les distributions des deux groupes se superposent')),
    ('EA.4.4', 'controle-synthetique'): ('EA.4.4p2', ('apres-texte', 'l’ampleur des écarts que l’on observe sans aucune politique')),
    ('2.1.3', 'hetero-3d'): ('2.1.3c', ('apres-texte', 'est homogène sur tout le spectre')),
    ('IA2.3.1', 'softmax-temperature'): ('IA2.3.1b', ('apres-texte', 'élimine définitivement la queue résiduelle')),
}
# (page d'origine, entraînement) -> page d'arrivée (par défaut : la dernière page)
FLASH = {('B.5.1', 'chi2-independance'): 'B.5.1p2', ('3.7.2', 'effet-marginal-quadratique'): '3.7.2b',
         ('B.2.0', 'imputation-tukey'): 'B.2.0p2', ('B.2.1a', 'matrice-confusion'): 'B.2.1ap2', ('B.2.1b', 'adaboost-poids'): 'B.2.1bp1',
         ('B.2.1l', 'bayes-naif'): 'B.2.1lp2', ('B.2.2', 'gini-decoupage'): 'B.2.2p1',
         ('EA.3.3', 'doubles-differences'): 'EA.3.3p2', ('EA.3.2', 'hausman-simple'): 'EA.3.2p3',
         ('EA.4.1', 'wald-late'): 'EA.4.1p3', ('EA.4.4', 'synthetique-poids'): 'EA.4.4p1',
         ('IA2.3.1', 'softmax-temp'): 'IA2.3.1b', ('4.2.3', 'fisher-scr'): '4.2.3',
         ('EA.5.2', 'glissement-annuel'): 'EA.5.2p3', ('EA.5.3', 'spread-carnet'): 'EA.5.3p2'}

TITRE = re.compile(r'\\subsubsection\{((?:[^{}]|\{[^{}]*\})*)\}[ \t]*\n?')


def normal(t):
    return re.sub(r'\s+', ' ', t.replace('\\og', '').replace('\\fg', '').replace('{}', '')).strip()


def parties(corps):
    """Introduction et parties de premier niveau (hors encadrés, énoncés et démonstrations)."""
    coupes = [m for m in TITRE.finditer(corps) if not ouverts(corps[:m.start()])]
    if not coupes:
        return corps, []
    intro = corps[:coupes[0].start()]
    out = []
    for k, m in enumerate(coupes):
        fin = coupes[k + 1].start() if k + 1 < len(coupes) else len(corps)
        out.append((m.group(1), corps[m.end():fin]))
    return intro, out


def assembler(liste, entrees, num):
    """Regroupe les parties selon les entrées : [(titre de page, titre anglais, corps)]."""
    groupes, cur = [], None
    restantes = list(entrees)
    for titre, corps in liste:
        e = next((x for x in restantes if normal(titre).startswith(normal(x[0]))), None)
        if e is not None:
            restantes.remove(e)
            if e[1]:
                cur = [e[1], e[2], '\\subsubsection{%s}\n\n%s' % (titre, corps)]
            else:
                cur = [titre, None, corps]
            groupes.append(cur)
        else:
            assert cur is not None, 'ÉCLATEMENT : partie avant la première page %s %s' % (num, titre)
            cur[2] += '\\subsubsection{%s}\n\n%s' % (titre, corps)
    assert not restantes, 'ÉCLATEMENT : entrées non trouvées %s %s' % (num, [x[0][:40] for x in restantes])
    return groupes


def nouvelle(p, num, titre, corps, **kw):
    q = {k: v for k, v in p.items() if k not in ('body', 'corps', 'has_intro', 'has_subs', 'title', 'short', 'num')}
    q.update(num=num, title=titre, short=None, body=corps, origine=p['num'], **kw)
    return q


def eclater(pages):
    resume = {}
    out = []
    for p in pages:
        num = p.get('num')
        if num in ENFANTS and p.get('body'):
            if num in PRE_COUPES:
                import eco_parties as ECP
                ECP.TITRES[num] = PRE_COUPES[num]
                p['body'] = ECP.restructurer(num, p['body'])
            intro, liste = parties(p['body'])
            groupes = assembler(liste, ENFANTS[num], num)
            a_intro = len(re.sub(r'\\(vspace|label)\{[^}]*\}|\s', '', intro)) > 0
            p.update(body=intro, has_intro=a_intro, has_subs=True, py_de=num)
            out.append(p)
            ids = []
            for k, (titre, _en, corps) in enumerate(groupes, 1):
                q = nouvelle(p, '%sp%d' % (num, k), titre, corps, niv='sub', kind='sub', sec=num,
                             aff='%s.%d' % (p['aff'], k), py_de=num)
                out.append(q)
                ids.append(q['num'])
            resume[num] = dict(pages=ids, premier=num if a_intro else ids[0], dernier=ids[-1],
                               titres=[(g[0], g[1]) for g in groupes])
        elif num in FRERES and p.get('body'):
            d = FRERES[num]
            intro, liste = parties(p['body'])
            if d.get('titre'):
                p['title'] = d['titre'][0]
            morceaux, cur = [[None, None, intro]], None
            cur = morceaux[0]
            restantes = list(d['coupes'])
            for titre, corps in liste:
                e = next((x for x in restantes if normal(titre).startswith(normal(x[0]))), None)
                if e is not None:
                    restantes.remove(e)
                    if e[1]:
                        cur = [e[1], e[2], '\\subsubsection{%s}\n\n%s' % (titre, corps)]
                    else:
                        cur = [titre, None, corps]
                    morceaux.append(cur)
                else:
                    cur[2] += '\\subsubsection{%s}\n\n%s' % (titre, corps)
            assert not restantes, 'ÉCLATEMENT : coupes non trouvées %s %s' % (num, [x[0][:40] for x in restantes])
            # la première page : si elle commence directement par une partie unique, celle-ci donne le titre
            p.update(body=morceaux[0][2], py_de=num)
            out.append(p)
            ids = [num]
            for k, (titre, _en, corps) in enumerate(morceaux[1:], 1):
                q = nouvelle(p, num + 'bcdef'[k - 1], titre, corps, py_de=num)
                out.append(q)
                ids.append(q['num'])
            resume[num] = dict(pages=ids, premier=num, dernier=ids[-1],
                               titres=([d['titre']] if d.get('titre') else []) + [(m[0], m[1]) for m in morceaux[1:]])
        else:
            out.append(p)
    # une page « frère » qui ne garde qu'une partie : son titre disparaît (la page porte le titre)
    for q in out:
        if q.get('origine') in FRERES or q.get('num') in FRERES:
            intro, liste = parties(q['body'])
            if len(liste) == 1:
                q['body'] = intro + liste[0][1]
    ajouter_parties(out)
    out = scinder_apres_parties(out, resume)
    out = regrouper(out, resume)
    out = inserer_nouvelles(out)
    ajouter_fins(out)
    titres_en_tete(out)
    # exercices de l'ancienne annexe placés en fin de page : à la dernière page obtenue
    for q in out:
        if q.get('hote') in resume:
            q['hote'] = resume[q['hote']]['dernier']
    # économétrie : numéros des sous-sections recalculés dans l'ordre
    compte = {}
    for q in out:
        if q['course'] == 'econometrie' and q.get('niv') == 'sub' and q.get('sec') and q.get('aff'):
            compte[q['sec']] = compte.get(q['sec'], 0) + 1
            q['aff'] = '%s.%d' % (q['sec'], compte[q['sec']])
    # intelligence artificielle : pages d'une même section (ou du chapitre 1) renumérotées dans l'ordre
    compte, aff_de = {}, {}
    for q in out:
        if q['course'] == 'intelligence-artificielle' and q.get('niv') in ('section', 'sub') and '.' in (q.get('aff') or ''):
            cle = ('section', q.get('achap')) if q['niv'] == 'section' else ('sub', q.get('sec'))
            compte[cle] = compte.get(cle, 0) + 1
            base = aff_de.get(q.get('sec')) if q['niv'] == 'sub' else None
            q['aff'] = '%s.%d' % (base or q['aff'].rsplit('.', 1)[0], compte[cle])
            aff_de[q['num']] = q['aff']
    # data mining : sections et sous-sections renumérotées dans l'ordre (sections créées par REGROUPEMENTS)
    compte, aff_de = {}, {}
    for q in out:
        if q['course'] != 'data-mining' or not q.get('achap') or not q.get('aff'):
            continue
        if q.get('niv') == 'section':
            compte[q['achap']] = compte.get(q['achap'], 0) + 1
            q['aff'] = '%s.%d' % (q['achap'], compte[q['achap']])
            aff_de[q['num']] = q['aff']
        elif q.get('niv') == 'sub' and q.get('sec') in aff_de:
            cle = ('sub', q['sec'])
            compte[cle] = compte.get(cle, 0) + 1
            q['aff'] = '%s.%d' % (aff_de[q['sec']], compte[cle])
    return out, resume


def remapper(C, CP, EXC, ET, EPR, FIG_PLACE, work):
    """Données des pages découpées : rattachées aux pages obtenues (appelé par render.py)."""
    f = os.path.join(work, 'eclatements.json')
    if not os.path.exists(f):
        return
    info = json.load(open(f, encoding='utf-8'))
    rep = repartition(info, CP, EXC, ET, work)
    for old, d in info.items():
        dernier, premier = d['dernier'], d['premier']
        # points à retenir, questions et exercices : répartis entre les pages obtenues (voir repartition)
        if old in rep:
            appliquer_repartition(old, rep[old], CP, EXC, ET, dernier)
        for dico in (EXC.RAPPELS,):
            if old in dico and dernier != old:
                dico[dernier] = dico.pop(old)
        if old in C.FLASH:
            for fl in C.FLASH.pop(old):
                C.FLASH.setdefault(FLASH.get((old, fl), dernier), []).append(fl)
        for g in C.GENERATEURS.values():
            if g.get('page') == old:
                g['page'] = dernier
        if old in EPR.EP and premier != old:
            EPR.EP[premier] = EPR.EP.pop(old)
        for fig in C.FIGURES.pop(old, []):
            dest, regle = FIGURES.get((old, fig), (premier, FIG_PLACE.get((old, fig))))
            C.FIGURES.setdefault(dest, []).append(fig)
            FIG_PLACE.pop((old, fig), None)
            if regle:
                FIG_PLACE[(dest, fig)] = regle


def traductions():
    """Titres des pages créées : fichier i18n/en/eclatements.txt (titres anglais donnés ici, sinon
    traduction de la partie correspondante)."""
    sys.path.insert(0, os.path.join(ICI, 'i18n'))
    import decoupe as D
    import extraire as X
    T = X.toutes_traductions()

    def en_partie(fr):
        for v in ('\\subsubsection{%s}' % fr, '\\subsubsection{%s}\n' % fr, '\\subsubsection{%s}\n\n' % fr):
            t = T.get(D.cle(v))
            if t:
                return re.sub(r'^\\subsubsection\{(.*)\}\s*$', r'\1', t.strip(), flags=re.S)
        return None
    lignes = ['### Titres des pages créées par eclatements.py']
    manquants = []
    info = json.load(open(os.path.join(ICI, 'work', 'eclatements.json'), encoding='utf-8'))
    paires = [tuple(t) for d in info.values() for t in d['titres']] + [(v[1], v[2]) for v in NOUVELLES.values()] + list(RETITRES.values())
    for fr, en in paires:
        en = en or en_partie(fr) or MANUELS.get(fr)
        if not en:
            manquants.append(fr)
            continue
        lignes.append('@@ T%s\n%s' % (D.cle(fr), en))
    for num, liste in list(PARTIES.items()) + list(PRE_COUPES.items()) + [(k, [(None,) + v]) for k, v in TETES.items()]:
        for _debut, fr, en in liste:
            for v in ('\\subsubsection{%s}' % fr, '\\subsubsection{%s}\n' % fr, '\\subsubsection{%s}\n\n' % fr):
                lignes.append('@@ %s\n\\subsubsection{%s}' % (D.cle(v), en))
    return '\n'.join(lignes) + '\n', manquants


# titres anglais des pages dont la partie d'origine n'a pas de traduction directe (titre du LaTeX)
MANUELS = {
    'Stationnarité et application aux cours du Bitcoin': 'Stationarity and application to Bitcoin prices',
    "Cadre axiomatique de l'ANOVA à deux facteurs": 'Axiomatic framework of two-way ANOVA',
    "Application de l'ANOVA à la psychologie cognitive": 'Applying ANOVA to cognitive psychology',
    'Quelques mots sur les séries temporelles': 'A few words on time series',
    'Discussion et amendement du modèle': 'Discussion and amendment of the model',
    "Les indicateurs d'aide au \\emph{money management}: l'exemple des bandes de Bollinger": 'Money management indicators: the example of Bollinger bands',
    'La prise en compte des différents frais': 'Taking the various fees into account',
    'Encoder et \\emph{backtester} la stratégie': 'Coding and \\emph{backtesting} the strategy',
    "Exemple d'analyse d'un \\emph{backtest}": 'Example of a \\emph{backtest} analysis',
}


# parties numérotées des pages obtenues : page -> [(début du paragraphe, titre français, titre anglais)]
PARTIES = {
    '5.3.1': [('defi[Estimateur du maximum de vraisemblance]', 'Définition et exemples', 'Definition and examples'),
              ("Dans l'exercice", 'Une application au modèle logit', 'An application to the logit model'),
              ('prop[Maximum de vraisemblance versus MCO]', 'Maximum de vraisemblance et moindres carrés', 'Maximum likelihood and least squares')],
    '5.3.1b': [('theo[de la limite centrée de Lindeberg-Lévy]', 'Le théorème central limite multidimensionnel', 'The multidimensional central limit theorem'),
               ("Bien souvent, lorsqu'on teste les hypothèses de Gauss-Markov", 'Normalité asymptotique des estimateurs des MCO', 'Asymptotic normality of the OLS estimators')],
    '5.3.2': [('Or on sait que', 'La loi asymptotique de la statistique de Student', 'The asymptotic distribution of the Student statistic'),
              ('On peut donc généraliser le test de significativité de Student', "Tester une combinaison linéaire", 'Testing a linear combination'),
              ('On peut dès lors généraliser les tests de significativité', 'La règle de décision', 'The decision rule')],
    '5.3.2b': [('theo[de Cochran]', 'Le théorème de Cochran', "Cochran's theorem"),
               ("Le test de l'hypothèse nulle", 'La statistique de Fisher asymptotique', 'The asymptotic Fisher statistic'),
               ('On peut retrouver la même simplification', 'Modèle contraint et sommes des carrés', 'Restricted model and sums of squares'),
               ("Qu'en est-il du test de significativité globale", 'La significativité globale', 'Overall significance')],
    '5.3.2c': [('prop[Méthode delta]', 'La méthode delta', 'The delta method'),
               ("On peut alors proposer un test de l'hypothèse nulle", 'La statistique de Wald', 'The Wald statistic'),
               ('On constate naturellement que le test de Fisher', 'Fisher, Wald et le test de Hausman', 'Fisher, Wald and the Hausman test')],
    'B.3.2p2': [('Décomposons alors la somme des carrés totale', 'La décomposition de la variance', 'Decomposing the variance'),
                ("L'équation d'analyse de la variance peut alors se décomposer", 'Les tests de Fisher et le tableau ANOVA', 'The Fisher tests and the ANOVA table'),
                ('Remarque. A priori', 'Le nombre de contraintes', 'The number of restrictions')],
    'B.4.2p1': [('Or, on a $L_i^T', 'Inertie expliquée et inertie résiduelle', 'Explained inertia and residual inertia'),
                ('On doit donc résoudre le programme', "Le programme d'optimisation", 'The optimisation problem'),
                ('lemme[Dérivée matricielle]', 'Résolution par les vecteurs propres', 'Solution through eigenvectors')],
    'B.4.2p3': [('Or, dans notre cas, $F$', 'Les composantes principales', 'The principal components'),
                ("prop[Explication de l'inertie en ACP]", "L'inertie expliquée par chaque axe", 'The inertia explained by each axis')],
    'B.5.1p2': [('On dispose donc de deux tableaux', 'Tableau observé et tableau théorique', 'Observed table and expected table'),
                ('lemme[Théorème central limite multinomial]', 'Deux lemmes', 'Two lemmas'),
                ('prop[Loi asymptotique de la statistique du', 'La loi asymptotique de la statistique', 'The asymptotic distribution of the statistic')],
    'B.5.2p2': [('On définit de même la distance du', 'Définition de la distance du khi-deux', 'Definition of the chi-squared distance'),
                ('lemme[La distance du', 'Une distance euclidienne', 'A Euclidean distance')],
    'B.5.2p4': [('Nous disposons désormais de deux nuages', 'Le barycentre du nuage', 'The centre of gravity of the cloud'),
                ('Rappelons alors la définition générale', "L'inertie du nuage des profils", 'The inertia of the cloud of profiles'),
                ('Ce résultat appelle plusieurs commentaires', 'Trois conséquences', 'Three consequences')],
    'B.5.3p1': [('Précisons la convention de notation', "Le programme d'optimisation", 'The optimisation problem'),
                ("Ce programme a l'air redoutable", 'Le changement de variable', 'The change of variable'),
                ('prop[Axes factoriels et composantes principales]', 'Axes factoriels et composantes principales', 'Factorial axes and principal components')],
    'B.5.3p2': [('Or nous avons déjà démontré', 'Les mêmes valeurs propres', 'The same eigenvalues'),
                ('prop[Relations de transition', 'Les relations de transition', 'The transition formulas'),
                ('La conséquence pratique est considérable', 'La représentation simultanée', 'The simultaneous representation')],
    'B.5.3p3': [('prop[Valeur propre triviale', 'Valeur propre triviale et bornes', 'Trivial eigenvalue and bounds'),
                ('Tirons-en les conséquences', 'Trois conséquences', 'Three consequences')],
    'A.5.1p1': [("Pour la gestion de l'arithmétique", 'Opérations arithmétiques', 'Arithmetic operations'),
                ('On peut aller plus loin dans la gestion des variables booléennes', 'Les booléens', 'Booleans'),
                ('Étudions maintenant les opérations de base sur les chaînes', 'Les chaînes de caractères', 'Character strings'),
                ('Bien évidemment, en pratique en économétrie', 'Les vecteurs', 'Vectors')],
    'A.5.1p3': [('En économétrie, on est principalement confronté', 'Les paramètres de position', 'Measures of location'),
                ("Les paramètres de position d'une série statistique sont généralement complétés", 'Les paramètres de dispersion', 'Measures of dispersion'),
                ('Quand on étudie une série statistique', 'Une série statistique en pratique', 'A statistical series in practice')],
    '4.1.3': [('Il faut maintenant répondre à la question pratique', 'Pourquoi tester la normalité', 'Why test normality'),
              ('defi[Test statistique]', "La définition d'un test", 'The definition of a test'),
              ('En pratique, pour mener à bien le test', "Région de rejet et risques d'erreur", 'Rejection region and error risks')],
    '5.2.2c': [('En pratique, la méthode des variables instrumentales est difficile', 'Les deux étapes', 'The two stages'),
               ('La méthode des doubles moindres carrés peut dès lors se lire', 'Une généralisation des variables instrumentales',
                'A generalisation of instrumental variables'),
               ('prop[Estimateur des doubles moindres carrés]', "La convergence de l'estimateur", 'The consistency of the estimator')],
    'B.1.1b': [('Les déterminants du langage demeurent toutefois', "Le rôle d'autrui et des émotions", 'The role of others and of emotions'),
               ('Ainsi, avec une machine qui aurait passé le test de Turing', 'Les chatbots face aux maximes de la conversation',
                'Chatbots and the maxims of conversation')],
    'IA2.2.3b': [('Pour rendre ces principes directement opérationnels', 'Construire et utiliser la grille', 'Building and using the grid'),
                 ('Au-delà du choix ponctuel effectué par un humain', 'Du choix ponctuel au routage automatique',
                  'From one-off choice to automatic routing')],
    'B.6.4p2': [('code Considérons une enquête fictive', 'Les données', 'The data'),
                ('On obtient dix valeurs propres', 'Valeurs propres et inerties corrigées', 'Eigenvalues and corrected inertia'),
                ('Interprétons. Le seuil de contribution', 'Interprétation des axes et des nuages', 'Interpreting the axes and the clouds')],
    'A.5.2p2': [('En cliquant sur le lien', 'Les données et la multicolinéarité', 'The data and multicollinearity'),
                ('On peut alors régresser le modèle linéaire', "L'estimation et la table de régression", 'Estimation and the regression table'),
                ('Ainsi, les résultats de la régression comportent', 'Les tests de significativité', 'Significance tests'),
                ('Examen préalable des corrélations', 'Vérifier les hypothèses du modèle', "Checking the model's assumptions")],
    'A.5.2p3': [('Lorsqu’on traite de séries temporelles au niveau master', 'Les processus AR, MA et ARMA', 'AR, MA and ARMA processes'),
                ('Comment concrètement déterminer les ordres', 'Choisir les ordres $p$ et $q$', 'Choosing the orders $p$ and $q$')],
    'A.5.2p4': [('Comme nous l’avons mentionné, les modèles AR', 'Stationnarité et différenciation', 'Stationarity and differencing'),
                ("code Notre objectif va être d'appliquer", 'Application aux cours du Bitcoin', 'Application to Bitcoin prices')],
    'A.5.3p2': [("L'estimation du modèle à l'aide de la méthode", "Les résultats de l'estimation", 'The estimation results'),
                ('Du côté de la qualité globale du modèle', 'La qualité globale du modèle', 'The overall quality of the model')],
    'B.9.1p1': [('Ces deux exemples montrent alors la nécessité', 'Le \\emph{stop loss}', 'The \\emph{stop loss}'),
                ("C'est justement le rôle des bandes de Bollinger", 'Les bandes de Bollinger', 'Bollinger bands'),
                ('code Débutons par une première analyse', 'Mise en pratique sur des données horaires', 'Practice on hourly data')],
    'B.9.2p2': [('Le problème du backtest est qu', 'Les frais de transaction', 'Transaction fees'),
                ('Autre point très important', "Prix affiché et carnet d'ordres", 'Displayed price and order book')],
}


# parties ajoutées le 6 décembre 2026 (soir), à la demande de l'auteur : pages longues qui n'en avaient pas
PARTIES.update({
    '3.9.1': [('Le modèle logit répond à une question simple', 'La fonction logistique', 'The logistic function'),
              ('La dernière égalité donne la lecture la plus utile', 'La cote et son logarithme', 'The odds and their logarithm'),
              ("prop[Interprétation des coefficients d'un logit]", 'Interpréter les coefficients', 'Interpreting the coefficients')],
    '3.9.4': [('Les modèles logit et probit ne sont pas linéaires', 'Le principe du maximum de vraisemblance', 'The principle of maximum likelihood'),
              ('prop[Équations de vraisemblance du logit]', 'Équations de vraisemblance et algorithme de Newton-Raphson',
               'Likelihood equations and the Newton-Raphson algorithm'),
              ("Sous les hypothèses du modèle, l'estimateur du maximum de vraisemblance", "Inférence et qualité de l'ajustement", 'Inference and goodness of fit'),
              ("En pratique, l'étude d'une variable binaire", 'Une démarche en quatre étapes', 'A four-step procedure')],
    '3.6.2b': [("-12pt prop[Estimateur sans biais de la variance", 'Un estimateur sans biais', 'An unbiased estimator'),
               ('proof Soit $k$ un entier naturel non nul. On considère une modélisation linéaire multiple', 'La démonstration par les matrices de projection',
                'The proof using projection matrices')],
    '3.7.2': [('Pour le modèle linéaire simple, nous avions déterminé', 'Les effets marginaux selon la forme du modèle',
               'Marginal effects according to the form of the model'),
              ('Plusieurs remarques découlent de ces premières considérations', 'Remarques et comparaison des coefficients',
               'Remarks and comparison of coefficients')],
    '4.2.1': [('defi[Loi du $^2$]', 'Définition et moments', 'Definition and moments'),
              ("prop[Loi de l'estimateur de la variance homoscédastique]", "La loi de l'estimateur de la variance", 'The distribution of the variance estimator')],
    '4.4.3': [('Le test de White', 'La régression auxiliaire et le test de Fisher', 'The auxiliary regression and the Fisher test'),
              ("White1980, à l'instar de Breusch et Pagan", 'La statistique asymptotique', 'The asymptotic statistic')],
    '5.1.1': [("Lorsqu'on étudie les modèles de régression linéaire, on suppose implicitement", 'Une erreur sur un régresseur', 'An error on a regressor')],
    '5.2.2b': [('prop[Estimateur des variables instrumentales]', "L'estimateur et sa convergence", 'The estimator and its consistency')],
    '2.3.1': [("Dans certains cours d'économétrie, on n'introduit pas", "L'équivalence des deux approches", 'The equivalence of the two approaches')],
    '2.1.3b': [('axiome[Absence de corrélation entre les erreurs]', "L'hypothèse et son interprétation", 'The assumption and its interpretation'),
               ("Un autre exemple où cette hypothèse n'est pas forcément pertinente", "Quand l'hypothèse est violée", 'When the assumption is violated')],
    '3.1.3': [('-18pt axiome[Absence de multicolinéarité]', "L'hypothèse et sa forme matricielle", 'The assumption and its matrix form'),
              ("-9pt En réalité, cette hypothèse est une façon d'éviter", 'Le piège des variables superflues', 'The pitfall of redundant variables')],
    'B.3.1p1': [("L'objectif est plus simple et moins ambitieux", "Le modèle de l'ANOVA à un facteur", 'The one-way ANOVA model'),
                ("Reste donc à tester l'hypothèse nulle", 'Le test de Levene', "Levene's test")],
    'B.3.1p2': [("La vérification du cadre axiomatique de l'ANOVA étant faite", "L'hypothèse d'égalité des moyennes", 'The hypothesis of equal means'),
                ('Essayons de réécrire la somme des carrés expliquée', 'Les sommes des carrés', 'The sums of squares'),
                ("On appelle alors, dans le cadre de l'ANOVA", 'Le tableau ANOVA', 'The ANOVA table')],
    'B.3.2p1': [("Le cadre axiomatique est analogue à celui de l'ANOVA à un facteur", "L'objet de l'analyse", 'The purpose of the analysis'),
                ('On modélise alors le processus', 'Le modèle et ses contraintes', 'The model and its constraints')],
    'B.4.3p1': [('Comment trouver la meilleure droite de projection', "L'inertie portée par un axe", 'The inertia carried by an axis'),
                ('On a donc-9pt', "Le programme d'optimisation et sa solution", 'The optimisation problem and its solution')],
    'B.5.2p3': [('Reste à justifier plus sérieusement le choix', 'Énoncé et démonstration', 'Statement and proof'),
                ("Cette propriété signifie qu'une AFC est insensible", 'Ce que garantit le principe', 'What the principle guarantees')],
    'B.5.4p1': [('Nous savons désormais produire un plan factoriel', "La double décomposition de l'inertie", 'The double decomposition of inertia'),
                ('Ces deux indicateurs répondent à deux questions', 'Contributions et qualités de représentation', 'Contributions and qualities of representation'),
                ("Reste à décider du nombre d'axes à retenir", "Le nombre d'axes à retenir", 'The number of axes to retain')],
    'B.6.1p1': [('Considérons donc $n$ individus décrits par $s$', 'Des données qualitatives à coder', 'Qualitative data to encode'),
                ('On appelle tableau disjonctif complet', 'Définition et propriétés', 'Definition and properties')],
    'IA2.3.1b': [('focus[les notions de température et de top-p]', 'La température dans le softmax', 'Temperature in the softmax'),
                 ('focusplus[la nature algébrique et le calcul du logit]', 'Le calcul du logit', 'Computing the logit')],
})

# pages dont tout le texte tient dans un seul encadré (« Application informatique ») : à chaque partie, l'encadré est
# fermé avant l'intertitre et rouvert après lui
BOITES = {'A.5.2p2': 'code', 'B.6.4p2': 'code'}


def restructurer_boite(num, corps, env):
    import decoupe as D
    from ia_parties import normaliser
    titres = list(PARTIES[num])
    out = []
    for genre, u in D.unites(corps):
        if genre == 'texte':
            n = normaliser(u)
            for t in titres:
                if n.startswith(normaliser(t[0])):
                    pile = ouverts(''.join(out))
                    if pile == [env]:
                        out.append('\\end{%s}\n\n\\subsubsection{%s}\n\n\\begin{%s}\n\n' % (env, t[1], env))
                    else:
                        assert not pile, 'ÉCLATEMENT : partie %s ouverte dans %s (%s)' % (t[1], num, pile)
                        out.append('\\subsubsection{%s}\n\n' % t[1])
                    titres.remove(t)
                    break
        out.append(u)
    assert not titres, 'ÉCLATEMENT : parties non placées %s %s' % (num, [t[0][:40] for t in titres])
    return ''.join(out)


# textes ajoutés à la fin d'une page APRÈS l'éclatement (identifiants des pages obtenues) : compléments des pages
# courtes et exemples d'application chiffrés (décembre 2026), fichiers plus/*.tex traduits dans plus/en/
FINS_APRES = {}


def _fins_apres():
    import glob
    FINS_APRES.clear()
    for f in sorted(glob.glob(os.path.join(ICI, 'plus', 'ajout_*.tex'))):
        tete = open(f, encoding='utf-8').readline()
        m = re.match(r'%\s*page\s+(\S+)(\s+avant)?', tete)
        assert m, 'ÉCLATEMENT : première ligne « %% page <identifiant> » attendue dans %s' % f
        # « % page <identifiant> avant » : texte placé en tête de page (ouverture d'une introduction de section)
        FINS_APRES.setdefault(m.group(1), []).append((f, bool(m.group(2))))


def ajouter_fins(pages):
    import texparse as T
    _fins_apres()
    vus = set()
    for p in pages:
        for f, avant in FINS_APRES.get(p.get('num'), []):
            texte = T.strip_comments(open(f, encoding='utf-8').read()).strip()
            if avant:
                p['body'] = texte + '\n\n' + p['body'].lstrip()
            else:
                p['body'] = p['body'].rstrip() + '\n\n' + texte + '\n'
            if p.get('has_intro') is False:
                p['has_intro'] = True          # section dont l'introduction est un ajout
            vus.add(p.get('num'))
    manquantes = set(FINS_APRES) - vus
    assert not manquantes, 'ÉCLATEMENT : pages inconnues pour les ajouts %s' % sorted(manquantes)


# une page découpée en parties commence par le titre de sa première partie (décembre 2026, à la demande de l'auteur) :
# le texte qui précède la première partie la rejoint ; quand les parties sont des ajouts (plus/ajout_*.tex,
# plus/complement_*.tex) et que le texte d'origine n'en a pas, TETES donne le titre de la partie qui le contient
TETES = {
    '1.1.4': ('Le niveau attendu', 'The expected level'),
    '2.2.2': ('Les estimateurs des moindres carrés ordinaires', 'The ordinary least squares estimators'),
    '2.4.1': ("L'absence de biais des estimateurs", 'The unbiasedness of the estimators'),
    '2.4.2': ('La variance des estimateurs', 'The variance of the estimators'),
    '2.4.3': ('Le théorème de minimalité', 'The minimality theorem'),
    '2.5.1': ("Un estimateur sans biais de la variance de l'aléa", 'An unbiased estimator of the error variance'),
    '2.5.2': ('Les erreurs-types des estimateurs', 'The standard errors of the estimators'),
    '2.5.3': ("L'espérance et la variance des résidus", 'The expectation and variance of the residuals'),
    '3.2.1': ('Les estimateurs sous forme matricielle', 'The estimators in matrix form'),
    '3.3.1': ("L'absence de biais des estimateurs", 'The unbiasedness of the estimators'),
    '3.3.3': ('Le théorème de minimalité', 'The minimality theorem'),
    '3.4.1': ("Un estimateur sans biais de la variance de l'aléa", 'An unbiased estimator of the error variance'),
    '3.4.2': ('Les erreurs-types des estimateurs', 'The standard errors of the estimators'),
    '3.4.3': ("L'espérance et la variance des résidus", 'The expectation and variance of the residuals'),
    '3.8.4': ('Les modèles à indice', 'Index models'),
    '4.2.5': ('La prévision et son intervalle', 'The forecast and its interval'),
    '4.3.3': ('Le principe du test', 'The principle of the test'),
    '4.5.1': ('La matrice des corrélations', 'The correlation matrix'),
    'B.2.0p3': ("L'encodage disjonctif", 'One-hot encoding'),
    'B.2.1bp1': ("Le principe d'AdaBoost", 'The principle of AdaBoost'),
    'B.2.4ip2': ('La dépendance partielle', 'Partial dependence'),
}


def titres_en_tete(pages):
    for p in pages:
        if not p.get('body') or 'conclusion' in (p.get('title') or '').lower():
            continue
        intro, liste = parties(p['body'])
        if not liste or '\\paragraph{' in intro:
            continue
        if not re.sub(r'\\(vspace|label)\{[^}]*\}|%[^\n]*|\s', '', intro):
            continue
        if p.get('num') in TETES:
            p['body'] = '\\subsubsection{%s}\n\n%s' % (TETES[p['num']][0], p['body'].lstrip())
        else:
            (t, c), reste = liste[0], liste[1:]
            p['body'] = ('\\subsubsection{%s}\n\n%s%s' % (t, intro.lstrip(), c) +
                         ''.join('\\subsubsection{%s}\n%s' % (t2, c2) for t2, c2 in reste))


# page -> (début du titre de la partie qui ouvre la nouvelle page, identifiant de la nouvelle page, titre français et
# anglais de la nouvelle page, nouveau titre français et anglais de la page d'origine) : coupe d'une page obtenue par
# éclatement une fois ses parties créées (PARTIES, BOITES), pour une page devenue trop longue (décembre 2026)
APRES_PARTIES = {
    'A.5.2p2': ('Les tests de significativit', 'A.5.2p2b', 'Tests statistiques et vérification du modèle',
                "Statistical tests and checking the model", ('Un modèle multiple : données et estimation',
                                                             'A multiple model: data and estimation')),
}


# sections créées pour regrouper des pages existantes, qui deviennent leurs sous-sections (intelligence artificielle,
# chapitre 1, décembre 2026 : même profondeur de titres que les autres chapitres) : [(identifiant de la section,
# (titre français, titre anglais), pages regroupées)] ; l'introduction de la section est un ajout (plus/ajout_intro_*.tex)
REGROUPEMENTS = [
    ('B.1.1s', ('Le langage et la conversation', 'Language and conversation'), ['B.1.1', 'B.1.1b']),
    ('B.1.2s', ('Intelligence, conscience et émotions', 'Intelligence, consciousness and emotions'), ['B.1.2', 'B.1.2b', 'B.1.2c']),
    # data mining (décembre 2026, à la demande de l'auteur) : 6.2 et 6.3 deviennent 6.2.1 et 6.2.2 ; au chapitre 7, la CAH
    # et sa mise en pratique forment la section 7.1, les autres méthodes la section 7.2
    ('B.6.2s', ('Les fondements de l\'ACM', 'The foundations of MCA'), ['B.6.2', 'B.6.3']),
    ('B.7.1s', ('La classification ascendante hiérarchique', 'Hierarchical agglomerative clustering'), ['B.7.1', 'B.7.3']),
    ('B.7.4s', ('Autres techniques de classification non supervisée', 'Other clustering techniques'), ['B.7.4', 'B.7.4a', 'B.7.4b']),
]

# pages regroupées qui changent de titre (le titre de la section les reprendrait sinon) : identifiant -> (français, anglais)
RETITRES = {
    'B.7.1': ('Principe et algorithme de la CAH', 'Principle and algorithm of HAC'),
}


# pages nouvelles, rédigées pour le site et insérées après une page existante de la même section : identifiant ->
# (page qui précède, titre français, titre anglais) ; leur contenu est un ajout (plus/ajout_*.tex, « % page <identifiant> »)
NOUVELLES = {
    'A.5.1p4': ('A.5.1p3', 'Représentations graphiques', 'Graphical representations'),
    'B.2.4p2': ('B.2.4p1', 'L’apprentissage d’un réseau de neurones', 'Training a neural network'),
}


def inserer_nouvelles(pages):
    for num, (apres, tfr, ten) in NOUVELLES.items():
        idx = next(i for i, q in enumerate(pages) if q.get('num') == apres)
        modele = pages[idx]
        q = nouvelle(modele, num, tfr, '', py_de=num)
        q.pop('origine', None)
        q['aff'] = '%s.%d' % (modele['aff'].rsplit('.', 1)[0], int(modele['aff'].rsplit('.', 1)[1]) + 1)
        pages.insert(idx + 1, q)
    return pages


def regrouper(pages, resume):
    for gid, (tfr, ten), membres in REGROUPEMENTS:
        idx = next(i for i, q in enumerate(pages) if q.get('num') == membres[0])
        modele = pages[idx]
        g = nouvelle(modele, gid, tfr, '', niv='section', has_subs=True, has_intro=True)
        g.pop('origine', None)
        g.pop('py_de', None)
        for q in pages:
            if q.get('num') in membres:
                q['niv'] = 'sub'
                q['sec'] = gid
        pages.insert(idx, g)
        resume[gid] = dict(pages=list(membres), premier=membres[0], dernier=membres[-1], titres=[(tfr, ten)])
    for q in pages:
        if q.get('num') in RETITRES:
            q['title'] = RETITRES[q['num']][0]
            q['short'] = None
    return pages


def scinder_apres_parties(pages, resume):
    out = []
    for idx, q in enumerate(pages):
        out.append(q)
        d = APRES_PARTIES.get(q.get('num'))
        if not d:
            continue
        intro, liste = parties(q['body'])
        k = next((i for i, (t, _c) in enumerate(liste) if normal(t).startswith(normal(d[0]))), None)
        assert k, 'ÉCLATEMENT : partie %s introuvable dans %s' % (d[0], q['num'])
        q['body'] = intro + ''.join('\\subsubsection{%s}\n\n%s' % (t, c) for t, c in liste[:k])
        q['title'] = d[4][0]
        n = nouvelle(q, d[1], d[2], ''.join('\\subsubsection{%s}\n\n%s' % (t, c) for t, c in liste[k:]))
        out.append(n)
        for r in resume.values():
            if q['num'] in r['pages']:
                r['pages'].insert(r['pages'].index(q['num']) + 1, d[1])
                if r['dernier'] == q['num']:
                    r['dernier'] = d[1]
                r['titres'] = list(r['titres']) + [tuple(d[4]), (d[2], d[3])]
        # numéros affichés de la section recalculés : la nouvelle page décale les suivantes
        freres = [x for x in out + pages[idx + 1:] if x.get('sec') == q.get('sec') and x.get('niv') == q.get('niv')]
        base = q['aff'].rsplit('.', 1)[0]
        for i, x in enumerate(freres, 1):
            x['aff'] = '%s.%d' % (base, i)
    return out


def ajouter_parties(pages):
    import eco_parties as ECP
    if os.environ.get('ECO_DUMP'):
        # contrôle : unités de texte de chaque page avant ses parties (pour écrire les débuts de paragraphe de PARTIES)
        import decoupe as D
        from ia_parties import normaliser
        os.makedirs(os.environ['ECO_DUMP'], exist_ok=True)
        for p in pages:
            if p.get('num') and p.get('body'):
                with open(os.path.join(os.environ['ECO_DUMP'], p['num'] + '.txt'), 'w', encoding='utf-8') as fd:
                    for genre, u in D.unites(p['body']):
                        if genre == 'texte':
                            fd.write('¶ ' + normaliser(u)[:150] + '\n')
                        elif genre == 'blanc':
                            fd.write('\n')
                        else:
                            fd.write('  [%s]\n' % genre)
    for p in pages:
        if p.get('num') in BOITES:
            p['body'] = restructurer_boite(p['num'], p['body'], BOITES[p['num']])
        elif p.get('num') in PARTIES:
            ECP.TITRES[p['num']] = PARTIES[p['num']]
            p['body'] = ECP.restructurer(p['num'], p['body'])


if __name__ == '__main__':
    texte, manquants = traductions()
    open(os.path.join(ICI, 'i18n', 'en', 'eclatements.txt'), 'w', encoding='utf-8').write(texte)
    print('titres', texte.count('@@'), 'sans traduction', manquants)


# ---------------------------------------------------------------------------
# Répartition des données d'une page découpée entre les pages obtenues
# ---------------------------------------------------------------------------
VIDES = set("""avec dans pour sont cette elle elles ils leur leurs mais plus moins tout tous toute toutes être avoir fait faire
peut peuvent donc ainsi alors comme quand lorsque entre sans sous chaque même autre autres très bien aussi encore dont
celui celle ceux selon dont quel quelle quels quelles nous vous parce puisque soit valeur valeurs page données donnée
modèle modèles variable variables méthode méthodes""".split())


def _mots(t):
    t = re.sub(r'\\[a-zA-Z]+', ' ', t)
    t = re.sub(r'[^a-zàâäçéèêëîïôöùûüœæ]+', ' ', t.lower())
    return [w for w in t.split() if len(w) >= 4 and w not in VIDES]


def _choix(textes_items, corps, minimum):
    """Pour chaque élément, la page dont le texte lui correspond le mieux (mots communs pondérés) ;
    chaque page en reçoit au moins un lorsque les éléments sont assez nombreux."""
    import math
    docs = [_mots(c) for c in corps]
    tf = [{} for _ in docs]
    for k, d in enumerate(docs):
        for w in d:
            tf[k][w] = tf[k].get(w, 0) + 1
    n = len(docs)
    df = {}
    for t in tf:
        for w in t:
            df[w] = df.get(w, 0) + 1
    def score(it, k):
        return sum(math.log(1 + n / df[w]) * math.log(1 + tf[k][w]) for w in set(_mots(it)) if w in tf[k])
    sc = [[score(it, k) for k in range(n)] for it in textes_items]
    dest = [max(range(n), key=lambda k: (s[k], -k)) for s in sc]
    if minimum and len(textes_items) >= n:
        for _ in range(n):
            vides = [k for k in range(n) if k not in dest]
            if not vides:
                break
            k = vides[0]
            comptes = {j: dest.count(j) for j in range(n)}
            cands = [i for i in range(len(dest)) if comptes[dest[i]] >= 2]
            if not cands:
                break
            i = max(cands, key=lambda i: sc[i][k] - sc[i][dest[i]])
            dest[i] = k
    return dest


# page d'origine -> {'retenir' | 'qcm' | 'fin' : {rang de l'élément : page imposée}}
# pages devenues sections dont le contenu forme une seule sous-page (les autres sous-pages sont nouvelles)
SOUS_PAGE_UNIQUE = {'B.2.4'}

REPARTITION_FORCEE = {
    # mise en pratique de l'ACP : éboulis et règle de Kaiser à la première page, contributions à la troisième
    'B.4.4': {'retenir': {0: 'B.4.4p1', 1: 'B.4.4p1', 2: 'B.4.4p2'}, 'qcm': {0: 'B.4.4p1', 1: 'B.4.4p1', 2: 'B.4.4p3'},
              'fin': {0: 'B.4.4p2', 1: 'B.4.4p3'}},
    'A.5.2': {'retenir': {0: 'A.5.2p2'}, 'qcm': {1: 'A.5.2p2b', 2: 'A.5.2p2b', 3: 'A.5.2p1'}, 'fin': {0: 'A.5.2p2'}},
    'IA2.3.1': {'qcm': {0: 'IA2.3.1', 1: 'IA2.3.1'}},
    '4.2.3': {'fin': {1: '4.2.3b'}},
    # exercices de fin de page rattachés à la page qu'ils traitent (la réécriture détaillée des corrigés, en
    # décembre 2026, avait déplacé leur rattachement par proximité de texte)
    '2.1.3': {'fin': {0: '2.1.3c'}},
    '3.5.3': {'fin': {0: '3.5.3b'}},
    'B.3.1': {'fin': {0: 'B.3.1p2'}},
    'B.6.1': {'fin': {0: 'B.6.1p2'}},
    'B.5.2': {'qcm': {2: 'B.5.2p4'}},
}


def repartition(info, CP, EXC, ET, work):
    """Répartition calculée par la construction française (texte français des pages) et notée dans
    work/repartition.json ; la construction anglaise la relit, pour que les deux versions coïncident."""
    from config import LANG
    f = os.path.join(ICI, 'work', 'repartition.json')
    if LANG != 'fr':
        return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    pages = {p['num']: p for p in json.load(open(os.path.join(work, 'pages.json'), encoding='utf-8'))['pages']}
    out = {}
    for old, d in info.items():
        cibles = [x for x in d['pages'] if x in pages]
        if len(cibles) == 1 and old in SOUS_PAGE_UNIQUE:
            # page devenue section avec une seule sous-page issue d'elle : toutes ses données y passent
            out[old] = {'pages': cibles}
            continue
        if len(cibles) < 2:
            continue
        corps = [pages[x].get('corps', '') + ' ' + pages[x].get('title', '') for x in cibles]
        r = {'pages': cibles}
        P = CP.P.get(old) or {}
        for cle in ('retenir', 'qcm'):
            L = P.get(cle) or []
            if L:
                txt = [x if isinstance(x, str) else ' '.join(str(y) for y in x if isinstance(y, (str, list))) for x in L]
                r[cle] = [cibles[k] for k in _choix(txt, corps, True)]
        F = EXC.FIN.get(old) or []
        if F:
            txt = [' '.join(x) if isinstance(x, (list, tuple)) else str(x) for x in F]
            r['fin'] = [cibles[k] for k in _choix(txt, corps, False)]
        # rattachements imposés (REPARTITION_FORCEE) quand la proximité de texte se trompe
        for cle, rangs in REPARTITION_FORCEE.get(old, {}).items():
            for rang, page in rangs.items():
                if cle in r and rang < len(r[cle]):
                    r[cle][rang] = page
        out[old] = r
    json.dump(out, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return out


def appliquer_repartition(old, r, CP, EXC, ET, dernier):
    P = CP.P.pop(old, None)
    if P is not None:
        for cle, L in P.items():
            dest = r.get(cle)
            if not isinstance(L, list) or not dest or len(dest) != len(L):
                CP.P.setdefault(dernier, {}).setdefault(cle, []).extend(L if isinstance(L, list) else [])
                continue
            for x, page in zip(L, dest):
                CP.P.setdefault(page, {}).setdefault(cle, []).append(x)
    F = EXC.FIN.pop(old, None)
    T = ET.TITRES.pop(old, None)
    if F is not None:
        dest = r.get('fin') or [dernier] * len(F)
        if len(dest) != len(F):
            dest = [dernier] * len(F)
        for i, (x, page) in enumerate(zip(F, dest)):
            EXC.FIN.setdefault(page, []).append(x)
            if T is not None and len(T) == len(F):
                ET.TITRES.setdefault(page, []).append(T[i])
        if T is not None and len(T) != len(F):
            ET.TITRES[dernier] = T
