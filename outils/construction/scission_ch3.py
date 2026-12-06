"""Cours d'économétrie : le chapitre 3 du LaTeX (« La régression linéaire multiple ») devient deux chapitres.

- Chapitre 3, « La régression linéaire multiple » : sections 3.1 à 3.4, puis 3.7 (interprétation des modèles et
  limites), affichée 3.5, et une fiche de conclusion rédigée pour le site (fiches/fiche3a.tex, identifiant 3.6f),
  affichée 3.6.
- Chapitre 4, « Régressions multiples avancées » (page de chapitre d'identifiant 3bis) : sections 3.5 (relâchement
  des hypothèses de Gauss-Markov), 3.6 (multicolinéarité), 3.8 et 3.9, affichées 4.1 à 4.4, et la conclusion 3.10,
  affichée 4.5, dont le contenu est la fiche fiches/fiche3.tex.
- Les chapitres 4 à 7 du LaTeX sont affichés 5 à 8.

Les identifiants internes (numéros du PDF) ne changent pas : toutes les données qui s'y rattachent (questions,
exercices, figures, programme des épreuves…) suivent leur page. La fonction appliquer est appelée par convert.py
après l'éclatement des pages et avant la numérotation des énoncés, qui suit donc le nouvel ordre des pages.
"""
import os

import texparse as T

ICI = os.path.dirname(os.path.abspath(__file__))

TITRE_CH4 = 'Régressions multiples avancées'
TITRE_FICHE3 = 'Conclusion sur le modèle linéaire multiple'
TITRE_FICHE4 = 'Conclusion sur les régressions multiples avancées'
# section du LaTeX -> section affichée
SECTIONS = {'3.1': '3.1', '3.2': '3.2', '3.3': '3.3', '3.4': '3.4', '3.7': '3.5', '3.6f': '3.6',
            '3.5': '4.1', '3.6': '4.2', '3.8': '4.3', '3.9': '4.4', '3.10': '4.5'}
ORDRE = ['3.1', '3.2', '3.3', '3.4', '3.7', '3.6f', '3bis', '3.5', '3.6', '3.8', '3.9', '3.10']
DECALES = ('4', '5', '6', '7')   # chapitres du LaTeX affichés un rang plus loin


def section_de(num):
    t = num.split('.')
    return '.'.join(t[:2]) if len(t) >= 2 else num


def appliquer(pages):
    eco = [p for p in pages if p.get('course') == 'econometrie']
    ch3 = next(p for p in eco if p.get('kind') == 'chapter' and p.get('num') == '3')
    # chapitres suivants : un rang plus loin
    for p in eco:
        if p.get('chap') in DECALES:
            p['achap'] = str(int(p['chap']) + 1)
            if p.get('aff'):
                t = p['aff'].split('.')
                t[0] = str(int(t[0]) + 1)
                p['aff'] = '.'.join(t)
    # région du chapitre 3 dans la liste des pages : ses pages et les exercices de l'ancienne annexe qu'elles accueillent
    debut = pages.index(ch3)
    fin = debut + 1
    while fin < len(pages) and (pages[fin].get('chap') == '3' or (pages[fin].get('hote') or '').startswith('3.')):
        fin += 1
    region = pages[debut + 1:fin]
    blocs, cle = {}, None
    for p in region:
        if p.get('chap') == '3':
            cle = section_de(p['num'])
        assert cle in SECTIONS, ('page du chapitre 3 hors des sections prévues', p.get('num'), p.get('hote'))
        blocs.setdefault(cle, []).append(p)
    # fiche du chapitre 3, rédigée pour le site
    fiche3 = dict(kind='section', chap='3', num='3.6f', title=TITRE_FICHE3, short=None,
                  body='\n\n' + T.strip_comments(open(os.path.join(ICI, 'fiches', 'fiche3a.tex'), encoding='utf-8').read()) + '\n',
                  course='econometrie', has_subs=False, has_intro=True, file=ch3.get('file'))
    blocs['3.6f'] = [fiche3]
    # conclusion du LaTeX : fiche du chapitre 4
    blocs['3.10'][0]['title'] = TITRE_FICHE4
    # page du chapitre 4
    blocs['3bis'] = [dict(kind='chapter', chap='3', num='3bis', title=TITRE_CH4, body='', course='econometrie',
                          file=ch3.get('file'), niv='chapter', aff='4', achap='4')]
    # numéros affichés
    for cle, lst in blocs.items():
        if cle == '3bis':
            continue
        nouvelle = SECTIONS[cle]
        for p in lst:
            if p.get('chap') != '3':
                continue          # exercice de l'ancienne annexe : son numéro est celui de sa page hôte
            if p['num'] == cle:
                p['niv'] = p.get('niv') or 'section'
                p['aff'] = nouvelle
            else:
                ancien = p['aff']
                prefixe = ancien.split('.')[:2]
                p['aff'] = nouvelle + ancien[len('.'.join(prefixe)):]
            p['achap'] = nouvelle.split('.')[0]
    fiche3.update(niv='section', aff='3.6', achap='3')
    assert sorted(blocs) == sorted(ORDRE), sorted(blocs)
    nouvelle_region = [p for cle in ORDRE for p in blocs[cle]]
    assert len(nouvelle_region) == len(region) + 2
    return pages[:debut + 1] + nouvelle_region + pages[fin:]
