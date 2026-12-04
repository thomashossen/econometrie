"""Intelligence artificielle : les trois « mises en pratique » du LaTeX (sections 4.1 à 4.3), rédigées
en exercices corrigés de fin de page (même format que exercices_fin.FIN ; le code est placé entre ```).
Elles sont ajoutées à exercices_fin.FIN et leurs titres à exercices_titres.TITRES."""

FIN = {}
TITRES = {}

FIN['IA4.1.3'] = [(
    r"""Une association reçoit chaque semaine des dizaines de courriels de bénévoles signalant des problèmes matériels. On souhaite, à partir du texte brut d'un courriel :

(a) Construire une invite structurée qui en extrait l'objet, l'urgence et le lieu sous un format exploitable.

(b) Esquisser une chaîne à deux maillons qui rédige ensuite une réponse adaptée et bienveillante au bénévole.

(c) Préparer le fichier .env.example du futur outil, sachant qu'il appellera un modèle et écrira dans une base de données.""",
    r"""(a) L'invite renseigne le rôle, la tâche, un format de sortie strict et un exemple :

```
[Rôle]    Tu es assistant de traitement des signalements.
[Tâche]   Extrais l'objet, l'urgence (faible, moyenne ou haute) et le lieu.
[Format]  Renvoie exactement : objet | urgence | lieu, et rien d'autre.
[Exemple] « La chaudière du local B est en panne » -> Chauffage | haute | Local B
Courriel : <<< texte brut >>>
```

(b) Le premier maillon produit la fiche du signalement, le second rédige la réponse à partir de cette fiche :

```
fiche = appeler_modele("Invite (a) ci-dessus\n" + courriel)
reponse = appeler_modele(
    "À partir de cette fiche, rédige une réponse brève, claire et "
    "bienveillante au bénévole, sans stéréotype :\n" + fiche)
```

(c) Le fichier d'exemple liste les secrets attendus, sans aucune valeur réelle ; on le copie sous le nom .env pour le renseigner localement :

```
CLE_API_MODELE=
BASE_URL=
BASE_UTILISATEUR=
BASE_MOT_DE_PASSE=
MODELE_PAR_DEFAUT=modele-economique
```

Cet exercice réunit les trois acquis de la section : structurer une invite vers un format exploitable, enchaîner les invites pour décomposer la tâche, et préparer la gestion des secrets avant même d'écrire la première ligne de l'application. Le format strict du maillon (a), trois champs séparés par une barre verticale, anticipe le traitement par programme de la section 4.2 : une invite bien conçue prépare déjà son intégration.""")]
TITRES['IA4.1.3'] = ['trier les signalements d’une association avec une chaîne d’invites']

FIN['IA4.2.3'] = [(
    r"""On repart du projet assistant-documentaire de la section 4.2.

(a) Mettre en place l'environnement virtuel et la structure de dossiers.

(b) Écrire une dorsale minimale qui sert une page et expose un point d'entrée /echo renvoyant la question reçue en majuscules, afin de vérifier la circulation entre façade et dorsale avant tout appel de modèle.

(c) Versionner le tout avec un fichier .gitignore correct.""",
    r"""(a) On crée et l'on active l'environnement, on installe les dépendances, on les fige et l'on crée les dossiers :

```
python -m venv .venv && source .venv/bin/activate
pip install fastapi uvicorn && pip freeze > requirements.txt
mkdir api frontend
```

(b) Le fichier api/serveur.py sert la page d'accueil et renvoie la question reçue en majuscules :

```
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

class Q(BaseModel):
    texte: str

@app.get("/")
def accueil():
    return FileResponse("frontend/index.html")

@app.post("/echo")
def echo(q: Q):
    return {"reponse": q.texte.upper()}   # vérifie l'aller-retour façade <-> dorsale
```

On lance le serveur par uvicorn api.serveur:app --reload, puis on ouvre l'adresse http://localhost:8000 dans le navigateur.

(c) Le fichier .gitignore exclut l'environnement virtuel, les secrets et les fichiers temporaires :

```
.venv/
.env
__pycache__/
```

En remplaçant l'écho par l'appel au modèle écrit en sous-section 4.2.3, on obtient un assistant fonctionnel : la dorsale reçoit la question, récupère le contexte documentaire, sollicite le modèle à température basse et renvoie la réponse. Vérifier d'abord la plomberie avec un écho trivial, brancher le modèle ensuite : cette progression isole les sources d'erreur.""")]
TITRES['IA4.2.3'] = ['une dorsale minimale qui renvoie l’écho de la question']

FIN['IA4.3.3'] = [(
    r"""On souhaite doter l'assistant documentaire d'une capacité d'action.

(a) Décrire en trois lignes la boucle penser-agir-observer appliquée à la question « Combien de jours de congés me reste-t-il, d'après le règlement ? », qui suppose à la fois de consulter un document et d'effectuer un calcul.

(b) Définir, en pseudo-code, les deux outils nécessaires et le registre qui les associe à leur nom.

(c) Indiquer le garde-fou qui empêche la boucle de tourner indéfiniment, et estimer l'effet d'un second outil sur le coût d'une requête.

(d) Justifier en une phrase le choix entre un enchaînement fixe et un agent pour cette tâche.""",
    r"""(a) Penser : il faut la règle d'acquisition des congés, qui se trouve dans le règlement, puis un calcul. Agir : appeler l'outil rechercher_documents avec la requête « règles de congés », qui renvoie le passage du règlement. Observer : 25 jours acquis et 11 jours pris ; appeler l'outil calculer avec « 25 - 11 », qui renvoie 14, et répondre « Il vous reste 14 jours ».

(b) Les deux outils sont des fonctions Python ; le registre associe à chaque nom d'outil la fonction à exécuter :

```
OUTILS = {
    "rechercher_documents": rechercher_documents,   # interroge la base (RAG)
    "calculer": calculer,                           # évalue un calcul simple
}
```

(c) Le garde-fou est la borne tours_max (par exemple 5) : au-delà, on interrompt la boucle. Un second outil rallonge surtout l'invite, puisque sa description est envoyée au modèle à chaque appel, et peut ajouter un aller-retour : on compte au pire un appel de modèle de plus par requête.

(d) Le parcours varie, puisque le calcul n'est utile que si le règlement fixe un quota : un agent se justifie, là où une simple foire aux questions se contenterait d'un enchaînement fixe.""")]
TITRES['IA4.3.3'] = ['un agent qui calcule un solde de congés']
