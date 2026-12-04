"""Cours d'intelligence artificielle : pages aérées.

1. Chaque page reçoit des parties numérotées (\\subsubsection), placées avant les paragraphes repérés
   par le début de leur texte (TITRES : page -> [(début du paragraphe, titre français, titre anglais)]).
2. Les paragraphes trop longs sont coupés en paragraphes plus courts, entre deux phrases. Les coupures
   sont calculées une fois pour toutes par ia_parties_trad.py (qui écrit aussi leurs traductions dans
   i18n/en/ia-parties.txt) et lues ici dans ia_parties.json : la page française et la page anglaise
   restent ainsi alignées.
"""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, 'i18n'))
import decoupe as D  # noqa: E402

TITRES = {
    'B.1.1': [("Quels sont les déterminants du développement du langage", "Le langage, de l'enfant à la machine", 'Language, from the child to the machine')],
    'B.1.2': [("Les émotions jouent ainsi un rôle fondamental", 'Le rôle des émotions', 'The role of emotions')],
    'B.1.3': [("Avant d'apprendre à choisir", "L'intelligence artificielle, un champ de recherche", 'Artificial intelligence, a field of research'),
              ("C'est ce second paradigme que recouvre", "L'apprentissage automatique", 'Machine learning'),
              ("Le traitement automatique du langage naturel", 'Le traitement automatique du langage', 'Natural language processing'),
              ("Reste alors à distinguer, au sein même", "L'IA générative", 'Generative AI')],
    'IA2.1.1': [("Le paysage des modèles génératifs accessibles", 'Les grands fournisseurs et leurs familles de modèles', 'The main providers and their model families'),
                ("Au-delà de leur appartenance à une famille", 'Les modalités traitées', 'The modalities handled'),
                ("Une ligne de partage fondamentale", 'Modèles propriétaires et modèles à poids ouverts', 'Proprietary and open-weight models')],
    'IA2.1.2': [("C'est dans la confrontation à des tâches concrètes", 'Rédaction et raisonnement', 'Writing and reasoning'),
                ("Par suite, la recherche d'information", "La recherche d'information", 'Information retrieval'),
                ("Enfin, le traitement de l'image", "Le traitement de l'image", 'Image processing'),
                ("focus[l'universalité de la notion de token]", 'Les tokens, unité commune du texte et de l’image', 'Tokens, a common unit for text and images')],
    'IA2.1.3': [("La production de code est devenue", 'Écrire et corriger du code avec un assistant', 'Writing and correcting code with an assistant'),
                ("Une seconde modalité du développement assisté", "L'assistant intégré à l'environnement de développement", 'The assistant built into the development environment'),
                ("Un troisième front du développement assisté", 'Les assistants des outils bureautiques', 'Assistants in office tools')],
    'IA2.2.1': [("Comprendre comment l'on paie un modèle", "L'abonnement forfaitaire", 'Flat-rate subscriptions'),
                ("Pour les développeurs et les usages automatisés", "La facturation à l'usage", 'Pay-per-use billing'),
                ("Choisir judicieusement entre abonnement", "Choisir entre abonnement et facturation à l'usage", 'Choosing between subscription and pay-per-use')],
    'IA2.2.2': [("Au-delà du seul prix, les fournisseurs distinguent", "Ce qu'apportent les comptes d'entreprise", 'What business accounts provide'),
                ("La question la plus sensible, et souvent la plus mal comprise", 'Le sort des données soumises au modèle', 'What happens to the data submitted to the model'),
                ("Le traitement de données personnelles par un modèle génératif", 'Le cadre du RGPD', 'The GDPR framework')],
    'IA2.2.3': [("Le choix du modèle pour une requête donnée", 'Évaluer la complexité de la requête', 'Assessing the complexity of the request'),
                ("Tout choix de modèle procède en définitive", 'Qualité, coût et latence', 'Quality, cost and latency'),
                ("Pour rendre ces principes directement opérationnels", 'Une grille de décision', 'A decision grid')],
    'IA2.3.1': [("La génération d'un texte par un modèle de langage", 'La température', 'Temperature'),
                ("Le top-p, aussi appelé", 'Le top-p', 'Top-p'),
                ("focus[les notions de température et de top-p]", 'Le calcul des probabilités : softmax et logits', 'Computing the probabilities: softmax and logits'),
                ("Plusieurs autres paramètres complètent", 'Les autres paramètres', 'Other parameters')],
    'IA2.3.2': [("Le mode d'accès le plus immédiat", "L'interface en ligne", 'The online interface'),
                ("L'accès à une API suppose d'abord", 'La clef API', 'The API key'),
                ("L'émission d'un premier appel en Python", 'Un premier appel en Python', 'A first call in Python')],
    'IA2.3.3': [("Le premier usage qui justifie le passage à l'API", 'Le traitement de données en masse', 'Bulk data processing'),
                ("Au-delà du traitement linéaire", 'Les agents', 'Agents'),
                ("La maîtrise technique des modèles génératifs se résume", 'Les bonnes pratiques', 'Good practices')],
    'IA3.1.1': [("La possibilité même de faire de l'IA locale", 'Les modèles à poids ouverts', 'Open-weight models'),
                ("Exécuter un modèle en local suppose", "Le moteur d'inférence", 'The inference engine'),
                ("Enfin, le paysage des modèles à poids ouverts", 'Les principales familles de modèles', 'The main model families')],
    'IA3.1.2': [("Le premier argument en faveur de l'IA locale", 'La confidentialité', 'Confidentiality'),
                ("Le deuxième argument est économique", 'Le coût', 'Cost'),
                ("Le fonctionnement hors-ligne constitue", 'Le fonctionnement hors ligne', 'Offline operation'),
                ("Au-delà de la confidentialité et du coût", 'La souveraineté numérique', 'Digital sovereignty')],
    'IA3.1.3': [("La faisabilité d'une installation locale", 'La mémoire, ressource déterminante', 'Memory, the decisive resource'),
                ("Si des modèles de plusieurs milliards de paramètres", 'La quantification', 'Quantisation'),
                ("Pour décider quel modèle une machine peut faire tourner", 'Estimer la mémoire requise', 'Estimating the memory required')],
    'IA3.2.1': [("Ollama est un logiciel libre", 'Installer Ollama', 'Installing Ollama'),
                ("Une fois Ollama installé", 'Les commandes essentielles', 'The essential commands'),
                ("Au-delà de l'exécution des modèles standard", 'Personnaliser un modèle', 'Customising a model')],
    'IA3.2.2': [("L'usage en ligne de commande, s'il convient", 'Open WebUI', 'Open WebUI'),
                ("À côté d'Open WebUI", 'Les applications de bureau', 'Desktop applications')],
    'IA3.2.3': [("Les interfaces graphiques conviennent à l'usage quotidien", "L'API locale d'Ollama", "Ollama's local API"),
                ("Une fois l'API comprise", 'Appeler une IA locale en Python', 'Calling a local AI from Python'),
                ("Ces trois voies reposent toutes sur Ollama", 'Utiliser directement llama.cpp', 'Using llama.cpp directly')],
    'IA3.3.1': [("Un modèle de langage ne connaît que ce que ses poids", 'Le principe de la génération augmentée', 'The principle of retrieval-augmented generation'),
                ("La mise en uvre locale d'un système RAG", 'Mettre en œuvre un RAG local', 'Implementing a local RAG'),
                ("Si le RAG améliore la fiabilité des réponses", 'Les limites du RAG', 'The limits of RAG')],
    'IA3.3.2': [("Le levier d'adaptation le plus immédiat", "L'ingénierie de l'invite", 'Prompt engineering'),
                ("Lorsque le prompt et le RAG ne suffisent pas", "L'ajustement fin", 'Fine-tuning'),
                ("Les usages les plus avancés transforment le modèle", "L'appel d'outils", 'Tool calling')],
    'IA3.3.3': [("L'IA locale supprime le risque lié", 'La sécurité du poste', 'Securing the machine'),
                ("En outre, le traitement de données personnelles par une IA locale", 'Le RGPD', 'The GDPR'),
                ("Enfin, les modèles de langage, fussent-ils locaux", 'Les hallucinations', 'Hallucinations')],
    'IA4.1.1': [("Une invite (prompt) bien construite", "Les cinq composants d'une invite", 'The five components of a prompt'),
                ("focus[le méta-prompting", 'Le méta-prompting', 'Meta-prompting'),
                ("Lorsqu'une tâche est trop complexe pour être traitée", "La chaîne d'invites", 'Prompt chaining'),
                ("Ainsi, une réponse rarement satisfaisante", 'Améliorer une réponse par itération', 'Improving a response through iteration')],
    'IA4.1.2': [("Produire un contenu n'est que la moitié", 'Adapter le registre et le format', 'Adapting the register and the format'),
                ("En particulier, l'inclusivité d'un contenu", "L'inclusivité", 'Inclusiveness'),
                ("Naturellement, répéter à chaque requête", 'La consigne système', 'The system prompt')],
    'IA4.1.3': [("Dès que l'on quitte le simple dialogue en ligne", 'Séparer les secrets du code', 'Keeping secrets out of the code'),
                ("La convention la plus répandue pour appliquer la règle", "Le fichier d'environnement", 'The environment file'),
                ("Le fichier d'environnement protège les secrets", 'Chiffrer un fichier sensible', 'Encrypting a sensitive file')],
    'IA4.2.1': [("Avant d'écrire la moindre ligne de code utile", 'Python et le terminal', 'Python and the terminal'),
                ("Un projet Python s'appuie presque toujours", 'Les environnements virtuels', 'Virtual environments'),
                ("Naturellement, un projet réduit à un unique fichier", 'Organiser un projet', 'Organising a project')],
    'IA4.2.2': [("Toute application interactive distingue deux mondes", 'Façade et dorsale', 'Frontend and backend'),
                ("Le versionnement (version control)", 'Versionner avec Git', 'Version control with Git'),
                ("Pour qu'une application soit interactive, sa dorsale", 'Une dorsale avec FastAPI', 'A backend with FastAPI')],
    'IA4.2.3': [("Il reste à donner vie à l'application", 'Appeler un modèle depuis la dorsale', 'Calling a model from the backend'),
                ("La génération augmentée par récupération, présentée", 'Découper un document en fragments', 'Splitting a document into chunks'),
                ("Toutefois, un programme qui émet de nombreuses requêtes", 'Limites de débit et réponses structurées', 'Rate limits and structured responses')],
    'IA4.3.1': [("Un assistant répond à une question", 'Assistant et agent', 'Assistant and agent'),
                ("N8N est un logiciel libre d'orchestration", "L'orchestration avec N8N", 'Orchestration with N8N'),
                ("On peut à présent esquisser, dans N8N", 'Un assistant documentaire', 'A document assistant')],
    'IA4.3.2': [("L'agent construit en local, reste à le rendre accessible", 'Déployer gratuitement', 'Deploying for free'),
                ("Le coût d'un agent fondé sur un modèle", "Le coût d'un agent", 'The cost of an agent'),
                ("L'autonomie d'un agent, qui fait sa puissance", 'Superviser un agent', 'Supervising an agent')],
    'IA4.3.3': [("L'agent documentaire bâti jusqu'ici", 'La boucle penser, agir, observer', 'The think, act, observe loop'),
                ("Décrire un outil pour le modèle suppose", 'Décrire les outils', 'Describing tools'),
                ("Au-delà de la boucle élémentaire, quelques motifs", 'Planification et systèmes multi-agents', 'Planning and multi-agent systems'),
                ("focus[Power Automate", 'Power Automate', 'Power Automate')],
    'IA4.4': [("Le parcours accompli a délibérément suivi", 'Le parcours accompli', 'The path travelled'),
              ("De ce parcours se dégage un petit nombre de principes", 'Des principes transversaux', 'Cross-cutting principles'),
              ("Au-delà de ces principes, le cours visait", 'Trois compétences', 'Three skills'),
              ("Reste une lucidité à cultiver", 'Une lucidité à cultiver', 'A lucidity to cultivate')],
}


def normaliser(t):
    """Texte comparable d'un début de paragraphe : sans commandes LaTeX, accolades ni espaces multiples."""
    t = re.sub(r'\\[a-zA-Z]+\{?|[{}]', '', t)
    return re.sub(r'\s+', ' ', t).strip()


FIN_PHRASE = re.compile(r'(?<=[.!?])(?:\u00a0»)?\s+(?=[A-ZÀÂÉÈÊÎÔÛÇ«⟨])')


def phrases(m):
    """Découpe un texte masqué en phrases (hors accolades), en gardant les séparateurs dans la phrase."""
    out, pos = [], 0
    for x in FIN_PHRASE.finditer(m):
        avant = m[:x.start()]
        if avant.count('{') != avant.count('}'):
            continue
        if re.search(r'(?:\b(?:p|etc|cf|ex|M|Mme|vol|éd|dir|fig|al)\.|\b[A-Z]\.)$', avant):
            continue
        out.append(m[pos:x.end()])
        pos = x.end()
    out.append(m[pos:])
    return out


_COUPES = None


def coupes():
    global _COUPES
    if _COUPES is None:
        f = os.path.join(ICI, 'ia_parties.json')
        _COUPES = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    return _COUPES


def couper(u, indices):
    """Paragraphe u (texte brut) coupé avant les phrases d'indices donnés (texte masqué demasqué)."""
    m, j = D.masquer_brut(u)
    ph = phrases(m)
    morceaux, cur = [], ''
    for i, p in enumerate(ph):
        if i in indices and cur:
            morceaux.append(cur)
            cur = ''
        cur += p
    morceaux.append(cur)
    tete = re.match(r'\s*', u).group(0)
    queue = re.search(r'\s*$', u).group(0)
    bruts = [D.demasquer(x, j).strip() for x in morceaux]
    return tete + '\n\n'.join(bruts) + queue


def restructurer(num, corps, decoupes=None):
    """Corps de la page avec ses parties numérotées et ses paragraphes coupés."""
    decoupes = coupes() if decoupes is None else decoupes
    titres = list(TITRES.get(num, []))
    out = []
    for genre, u in D.unites(corps):
        if genre == 'texte':
            n = normaliser(u)
            for t in titres:
                if n.startswith(normaliser(t[0])):
                    out.append('\\subsubsection{%s}\n\n' % t[1])
                    titres.remove(t)
                    break
            k = D.cle(u)
            if k in decoupes:
                u = couper(u, decoupes[k])
        out.append(u)
    if titres:
        print('IA : PARTIES NON PLACÉES', num, [t[0][:40] for t in titres])
    return ''.join(out)
