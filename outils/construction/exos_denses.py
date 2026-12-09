"""Second exercice corrigé des pages les plus denses (décembre 2026) : économétrie, chapitres 2 à 4 ; data mining,
ANOVA, ACP, AFC et ACM ; économétrie appliquée, chapitres 3 et 4. Les exercices sont écrits dans les modules
exos_denses_*.py, au même format que exos_pages.E, avec un niveau de difficulté (1 : application directe,
2 : intermédiaire, 3 : approfondi) ; exos_pages les ajoute à sa liste et niveaux.py lit leurs niveaux."""

E = []


def ex(page, titre, enonce, corrige, titre_en, enonce_en, corrige_en, niveau=None):
    E.append(dict(page=page, titre=titre, enonce=enonce.strip(), corrige=corrige.strip(), titre_en=titre_en,
                  enonce_en=enonce_en.strip(), corrige_en=corrige_en.strip(), niveau=niveau))


import exos_denses_c2  # noqa: E402,F401
import exos_denses_c3  # noqa: E402,F401
import exos_denses_c4  # noqa: E402,F401
import exos_denses_c6  # noqa: E402,F401
import exos_denses_dm  # noqa: E402,F401
import exos_denses_ea  # noqa: E402,F401
import exos_denses_ea5  # noqa: E402,F401
import exos_fiches  # noqa: E402,F401
