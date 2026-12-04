"""Chapitre 5 d'intelligence artificielle (déployer un site via GitHub et Render) : glossaire et mises en
pratique corrigées (une par section, en fin de section), en français et en anglais, structures parallèles."""

GL_FR = [
    ('github', 'GitHub', 'GitHub', ['GitHub'], 'IA5.1.1',
     'Site web qui héberge des dépôts Git, publics ou privés, et leur ajoute des outils de collaboration, d’automatisation (GitHub Actions) et de publication (releases). C’est un service distinct de Git, le logiciel qui enregistre l’historique du projet.'),
    ('depot-git', 'Dépôt (repository)', 'repository', ['dépôt distant', 'dépôts distants'], 'IA5.1.1',
     'Dossier d’un projet accompagné de l’historique complet de ses modifications, enregistrées sous forme de commits. Le dépôt local se trouve sur la machine de travail ; le dépôt distant, sur GitHub, reçoit les commits par git push.'),
    ('github-actions', 'GitHub Actions', 'GitHub Actions', ['GitHub Actions'], 'IA5.1.2',
     'Service d’automatisation de GitHub, qui exécute des workflows sur des ordinateurs temporaires (runners), selon un horaire, à la demande ou à chaque envoi de code. Il est gratuit avec les runners standards pour les dépôts publics.'),
    ('render', 'Render', 'Render', ['service Render', 'services Render'], 'IA5.1.3',
     'Hébergeur qui exécute des services web à partir d’un dépôt GitHub et les redéploie à chaque commit. Son offre gratuite met le service en veille après quinze minutes sans visite et efface ses fichiers à chaque redémarrage.'),
    ('blueprint', 'Blueprint (render.yaml)', 'Blueprint (render.yaml)', ['Blueprint'], 'IA5.3.3',
     'Plan de déploiement écrit dans un fichier render.yaml à la racine du dépôt : type de service, offre, commandes de construction et de démarrage, page de santé et variables d’environnement, les secrets étant marqués sync: false.'),
    ('jeton-acces', 'Jeton d’accès personnel', 'personal access token', ['jeton d’accès personnel', "jeton d'accès personnel", 'jetons d’accès personnels'], 'IA5.2.3',
     'Chaîne de caractères qui remplace le mot de passe d’un compte GitHub pour un programme. Un jeton à granularité fine est limité à certains dépôts, à certaines permissions et à une durée ; c’est un secret, qui se révoque immédiatement en cas de fuite.'),
    ('variable-environnement', 'Variable d’environnement', 'environment variable', ['variable d’environnement', "variable d'environnement", 'variables d’environnement', "variables d'environnement"], 'IA5.2.3',
     'Réglage transmis à un programme par le système qui l’exécute, et non écrit dans son code. On y place ce qui change d’un environnement à l’autre (machine locale, robot, hébergeur) et les secrets.'),
]
GL_EN = [
    ('github', 'GitHub', 'GitHub', ['GitHub'], 'IA5.1.1',
     'Website that hosts Git repositories, public or private, and adds tools for collaboration, automation (GitHub Actions) and publication (releases). It is a service distinct from Git, the software that records the project’s history.'),
    ('depot-git', 'Repository', 'repository', ['remote repository', 'remote repositories'], 'IA5.1.1',
     'Folder of a project together with the complete history of its changes, recorded as commits. The local repository is on the working machine; the remote repository, on GitHub, receives commits through git push.'),
    ('github-actions', 'GitHub Actions', 'GitHub Actions', ['GitHub Actions'], 'IA5.1.2',
     'GitHub’s automation service, which runs workflows on temporary computers (runners), on a schedule, on demand or on each code push. It is free with standard runners for public repositories.'),
    ('render', 'Render', 'Render', ['Render service', 'Render services'], 'IA5.1.3',
     'Host that runs web services from a GitHub repository and redeploys them on each commit. Its free plan spins the service down after fifteen minutes without visits and erases its files on each restart.'),
    ('blueprint', 'Blueprint (render.yaml)', 'Blueprint (render.yaml)', ['Blueprint'], 'IA5.3.3',
     'Deployment plan written in a render.yaml file at the root of the repository: service type, plan, build and start commands, health page and environment variables, secrets being marked sync: false.'),
    ('jeton-acces', 'Personal access token', 'personal access token', ['personal access token', 'personal access token', 'personal access tokens'], 'IA5.2.3',
     'String of characters that replaces a GitHub account’s password for a program. A fine-grained token is limited to certain repositories, certain permissions and a lifetime; it is a secret, to be revoked immediately if it leaks.'),
    ('variable-environnement', 'Environment variable', 'environment variable', ['environment variable', 'environment variable', 'environment variables', 'environment variables'], 'IA5.2.3',
     'Setting passed to a program by the system that runs it, rather than written in its code. It holds what changes from one environment to another (local machine, robot, host) and the secrets.'),
]

FIN, TITRES = {}, {}
FIN_EN, TITRES_EN = {}, {}

FIN['IA5.1.3'] = [(
    r"""Une association souhaite mettre en ligne gratuitement un tableau de bord qui récupère chaque heure des mesures publiques de qualité de l'air, les agrège et les affiche.

(a) Répartir le travail entre GitHub Actions et Render, en justifiant ce choix par les contraintes des offres gratuites.

(b) Où conserver les données agrégées entre deux passages du robot, et pourquoi pas sur Render ?

(c) Quelles conséquences le recours gratuit à GitHub Actions a-t-il sur le dépôt et sur son contenu ?""",
    r"""(a) GitHub Actions effectue le travail régulier : un workflow programmé toutes les heures récupère les mesures, les agrège et publie le résultat. Render se contente de servir le tableau de bord en lecture seule. Le service gratuit de Render est en effet mis en veille après quinze minutes sans visite : il ne pourrait pas assurer une récupération horaire.

(b) Dans une release du dépôt, sous forme de fichier joint remplacé à chaque passage ; le site le télécharge au démarrage, puis régulièrement. Le disque de Render est éphémère : un fichier qui y serait écrit disparaîtrait au premier redémarrage ou à la première mise en veille.

(c) Le dépôt doit être public : le code, la configuration, l'historique et les fichiers des releases sont visibles de tous. Il ne doit donc contenir ni secret ni donnée personnelle, ce qui convient ici puisque les mesures sont publiques.""")]
TITRES['IA5.1.3'] = ['répartir le travail entre GitHub Actions et Render']
FIN_EN['IA5.1.3'] = [(
    r"""An association wants to put online, for free, a dashboard that retrieves public air quality measurements every hour, aggregates them and displays them.

(a) Divide the work between GitHub Actions and Render, justifying this choice by the constraints of the free plans.

(b) Where should the aggregated data be kept between two runs of the robot, and why not on Render?

(c) What consequences does the free use of GitHub Actions have for the repository and its content?""",
    r"""(a) GitHub Actions does the regular work: a workflow scheduled every hour retrieves the measurements, aggregates them and publishes the result. Render merely serves the dashboard in read-only mode. Render's free service is indeed spun down after fifteen minutes without visits: it could not ensure an hourly retrieval.

(b) In a release of the repository, as an attached file replaced at each run; the site downloads it at start-up, then regularly. Render's disk is ephemeral: a file written to it would disappear at the first restart or the first spin-down.

(c) The repository must be public: the code, the configuration, the history and the release files are visible to everyone. It must therefore contain neither secrets nor personal data, which is fine here since the measurements are public.""")]
TITRES_EN['IA5.1.3'] = ['dividing the work between GitHub Actions and Render']

FIN['IA5.2.3'] = [(
    r"""Avant un premier déploiement, on relit le fichier app/config.py et la commande de démarrage d'un projet :

```
# app/config.py
JETON_GITHUB = "github_pat_11AB..."      # jeton complet
DOSSIER_DONNEES = "/Users/camille/projet/donnees"

# Commande de démarrage prévue sur Render
uvicorn app.main:app --port 8000
```

(a) Relever les trois problèmes que pose ce projet pour un déploiement sur Render.

(b) Proposer une version corrigée du fichier et de la commande.

(c) Écrire un test qui vérifie que la page de santé /healthz répond.""",
    r"""(a) Le jeton est écrit dans le code : publié, il serait lisible par tous et resterait dans l'historique. Le dossier des données est un chemin propre à la machine du développeur, qui n'existe pas chez l'hébergeur. La commande de démarrage écoute sur 127.0.0.1 et sur le port 8000, alors que Render attend 0.0.0.0 et le port fourni par la variable PORT : le déploiement échouerait faute de port ouvert.

(b) On lit la configuration dans les variables d'environnement, sans valeur par défaut pour le secret, et l'on reprend l'adresse et le port attendus. Le jeton déjà écrit doit en outre être révoqué et remplacé, puisqu'il figure dans l'historique.

```
# app/config.py
import os
JETON_GITHUB = os.environ.get("JETON_GITHUB")              # saisi dans Render
DOSSIER_DONNEES = os.environ.get("DOSSIER_DONNEES", "var")

# Commande de démarrage
python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

(c) Avec le client de test de FastAPI :

```
from fastapi.testclient import TestClient
from app.main import app

def test_sante():
    assert TestClient(app).get("/healthz").status_code == 200
```""")]
TITRES['IA5.2.3'] = ['préparer la configuration d\'un projet avant son déploiement']
FIN_EN['IA5.2.3'] = [(
    r"""Before a first deployment, one rereads the file app/config.py and the start command of a project:

```
# app/config.py
GITHUB_TOKEN = "github_pat_11AB..."      # full token
DATA_FOLDER = "/Users/camille/project/data"

# Start command planned on Render
uvicorn app.main:app --port 8000
```

(a) Identify the three problems this project raises for a deployment on Render.

(b) Propose a corrected version of the file and of the command.

(c) Write a test that checks that the health page /healthz responds.""",
    r"""(a) The token is written in the code: once published, it would be readable by everyone and would remain in the history. The data folder is a path specific to the developer's machine, which does not exist on the host. The start command listens on 127.0.0.1 and on port 8000, whereas Render expects 0.0.0.0 and the port provided by the PORT variable: the deployment would fail for lack of an open port.

(b) The configuration is read from environment variables, with no default value for the secret, and the expected address and port are used. The token already written must also be revoked and replaced, since it is in the history.

```
# app/config.py
import os
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")               # entered in Render
DATA_FOLDER = os.environ.get("DATA_FOLDER", "var")

# Start command
python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

(c) With FastAPI's test client:

```
from fastapi.testclient import TestClient
from app.main import app

def test_health():
    assert TestClient(app).get("/healthz").status_code == 200
```""")]
TITRES_EN['IA5.2.3'] = ['preparing a project’s configuration before deployment']

FIN['IA5.3.3'] = [(
    r"""On reprend le tableau de bord de la qualité de l'air. Le script python -m app.collecte écrit le fichier var/mesures.json.

(a) Écrire le workflow qui lance ce script chaque heure, à la septième minute, et à la demande, puis publie le fichier dans la release nommée data.

(b) Écrire le render.yaml d'un service gratuit qui sert le site, sachant que l'application lit le nom du dépôt dans la variable DEPOT_GITHUB.

(c) Indiquer l'ordre dans lequel réaliser les opérations, du premier envoi du code à la vérification du site.""",
    r"""(a) Le workflow déclare ses deux déclencheurs et le droit d'écrire dans le dépôt :

```
name: Collecte
on:
  schedule:
    - cron: "7 * * * *"        # chaque heure, à la septième minute (UTC)
  workflow_dispatch:
permissions:
  contents: write
jobs:
  collecte:
    runs-on: ubuntu-latest
    env:
      GH_TOKEN: ${{ github.token }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11" }
      - run: pip install -r requirements.txt
      - run: python -m app.collecte
      - run: |
          gh release view data > /dev/null 2>&1 || gh release create data --title "Données" --notes "Mesures"
          gh release upload data var/mesures.json --clobber
```

(b) Le nom du dépôt n'est pas secret, mais il change d'une copie à l'autre : on le fait demander à la création.

```
services:
  - type: web
    name: qualite-air
    runtime: python
    plan: free
    branch: main
    buildCommand: pip install -r requirements.txt
    startCommand: python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
    healthCheckPath: /healthz
    envVars:
      - key: PYTHON_VERSION
        value: "3.11.9"
      - key: DEPOT_GITHUB
        sync: false
```

(c) Publier le code sur GitHub ; lancer le workflow à la main avec Run workflow et vérifier que la release data contient mesures.json ; créer le service Render par New, puis Blueprint, en saisissant DEPOT_GITHUB ; suivre les journaux jusqu'à l'état Live ; ouvrir l'adresse du site et sa page de santé.""")]
TITRES['IA5.3.3'] = ['écrire un workflow et un Blueprint']
FIN_EN['IA5.3.3'] = [(
    r"""We return to the air quality dashboard. The script python -m app.collecte writes the file var/mesures.json.

(a) Write the workflow that runs this script every hour, at the seventh minute, and on demand, then publishes the file in the release named data.

(b) Write the render.yaml of a free service that serves the site, given that the application reads the repository name from the DEPOT_GITHUB variable.

(c) State the order in which to carry out the operations, from the first code push to checking the site.""",
    r"""(a) The workflow declares its two triggers and the right to write to the repository:

```
name: Collection
on:
  schedule:
    - cron: "7 * * * *"        # every hour, at the seventh minute (UTC)
  workflow_dispatch:
permissions:
  contents: write
jobs:
  collecte:
    runs-on: ubuntu-latest
    env:
      GH_TOKEN: ${{ github.token }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11" }
      - run: pip install -r requirements.txt
      - run: python -m app.collecte
      - run: |
          gh release view data > /dev/null 2>&1 || gh release create data --title "Data" --notes "Measurements"
          gh release upload data var/mesures.json --clobber
```

(b) The repository name is not secret, but it changes from one copy to another: it is requested at creation.

```
services:
  - type: web
    name: air-quality
    runtime: python
    plan: free
    branch: main
    buildCommand: pip install -r requirements.txt
    startCommand: python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
    healthCheckPath: /healthz
    envVars:
      - key: PYTHON_VERSION
        value: "3.11.9"
      - key: DEPOT_GITHUB
        sync: false
```

(c) Publish the code on GitHub; run the workflow by hand with Run workflow and check that the data release contains mesures.json; create the Render service through New, then Blueprint, entering DEPOT_GITHUB; follow the logs until the Live status; open the site's address and its health page.""")]
TITRES_EN['IA5.3.3'] = ['writing a workflow and a Blueprint']

FIN['IA5.4.3'] = [(
    r"""Un site déployé selon l'architecture du chapitre fonctionne depuis un an. Un matin, l'accueil affiche « Aucune donnée », et les journaux de Render contiennent la ligne : sync: HTTP 401 Unauthorized.

(a) Appliquer la méthode en quatre réflexes pour localiser la panne et en trouver la cause.

(b) Corriger la panne, et indiquer comment éviter qu'elle se reproduise.

(c) Le site doit désormais servir de référence à plusieurs services d'une collectivité, qui exigent une disponibilité permanente et un dépôt privé. Que recommander ?""",
    r"""(a) Le message, lu en entier, signale un refus d'authentification (401) lors du téléchargement de la base. La panne est localisée entre Render et GitHub : le robot peut être vert et la release à jour, c'est le site qui ne parvient pas à s'identifier. Ce qui a changé depuis que tout fonctionnait : le temps, et l'expiration probable du jeton, créé pour un an.

(b) On crée un nouveau jeton à granularité fine, limité au dépôt, avec les mêmes permissions et une nouvelle date d'expiration, puis on le remplace dans l'onglet Environment du service Render, qui redémarre ; on vérifie ensuite que l'accueil affiche de nouveau les données. Pour éviter la récidive, on inscrit la date d'expiration du nouveau jeton dans un agenda, avec un rappel quelques semaines avant.

(c) Une offre payante sur un serveur unique doté d'un disque permanent : plus de mise en veille, une base conservée sur le serveur, une collecte régulière effectuée par le service lui-même, et un dépôt qui peut redevenir privé puisqu'on ne dépend plus de la gratuité de GitHub Actions. Le coût, de quelques dollars par mois, est modeste au regard de la fiabilité exigée.""")]
TITRES['IA5.4.3'] = ['diagnostiquer une panne et choisir une offre']
FIN_EN['IA5.4.3'] = [(
    r"""A site deployed according to the chapter's architecture has been running for a year. One morning, the home page displays “No data”, and Render's logs contain the line: sync: HTTP 401 Unauthorized.

(a) Apply the four-reflex method to locate the failure and find its cause.

(b) Fix the failure, and state how to prevent it from happening again.

(c) The site must now serve as a reference for several departments of a local authority, which require permanent availability and a private repository. What should be recommended?""",
    r"""(a) The message, read in full, reports an authentication refusal (401) when downloading the database. The failure is located between Render and GitHub: the robot may be green and the release up to date; it is the site that cannot authenticate. What has changed since everything worked: time, and the probable expiry of the token, created for one year.

(b) Create a new fine-grained token, limited to the repository, with the same permissions and a new expiry date, then replace it in the Environment tab of the Render service, which restarts; then check that the home page displays the data again. To prevent a recurrence, record the new token's expiry date in a calendar, with a reminder a few weeks before.

(c) A paid plan on a single server with a persistent disk: no more spin-down, a database kept on the server, regular collection carried out by the service itself, and a repository that can become private again since it no longer depends on free GitHub Actions. The cost, a few dollars a month, is modest given the reliability required.""")]
TITRES_EN['IA5.4.3'] = ['diagnosing a failure and choosing a plan']
