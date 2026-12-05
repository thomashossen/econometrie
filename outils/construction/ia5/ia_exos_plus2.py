"""Cours d'intelligence artificielle, chapitres 2 à 5 : exercices corrigés ajoutés pour le site sur les pages qui
n'en avaient pas (un par page), en français et en anglais, structures parallèles. Traductions écrites par
ia5/gen_trad.py."""

FIN, FIN_EN, TITRES, TITRES_EN = {}, {}, {}, {}


def ajoute(num, titre, titre_en, enonce, corrige, enonce_en, corrige_en):
    FIN[num] = [(enonce, corrige)]
    FIN_EN[num] = [(enonce_en, corrige_en)]
    TITRES[num] = [titre]
    TITRES_EN[num] = [titre_en]


ajoute('IA2.1.1', 'choisir entre modèle propriétaire et modèle à poids ouverts', 'choosing between a proprietary and an open-weight model',
r"""Une collectivité territoriale veut un assistant qui résume des délibérations et répond aux questions des agents. Elle hésite entre un modèle propriétaire accessible par API et un modèle à poids ouverts installé sur ses serveurs.

(a) Rappeler ce qui distingue un modèle à poids ouverts d'un modèle propriétaire.

(b) Donner deux arguments en faveur de chaque solution dans ce contexte.

(c) Les délibérations comportent des tableaux scannés. Quelle modalité le modèle doit-il traiter, et quelle conséquence cela a-t-il sur le choix ?""",
r"""(a) Le fournisseur d'un modèle à poids ouverts publie le fichier de ses paramètres : on peut le télécharger, l'exécuter sur sa propre machine et l'adapter. Un modèle propriétaire n'est accessible que par l'application ou l'API de son fournisseur, qui exécute le calcul sur ses serveurs.

(b) Pour le modèle propriétaire : des performances en général supérieures sur les tâches difficiles, et aucune infrastructure à gérer. Pour le modèle à poids ouverts : les données des agents et des administrés ne quittent pas les serveurs de la collectivité, et le coût ne dépend pas du volume de requêtes une fois le matériel acquis.

(c) Des tableaux scannés sont des images : il faut un modèle multimodal, capable de lire une image, ou une étape préalable de reconnaissance de caractères. Tous les modèles à poids ouverts ne traitent pas les images ; ce critère restreint le choix, et doit être vérifié avant de comparer les coûts.""",
r"""A local authority wants an assistant that summarises council deliberations and answers staff questions. It hesitates between a proprietary model accessed by API and an open-weight model installed on its own servers.

(a) Recall what distinguishes an open-weight model from a proprietary model.

(b) Give two arguments in favour of each solution in this context.

(c) The deliberations include scanned tables. Which modality must the model handle, and what consequence does this have on the choice?""",
r"""(a) The provider of an open-weight model publishes the file of its parameters: it can be downloaded, run on one's own machine and adapted. A proprietary model is only accessible through its provider's application or API, which runs the computation on its servers.

(b) For the proprietary model: generally better performance on difficult tasks, and no infrastructure to manage. For the open-weight model: the data of staff and citizens do not leave the authority's servers, and the cost does not depend on the volume of requests once the hardware is acquired.

(c) Scanned tables are images: a multimodal model, able to read an image, is needed, or a prior optical character recognition step. Not all open-weight models handle images; this criterion narrows the choice, and must be checked before comparing costs.""")

ajoute('IA2.1.2', 'compter les tokens et juger une recherche ancrée', 'counting tokens and judging a grounded search',
r"""Un étudiant soumet à un assistant un rapport de 40 pages, d'environ 500 mots chacune, et lui demande une synthèse de 800 mots en citant ses sources.

(a) En comptant environ 1,3 token par mot en français, estimer le nombre de tokens lus et produits.

(b) Le modèle dispose d'une fenêtre de contexte de 32 000 tokens. La requête tient-elle ? Que faire sinon ?

(c) L'assistant ajoute des références trouvées sur le web. Pourquoi faut-il les vérifier, et que gagne-t-on à une recherche ancrée sur des sources consultées ?""",
r"""(a) Le rapport compte environ \(40\times 500=20\,000\) mots, soit environ 26 000 tokens lus ; la synthèse, environ \(800\times 1{,}3\approx 1\,040\) tokens produits.

(b) Il faut ajouter la consigne et la réponse : environ 27 000 tokens, sous la limite de 32 000, mais avec peu de marge. Sinon, on découpe le rapport en parties résumées séparément, puis on synthétise les résumés, ou l'on choisit un modèle à fenêtre plus large.

(c) Un modèle peut produire des références plausibles mais inexistantes : il génère un texte vraisemblable, pas un fait vérifié. Une recherche ancrée consulte réellement des pages et cite celles qu'elle a lues : les liens sont cliquables et l'on peut contrôler que la source dit bien ce qui lui est attribué.""",
r"""A student submits to an assistant a 40-page report, of about 500 words per page, and asks for an 800-word summary citing its sources.

(a) Counting about 1.3 tokens per word, estimate the number of tokens read and produced.

(b) The model has a context window of 32,000 tokens. Does the request fit? What should be done otherwise?

(c) The assistant adds references found on the web. Why must they be checked, and what is gained by a search grounded in consulted sources?""",
r"""(a) The report contains about \(40\times 500=20,000\) words, that is about 26,000 tokens read; the summary, about \(800\times 1.3\approx 1,040\) tokens produced.

(b) The instruction and the answer must be added: about 27,000 tokens, below the 32,000 limit, but with little margin. Otherwise, the report is split into parts summarised separately, then the summaries are synthesised, or a model with a larger window is chosen.

(c) A model can produce plausible but non-existent references: it generates a likely text, not a verified fact. A grounded search actually consults pages and cites those it has read: the links can be clicked and one can check that the source does say what is attributed to it.""")

ajoute('IA2.1.3', 'relire un code produit par un assistant', 'reviewing code produced by an assistant',
r"""Un assistant propose la fonction Python suivante pour calculer la moyenne des notes d'une liste : def moyenne(notes): return sum(notes) / len(notes).

(a) Dans quel cas cette fonction échoue-t-elle ? Proposer une correction.

(b) Pourquoi faut-il tester un code produit par un assistant avant de l'utiliser, même s'il paraît correct ?

(c) Quel avantage apporte un assistant intégré à l'environnement de développement par rapport à un assistant conversationnel, et quel risque supplémentaire faut-il surveiller ?""",
r"""(a) Pour une liste vide, la division par zéro provoque une erreur. On peut écrire return sum(notes) / len(notes) if notes else None, ou lever une erreur explicite, selon ce que doit faire le programme dans ce cas.

(b) Le modèle produit un code plausible, pas un code vérifié : il peut ignorer des cas limites, utiliser une fonction qui n'existe pas dans la version installée d'une bibliothèque ou mal comprendre la demande. Des tests sur des cas simples et limites détectent ces erreurs avant qu'elles n'atteignent les résultats.

(c) L'assistant intégré voit le projet : il propose du code cohérent avec les autres fichiers et peut lancer les tests. Mais il peut modifier plusieurs fichiers à la fois : il faut relire chaque modification, de préférence avec un système de versions qui permet de revenir en arrière.""",
r"""An assistant proposes the following Python function to compute the average of a list of marks: def moyenne(notes): return sum(notes) / len(notes).

(a) In which case does this function fail? Propose a correction.

(b) Why must code produced by an assistant be tested before being used, even if it looks correct?

(c) What advantage does an assistant integrated into the development environment bring compared with a conversational assistant, and what additional risk must be watched?""",
r"""(a) For an empty list, the division by zero raises an error. One can write return sum(notes) / len(notes) if notes else None, or raise an explicit error, depending on what the program must do in this case.

(b) The model produces plausible code, not verified code: it may ignore edge cases, use a function that does not exist in the installed version of a library or misunderstand the request. Tests on simple and edge cases detect these errors before they reach the results.

(c) The integrated assistant sees the project: it proposes code consistent with the other files and can run the tests. But it can modify several files at once: each change must be reviewed, preferably with a version control system that makes it possible to go back.""")

ajoute('IA2.2.2', 'compte individuel, compte d’entreprise et RGPD', 'individual account, business account and GDPR',
r"""Une PME de 25 salariés utilise des comptes individuels gratuits d'un assistant conversationnel, sur lesquels les salariés collent parfois des courriels de clients.

(a) Quels risques cette pratique fait-elle courir à l'entreprise ?

(b) Quelles garanties un compte d'entreprise apporte-t-il en général ?

(c) Au regard du RGPD, quelles questions l'entreprise doit-elle se poser avant d'autoriser l'envoi de données de clients à un fournisseur ?""",
r"""(a) Sur un compte individuel, les conversations peuvent servir à entraîner les modèles, selon les conditions du fournisseur ; l'entreprise ne contrôle ni les accès, ni la durée de conservation, ni ce qui se passe quand un salarié part. Des données personnelles de clients sont ainsi transmises sans cadre.

(b) Un compte d'entreprise exclut en général l'usage des données pour l'entraînement, offre une administration centralisée des accès, des engagements contractuels sur la conservation et la sécurité des données, et parfois un hébergement dans une région choisie.

(c) Sur quelle base légale les données sont-elles traitées ? Le traitement est-il nécessaire, ou peut-on anonymiser les courriels ? Où les données sont-elles hébergées, et un transfert hors de l'Union européenne est-il encadré ? Un contrat de sous-traitance précise-t-il les obligations du fournisseur ? Les clients sont-ils informés ?""",
r"""An SME with 25 employees uses free individual accounts of a conversational assistant, on which employees sometimes paste customer emails.

(a) What risks does this practice create for the company?

(b) What guarantees does a business account generally provide?

(c) Under the GDPR, what questions must the company ask itself before authorising the sending of customer data to a provider?""",
r"""(a) On an individual account, conversations may be used to train the models, depending on the provider's terms; the company controls neither access, nor the retention period, nor what happens when an employee leaves. Customers' personal data are thus transmitted without any framework.

(b) A business account generally excludes the use of data for training, offers centralised access management, contractual commitments on data retention and security, and sometimes hosting in a chosen region.

(c) On what legal basis are the data processed? Is the processing necessary, or can the emails be anonymised? Where are the data hosted, and is a transfer outside the European Union regulated? Does a data processing agreement specify the provider's obligations? Are customers informed?""")

ajoute('IA2.2.3', 'choisir un modèle selon la complexité et le coût', 'choosing a model according to complexity and cost',
r"""Un service doit traiter chaque jour trois types de requêtes : 2 000 classements de messages par thème, 200 réponses personnalisées à des réclamations, et 5 analyses juridiques de contrats.

(a) Classer ces tâches par niveau de complexité.

(b) Un modèle léger coûte 0,2 euro par million de tokens et un modèle de raisonnement 10 euros. Avec 1 000 tokens par classement, quel est le coût quotidien des classements avec chacun des deux modèles ?

(c) Proposer une répartition des tâches entre modèles, et une précaution pour les analyses juridiques.""",
r"""(a) Le classement est une tâche simple ; la réponse personnalisée, une tâche intermédiaire de rédaction ; l'analyse juridique, une tâche complexe qui demande un raisonnement en plusieurs étapes.

(b) Les classements représentent \(2\,000\times 1\,000=2\) millions de tokens par jour : 0,4 euro avec le modèle léger, 20 euros avec le modèle de raisonnement, cinquante fois plus pour un résultat comparable.

(c) Le modèle léger pour les classements, un modèle généraliste pour les réclamations, un modèle de raisonnement pour les contrats. Les analyses juridiques, peu nombreuses mais à fort enjeu, doivent être relues par un juriste : le modèle prépare le travail, il ne le valide pas.""",
r"""A department must handle three types of requests every day: 2,000 classifications of messages by topic, 200 personalised replies to complaints, and 5 legal analyses of contracts.

(a) Rank these tasks by level of complexity.

(b) A light model costs 0.2 euro per million tokens and a reasoning model 10 euros. With 1,000 tokens per classification, what is the daily cost of the classifications with each of the two models?

(c) Propose an allocation of tasks between models, and a precaution for the legal analyses.""",
r"""(a) Classification is a simple task; the personalised reply, an intermediate writing task; the legal analysis, a complex task that requires multi-step reasoning.

(b) The classifications represent \(2,000\times 1,000=2\) million tokens per day: 0.4 euro with the light model, 20 euros with the reasoning model, fifty times more for a comparable result.

(c) The light model for classifications, a general-purpose model for complaints, a reasoning model for contracts. The legal analyses, few in number but high-stakes, must be reviewed by a lawyer: the model prepares the work, it does not validate it.""")

ajoute('IA2.3.2', 'protéger une clef API', 'protecting an API key',
r"""Un étudiant écrit le script suivant et le publie sur un dépôt public : client = OpenAI(api_key="sk-abc123...").

(a) Quel est le risque, et que doit-il faire immédiatement ?

(b) Comment aurait-il dû transmettre la clef au programme ?

(c) Pourquoi l'accès programmatique permet-il des usages impossibles dans l'interface en ligne ? Donner un exemple.""",
r"""(a) Toute personne qui lit le dépôt peut utiliser la clef, et les appels sont facturés à son compte. Il doit révoquer la clef sur la plateforme du fournisseur et en créer une nouvelle ; la supprimer du fichier ne suffit pas, puisqu'elle reste dans l'historique du dépôt.

(b) Par une variable d'environnement, lue par le programme (os.environ["OPENAI_API_KEY"]), éventuellement définie dans un fichier .env exclu du dépôt par le fichier .gitignore.

(c) Un script peut envoyer des centaines de requêtes, réutiliser les réponses dans un calcul et fixer les paramètres de génération. Par exemple, classer automatiquement les 3 000 commentaires d'une enquête et compter les thèmes, ce qui demanderait des jours de copier-coller dans l'interface.""",
r"""A student writes the following script and publishes it on a public repository: client = OpenAI(api_key="sk-abc123...").

(a) What is the risk, and what must he do immediately?

(b) How should he have passed the key to the program?

(c) Why does programmatic access allow uses that are impossible in the online interface? Give an example.""",
r"""(a) Anyone who reads the repository can use the key, and the calls are billed to his account. He must revoke the key on the provider's platform and create a new one; deleting it from the file is not enough, since it remains in the repository's history.

(b) Through an environment variable, read by the program (os.environ["OPENAI_API_KEY"]), possibly defined in a .env file excluded from the repository by the .gitignore file.

(c) A script can send hundreds of requests, reuse the answers in a computation and set the generation parameters. For example, automatically classifying the 3,000 comments of a survey and counting the topics, which would take days of copy and paste in the interface.""")

ajoute('IA2.3.3', 'traitement en masse et bonnes pratiques', 'batch processing and good practice',
r"""On veut résumer 10 000 avis de clients, de 150 tokens chacun en moyenne, avec un résumé de 40 tokens par avis. Le modèle coûte 0,5 euro par million de tokens lus et 1,5 euro par million de tokens produits.

(a) Calculer le coût total du traitement.

(b) Le script s'arrête à l'avis 6 214 après une erreur de limite de débit. Quelles bonnes pratiques auraient évité de tout relancer ?

(c) Pourquoi faut-il contrôler un échantillon des résumés, et comment le choisir ?""",
r"""(a) Tokens lus : \(10\,000\times 150=1{,}5\) million, soit 0,75 euro ; tokens produits : \(10\,000\times 40=0{,}4\) million, soit 0,60 euro ; total, 1,35 euro, auquel s'ajoute la consigne répétée à chaque requête.

(b) Enregistrer chaque résultat au fur et à mesure, pour reprendre là où le script s'est arrêté ; respecter la limite de débit, en espaçant les requêtes et en réessayant après une attente croissante ; tester d'abord le script sur quelques dizaines d'avis.

(c) Un traitement automatique peut produire des erreurs systématiques, comme des résumés qui inversent le sens des avis négatifs. On tire au hasard quelques dizaines d'avis, en incluant des avis courts, longs et négatifs, et on compare les résumés aux textes.""",
r"""We want to summarise 10,000 customer reviews, of 150 tokens each on average, with a 40-token summary per review. The model costs 0.5 euro per million tokens read and 1.5 euros per million tokens produced.

(a) Compute the total cost of the processing.

(b) The script stops at review 6,214 after a rate limit error. Which good practices would have avoided restarting everything?

(c) Why must a sample of the summaries be checked, and how should it be chosen?""",
r"""(a) Tokens read: \(10,000\times 150=1.5\) million, that is 0.75 euro; tokens produced: \(10,000\times 40=0.4\) million, that is 0.60 euro; total, 1.35 euros, to which the instruction repeated in each request must be added.

(b) Saving each result as it goes, to resume where the script stopped; respecting the rate limit, by spacing requests and retrying after an increasing wait; first testing the script on a few dozen reviews.

(c) Automatic processing can produce systematic errors, such as summaries that reverse the meaning of negative reviews. A few dozen reviews are drawn at random, including short, long and negative ones, and the summaries are compared with the texts.""")

ajoute('IA3.1.1', 'poids ouverts, moteur d’inférence et taille des modèles', 'open weights, inference engine and model size',
r"""On télécharge un modèle de 7 milliards de paramètres au format GGUF, quantifié sur 4 bits.

(a) Que contient le fichier téléchargé, et quel logiciel est nécessaire pour l'utiliser ?

(b) Estimer la taille du fichier, puis celle du même modèle en 16 bits.

(c) Un modèle de 70 milliards de paramètres est-il utilisable sur un ordinateur portable de 16 Go de mémoire ? Justifier.""",
r"""(a) Le fichier contient les poids du modèle, c'est-à-dire ses paramètres appris, et des métadonnées. Il faut un moteur d'inférence, comme llama.cpp ou Ollama qui l'encapsule, pour charger ces poids et calculer les réponses.

(b) En 4 bits, chaque paramètre occupe un demi-octet : environ \(7\times 0{,}5=3{,}5\) milliards d'octets, soit 3,5 Go, un peu plus en pratique. En 16 bits, deux octets par paramètre : environ 14 Go.

(c) Même en 4 bits, il faut environ \(70\times 0{,}5=35\) Go pour les seuls poids : le modèle ne tient pas en mémoire. Il faut une machine plus puissante ou un modèle plus petit.""",
r"""A model with 7 billion parameters is downloaded in GGUF format, quantised to 4 bits.

(a) What does the downloaded file contain, and what software is needed to use it?

(b) Estimate the size of the file, then that of the same model in 16 bits.

(c) Can a 70-billion-parameter model be used on a laptop with 16 GB of memory? Justify.""",
r"""(a) The file contains the model's weights, that is, its learned parameters, and metadata. An inference engine, such as llama.cpp or Ollama, which wraps it, is needed to load these weights and compute the answers.

(b) In 4 bits, each parameter takes half a byte: about \(7\times 0.5=3.5\) billion bytes, that is 3.5 GB, a little more in practice. In 16 bits, two bytes per parameter: about 14 GB.

(c) Even in 4 bits, about \(70\times 0.5=35\) GB are needed for the weights alone: the model does not fit in memory. A more powerful machine or a smaller model is needed.""")

ajoute('IA3.1.2', 'arbitrer entre IA locale et IA en ligne', 'weighing local AI against online AI',
r"""Un cabinet médical envisage de faire résumer ses comptes rendus de consultation par une IA. Une offre en ligne coûte 20 euros par mois et par praticien ; une solution locale demande un ordinateur de 2 400 euros, amorti sur quatre ans, pour les cinq praticiens.

(a) Quel argument est décisif en faveur de l'IA locale dans ce contexte ?

(b) Comparer le coût mensuel des deux solutions.

(c) Donner deux inconvénients de la solution locale.""",
r"""(a) La confidentialité : les comptes rendus contiennent des données de santé, soumises au secret médical et protégées par le RGPD. Avec une IA locale, elles ne quittent jamais la machine du cabinet.

(b) En ligne : \(5\times 20=100\) euros par mois. Localement : \(2\,400/48=50\) euros par mois, hors électricité et entretien. La solution locale est ici moins chère, d'autant plus que le volume d'usage n'a pas d'effet sur son coût.

(c) Les modèles exécutables localement sont en général moins performants que les meilleurs modèles en ligne, et la sécurité, les mises à jour et les sauvegardes reposent sur le cabinet.""",
r"""A medical practice considers having its consultation reports summarised by an AI. An online offer costs 20 euros per month per practitioner; a local solution requires a 2,400-euro computer, depreciated over four years, for the five practitioners.

(a) Which argument is decisive in favour of local AI in this context?

(b) Compare the monthly cost of the two solutions.

(c) Give two drawbacks of the local solution.""",
r"""(a) Confidentiality: the reports contain health data, subject to medical secrecy and protected by the GDPR. With a local AI, they never leave the practice's machine.

(b) Online: \(5\times 20=100\) euros per month. Locally: \(2,400/48=50\) euros per month, excluding electricity and maintenance. The local solution is cheaper here, all the more so as the volume of use has no effect on its cost.

(c) Models that can be run locally are generally less capable than the best online models, and security, updates and backups rest on the practice.""")

ajoute('IA3.2.1', 'les commandes essentielles d’Ollama', 'Ollama’s essential commands',
r"""(a) Quelle commande télécharge le modèle llama3.2 sans le lancer ? Laquelle le lance en mode conversationnel ? Laquelle affiche les modèles installés ?

(b) On veut un assistant qui réponde toujours en français, de façon concise, avec une température de 0,2. Écrire le contenu du fichier Modelfile correspondant, et la commande qui crée le modèle personnalisé assistant.

(c) Pourquoi une température faible convient-elle à cet usage ?""",
r"""(a) ollama pull llama3.2 télécharge le modèle ; ollama run llama3.2 le lance (et le télécharge s'il est absent) ; ollama list affiche les modèles installés.

(b) Le fichier contient trois lignes : FROM llama3.2, PARAMETER temperature 0.2 et SYSTEM "Tu réponds toujours en français, de façon concise.". La commande ollama create assistant -f Modelfile crée le modèle, que l'on lance par ollama run assistant.

(c) Une température faible concentre la probabilité sur les tokens les plus probables : les réponses sont plus stables et plus factuelles, ce que l'on attend d'un assistant de travail, au prix d'une moindre variété.""",
r"""(a) Which command downloads the llama3.2 model without running it? Which one runs it in conversational mode? Which one lists the installed models?

(b) We want an assistant that always answers in French, concisely, with a temperature of 0.2. Write the content of the corresponding Modelfile, and the command that creates the custom model assistant.

(c) Why does a low temperature suit this use?""",
r"""(a) ollama pull llama3.2 downloads the model; ollama run llama3.2 runs it (and downloads it if it is missing); ollama list lists the installed models.

(b) The file contains three lines: FROM llama3.2, PARAMETER temperature 0.2 and SYSTEM "Tu réponds toujours en français, de façon concise.". The command ollama create assistant -f Modelfile creates the model, which is run with ollama run assistant.

(c) A low temperature concentrates probability on the most likely tokens: answers are more stable and more factual, which is expected from a work assistant, at the cost of less variety.""")

ajoute('IA3.2.2', 'choisir une interface pour une IA locale', 'choosing an interface for local AI',
r"""Un laboratoire de cinq chercheurs veut utiliser un modèle local avec une interface graphique.

(a) Quelle différence y a-t-il entre Open WebUI et une application de bureau comme LM Studio ?

(b) Quelle solution convient à un usage partagé par les cinq chercheurs depuis leurs postes ? Quelle précaution prendre ?

(c) Les conversations restent-elles locales avec Open WebUI ? Sous quelle condition ?""",
r"""(a) Open WebUI est une application web qui se connecte au service Ollama et s'utilise dans un navigateur ; elle peut servir plusieurs utilisateurs. Une application de bureau s'installe sur un poste et regroupe le moteur et l'interface pour un seul utilisateur.

(b) Open WebUI, installée sur une machine du laboratoire équipée d'une carte graphique, et ouverte aux postes du réseau local. Il faut créer un compte par utilisateur et ne pas exposer le service sur Internet sans authentification ni chiffrement.

(c) Oui, tant que le modèle tourne sur une machine du laboratoire et que les fonctions qui appellent des services extérieurs, comme une recherche web ou un modèle en ligne, ne sont pas activées.""",
r"""A laboratory of five researchers wants to use a local model with a graphical interface.

(a) What is the difference between Open WebUI and a desktop application such as LM Studio?

(b) Which solution suits use shared by the five researchers from their workstations? What precaution should be taken?

(c) Do the conversations stay local with Open WebUI? Under what condition?""",
r"""(a) Open WebUI is a web application that connects to the Ollama service and is used in a browser; it can serve several users. A desktop application is installed on one workstation and bundles the engine and the interface for a single user.

(b) Open WebUI, installed on a laboratory machine with a graphics card, and opened to the workstations of the local network. One account per user must be created and the service must not be exposed on the Internet without authentication or encryption.

(c) Yes, as long as the model runs on a laboratory machine and the functions that call external services, such as a web search or an online model, are not activated.""")

ajoute('IA3.2.3', 'interroger l’API locale d’Ollama', 'querying Ollama’s local API',
r"""On interroge l'API locale d'Ollama depuis Python avec requests.post("http://localhost:11434/api/generate", json={"model": "llama3.2", "prompt": "Résume ce texte : ...", "stream": False}).

(a) À quoi correspondent localhost et 11434 ?

(b) Que change le paramètre stream ?

(c) Un collègue sur une autre machine du réseau n'arrive pas à joindre l'API à la même adresse. Pourquoi ?""",
r"""(a) localhost désigne la machine elle-même ; 11434 est le port sur lequel le service Ollama attend les requêtes. L'appel ne sort donc pas de l'ordinateur.

(b) Avec stream à False, la réponse arrive en une seule fois, quand elle est complète. Avec True, elle arrive morceau par morceau, au fur et à mesure de la génération, ce qui permet d'afficher le texte progressivement.

(c) Sur sa machine, localhost désigne son propre ordinateur, où Ollama ne tourne pas. Il faut utiliser l'adresse de la machine qui héberge Ollama, et configurer celui-ci pour écouter sur le réseau, ce qui demande de restreindre l'accès.""",
r"""Ollama's local API is queried from Python with requests.post("http://localhost:11434/api/generate", json={"model": "llama3.2", "prompt": "Résume ce texte : ...", "stream": False}).

(a) What do localhost and 11434 correspond to?

(b) What does the stream parameter change?

(c) A colleague on another machine of the network cannot reach the API at the same address. Why?""",
r"""(a) localhost refers to the machine itself; 11434 is the port on which the Ollama service waits for requests. The call therefore does not leave the computer.

(b) With stream set to False, the answer arrives all at once, when it is complete. With True, it arrives piece by piece, as it is generated, which makes it possible to display the text progressively.

(c) On his machine, localhost refers to his own computer, where Ollama is not running. The address of the machine hosting Ollama must be used, and Ollama must be configured to listen on the network, which requires restricting access.""")

ajoute('IA3.3.3', 'sécurité, RGPD et hallucinations d’une IA locale', 'security, GDPR and hallucinations of a local AI',
r"""Un service des ressources humaines installe un modèle local pour répondre aux questions des salariés sur la convention collective.

(a) L'IA étant locale, le service est-il dispensé de toute obligation au titre du RGPD ? Justifier.

(b) Citer deux mesures de sécurité du poste qui héberge le modèle.

(c) Le modèle affirme qu'un salarié a droit à 12 jours de congé pour un mariage, alors que la convention en prévoit 4. Comment limiter ce type d'erreur ?""",
r"""(a) Non : si les questions contiennent des données personnelles, le traitement reste soumis au RGPD (finalité, minimisation, durée de conservation, information des personnes). L'IA locale évite seulement le transfert des données à un tiers.

(b) Le chiffrement du disque, le contrôle des accès à la machine et au service, et l'application régulière des mises à jour.

(c) C'est une hallucination : le modèle produit une réponse plausible sans source. On lui fournit le texte de la convention par une recherche augmentée, on lui demande de citer l'article sur lequel il s'appuie, et l'on rappelle aux salariés que la réponse doit être vérifiée auprès du service.""",
r"""A human resources department installs a local model to answer employees' questions about the collective agreement.

(a) Since the AI is local, is the department exempt from any obligation under the GDPR? Justify.

(b) Cite two security measures for the workstation hosting the model.

(c) The model states that an employee is entitled to 12 days of leave for a wedding, whereas the agreement provides for 4. How can this type of error be limited?""",
r"""(a) No: if the questions contain personal data, the processing remains subject to the GDPR (purpose, minimisation, retention period, information of the persons concerned). Local AI only avoids transferring the data to a third party.

(b) Disk encryption, access control to the machine and to the service, and regular application of updates.

(c) It is a hallucination: the model produces a plausible answer without a source. It is given the text of the agreement through retrieval-augmented generation, asked to cite the article it relies on, and employees are reminded that the answer must be checked with the department.""")

ajoute('IA4.1.1', 'construire une invite en cinq composants', 'building a prompt with five components',
r"""Un étudiant écrit l'invite : « Parle-moi de l'inflation. »

(a) Pourquoi la réponse risque-t-elle d'être décevante ?

(b) Réécrire l'invite en précisant les cinq composants : rôle, tâche, contexte, format et contraintes, pour préparer un oral de cinq minutes en licence d'économie.

(c) La réponse obtenue est trop technique. Proposer une relance qui l'améliore sans tout reprendre.""",
r"""(a) Elle ne dit ni qui est le lecteur, ni ce qu'il veut faire de la réponse, ni sous quelle forme : le modèle produira un texte général, de longueur et de niveau arbitraires.

(b) Par exemple : « Tu es un enseignant d'économie (rôle). Prépare le plan d'un exposé oral de cinq minutes sur l'inflation (tâche), pour des étudiants de licence qui connaissent l'offre et la demande mais pas la politique monétaire (contexte). Présente un plan en trois parties avec, pour chacune, deux idées et un chiffre récent à vérifier (format). N'utilise pas d'équation et signale les chiffres dont tu n'es pas sûr (contraintes). »

(c) « Reprends la deuxième partie pour un public non spécialiste : remplace les termes techniques par des exemples de la vie courante, sans changer le plan. » La relance cible ce qui ne convient pas et conserve le reste.""",
r"""A student writes the prompt: “Tell me about inflation.”

(a) Why is the answer likely to be disappointing?

(b) Rewrite the prompt specifying the five components: role, task, context, format and constraints, to prepare a five-minute oral presentation in a bachelor's degree in economics.

(c) The answer obtained is too technical. Propose a follow-up that improves it without starting over.""",
r"""(a) It says neither who the reader is, nor what they want to do with the answer, nor in what form: the model will produce a general text, of arbitrary length and level.

(b) For example: “You are an economics teacher (role). Prepare the outline of a five-minute oral presentation on inflation (task), for undergraduate students who know supply and demand but not monetary policy (context). Present a three-part outline with, for each part, two ideas and a recent figure to be checked (format). Do not use any equation and flag the figures you are not sure about (constraints).”

(c) “Rewrite the second part for a non-specialist audience: replace technical terms with everyday examples, without changing the outline.” The follow-up targets what does not work and keeps the rest.""")

ajoute('IA4.1.2', 'adapter le registre et rédiger une consigne système', 'adapting the register and writing a system instruction',
r"""Une mutuelle veut transformer une note technique sur le remboursement des lunettes en message pour ses adhérents.

(a) Quels éléments faut-il préciser au modèle pour adapter le registre ?

(b) Le modèle propose : « Chers adhérents, chaque homme pourra bénéficier... ». Que faut-il corriger, et comment l'éviter à l'avenir ?

(c) Rédiger une consigne système courte pour l'assistant de rédaction de la mutuelle.""",
r"""(a) Le destinataire (des adhérents non spécialistes, de tous âges), le canal (courriel, courrier, site), la longueur, le ton (clair et bienveillant) et ce qui doit être conservé (montants, conditions, délais).

(b) « Chaque homme » exclut une partie des adhérents : on écrit « chaque adhérent » ou « chaque personne ». On l'évite en demandant explicitement une rédaction inclusive, dans l'invite ou dans la consigne système.

(c) Par exemple : « Tu rédiges des messages destinés aux adhérents de la mutuelle. Utilise un langage clair, sans jargon, avec des phrases courtes. Rédige de façon inclusive. Conserve exactement les montants, les conditions et les délais de la note fournie, et signale toute information manquante au lieu de l'inventer. »""",
r"""A health insurer wants to turn a technical note on the reimbursement of glasses into a message for its members.

(a) What elements must be specified to the model to adapt the register?

(b) The model proposes: “Dear members, every man will be able to benefit...”. What must be corrected, and how can it be avoided in the future?

(c) Write a short system instruction for the insurer's writing assistant.""",
r"""(a) The recipient (non-specialist members of all ages), the channel (email, letter, website), the length, the tone (clear and friendly) and what must be preserved (amounts, conditions, deadlines).

(b) “Every man” excludes part of the members: one writes “every member” or “every person”. It is avoided by explicitly asking for inclusive wording, in the prompt or in the system instruction.

(c) For example: “You write messages for the insurer's members. Use clear language, without jargon, with short sentences. Write inclusively. Keep exactly the amounts, conditions and deadlines of the note provided, and flag any missing information instead of making it up.”""")

ajoute('IA4.2.1', 'environnement virtuel et dépendances', 'virtual environment and dependencies',
r"""Un étudiant installe toutes ses bibliothèques Python directement sur sa machine. Un projet ancien cesse de fonctionner après la mise à jour d'une bibliothèque pour un nouveau projet.

(a) Expliquer ce qui s'est passé, et comment un environnement virtuel l'aurait évité.

(b) Écrire les commandes qui créent un environnement virtuel .venv, l'activent sous macOS ou Linux, puis installent fastapi et uvicorn.

(c) Comment permettre à un camarade de reproduire exactement l'environnement ?""",
r"""(a) Les deux projets partageaient la même installation : la mise à jour exigée par le nouveau projet a introduit une version incompatible avec l'ancien. Un environnement virtuel donne à chaque projet ses propres bibliothèques, dans les versions qu'il requiert.

(b) python3 -m venv .venv, puis source .venv/bin/activate, puis pip install fastapi uvicorn.

(c) On enregistre les versions installées dans un fichier requirements.txt, par pip freeze > requirements.txt ou en l'écrivant à la main, et on le place dans le dépôt ; le camarade crée son propre environnement et lance pip install -r requirements.txt. Le dossier .venv lui-même n'est pas versionné.""",
r"""A student installs all his Python libraries directly on his machine. An old project stops working after a library is updated for a new project.

(a) Explain what happened, and how a virtual environment would have avoided it.

(b) Write the commands that create a virtual environment .venv, activate it on macOS or Linux, then install fastapi and uvicorn.

(c) How can a classmate reproduce the environment exactly?""",
r"""(a) Both projects shared the same installation: the update required by the new project introduced a version incompatible with the old one. A virtual environment gives each project its own libraries, in the versions it requires.

(b) python3 -m venv .venv, then source .venv/bin/activate, then pip install fastapi uvicorn.

(c) The installed versions are recorded in a requirements.txt file, with pip freeze > requirements.txt or by writing it by hand, and placed in the repository; the classmate creates his own environment and runs pip install -r requirements.txt. The .venv folder itself is not versioned.""")

ajoute('IA4.2.2', 'façade, dorsale et versionnement', 'frontend, backend and version control',
r"""Une application affiche une page web où l'utilisateur pose une question ; la réponse est produite par un modèle appelé avec une clef API.

(a) Quelles tâches reviennent à la façade, et lesquelles à la dorsale ?

(b) Pourquoi la clef API ne doit-elle jamais figurer dans le code de la façade ?

(c) Donner la suite de commandes Git qui enregistre une modification du fichier main.py avec un message, puis l'envoie sur le dépôt distant.""",
r"""(a) La façade affiche la page, recueille la question et présente la réponse ; la dorsale reçoit la question, appelle le modèle avec la clef, éventuellement consulte une base, et renvoie la réponse.

(b) Le code de la façade s'exécute dans le navigateur de l'utilisateur, qui peut le lire : une clef qui y figure est publique. Seule la dorsale, sur le serveur, doit la connaître, par une variable d'environnement.

(c) git add main.py, puis git commit -m "Ajoute la route de question", puis git push.""",
r"""An application displays a web page where the user asks a question; the answer is produced by a model called with an API key.

(a) Which tasks belong to the frontend, and which to the backend?

(b) Why must the API key never appear in the frontend code?

(c) Give the sequence of Git commands that records a change to the main.py file with a message, then sends it to the remote repository.""",
r"""(a) The frontend displays the page, collects the question and presents the answer; the backend receives the question, calls the model with the key, possibly queries a database, and returns the answer.

(b) The frontend code runs in the user's browser, who can read it: a key that appears in it is public. Only the backend, on the server, must know it, through an environment variable.

(c) git add main.py, then git commit -m "Ajoute la route de question", then git push.""")

ajoute('IA4.3.1', 'concevoir un agent et mesurer sa fiabilité', 'designing an agent and measuring its reliability',
r"""Un agent reçoit chaque facture envoyée par courriel, en extrait le montant et le fournisseur, l'enregistre dans un tableur et prévient le comptable en cas d'anomalie.

(a) En quoi s'agit-il d'un agent et non d'un simple assistant ? Quel est son déclencheur ?

(b) Chacune des quatre étapes réussit avec une probabilité de 0,97, indépendamment des autres. Quelle est la probabilité qu'une facture soit traitée sans erreur ? Sur 500 factures par mois, combien d'erreurs attendre ?

(c) Proposer deux moyens de rendre l'agent plus fiable.""",
r"""(a) Il enchaîne des étapes et déclenche des actions, lire, extraire, écrire, prévenir, sans qu'on l'interroge ; il est déclenché par un événement, l'arrivée d'un courriel.

(b) On a \(0{,}97^4\approx 0{,}885\) : environ 11,5 % des factures comportent au moins une erreur, soit près de 58 factures sur 500.

(c) Ajouter une étape de vérification, par exemple un contrôle de cohérence entre le montant hors taxe, la TVA et le total, qui rattrape une partie des erreurs ; faire valider par le comptable les factures au-dessus d'un montant ou celles dont l'extraction est incertaine.""",
r"""An agent receives each invoice sent by email, extracts the amount and the supplier, records it in a spreadsheet and alerts the accountant in case of an anomaly.

(a) Why is this an agent and not a mere assistant? What is its trigger?

(b) Each of the four steps succeeds with probability 0.97, independently of the others. What is the probability that an invoice is processed without error? Out of 500 invoices per month, how many errors should be expected?

(c) Propose two ways of making the agent more reliable.""",
r"""(a) It chains steps and triggers actions, reading, extracting, writing, alerting, without being asked; it is triggered by an event, the arrival of an email.

(b) We have \(0.97^4\approx 0.885\): about 11.5% of invoices contain at least one error, that is nearly 58 invoices out of 500.

(c) Adding a verification step, for example a consistency check between the amount before tax, the VAT and the total, which catches part of the errors; having the accountant validate invoices above an amount or those whose extraction is uncertain.""")

ajoute('IA4.3.2', 'coût d’un agent déployé', 'cost of a deployed agent',
r"""Un agent répond aux questions des clients d'une boutique en ligne. Chaque conversation compte en moyenne quatre appels au modèle, de 2 000 tokens lus et 300 tokens produits chacun. Le modèle coûte 1 euro par million de tokens lus et 4 euros par million de tokens produits.

(a) Calculer le coût d'une conversation, puis le coût mensuel pour 3 000 conversations.

(b) Pourquoi le nombre de tokens lus augmente-t-il d'un appel à l'autre dans une même conversation ?

(c) Quels indicateurs suivre pour superviser l'agent une fois déployé ?""",
r"""(a) Par appel : \(2\,000\times 10^{-6}+300\times 4\times 10^{-6}=0{,}002+0{,}0012=0{,}0032\) euro ; par conversation, \(4\times 0{,}0032=0{,}0128\) euro ; pour 3 000 conversations, environ 38 euros par mois.

(b) Chaque appel relit l'historique de la conversation, qui s'allonge à chaque échange : le coût d'une longue conversation croît plus vite que son nombre d'échanges.

(c) Le coût quotidien et le nombre de tokens par conversation, le taux d'erreur ou d'échec des appels, la part des conversations transmises à un humain, et un échantillon de réponses relues régulièrement pour en contrôler la qualité.""",
r"""An agent answers the questions of an online shop's customers. Each conversation involves on average four calls to the model, of 2,000 tokens read and 300 tokens produced each. The model costs 1 euro per million tokens read and 4 euros per million tokens produced.

(a) Compute the cost of a conversation, then the monthly cost for 3,000 conversations.

(b) Why does the number of tokens read increase from one call to the next within the same conversation?

(c) Which indicators should be monitored to supervise the agent once deployed?""",
r"""(a) Per call: \(2,000\times 10^{-6}+300\times 4\times 10^{-6}=0.002+0.0012=0.0032\) euro; per conversation, \(4\times 0.0032=0.0128\) euro; for 3,000 conversations, about 38 euros per month.

(b) Each call rereads the conversation history, which grows with each exchange: the cost of a long conversation grows faster than its number of exchanges.

(c) The daily cost and the number of tokens per conversation, the error or failure rate of calls, the share of conversations handed over to a human, and a sample of answers reviewed regularly to check their quality.""")

ajoute('IA5.1.1', 'commits, dépôt distant et fichiers à exclure', 'commits, remote repository and files to exclude',
r"""Un dossier de projet contient : app/main.py, requirements.txt, .env (avec une clef API), .venv/ et data/cache.json, régénéré à chaque exécution.

(a) Quels fichiers doivent être versionnés, et lesquels exclus ? Écrire le fichier .gitignore.

(b) Quelle est la différence entre git commit et git push ?

(c) Un commit contenant .env a déjà été envoyé sur un dépôt public. Que faire ?""",
r"""(a) On versionne app/main.py et requirements.txt. On exclut .env, qui contient un secret, .venv/, propre à chaque machine et recréable, et data/cache.json, produit par le programme. Le fichier .gitignore contient les trois lignes .env, .venv/ et data/cache.json.

(b) git commit enregistre un instantané dans le dépôt local ; git push envoie les commits locaux vers le dépôt distant, sur GitHub.

(c) Considérer la clef comme compromise : la révoquer et en créer une nouvelle. La supprimer du dépôt ne suffit pas, puisqu'elle reste dans l'historique ; on ajoute .env au fichier .gitignore pour l'avenir.""",
r"""A project folder contains: app/main.py, requirements.txt, .env (with an API key), .venv/ and data/cache.json, regenerated at each run.

(a) Which files must be versioned, and which excluded? Write the .gitignore file.

(b) What is the difference between git commit and git push?

(c) A commit containing .env has already been pushed to a public repository. What should be done?""",
r"""(a) app/main.py and requirements.txt are versioned. .env, which contains a secret, .venv/, specific to each machine and recreatable, and data/cache.json, produced by the program, are excluded. The .gitignore file contains the three lines .env, .venv/ and data/cache.json.

(b) git commit records a snapshot in the local repository; git push sends the local commits to the remote repository, on GitHub.

(c) Consider the key compromised: revoke it and create a new one. Removing it from the repository is not enough, since it remains in the history; .env is added to the .gitignore file for the future.""")

ajoute('IA5.1.2', 'déclencheurs et quota de GitHub Actions', 'GitHub Actions triggers and quota',
r"""Un workflow collecte des données toutes les quinze minutes ; chaque exécution dure deux minutes. Le dépôt est privé, avec un quota de 2 000 minutes par mois.

(a) Combien de minutes le workflow consomme-t-il par mois de 30 jours ? Le quota suffit-il ?

(b) Proposer deux solutions.

(c) Pourquoi le runner est-il qualifié d'ordinateur éphémère, et quelle conséquence cela a-t-il pour les fichiers produits ?""",
r"""(a) On a \(4\times 24\times 30=2\,880\) exécutions de deux minutes, soit 5 760 minutes : le quota est largement dépassé.

(b) Rendre le dépôt public, si le code ne contient ni secret ni donnée personnelle, puisque les minutes y sont gratuites et illimitées ; ou réduire la fréquence, par exemple à une collecte par heure (1 440 minutes par mois), ou raccourcir chaque exécution.

(c) GitHub crée une machine virtuelle neuve pour chaque exécution et la détruit à la fin : tout fichier produit disparaît. Les résultats doivent être enregistrés ailleurs, dans le dépôt, dans une release ou dans un stockage externe.""",
r"""A workflow collects data every fifteen minutes; each run lasts two minutes. The repository is private, with a quota of 2,000 minutes per month.

(a) How many minutes does the workflow use per 30-day month? Is the quota enough?

(b) Propose two solutions.

(c) Why is the runner described as an ephemeral computer, and what consequence does this have for the files produced?""",
r"""(a) We have \(4\times 24\times 30=2,880\) runs of two minutes, that is 5,760 minutes: the quota is far exceeded.

(b) Making the repository public, if the code contains no secret or personal data, since minutes are free and unlimited there; or reducing the frequency, for example to one collection per hour (1,440 minutes per month), or shortening each run.

(c) GitHub creates a fresh virtual machine for each run and destroys it at the end: every file produced disappears. The results must be saved elsewhere, in the repository, in a release or in external storage.""")

ajoute('IA5.2.1', 'organiser un dépôt prêt au déploiement', 'organising a repository ready for deployment',
r"""Un projet tient dans un seul dossier où se mêlent main.py, index.html, style.css, test_main.py, logo.png et des notes personnelles.

(a) Proposer une arborescence conforme à l'organisation type.

(b) Quels fichiers la racine doit-elle contenir ?

(c) Pourquoi faut-il indiquer des versions dans requirements.txt, par exemple fastapi==0.115.0 ?""",
r"""(a) app/main.py pour le code, templates/index.html pour le modèle de page, static/style.css et static/logo.png pour les fichiers envoyés tels quels au navigateur, tests/test_main.py pour les tests ; les notes personnelles sortent du dépôt.

(b) Les fichiers de description du projet : README.md, requirements.txt, .gitignore, et le fichier de configuration de l'hébergeur s'il y en a un.

(c) Sans version fixée, l'hébergeur installe la dernière version disponible au moment du déploiement, qui peut être incompatible avec le code : le site fonctionne en local et échoue en ligne. Fixer les versions rend l'installation reproductible.""",
r"""A project fits in a single folder mixing main.py, index.html, style.css, test_main.py, logo.png and personal notes.

(a) Propose a tree that follows the standard organisation.

(b) Which files must the root contain?

(c) Why must versions be specified in requirements.txt, for example fastapi==0.115.0?""",
r"""(a) app/main.py for the code, templates/index.html for the page template, static/style.css and static/logo.png for the files sent as they are to the browser, tests/test_main.py for the tests; the personal notes leave the repository.

(b) The project description files: README.md, requirements.txt, .gitignore, and the host's configuration file if there is one.

(c) Without a fixed version, the host installs the latest version available at deployment time, which may be incompatible with the code: the site works locally and fails online. Fixing the versions makes the installation reproducible.""")

ajoute('IA5.2.2', 'adresse, port et page de santé', 'address, port and health page',
r"""Une application FastAPI fonctionne en local avec uvicorn app.main:app, mais l'hébergeur indique qu'aucun service ne répond.

(a) Sur quelle adresse et quel port Uvicorn écoute-t-il par défaut ? Pourquoi est-ce un problème chez l'hébergeur ?

(b) Écrire la commande de démarrage adaptée, sachant que l'hébergeur fournit le port dans la variable d'environnement PORT.

(c) À quoi sert une page de santé comme /sante, et que doit-elle renvoyer ?""",
r"""(a) Par défaut, Uvicorn écoute sur 127.0.0.1, l'adresse locale, et sur le port 8000. Chez l'hébergeur, les requêtes arrivent de l'extérieur de la machine et sur le port qu'il a choisi : l'application ne les reçoit pas.

(b) uvicorn app.main:app --host 0.0.0.0 --port $PORT : l'application écoute sur toutes les interfaces, au port fourni par l'hébergeur.

(c) Elle permet à l'hébergeur, ou à un outil de surveillance, de vérifier que l'application répond. Elle doit être légère et renvoyer rapidement un code 200 avec un court message, par exemple {"statut": "ok"}, sans appeler de service extérieur.""",
r"""A FastAPI application works locally with uvicorn app.main:app, but the host reports that no service is responding.

(a) On which address and port does Uvicorn listen by default? Why is this a problem at the host?

(b) Write the appropriate start command, knowing that the host provides the port in the environment variable PORT.

(c) What is a health page such as /sante for, and what must it return?""",
r"""(a) By default, Uvicorn listens on 127.0.0.1, the local address, and on port 8000. At the host, requests come from outside the machine and on the port it has chosen: the application does not receive them.

(b) uvicorn app.main:app --host 0.0.0.0 --port $PORT: the application listens on all interfaces, on the port provided by the host.

(c) It allows the host, or a monitoring tool, to check that the application responds. It must be lightweight and quickly return a 200 code with a short message, for example {"statut": "ok"}, without calling any external service.""")

ajoute('IA5.3.1', 'publier un projet sur GitHub', 'publishing a project on GitHub',
r"""(a) Écrire la suite de commandes qui transforme un dossier local en dépôt Git, enregistre un premier commit et l'envoie vers le dépôt distant https://github.com/utilisateur/projet.git.

(b) Lors du git push, le terminal demande un mot de passe et refuse celui du compte GitHub. Pourquoi, et que faut-il utiliser ?

(c) Faut-il choisir un dépôt public ou privé pour un site qui affiche des données publiques, avec un robot GitHub Actions ? Justifier.""",
r"""(a) git init, git add ., git commit -m "Premier commit", git branch -M main, git remote add origin https://github.com/utilisateur/projet.git, puis git push -u origin main.

(b) GitHub n'accepte plus le mot de passe du compte pour les opérations Git en HTTPS. Il faut un jeton d'accès personnel, saisi à la place du mot de passe, ou une clef SSH, ou encore l'outil en ligne de commande de GitHub qui gère l'authentification.

(c) Un dépôt public, si le code ne contient aucun secret ni aucune donnée personnelle : les minutes de GitHub Actions y sont gratuites et illimitées. Les secrets sont stockés dans les paramètres du dépôt, jamais dans le code.""",
r"""(a) Write the sequence of commands that turns a local folder into a Git repository, records a first commit and sends it to the remote repository https://github.com/utilisateur/projet.git.

(b) During git push, the terminal asks for a password and rejects that of the GitHub account. Why, and what must be used?

(c) Should a public or private repository be chosen for a site that displays public data, with a GitHub Actions robot? Justify.""",
r"""(a) git init, git add ., git commit -m "Premier commit", git branch -M main, git remote add origin https://github.com/utilisateur/projet.git, then git push -u origin main.

(b) GitHub no longer accepts the account password for Git operations over HTTPS. A personal access token, entered instead of the password, or an SSH key, or GitHub's command-line tool which handles authentication, must be used.

(c) A public repository, if the code contains no secret or personal data: GitHub Actions minutes are free and unlimited there. Secrets are stored in the repository settings, never in the code.""")

ajoute('IA5.3.2', 'lire et corriger un workflow', 'reading and correcting a workflow',
r"""Un workflow contient les lignes on: schedule: - cron: "*/15 * * * *" et concurrency: collecte, et publie ses résultats dans une release.

(a) Que signifie l'expression */15 * * * * ? À quel fuseau horaire se réfère-t-elle ?

(b) À quoi sert la rubrique concurrency ?

(c) L'exécution échoue avec une erreur d'autorisation au moment de publier la release. Quelle rubrique faut-il ajouter ?""",
r"""(a) Une exécution toutes les quinze minutes, à toute heure, tous les jours. Les horaires de GitHub Actions sont exprimés en temps universel (UTC), et les exécutions planifiées peuvent être retardées aux heures chargées.

(b) Elle garantit qu'une seule exécution du groupe collecte a lieu à la fois : si une exécution est encore en cours, la suivante attend, ce qui évite que deux passages écrivent en même temps les mêmes résultats.

(c) La rubrique permissions, avec contents: write, qui autorise le jeton automatique du workflow à écrire dans le dépôt, et donc à publier la release.""",
r"""A workflow contains the lines on: schedule: - cron: "*/15 * * * *" and concurrency: collecte, and publishes its results in a release.

(a) What does the expression */15 * * * * mean? Which time zone does it refer to?

(b) What is the concurrency section for?

(c) The run fails with a permission error when publishing the release. Which section must be added?""",
r"""(a) One run every fifteen minutes, at every hour, every day. GitHub Actions schedules are expressed in Coordinated Universal Time (UTC), and scheduled runs may be delayed at busy times.

(b) It guarantees that only one run of the collecte group takes place at a time: if a run is still in progress, the next one waits, which prevents two passes from writing the same results at the same time.

(c) The permissions section, with contents: write, which allows the workflow's automatic token to write to the repository, and therefore to publish the release.""")

ajoute('IA5.4.1', 'revenir en arrière et travailler en branche', 'going back and working on a branch',
r"""Après un git push, le site déployé affiche une erreur. Le commit fautif est le dernier.

(a) Quelle commande annule ses effets sans réécrire l'historique ? Pourquoi est-ce préférable sur un dépôt partagé ?

(b) Que se passe-t-il ensuite pour le site ?

(c) Pour la prochaine fonctionnalité, décrire le cycle avec une branche et une demande de fusion.""",
r"""(a) git revert HEAD, suivi de git push : elle crée un nouveau commit qui défait le précédent. L'historique est conservé, si bien que les collaborateurs qui ont déjà récupéré le commit fautif ne se retrouvent pas avec un historique incompatible.

(b) Le nouveau commit déclenche un redéploiement automatique : le site revient à l'état précédant l'erreur.

(c) On crée une branche (git switch -c nouvelle-fonction), on y développe et teste la fonctionnalité, on l'envoie sur GitHub, puis on ouvre une demande de fusion ; après relecture et passage des tests automatiques, on fusionne dans main, ce qui déclenche le déploiement.""",
r"""After a git push, the deployed site displays an error. The faulty commit is the last one.

(a) Which command cancels its effects without rewriting history? Why is this preferable on a shared repository?

(b) What happens next for the site?

(c) For the next feature, describe the cycle with a branch and a pull request.""",
r"""(a) git revert HEAD, followed by git push: it creates a new commit that undoes the previous one. History is preserved, so collaborators who have already fetched the faulty commit do not end up with an incompatible history.

(b) The new commit triggers an automatic redeployment: the site returns to the state before the error.

(c) A branch is created (git switch -c nouvelle-fonction), the feature is developed and tested on it, sent to GitHub, then a pull request is opened; after review and the automatic tests passing, it is merged into main, which triggers deployment.""")

ajoute('IA5.4.2', 'diagnostiquer une panne', 'diagnosing a failure',
r"""Le site affiche depuis ce matin des données de la veille. L'onglet Actions de GitHub montre que la dernière exécution réussie date d'hier soir ; les suivantes ont échoué avec le message « 401 Unauthorized ».

(a) Appliquer la méthode : quel est le symptôme, où regarder, quelle hypothèse formuler ?

(b) Quelle est la cause la plus probable de l'erreur 401, et comment la corriger ?

(c) Comment être prévenu plus tôt la prochaine fois ?""",
r"""(a) Le symptôme : des données qui ne se mettent plus à jour, alors que le site répond. On regarde les journaux de l'étape qui produit les données, ici les exécutions du workflow. L'erreur 401 indique un refus d'authentification : l'hypothèse est un jeton ou une clef devenu invalide.

(b) Un jeton ou une clef API expiré ou révoqué. On en crée un nouveau chez le service concerné, on remplace l'ancien dans les secrets du dépôt, puis on relance le workflow à la main pour vérifier.

(c) Activer les notifications d'échec des workflows, noter les dates d'expiration des jetons pour les renouveler avant terme, et afficher sur le site la date de la dernière mise à jour des données.""",
r"""Since this morning, the site has been showing the previous day's data. GitHub's Actions tab shows that the last successful run was last night; the following ones failed with the message “401 Unauthorized”.

(a) Apply the method: what is the symptom, where should one look, what hypothesis should be formulated?

(b) What is the most likely cause of the 401 error, and how can it be fixed?

(c) How can one be warned earlier next time?""",
r"""(a) The symptom: data that are no longer updated, while the site responds. One looks at the logs of the step that produces the data, here the workflow runs. The 401 error indicates an authentication refusal: the hypothesis is a token or key that has become invalid.

(b) An expired or revoked token or API key. A new one is created with the service concerned, it replaces the old one in the repository secrets, then the workflow is rerun manually to check.

(c) Enabling workflow failure notifications, noting token expiry dates to renew them in advance, and displaying on the site the date of the last data update.""")
