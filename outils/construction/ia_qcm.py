"""Cours d'intelligence artificielle : chaque QCM du LaTeX, placé en fin de section, est réparti entre les
pages de la section selon la notion qu'il interroge. Clé : (page d'origine, rang de la question dans la
liste de la page d'origine) ; valeur : page où la question est posée. Les questions non listées restent
sur leur page d'origine."""
PAGE = {
    ('IA2.1.3', 0): 'IA2.1.1', ('IA2.1.3', 1): 'IA2.1.1', ('IA2.1.3', 2): 'IA2.1.1',
    ('IA2.1.3', 3): 'IA2.1.2', ('IA2.1.3', 4): 'IA2.1.2', ('IA2.1.3', 6): 'IA2.1.2',
    ('IA2.2.3', 0): 'IA2.2.1', ('IA2.2.3', 1): 'IA2.2.1', ('IA2.2.3', 2): 'IA2.2.1', ('IA2.2.3', 5): 'IA2.2.1',
    ('IA2.2.3', 3): 'IA2.2.2', ('IA2.2.3', 4): 'IA2.2.2',
    ('IA2.3.3', 0): 'IA2.3.1', ('IA2.3.3', 1): 'IA2.3.1', ('IA2.3.3', 2): 'IA2.3.1', ('IA2.3.3', 4): 'IA2.3.1',
    ('IA2.3.3', 5): 'IA2.3.1', ('IA2.3.3', 3): 'IA2.3.2',
    ('IA3.1.3', 0): 'IA3.1.1', ('IA3.1.3', 1): 'IA3.1.2', ('IA3.1.3', 4): 'IA3.1.2', ('IA3.1.3', 5): 'IA3.1.2',
    ('IA3.2.3', 0): 'IA3.2.1', ('IA3.2.3', 2): 'IA3.2.2',
    ('IA3.3.3', 0): 'IA3.3.1', ('IA3.3.3', 4): 'IA3.3.1', ('IA3.3.3', 1): 'IA3.3.2', ('IA3.3.3', 2): 'IA3.3.2',
    ('IA4.1.3', 0): 'IA4.1.1', ('IA4.1.3', 1): 'IA4.1.1', ('IA4.1.3', 2): 'IA4.1.1', ('IA4.1.3', 3): 'IA4.1.1',
    ('IA4.1.3', 5): 'IA4.1.1',
    ('IA4.2.3', 0): 'IA4.2.1', ('IA4.2.3', 1): 'IA4.2.2', ('IA4.2.3', 3): 'IA4.2.2', ('IA4.2.3', 4): 'IA4.2.2',
    ('IA4.3.3', 4): 'IA4.3.2',
}
