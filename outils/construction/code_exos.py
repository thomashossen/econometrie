"""Code R, Python et commandes dans les énoncés et corrigés des exercices (décembre 2026, à la demande de
l'auteur) : comme dans le cours, le code s'affiche en police de code.

Deux écritures sont reconnues par render.paras et render.tx :
- un bloc entre ``` (plusieurs lignes), rendu en <pre> ;
- un fragment entre accents graves, `git push`, rendu en <code>, à l'abri de la typographie française
  (espaces insécables, apostrophes courbes).
Les exercices déjà écrits citent leur code dans le texte, sans accents graves : FRAGMENTS liste ces fragments,
que marquer() entoure d'accents graves avant le rendu, en français comme en anglais (le code est le même dans
les deux langues). Un nouvel exercice peut écrire directement `…`."""
import re

FRAGMENTS = [
    # économétrie appliquée 1.1.1 : commandes R et Python
    'x <- c(2, 4, 6)', 'x[2]', 'x[1]', 'length(c(x, 1:3))', 'x = np.array([2, 4, 6])',
    'len(np.concatenate([x, np.arange(1, 4)]))', 'seq(from = 1, to = 2, by = 0.25)',
    'np.arange(1, 2.25, 0.25)', 'np.arange(1, 2, 0.25)', 'np.arange(1, 4)', '1:3',
    # économétrie appliquée 1.1.2 : dplyr et pandas
    'ventes %>% filter(montant > 100)', 'ventes[ventes["montant"] > 100]',
    # économétrie appliquée 1.2.2 : régression log-log
    'reg <- lm(log(Y) ~ log(X), data = db)', 'summary(reg)',
    'reg = smf.ols("np.log(Y) ~ np.log(X)", data=db).fit()', 'print(reg.summary())',
    # bibliothèques et programmes cités
    'numpy', 'pandas', 'dplyr', 'statsmodels', 'fastapi', 'uvicorn',
    # intelligence artificielle 3.1.4 : relire une fonction
    'def moyenne(notes): return sum(notes) / len(notes)', 'return sum(notes) / len(notes) if notes else None',
    # intelligence artificielle 3.3.4 : clef d'interface de programmation
    'client = OpenAI(api_key="sk-abc123...")', 'os.environ["OPENAI_API_KEY"]',
    # environnement, dépendances et fichiers d'un projet
    'python3 -m venv .venv', 'source .venv/bin/activate', 'pip install fastapi uvicorn',
    'pip freeze > requirements.txt', 'pip install -r requirements.txt', 'fastapi==0.115.0',
    '.env.example', '.env', '.venv/', '.venv', '.gitignore', 'requirements.txt', 'README.md',
    'api/serveur.py', 'app/main.py', 'app/config.py', 'main.py', 'index.html', 'style.css', 'test_main.py',
    'logo.png', 'templates/index.html', 'static/style.css', 'static/logo.png', 'tests/test_main.py',
    'data/cache.json', 'var/mesures.json', 'mesures.json', 'render.yaml',
    # serveur et adresses
    'uvicorn api.serveur:app --reload', 'uvicorn app.main:app --host 0.0.0.0 --port $PORT', 'uvicorn app.main:app',
    'python -m app.collecte', 'http://localhost:8000', '127.0.0.1', '0.0.0.0', '/echo', '/sante', '/healthz',
    '{"statut": "ok"}', 'PORT', 'DEPOT_GITHUB',
    # Git
    'git add main.py', 'git commit -m "Ajoute la route de question"', 'git commit -m "Premier commit"',
    'git branch -M main', 'git remote add origin https://github.com/utilisateur/projet.git',
    'https://github.com/utilisateur/projet.git', 'git push -u origin main', 'git revert HEAD',
    'git switch -c nouvelle-fonction', 'git init', 'git add .', 'git commit', 'git push', 'git add',
]

# le plus long d'abord ; un fragment n'est reconnu ni au milieu d'un mot ni collé à un autre fragment de code
_RE = re.compile('|'.join(
    r'(?<![\w`./-])' + re.escape(f) + (r'(?![\w`/-]|\.\w)' if re.match(r'[\w/.]', f[-1]) else r'(?!`)')
    for f in sorted(FRAGMENTS, key=len, reverse=True)))


def marquer(texte):
    """Entoure d'accents graves les fragments de code connus d'un texte d'exercice, hors formules et hors
    fragments déjà marqués."""
    morceaux = re.split(r'(\\\(.*?\\\)|\\\[.*?\\\]|`[^`\n]*`)', texte, flags=re.S)
    for k in range(0, len(morceaux), 2):
        morceaux[k] = _RE.sub(lambda m: '`%s`' % m.group(0), morceaux[k])
    return ''.join(morceaux)
