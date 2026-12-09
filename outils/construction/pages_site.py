"""Pages rédigées pour le site et insérées dans les cours tirés du LaTeX (voir convert.inserer_pages_site).

AJOUTS : (page après laquelle insérer, identifiant de la nouvelle page, fichier source, niveau).
L'identifiant n'est pas le numéro affiché : renumeroter recalcule celui-ci dans l'ordre des pages,
si bien que les données rattachées aux pages existantes (questions, figures, exercices) restent valables.
Le fichier commence par \\subsection{Titre} (niveau 'sub') ou \\section{Titre} (niveau 'section').
"""
AJOUTS = [
    # data mining, chapitre 1 « Fondements du machine learning supervisé » : préparation des données (1.1), principes (1.2),
    # évaluation d'un modèle (1.3), régularisation (1.4), boosting (1.5) et fiche de révision (1.6)
    ('B.2', 'B.2.0', 'dm/preparation.tex', 'sub'),
    ('B.2.1', 'B.2.1a', 'dm/evaluation.tex', 'sub'),
    ('B.2.1a', 'B.2.1r', 'dm/regularisation.tex', 'sub'),
    ('B.2.1r', 'B.2.1b', 'dm/boosting.tex', 'sub'),
    ('B.2.1b', 'B.2.1c', 'dm/fiche0.tex', 'sub'),
    # data mining, chapitre 2 « Les principaux modèles de machine learning supervisés » (voir SCISSIONS) : k plus proches
    # voisins (2.1), puis les arbres, les SVM et les réseaux de neurones de l'ancien chapitre 1, et sa fiche de révision
    ('B.2.1c', 'B.2m', 'dm/modeles.tex', 'section'),
    ('B.2m', 'B.2.1k', 'dm/knn.tex', 'sub'),
    ('B.2.1k', 'B.2.1l', 'dm/discriminante.tex', 'sub'),
    # fiches de révision en conclusion des chapitres d'intelligence artificielle (1 à 4) et d'économétrie appliquée (1 et 2)
    ('B.1.3', 'B.1.4', 'plus/fiche_ia1.tex', 'sub'),
    ('IA2.3.3', 'IA2.4', 'plus/fiche_ia2.tex', 'section'),
    ('IA3.3.3', 'IA3.4', 'plus/fiche_ia3.tex', 'section'),
    ('IA4.3.3', 'IA4.4', 'plus/fiche_ia4.tex', 'section'),
    ('A.5.3', 'A.5.4', 'plus/fiche_ea1.tex', 'sub'),
    ('B.9.3', 'B.9.4', 'plus/fiche_ea2.tex', 'sub'),
    # économétrie, chapitre 5 : la méthode des moments généralisés (5.2.4), après les équations simultanées
    ('5.2.3', '5.2.4', 'plus/gmm.tex', 'sub'),
    # économétrie, chapitre 5 : fiche de révision en conclusion (section 5.4)
    ('5.3.2', '5.4', 'fiches/fiche5.tex', 'section'),
    # data mining : fiches de révision en conclusion des chapitres 1, 3, 4, 5 et 6
    # data mining, chapitre 2 : interpréter un modèle (2.6), avant la fiche de révision
    ('B.2.4', 'B.2.4i', 'dm/interpretabilite.tex', 'sub'),
    ('B.2.4i', 'B.2.5', 'dm/fiche1.tex', 'sub'),
    ('B.4.4', 'B.4.5', 'dm/fiche3.tex', 'sub'),
    ('B.5.4', 'B.5.5', 'dm/fiche4.tex', 'sub'),
    ('B.6.4', 'B.6.5', 'dm/fiche5.tex', 'sub'),
    # data mining, chapitre 6 : indice de silhouette et règles d'association, après les k-means
    ('B.7.4', 'B.7.4a', 'dm/silhouette.tex', 'sub'),
    ('B.7.4a', 'B.7.4b', 'dm/dbscan.tex', 'sub'),
    ('B.7.4b', 'B.7.5', 'dm/fiche6.tex', 'sub'),
]

# SCISSIONS : (identifiant d'un chapitre inséré par AJOUTS, chapitre d'origine). Les pages du chapitre d'origine placées
# après le nouveau chapitre lui sont rattachées : le chapitre 1 de data mining est ainsi coupé en deux.
SCISSIONS = [
    ('B.2m', 'B.2'),
]

# FINS : (page existante, fichier ajouté à la fin de son corps). Le chapitre 2 de data mining a déjà une
# conclusion : sa fiche de révision la complète.
FINS = [
    ('B.3.3', 'dm/fiche2.tex'),
    # pages courtes d'économétrie allongées (décembre 2026) : intuition et exemple d'application chiffré
    ('1.1.4', 'plus/complement_114.tex'), ('2.4.1', 'plus/complement_241.tex'), ('2.4.3', 'plus/complement_243.tex'),
    ('2.5.1', 'plus/complement_251.tex'), ('2.5.2', 'plus/complement_252.tex'), ('3.3.1', 'plus/complement_331.tex'),
    ('3.3.3', 'plus/complement_333.tex'), ('3.4.2', 'plus/complement_342.tex'),
]

# CHAPITRES : (préfixe des pages après lesquelles insérer, identifiant du chapitre, fichier source). Le fichier
# commence par \\section{Titre du chapitre}, suivi de son introduction et de ses pages (\\subsection).
CHAPITRES = [
    # économétrie appliquée, chapitre 3 : données de panel et évaluation des politiques, après le trading (B.9)
    ('B.9', 'EA.3', 'ea/ea3.tex'),
    # économétrie appliquée, chapitre 4 : méthodes quasi expérimentales, après les données de panel
    ('EA.3', 'EA.4', 'ea/ea4.tex'),
    # économétrie appliquée, chapitre 5 : les données publiques (décembre 2026)
    ('EA.4', 'EA.5', 'ea/ea5.tex'),
]

# FUSIONS : (page conservée, page absorbée, nouveau titre). Le texte de la page absorbée s'ajoute à celui de la
# page conservée, qui prend le nouveau titre ; fusionner() regroupe les données des deux pages (questions,
# exercices, entraînements…) sous l'identifiant conservé.
FUSIONS = [
    # data mining, chapitre 6 : les deux premières pages de la CAH n'en font plus qu'une
    ('B.7.1', 'B.7.2', 'Classification ascendante hiérarchique'),
]


def fusionner(d):
    """Regroupe dans le dictionnaire d (indexé par identifiant de page) les entrées des pages absorbées."""
    for a, b, _ in FUSIONS:
        if b not in d:
            continue
        v = d.pop(b)
        if a not in d:
            d[a] = v
        elif isinstance(v, dict):
            for k, x in v.items():
                if k in d[a] and isinstance(x, list):
                    d[a][k] = list(d[a][k]) + [y for y in x if y not in d[a][k]]
                else:
                    d[a].setdefault(k, x)
        elif isinstance(v, tuple):
            d[a] = tuple(list(p) + [y for y in q if y not in p] for p, q in zip(d[a], v))
        else:
            d[a] = list(d[a]) + [y for y in v if y not in d[a]]
    return d
