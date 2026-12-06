"""Textes des données rédigées pour le site (exercices, questions, points à retenir, corrigés détaillés), en
français et en anglais, pour les contrôles de formules et de style. textes() renvoie des triplets
(étiquette, langue, texte, genre), le genre valant « option » pour une réponse
proposée d'une question (qui peut commencer par une formule) et « texte » sinon ; les textes anglais sont pris tels que le site les affiche (audit_en.en)."""
import importlib.util
import os

from commun import CONSTRUCTION


def _module(nom, chemin=None):
    if chemin is None:
        return __import__(nom)
    spec = importlib.util.spec_from_file_location(nom, os.path.join(CONSTRUCTION, chemin))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def textes():
    from audit_en import en
    X = _module('exos_pages')
    R = _module('retenir_pages')
    CD = _module('corriges_detailles')
    DM = _module('dm_donnees_controle', os.path.join('dm', 'dm_donnees.py'))
    out = []
    for e in X.E:                                   # exercices de fin de page (dont exos_denses et les fiches)
        lab = 'exercice %s « %s »' % (e['page'], e['titre'][:40])
        out += [(lab, 'fr', e['enonce'], 'texte'), (lab, 'fr', e['corrige'], 'texte'),
                (lab, 'en', en(e['enonce_en']), 'texte'), (lab, 'en', en(e['corrige_en']), 'texte')]
    for langue, Q in (('fr', X.QCM), ('en', X.QCM_EN)):   # questions de compréhension ajoutées
        for page, L in Q.items():
            for q in L:
                lab = 'question %s « %s »' % (page, q[0][:40])
                txt = [(q[0], 'texte')] + [(o, 'option') for o in q[1]] + [(q[3], 'texte')]
                out += [(lab, langue, en(t) if langue == 'en' else t, g) for t, g in txt]
    for langue, D in (('fr', R.RETENIR), ('en', R.RETENIR_EN)):  # points à retenir réécrits
        for page, L in D.items():
            out += [('à retenir %s' % page, langue, en(t) if langue == 'en' else t, 'texte') for t in L]
    for d in CD.D:                                  # corrigés détaillés
        out += [('corrigé %s' % d['page'], 'fr', d['fr'], 'texte'), ('corrigé %s' % d['page'], 'en', en(d['en']), 'texte')]
    for page in DM.P:                               # data mining : points à retenir, questions, exercices
        for langue, P, F in (('fr', DM.P, DM.FIN), ('en', DM.P_EN, DM.FIN_EN)):
            if page not in P:
                continue
            out += [('à retenir %s' % page, langue, t, 'texte') for t in P[page].get('retenir', [])]
            for q in P[page].get('qcm', []):
                lab = 'question %s « %s »' % (page, q[0][:40])
                out += [(lab, langue, q[0], 'texte')] + [(lab, langue, o, 'option') for o in q[1]] + [(lab, langue, q[3], 'texte')]
            for a, b in F.get(page, []):
                out += [('exercice %s' % page, langue, a, 'texte'), ('exercice %s' % page, langue, b, 'texte')]
    return out
