"""Cours de data mining : parties numérotées dans chaque page.

Chaque page reçoit des parties (\\subsubsection), placées avant les paragraphes repérés par le début de
leur texte (TITRES : page -> [(début du paragraphe, titre français, titre anglais)]). Les titres déjà
présents dans le LaTeX peuvent être renommés (RENOMMER : page -> [(titre actuel, titre français, titre
anglais)]). Une partie n'est jamais ouverte à l'intérieur d'un encadré, d'un énoncé ou d'une
démonstration : la construction s'arrête si c'est le cas.
Les traductions des titres sont écrites dans i18n/en/dm-parties.txt par « python3 dm_parties.py ».
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, 'i18n'))
import decoupe as D  # noqa: E402
from ia_parties import normaliser  # noqa: E402

TITRES = {
    'B.2.1': [("Le ML appliqué à l'apprentissage supervisé,", 'Prédicteur, fonction de perte et risque', 'Predictor, loss function and risk'),
              ('Dans tous les cas, il y a une réflexion', 'Le choix des variables explicatives', 'Choosing the explanatory variables'),
              ('Autre élément important pour construire', "Données d'entraînement et données de test", 'Training data and test data'),
              ('Mais pour conclure que le cours est', "Mesurer la performance d'un modèle", 'Measuring the performance of a model')],
    'B.2.2': [('Les arbres de décision sont des outils de', 'Le principe des arbres de décision', 'The principle of decision trees'),
              ('Dans la suite, nous nous concentrerons sur des', 'Construire un arbre binaire', 'Building a binary tree'),
              ('code Les logiciels R et Python (bibliothèque', 'Un arbre de décision sur les iris', 'A decision tree on the iris data'),
              ('Si les arbres de décision sont particulièrement', 'Les forêts aléatoires', 'Random forests'),
              ('code Face aux limites des arbres de décision,', 'Une forêt aléatoire sur les iris', 'A random forest on the iris data')],
    'B.2.3': [('Les machines à support vectoriel (support', 'Un hyperplan séparateur', 'A separating hyperplane'),
              ('Comment concrètement déterminer cette', 'Marge maximale et marge souple', 'Maximum margin and soft margin'),
              ("La grande limite du SVM, c'est le fait que", "L'astuce du noyau", 'The kernel trick'),
              ('code Le package partykit de R contient une base', 'Un SVM sur des données météorologiques', 'An SVM on weather data')],
    'B.2.4': [('Les réseaux de neurones (neural network, NN)', "L'architecture d'un réseau de neurones", 'The architecture of a neural network'),
              ('Il faut voir chaque neurone caché (et chaque', "Le fonctionnement d'un neurone", 'How a neuron works'),
              ("code Pour cette première implémentation d'un", 'Un réseau de neurones sur les iris', 'A neural network on the iris data')],
    'B.3.3': [("Dans le fond, l'ANOVA ne permet donc pas de", "Apports et limites de l'ANOVA", 'Strengths and limits of ANOVA')],
    'B.4.1': [('Soit $k$ un entier naturel non nul. On suppose', 'Le tableau des données', 'The data table'),
              ('Pour ce faire, on commence parfois par centrer', 'Données centrées et matrice de variance-covariance', 'Centred data and variance-covariance matrix'),
              ('On note -1ptalors, pour tout entier $j$ compris', 'Données centrées réduites et matrice des corrélations', 'Standardised data and correlation matrix')],
    'B.4.2': [('Dans tous les cas, ne perdons pas de vue notre', 'Le premier axe principal', 'The first principal axis'),
              ('Naturellement, $F_1$ appartient au plan de', 'Le deuxième axe principal', 'The second principal axis'),
              ("En itérant le processus, on comprend qu'on peut", "Les axes suivants et l'inertie expliquée", 'The following axes and the explained inertia')],
    'B.4.3': [('Comment trouver la meilleure droite de', 'Le premier axe du nuage des variables', 'The first axis of the cloud of variables'),
              ('Reste à savoir si un seul axe individuel suffit', 'Les axes suivants', 'The following axes'),
              ("Le choix d'avoir noté les valeurs propres du", 'Les relations entre les deux nuages', 'The relationships between the two clouds')],
    'B.4.4': [('Aux Jeux olympiques, le décathlon consiste en', "L'exemple du décathlon", 'The decathlon example'),
              ('Résumons notre capacité à analyser des données', 'Quelle méthode pour quelles données ?', 'Which method for which data?')],
    'B.5.1': [('Soit $p$ et $q$ deux entiers naturels', 'Le tableau de contingence et ses marges', 'The contingency table and its margins'),
              ('Muni de ces notations, on peut poser proprement', "Le test d'indépendance du $\\chi^2$", 'The $\\chi^2$ test of independence'),
              ('lemme[Théorème central limite multinomial]', 'La loi asymptotique de la statistique du $\\chi^2$', 'The asymptotic distribution of the $\\chi^2$ statistic'),
              ("La mise en uvre pratique du test s'en déduit", 'Mise en œuvre et portée du test', 'Implementation and scope of the test'),
              ("Avant d'en venir là, une dernière remarque", "Mesurer l'intensité de la liaison", 'Measuring the strength of the association')],
    'B.5.2': [('Venons-en à la distance, qui est le point', 'La distance du $\\chi^2$', 'The $\\chi^2$ distance'),
              ('Reste à justifier plus sérieusement le choix,', "Le principe d'équivalence distributionnelle", 'The principle of distributional equivalence')],
    'B.5.4': [('Nous savons désormais produire un plan', 'Contributions et qualités de représentation', 'Contributions and quality of representation'),
              ("Reste à décider du nombre d'axes à retenir. Le", "Le nombre d'axes à retenir", 'The number of axes to retain'),
              ('Venons-en en effet aux pièges classiques, dont', "Les pièges de l'interprétation", 'The pitfalls of interpretation'),
              ("Ce dernier point mérite d'être développé, car", 'Les modalités supplémentaires', 'Supplementary categories'),
              ('code Existe-t-il un lien entre la position', 'Un exemple : position professionnelle et diplôme', 'An example: occupational position and qualification'),
              ("Récapitulons ce que l'AFC nous a permis de", "Ce qu'apporte l'AFC", 'What CA brings')],
    'B.6.1': [('Considérons donc $n$ individus décrits par $s$', 'Le tableau disjonctif complet', 'The complete disjunctive table'),
              ('Le tableau disjonctif complet est fidèle mais', 'Le tableau de Burt', 'The Burt table'),
              ('Reste à vérifier que nous avons bien affaire à', "Deux variables : le retour à l'AFC", 'Two variables: back to CA')],
    'B.6.2': [('On appelle analyse des correspondances', 'Distances entre individus et entre modalités', 'Distances between individuals and between categories'),
              ("prop[Inertie d'une modalité, d'une variable et", "L'inertie d'une ACM", 'The inertia of an MCA')],
    'B.6.3': [("Si l'inertie totale d'une ACM ne mesure rien,", "Des parts d'inertie trompeuses", 'Misleading shares of inertia'),
              ('Reste à localiser précisément cette inertie', 'Les valeurs propres du tableau de Burt', 'The eigenvalues of the Burt table'),
              ('De là les corrections proposées par la', 'Les corrections de Benzécri et de Greenacre', 'The Benzécri and Greenacre corrections'),
              ('Que faut-il, en pratique, faire figurer dans un', 'Ce que doit présenter un rapport', 'What a report should present')],
    'B.6.4': [("Puisque l'ACM n'est qu'une AFC, les relations", "Lire les graphiques d'une ACM", 'Reading the graphs of an MCA'),
              ('prop[La valeur propre est le rapport de', 'Valeurs propres et rapports de corrélation', 'Eigenvalues and correlation ratios'),
              ('code Considérons une enquête fictive portant', 'Un exemple : une enquête auprès de ménages', 'An example: a household survey'),
              ('Prenons un peu de hauteur, car nous voici', 'Une méthode pour chaque type de données', 'A method for each type of data')],
    'B.7.1': [('Soit $n$ un entier naturel. On considère donc', 'Le problème de la classification', 'The clustering problem'),
              ('Parmi les méthodes de clustering, la', 'Le principe de la CAH', 'The principle of AHC'),
              ("Mais si l'on sait calculer les distances entre", 'Distances entre classes', 'Distances between clusters')],
    'B.7.2': [('Lorsque, parmi $n$ points-individus $X_1,,X_n$', 'Inertie intra-classe et inertie inter-classes', 'Within-cluster inertia and between-cluster inertia'),
              ('Revenons donc à notre problématique de', 'La distance de Ward', "Ward's distance")],
}

RENOMMER = {
    'B.5.2': [('Profils-lignes, profils-colonnes et distance du $\\chi^2$', 'Profils-lignes et profils-colonnes', 'Row profiles and column profiles')],
}

# environnements dans lesquels une partie ne peut pas s'ouvrir
FERMES = ('code', 'proof', 'theo', 'prop', 'coro', 'lemme', 'defi', 'axiome', 'meth', 'appli', 'retenir',
          'itemize', 'enumerate', 'center', 'table', 'figure', 'tabular')


def ouverts(texte):
    """Environnements de FERMES ouverts et non refermés à la fin du texte."""
    pile = []
    for m in re.finditer(r'\\(begin|end)\{(\w+)\}', texte):
        if m.group(2) not in FERMES:
            continue
        if m.group(1) == 'begin':
            pile.append(m.group(2))
        elif pile and pile[-1] == m.group(2):
            pile.pop()
    return pile


def restructurer(num, corps):
    """Corps de la page avec ses parties numérotées."""
    for ancien, fr, _en in RENOMMER.get(num, []):
        a = '\\subsubsection{%s}' % ancien
        assert a in corps, 'DATA MINING : titre à renommer introuvable %s %s' % (num, ancien)
        corps = corps.replace(a, '\\subsubsection{%s}' % fr)
    titres = list(TITRES.get(num, []))
    out = []
    for genre, u in D.unites(corps):
        if genre == 'texte':
            n = normaliser(u)
            for t in titres:
                if n.startswith(normaliser(t[0])):
                    pile = ouverts(''.join(out))
                    assert not pile, 'DATA MINING : partie %s ouverte dans %s (%s)' % (t[1], num, pile)
                    out.append('\\subsubsection{%s}\n\n' % t[1])
                    titres.remove(t)
                    break
        out.append(u)
    assert not titres, 'DATA MINING : parties non placées %s %s' % (num, [t[0][:40] for t in titres])
    return ''.join(out)


def traductions():
    lignes = ['### Cours de data mining : titres des parties, généré par dm_parties.py']
    for num in sorted(set(TITRES) | set(RENOMMER)):
        lignes.append('### page %s' % num)
        for t in TITRES.get(num, []) + RENOMMER.get(num, []):
            fr, en = '\\subsubsection{%s}' % t[1], '\\subsubsection{%s}' % t[2]
            cles = []
            for v in (fr, fr + '\n', fr + '\n\n'):
                if D.cle(v) not in cles:
                    cles.append(D.cle(v))
            for k in cles:
                lignes.append('@@ %s\n%s' % (k, en))
    return '\n'.join(lignes) + '\n'


if __name__ == '__main__':
    open(os.path.join(ICI, 'i18n', 'en', 'dm-parties.txt'), 'w', encoding='utf-8').write(traductions())
    print('titres', sum(len(v) for v in TITRES.values()) + sum(len(v) for v in RENOMMER.values()))
