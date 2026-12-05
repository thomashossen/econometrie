"""Pages rédigées pour le site et insérées dans les cours tirés du LaTeX (voir convert.inserer_pages_site).

AJOUTS : (page après laquelle insérer, identifiant de la nouvelle page, fichier source, niveau).
L'identifiant n'est pas le numéro affiché : renumeroter recalcule celui-ci dans l'ordre des pages,
si bien que les données rattachées aux pages existantes (questions, figures, exercices) restent valables.
Le fichier commence par \\subsection{Titre} (niveau 'sub') ou \\section{Titre} (niveau 'section').
"""
AJOUTS = [
    # data mining, chapitre 1 : évaluer un modèle, entre les principes du ML (1.1) et les arbres (1.2)
    ('B.2.1', 'B.2.1a', 'dm/evaluation.tex', 'sub'),
    # économétrie, chapitre 5 : fiche de révision en conclusion (section 5.4)
    ('5.3.2', '5.4', 'fiches/fiche5.tex', 'section'),
    # data mining : fiches de révision en conclusion des chapitres 1, 3, 4, 5 et 6
    ('B.2.4', 'B.2.5', 'dm/fiche1.tex', 'sub'),
    ('B.4.4', 'B.4.5', 'dm/fiche3.tex', 'sub'),
    ('B.5.4', 'B.5.5', 'dm/fiche4.tex', 'sub'),
    ('B.6.4', 'B.6.5', 'dm/fiche5.tex', 'sub'),
    ('B.7.4', 'B.7.5', 'dm/fiche6.tex', 'sub'),
]

# FINS : (page existante, fichier ajouté à la fin de son corps). Le chapitre 2 de data mining a déjà une
# conclusion : sa fiche de révision la complète.
FINS = [
    ('B.3.3', 'dm/fiche2.tex'),
]

# CHAPITRES : (préfixe des pages après lesquelles insérer, identifiant du chapitre, fichier source). Le fichier
# commence par \\section{Titre du chapitre}, suivi de son introduction et de ses pages (\\subsection).
CHAPITRES = [
    # économétrie appliquée, chapitre 3 : données de panel et évaluation des politiques, après le trading (B.9)
    ('B.9', 'EA.3', 'ea/ea3.tex'),
]
