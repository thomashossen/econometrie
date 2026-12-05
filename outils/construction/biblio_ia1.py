"""Bibliographie du chapitre 1 du cours d'intelligence artificielle (pages 1.1 et 1.2, issues de
l'ancien chapitre 1 de data mining) : même traitement que le reste du cours (ia_source.BIBLIO).

- les références, vérifiées et corrigées (année de Creaghe et al. : 2021 ; Zincq est le traducteur
  de Zahavi ; Vigliocco ; Tomasello chez Harvard University Press ; Piaget chez International
  Universities Press ; Dumouchel et Damiano au Seuil), avec un lien vers la source quand il existe ;
- les appels dans le texte deviennent des \\citep / \\citet, rendus en liens « (Auteur, année) » ;
- les listes « Références bibliographiques » de fin de page sont retirées : ces références figurent dans
  la liste de la page de présentation du cours.
"""
import re
import unicodedata

# clé : (auteur(s) cité(s), année, adresse ou None, référence complète)
ENTREES = {
    'Banissy2012': ('Banissy et al.', '2012', 'https://doi.org/10.1016/j.neuroimage.2012.05.081',
                    'Banissy, M. J., Kanai, R., Walsh, V. et Rees, G. (2012). Inter-individual differences in empathy are reflected in human brain structure. NeuroImage, 62(3), 2034-2039.'),
    'Barsalou2008': ('Barsalou', '2008', 'https://doi.org/10.1146/annurev.psych.59.103006.093639',
                     'Barsalou, L. W. (2008). Grounded cognition. Annual Review of Psychology, 59, 617-645.'),
    'Chastagnol2013': ('Chastagnol', '2013', 'https://theses.hal.science/tel-00923201',
                       'Chastagnol, C. (2013). Reconnaissance automatique des dimensions affectives dans l’interaction orale homme-machine pour des personnes dépendantes. Thèse de doctorat, Université Paris-Sud.'),
    'Creaghe2021': ('Creaghe et al.', '2021', 'https://doi.org/10.1111/infa.12422',
                    'Creaghe, N., Quinn, S. et Kidd, E. (2021). Symbolic play provides a fertile context for language development. Infancy, 26(6), 980-1010.'),
    'DeMartino2006': ('De Martino et al.', '2006', 'https://doi.org/10.1126/science.1128356',
                      'De Martino, B., Kumaran, D., Seymour, B. et Dolan, R. J. (2006). Frames, biases, and rational decision-making in the human brain. Science, 313(5787), 684-687.'),
    'Devillers2017': ('Devillers', '2017', None,
                      'Devillers, L. (2017). Des robots et des hommes : mythes, fantasmes et réalité. Plon.'),
    'Dumouchel2016': ('Dumouchel et Damiano', '2016', 'https://bibliotheques.paris.fr/doc/SYRACUSE/1046754',
                      'Dumouchel, P. et Damiano, L. (2016). Vivre avec les robots : essai sur l’empathie artificielle. Seuil.'),
    'Ekman2007': ('Ekman', '2007', None,
                  'Ekman, P. (2007). Emotions revealed: recognizing faces and feelings to improve communication and emotional life (2e éd.). Henry Holt.'),
    'Feinstein2011': ('Feinstein et al.', '2011', 'https://doi.org/10.1016/j.cub.2010.11.042',
                      'Feinstein, J. S., Adolphs, R., Damasio, A. et Tranel, D. (2011). The human amygdala and the induction and experience of fear. Current Biology, 21(1), 34-38.'),
    'JamesBose2011': ('James et Bose', '2011', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4274734',
                      'James, K. H. et Bose, P. (2011). Self-generated actions during learning objects and sounds create sensori-motor systems in the developing brain. Cognition, Brain, Behavior, 15(4), 485-503.'),
    'Lakoff1989': ('Lakoff et Turner', '1989', 'https://doi.org/10.7208/chicago/9780226470986.001.0001',
                   'Lakoff, G. et Turner, M. (1989). More than cool reason: a field guide to poetic metaphor. University of Chicago Press.'),
    'Mahon2008': ('Mahon et Caramazza', '2008', 'https://doi.org/10.1016/j.jphysparis.2008.03.004',
                  'Mahon, B. Z. et Caramazza, A. (2008). A critical look at the embodied cognition hypothesis and a new proposal for grounding conceptual content. Journal of Physiology-Paris, 102(1-3), 59-70.'),
    'Meteyard2012': ('Meteyard et al.', '2012', 'https://doi.org/10.1016/j.cortex.2010.11.002',
                     'Meteyard, L., Cuadrado, S. R., Bahrami, B. et Vigliocco, G. (2012). Coming of age: a review of embodiment and the neuroscience of semantics. Cortex, 48(7), 788-804.'),
    'Piaget1952': ('Piaget', '1952', 'https://doi.org/10.1037/11494-000',
                   'Piaget, J. (1952). The origins of intelligence in children. International Universities Press.'),
    'Picard1997': ('Picard', '1997', 'https://doi.org/10.7551/mitpress/1140.001.0001',
                   'Picard, R. W. (1997). Affective computing. MIT Press.'),
    'Reeves1996': ('Reeves et Nass', '1996', None,
                   'Reeves, B. et Nass, C. (1996). The media equation: how people treat computers, television, and new media like real people and places. CSLI Publications et Cambridge University Press.'),
    'Rowe2017': ('Rowe et al.', '2017', 'https://doi.org/10.1111/cogs.12349',
                 'Rowe, M. L., Leech, K. A. et Cabrera, N. (2017). Going beyond input quantity: wh-questions matter for toddlers’ language and cognitive development. Cognitive Science, 41(S1), 162-179.'),
    'Saygin2002': ('Saygin et Cicekli', '2002', 'https://avesis.hacettepe.edu.tr/yayin/e5674a80-b930-498d-8cc7-f85c8aa945ac/pragmatics-in-human-computer-conversations',
                   'Saygin, A. P. et Cicekli, I. (2002). Pragmatics in human-computer conversations. Journal of Pragmatics, 34(3), 227-258.'),
    'Smith2007': ('Smith et al.', '2007', 'https://cogdev.sitehost.iu.edu/labwork/WordLearning.pdf',
                  'Smith, L. B., Maouene, J. et Hidaka, S. (2007). The body and children’s word learning. Dans J. M. Plumert et J. P. Spencer (dir.), The emerging spatial mind (p. 168-192). Oxford University Press.'),
    'Tomasello2003': ('Tomasello', '2003', None,
                      'Tomasello, M. (2003). Constructing a language: a usage-based theory of language acquisition. Harvard University Press.'),
    'Turing1950': ('Turing', '1950', 'https://doi.org/10.1093/mind/LIX.236.433',
                   'Turing, A. M. (1950). Computing machinery and intelligence. Mind, 59(236), 433-460.'),
    'Wellsby2014': ('Wellsby et Pexman', '2014', 'https://doi.org/10.3389/fpsyg.2014.00506',
                    'Wellsby, M. et Pexman, P. M. (2014). Developing embodied cognition: insights from children’s concepts and language processing. Frontiers in Psychology, 5, 506.'),
    'Zahavi2015': ('Zahavi', '2015', 'https://orbi.uliege.be/handle/2268/193642',
                   'Zahavi, D. (2015). Intentionnalité et phénoménalité : un regard phénoménologique sur le « problème difficile » (A. Zincq, trad.). Philosophie, 124, 80-104.'),
}

# premier auteur tel qu'il apparaît dans le texte -> clé
_AUTEURS = {
    'Banissy': 'Banissy2012', 'Barsalou': 'Barsalou2008', 'Chastagnol': 'Chastagnol2013',
    'Creaghe': 'Creaghe2021', 'Martino': 'DeMartino2006', 'Devillers': 'Devillers2017',
    'Ekman': 'Ekman2007', 'Feinstein': 'Feinstein2011', 'James': 'JamesBose2011',
    'Lakoff': 'Lakoff1989', 'Mahon': 'Mahon2008', 'Meteyard': 'Meteyard2012',
    'Piaget': 'Piaget1952', 'Picard': 'Picard1997', 'Reeves': 'Reeves1996', 'Rowe': 'Rowe2017',
    'Saygin': 'Saygin2002', 'Smith': 'Smith2007', 'Tomasello': 'Tomasello2003',
    'Turing': 'Turing1950', 'Wellsby': 'Wellsby2014', 'Zahavi': 'Zahavi2015',
}
# références de chaque liste de fin de page (en plus des ouvrages cités)
LISTE_11 = ['Barsalou2008', 'Creaghe2021', 'DeMartino2006', 'Devillers2017', 'JamesBose2011', 'Lakoff1989',
            'Mahon2008', 'Meteyard2012', 'Piaget1952', 'Rowe2017', 'Saygin2002', 'Smith2007',
            'Tomasello2003', 'Turing1950', 'Wellsby2014', 'Zahavi2015']
LISTE_12 = ['Banissy2012', 'Chastagnol2013', 'Devillers2017', 'Dumouchel2016', 'Ekman2007', 'Feinstein2011',
            'Picard1997', 'Reeves1996', 'Turing1950', 'Zahavi2015']

_NOM = r'(?:(?:de |De )(?=Martino))?([A-Z][A-Za-zéèëï\-]+)(?:\s*\\&\{\}\s*[A-Z][A-Za-zéèëï\-]+|\s*\\emph\{et al\.\})?'
_UN = re.compile(r'^\s*' + _NOM + r',\s*((?:19|20)\d\d)\s*$')
_TEXTUEL = re.compile(_NOM + r'\s*\(((?:19|20)\d\d)\)')


def _cle(nom):
    return _AUTEURS.get(nom)


def appels(texte):
    """« (Wellsby \\&{} Pexman, 2014; Creaghe \\emph{et al.}, 2020) » -> \\citep{Wellsby2014,Creaghe2021} ;
    « Creaghe \\emph{et al.} (2020) » -> \\citet{Creaghe2021}."""
    def paren(m):
        parts = m.group(1).split(';')
        cles = []
        for p in parts:
            mm = _UN.match(p)
            if not mm or not _cle(mm.group(1)):
                return m.group(0)
            cles.append(_cle(mm.group(1)))
        return '\\citep{%s}' % ','.join(cles)
    texte = re.sub(r'\(([^()]*?(?:19|20)\d\d)\)', paren, texte)

    def textuel(m):
        k = _cle(m.group(1))
        if not k:
            return m.group(0)
        return '\\citet{%s}' % k
    return _TEXTUEL.sub(textuel, texte)


def liste(cles, entrees=None):
    """Liste de références (ordre alphabétique), chacune liée à sa source quand elle en a une."""
    E = entrees or ENTREES
    items = []
    for k in sorted(cles, key=lambda c: unicodedata.normalize('NFKD', E[c][3].lower()).encode('ascii', 'ignore')):
        _a, _an, url, ref = E[k]
        items.append('\\item ' + ('\\href{%s}{%s}' % (url, ref) if url else ref))
    return '\\begin{itemize}\n' + '\n'.join(items) + '\n\\end{itemize}'


def traiter(src):
    """Chapitre chap98 (pages 1.1 et 1.2 du cours d'IA) : appels et listes de références."""
    a = src.index('\\subsection{Du langage')
    # premier chapitre de data mining (renommé « Fondements du machine learning supervisé », voir retouches_site)
    b = src.index('\\section{Fondements du') if '\\section{Fondements du' in src else src.index('\\section{Les principaux modèles')
    t = src[a:b]
    # faits : la première victoire d'une machine sur le champion du monde d'échecs date de 1997
    t = t.replace("les meilleurs joueurs d'échecs (1951) ou plus récemment les meilleurs joueurs de go (mars 2016)",
                  "les meilleurs joueurs d'échecs (Deep Blue face à Garry Kasparov, 1997) ou plus récemment les meilleurs joueurs de go (AlphaGo face à Lee Sedol, mars 2016)")
    # Wellsby et Pexman : 2014 (et non 2004)
    t = t.replace('Wellsby \\&{} Pexman (2004)', 'Wellsby \\&{} Pexman (2014)')
    # test de Turing (1950) -> test de Turing (1950) lié
    t = t.replace('test de Turing (1950)', 'test de \\citet{Turing1950}')
    listes = list(re.finditer(r'\\(?:textbf|subsubsection)\{Références bibliographiques\}\s*\\begin\{description\}.*?\\end\{description\}', t, re.S))
    if len(listes) != 2:
        raise SystemExit('biblio_ia1 : deux listes de références attendues, %d trouvées' % len(listes))
    # les listes de fin de page sont retirées : toutes ces références figurent dans la liste de la page
    # de présentation du cours (apropos.py), et les appels du texte restent liés à leur source
    morceaux, pos = [], 0
    for m, cles in zip(listes, (LISTE_11, LISTE_12)):
        assert all(k in ENTREES for k in cles)
        morceaux.append(appels(t[pos:m.start()]).rstrip() + '\n\n')
        pos = m.end()
    morceaux.append(appels(t[pos:]))
    return src[:a] + ''.join(morceaux) + src[b:]


# Autres cours : étude des Jeux olympiques de Tokyo (économétrie appliquée), mêmes conventions
AUTRES = {
    'Bernard2004': ('Bernard et Busse', '2004', 'https://doi.org/10.1162/003465304774201824',
                    'Bernard, A. B. et Busse, M. R. (2004). Who wins the Olympic Games: economic resources and medal totals. Review of Economics and Statistics, 86(1), 413-417.'),
    'Krishna2008': ('Krishna et Haglund', '2008', 'https://scholars.duke.edu/publication/704201',
                    'Krishna, A. et Haglund, E. (2008). Why do some countries win more Olympic medals? Lessons for social mobility and poverty reduction. Economic and Political Weekly, 43(28), 143-151.'),
    'Wahl2004': ('Wahl', '2004', 'https://www.cairn.info/revue-outre-terre1-2004-3-page-13.htm',
                 'Wahl, A. (2004). Sport et politique, toute une histoire ! Outre-Terre, 8, 13-20.'),
}
