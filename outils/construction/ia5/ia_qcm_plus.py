"""Cours d'intelligence artificielle, chapitres 1 à 4 : questions de compréhension ajoutées pour le site,
en français (FR) et en anglais (EN), structures parallèles. Comme dans le reste du cours d'IA, une question
peut avoir plusieurs bonnes réponses (liste de leurs rangs). Elles s'ajoutent aux questions du LaTeX."""

FR, EN = {}, {}

FR['B.1.3'] = [
    ('L’apprentissage automatique :', ['est un sous-ensemble de l’intelligence artificielle', 'consiste à programmer explicitement les règles de décision', 'apprend à résoudre une tâche à partir d’exemples', 'est un champ d’application défini par la langue'], [0, 2],
     'L’approche symbolique programme les règles ; l’apprentissage automatique les infère des données. Le champ défini par la langue est le traitement automatique du langage.'),
    ('Le traitement automatique du langage (NLP) :', ['est une méthode d’apprentissage', 'est un champ d’application défini par son objet, la langue', 'est toujours génératif', 'peut recourir à des méthodes symboliques comme à l’apprentissage automatique'], [1, 3],
     'Le NLP se définit par son objet et non par sa méthode ; il existe du NLP non génératif, comme un classifieur de courriels.'),
    ('Un modèle de langage produit un texte :', ['en recopiant des phrases de ses données d’entraînement', 'en estimant une distribution de probabilité sur le token suivant', 'en appliquant des règles grammaticales écrites par des experts', 'token par token, chaque token tiré étant ajouté au texte avant le suivant'], [1, 3],
     'C’est la prédiction du token suivant : le modèle tire un token, l’ajoute au texte, puis recommence.'),
]
EN['B.1.3'] = [
    ('Machine learning:', ['is a subset of artificial intelligence', 'consists in explicitly programming decision rules', 'learns to solve a task from examples', 'is a field of application defined by language'], [0, 2],
     'The symbolic approach programs the rules; machine learning infers them from data. The field defined by language is natural language processing.'),
    ('Natural language processing (NLP):', ['is a learning method', 'is a field of application defined by its object, language', 'is always generative', 'may rely on symbolic methods as well as on machine learning'], [1, 3],
     'NLP is defined by its object, not by its method; there is non-generative NLP, such as an email classifier.'),
    ('A language model produces a text:', ['by copying sentences from its training data', 'by estimating a probability distribution over the next token', 'by applying grammatical rules written by experts', 'token by token, each token drawn being added to the text before the next one'], [1, 3],
     'This is next-token prediction: the model draws a token, adds it to the text, then starts again.'),
]

FR['IA2.1.3'] = [
    ('Par rapport à un assistant conversationnel, un agent de codage comme Claude Code ou Codex :', ['explore le projet et modifie plusieurs fichiers', 'vérifie ses modifications par les tests et itère', 'dispense de relire le code produit', 'ne peut que suggérer du texte'], [0, 1],
     'L’agent agit sur le projet, mais la supervision humaine reste la règle : le développeur reste responsable du code livré.'),
    ('Pour l’assistant intégré aux outils bureautiques d’une entreprise, le critère souvent décisif est :', ['la performance brute du modèle', 'l’intégration aux outils et aux données du quotidien', 'le nombre de langues gérées', 'la gratuité'], [1],
     'Un assistant un peu moins performant mais bien intégré apporte souvent plus de valeur ; son accès aux données suppose des garanties contractuelles.'),
]
EN['IA2.1.3'] = [
    ('Compared with a conversational assistant, a coding agent such as Claude Code or Codex:', ['explores the project and edits several files', 'checks its changes with the tests and iterates', 'makes it unnecessary to review the code produced', 'can only suggest text'], [0, 1],
     'The agent acts on the project, but human supervision remains the rule: the developer remains responsible for the code delivered.'),
    ('For the assistant built into a company’s office tools, the often decisive criterion is:', ['the raw performance of the model', 'integration with everyday tools and data', 'the number of languages supported', 'being free of charge'], [1],
     'A slightly less powerful but well-integrated assistant often brings more value; its access to data requires contractual guarantees.'),
]

FR['IA2.2.2'] = [
    ('Les formules d’entreprise (Team, Business, Enterprise) apportent généralement :', ['une administration centralisée des accès', 'l’engagement contractuel de ne pas entraîner les modèles sur les données', 'la garantie que le modèle ne se trompe jamais', 'la journalisation des usages'], [0, 1, 3],
     'Ces fonctions conditionnent le pilotage de l’IA dans une organisation ; aucune formule ne garantit l’exactitude des réponses.'),
    ('Avec un modèle exécuté localement, les données soumises :', ['transitent par l’infrastructure du fournisseur du modèle', 'ne sont transmises à aucun tiers', 'échappent au RGPD', 'restent soumises au RGPD lorsqu’elles sont personnelles'], [1, 3],
     'L’inférence locale supprime la transmission à un tiers, mais pas les obligations liées aux données personnelles.'),
]
EN['IA2.2.2'] = [
    ('Business plans (Team, Business, Enterprise) generally provide:', ['centralised administration of access', 'a contractual commitment not to train the models on the data', 'a guarantee that the model never makes mistakes', 'logging of usage'], [0, 1, 3],
     'These functions determine how AI can be managed in an organisation; no plan guarantees that the answers are correct.'),
    ('With a model run locally, the data submitted:', ['pass through the infrastructure of the model provider', 'are transmitted to no third party', 'escape the GDPR', 'remain subject to the GDPR when they are personal data'], [1, 3],
     'Local inference removes transmission to a third party, but not the obligations attached to personal data.'),
]

FR['IA2.2.3'] = [
    ('Tout choix de modèle arbitre entre :', ['la qualité, le coût et la latence', 'la taille du vocabulaire et la température', 'le système d’exploitation et le navigateur', 'la langue et la police de caractères'], [0],
     'Aucun modèle ne maximise simultanément ces trois grandeurs : leur poids dépend de l’usage.'),
    ('Pour classer des millions de courts messages, on privilégie :', ['un grand modèle de raisonnement pour chaque message', 'un petit modèle rapide et économique, appelé par l’API', 'l’interface en ligne, message par message', 'le modèle le plus récent, quel que soit son prix'], [1],
     'Pour un traitement de masse, le coût unitaire devient déterminant ; on réserve un grand modèle aux étapes critiques.'),
]
EN['IA2.2.3'] = [
    ('Every choice of model is a trade-off between:', ['quality, cost and latency', 'vocabulary size and temperature', 'the operating system and the browser', 'the language and the font'], [0],
     'No model maximises these three quantities at once: their weight depends on the use.'),
    ('To classify millions of short messages, one favours:', ['a large reasoning model for each message', 'a small, fast and cheap model, called through the API', 'the online interface, message by message', 'the most recent model, whatever its price'], [1],
     'For bulk processing, the unit cost becomes decisive; a large model is kept for the critical steps.'),
]

FR['IA2.3.2'] = [
    ('Une requête à l’API d’un modèle de langage contient :', ['l’identifiant du modèle', 'les messages, chacun avec un rôle (système, utilisateur, assistant)', 'le mot de passe du compte en ligne', 'le cas échéant, des paramètres de génération comme la température'], [0, 1, 3],
     'L’appelant est authentifié par la clef d’API, et non par le mot de passe de son compte.'),
    ('Une clef d’API doit être :', ['écrite en clair dans le code pour être retrouvée facilement', 'lue depuis une variable d’environnement', 'partagée dans le dépôt pour les collaborateurs', 'révoquée si elle a été exposée'], [1, 3],
     'Une clef exposée permet à un tiers d’engager des dépenses : elle ne figure jamais dans le code.'),
]
EN['IA2.3.2'] = [
    ('A request to the API of a language model contains:', ['the identifier of the model', 'the messages, each with a role (system, user, assistant)', 'the password of the online account', 'where relevant, generation parameters such as temperature'], [0, 1, 3],
     'The caller is authenticated by the API key, not by the password of their account.'),
    ('An API key must be:', ['written in plain text in the code so that it is easy to find', 'read from an environment variable', 'shared in the repository for collaborators', 'revoked if it has been exposed'], [1, 3],
     'An exposed key allows a third party to incur expenses: it never appears in the code.'),
]

FR['IA2.3.3'] = [
    ('Pour un traitement de masse par l’API, on :', ['estime au préalable le volume de tokens, donc le coût', 'pose un plafond de dépense', 'gère les erreurs et reprend les éléments en échec', 'envoie tous les éléments dans une seule invite géante'], [0, 1, 2],
     'Le script traite les éléments un à un ou par lots, en maîtrisant le coût et la robustesse.'),
    ('Un agent se distingue d’un simple appel au modèle parce qu’il :', ['enchaîne raisonnement et actions, en appelant des outils', 'ne consomme aucun token', 'peut multiplier les appels, donc les coûts', 'n’a jamais besoin d’être supervisé'], [0, 2],
     'Son autonomie impose de relire et de valider ce qu’il produit, et de surveiller sa consommation.'),
    ('L’API est préférable à l’interface en ligne :', ['pour tout usage, dès qu’on sait programmer', 'pour automatiser, traiter en masse ou intégrer le modèle à une application', 'pour une conversation ponctuelle', 'lorsqu’il faut contrôler les paramètres et reproduire les résultats'], [1, 3],
     'Pour un échange ponctuel, l’interface en ligne reste plus simple et plus complète.'),
]
EN['IA2.3.3'] = [
    ('For bulk processing through the API, one:', ['estimates the volume of tokens, hence the cost, beforehand', 'sets a spending cap', 'handles errors and retries the items that failed', 'sends all the items in a single giant prompt'], [0, 1, 2],
     'The script processes the items one by one or in batches, while keeping cost and robustness under control.'),
    ('An agent differs from a simple call to the model because it:', ['chains reasoning and actions, calling tools', 'consumes no tokens', 'may multiply calls, hence costs', 'never needs to be supervised'], [0, 2],
     'Its autonomy requires reviewing and validating what it produces, and monitoring its consumption.'),
    ('The API is preferable to the online interface:', ['for every use, as soon as one can program', 'to automate, process in bulk or integrate the model into an application', 'for a one-off conversation', 'when the parameters must be controlled and the results reproduced'], [1, 3],
     'For a one-off exchange, the online interface remains simpler and more complete.'),
]

FR['IA3.1.1'] = [
    ('Un modèle à poids ouverts :', ['publie ses paramètres, ce qui permet de l’exécuter sur sa propre machine', 'est forcément un logiciel libre au sens strict', 'publie toujours ses données d’entraînement', 'est distribué sous une licence qu’il faut lire avant tout usage commercial'], [0, 3],
     'Poids ouverts ne veut pas dire logiciel libre : le code et les données d’entraînement restent souvent fermés, et la licence peut restreindre l’usage.'),
    ('Le format GGUF et le moteur llama.cpp :', ['GGUF est un format de fichier qui réunit les poids et les métadonnées d’un modèle', 'llama.cpp est un moteur d’inférence qui charge les poids et calcule les prédictions', 'GGUF est un modèle de langage', 'llama.cpp ne fonctionne qu’avec une carte graphique'], [0, 1],
     'Le moteur d’inférence peut aussi s’exécuter sur le processeur, plus lentement.'),
]
EN['IA3.1.1'] = [
    ('An open-weight model:', ['publishes its parameters, which makes it possible to run it on one’s own machine', 'is necessarily free software in the strict sense', 'always publishes its training data', 'is distributed under a licence that must be read before any commercial use'], [0, 3],
     'Open weights do not mean free software: the code and training data often remain closed, and the licence may restrict use.'),
    ('The GGUF format and the llama.cpp engine:', ['GGUF is a file format that brings together the weights and metadata of a model', 'llama.cpp is an inference engine that loads the weights and computes the predictions', 'GGUF is a language model', 'llama.cpp only works with a graphics card'], [0, 1],
     'The inference engine can also run on the processor, more slowly.'),
]

FR['IA3.1.3'] = [
    ('Les poids d’un modèle de 13 milliards de paramètres quantifié sur 4 bits occupent environ :', ['6,5 Go', '13 Go', '26 Go', '52 Go'], [0],
     'On a 13 × 4 / 8 = 6,5 Go ; le contexte et le moteur d’exécution demandent un peu plus.'),
    ('Quantifier un modèle sur moins de bits :', ['réduit la mémoire nécessaire', 'peut dégrader la qualité des réponses', 'augmente le nombre de paramètres', 'est impossible pour un modèle à poids ouverts'], [0, 1],
     'C’est un compromis : plus on réduit la précision des poids, plus le modèle est léger, mais plus il perd en qualité.'),
]
EN['IA3.1.3'] = [
    ('The weights of a 13-billion-parameter model quantised to 4 bits take up about:', ['6.5 GB', '13 GB', '26 GB', '52 GB'], [0],
     'We have 13 × 4 / 8 = 6.5 GB; the context and the runtime engine require a little more.'),
    ('Quantising a model to fewer bits:', ['reduces the memory required', 'may degrade the quality of the answers', 'increases the number of parameters', 'is impossible for an open-weight model'], [0, 1],
     'It is a trade-off: the more the precision of the weights is reduced, the lighter the model, but the more quality it loses.'),
]

FR['IA3.2.1'] = [
    ('Avec Ollama, la commande ollama run suivie du nom d’un modèle :', ['télécharge le modèle s’il est absent, puis ouvre une session de dialogue', 'supprime le modèle', 'liste les modèles installés', 'met à jour Ollama'], [0],
     'ollama rm supprime un modèle ; ollama pull le télécharge ou le met à jour.'),
    ('Un modelfile permet de :', ['dériver un modèle personnalisé d’un modèle de base', 'fixer un prompt système et des paramètres comme la température', 'réentraîner les poids du modèle', 'changer la langue du terminal'], [0, 1],
     'Le modelfile ne modifie pas les poids : il fixe le cadre et les paramètres de génération.'),
]
EN['IA3.2.1'] = [
    ('With Ollama, the command ollama run followed by the name of a model:', ['downloads the model if it is missing, then opens a chat session', 'deletes the model', 'lists the installed models', 'updates Ollama'], [0],
     'ollama rm deletes a model; ollama pull downloads or updates it.'),
    ('A modelfile makes it possible to:', ['derive a customised model from a base model', 'set a system prompt and parameters such as temperature', 'retrain the weights of the model', 'change the language of the terminal'], [0, 1],
     'The modelfile does not change the weights: it sets the framework and the generation parameters.'),
]

FR['IA3.2.2'] = [
    ('Open WebUI :', ['est une interface web qui se connecte à un serveur de modèles comme Ollama', 's’installe commodément avec Docker', 'est un modèle de langage', 'impose d’envoyer les conversations à un fournisseur en ligne'], [0, 1],
     'Open WebUI offre une interface proche des assistants grand public, au-dessus de modèles exécutés localement.'),
    ('LM Studio et Ollama exécutent le même modèle, avec la même quantification. La qualité des réponses :', ['dépend surtout de l’outil', 'dépend surtout du modèle et de sa quantification', 'est toujours meilleure avec une interface graphique', 'est toujours meilleure en ligne de commande'], [1],
     'L’outil d’exécution n’est qu’un support : la qualité tient au modèle choisi.'),
]
EN['IA3.2.2'] = [
    ('Open WebUI:', ['is a web interface that connects to a model server such as Ollama', 'is conveniently installed with Docker', 'is a language model', 'requires sending conversations to an online provider'], [0, 1],
     'Open WebUI offers an interface close to consumer assistants, on top of locally run models.'),
    ('LM Studio and Ollama run the same model, with the same quantisation. The quality of the answers:', ['depends mainly on the tool', 'depends mainly on the model and its quantisation', 'is always better with a graphical interface', 'is always better from the command line'], [1],
     'The runtime tool is only a vehicle: quality comes from the model chosen.'),
]

FR['IA3.3.2'] = [
    ('Pour qu’un assistant réponde à partir des documents internes d’une entreprise, souvent mis à jour, on privilégie :', ['l’ajustement fin du modèle sur ces documents', 'un système RAG qui récupère les passages pertinents', 'une température élevée', 'un modèle plus grand'], [1],
     'L’ajustement fin apprend un comportement plutôt que des faits ; le RAG ancre la réponse dans des documents à jour.'),
    ('La méthode LoRA :', ['gèle les poids d’origine et entraîne deux petites matrices de faible rang', 'réduit fortement le nombre de paramètres à entraîner', 'modifie tous les poids du modèle', 'remplace le prompt système'], [0, 1],
     'La mise à jour des poids est approchée par un produit de deux matrices de faible rang, ce qui rend l’ajustement possible sur une seule carte graphique.'),
]
EN['IA3.3.2'] = [
    ('For an assistant to answer from a company’s internal documents, which are often updated, one favours:', ['fine-tuning the model on these documents', 'a RAG system that retrieves the relevant passages', 'a high temperature', 'a larger model'], [1],
     'Fine-tuning teaches a behaviour rather than facts; RAG anchors the answer in up-to-date documents.'),
    ('The LoRA method:', ['freezes the original weights and trains two small low-rank matrices', 'greatly reduces the number of parameters to train', 'changes all the weights of the model', 'replaces the system prompt'], [0, 1],
     'The weight update is approximated by the product of two low-rank matrices, which makes fine-tuning possible on a single graphics card.'),
]

FR['IA3.3.3'] = [
    ('L’affirmation « avec l’IA locale, les données ne quittent jamais la machine » :', ['n’est vraie que si le poste est sécurisé et correctement configuré', 'dispense de respecter le RGPD', 'suppose par exemple un disque chiffré', 'garantit l’absence d’hallucinations'], [0, 2],
     'La confidentialité de l’IA locale est conditionnelle, et ne dit rien de la fiabilité des réponses.'),
    ('Les hallucinations d’un modèle local :', ['n’existent pas, puisque le modèle tourne sur la machine', 'peuvent être plus fréquentes qu’avec un grand modèle en ligne', 'se repèrent toujours facilement', 'imposent d’évaluer le modèle sur la tâche visée avant de l’adopter'], [1, 3],
     'Les modèles locaux, plus petits, ont souvent une fiabilité brute inférieure : la confidentialité ne garantit pas l’exactitude.'),
]
EN['IA3.3.3'] = [
    ('The statement “with local AI, the data never leave the machine”:', ['is only true if the workstation is secured and correctly configured', 'makes it unnecessary to comply with the GDPR', 'assumes, for instance, an encrypted disk', 'guarantees the absence of hallucinations'], [0, 2],
     'The confidentiality of local AI is conditional, and says nothing about the reliability of the answers.'),
    ('The hallucinations of a local model:', ['do not exist, since the model runs on the machine', 'may be more frequent than with a large online model', 'are always easy to spot', 'require evaluating the model on the intended task before adopting it'], [1, 3],
     'Local models, which are smaller, often have a lower raw reliability: confidentiality does not guarantee accuracy.'),
]

FR['IA4.1.2'] = [
    ('Pour adapter un contenu à son public, on précise dans l’invite :', ['le public visé et le registre', 'le niveau de difficulté et le format', 'la fréquence du processeur', 'rien : le modèle devine le public'], [0, 1],
     'Expliciter le public, le registre, le niveau et le format permet au modèle d’ajuster vocabulaire, longueur et ton.'),
    ('Demander à un modèle d’être « inclusif » :', ['supprime tous les biais', 'réduit les biais les plus visibles sans les supprimer', 'peut introduire de nouveaux biais par surcorrection', 'dispense de relire le contenu'], [1, 2],
     'Les biais ne disparaissent pas sur commande : la relecture humaine reste nécessaire.'),
    ('La consigne système :', ['définit une fois pour toutes le cadre des réponses', 'assure constance et économie d’effort', 'contraint absolument le modèle, qui ne peut s’en écarter', 'est placée en tête de la conversation'], [0, 1, 3],
     'Elle oriente fortement le comportement du modèle, sans le contraindre absolument.'),
]
EN['IA4.1.2'] = [
    ('To adapt a content to its audience, one specifies in the prompt:', ['the intended audience and the register', 'the level of difficulty and the format', 'the frequency of the processor', 'nothing: the model guesses the audience'], [0, 1],
     'Making the audience, register, level and format explicit allows the model to adjust vocabulary, length and tone.'),
    ('Asking a model to be “inclusive”:', ['removes all biases', 'reduces the most visible biases without removing them', 'may introduce new biases through overcorrection', 'makes it unnecessary to review the content'], [1, 2],
     'Biases do not disappear on command: human review remains necessary.'),
    ('The system prompt:', ['defines once and for all the framework of the answers', 'ensures consistency and saves effort', 'constrains the model absolutely, which cannot depart from it', 'is placed at the start of the conversation'], [0, 1, 3],
     'It strongly guides the behaviour of the model, without constraining it absolutely.'),
]

FR['IA4.1.3'] = [
    ('Le fichier .env :', ['contient les secrets du projet', 'est inscrit dans .gitignore pour ne pas être versionné', 'est partagé avec les collaborateurs dans le dépôt', 'est accompagné d’un fichier .env.example sans valeurs réelles'], [0, 1, 3],
     'Le fichier d’exemple documente les secrets nécessaires sans les exposer.'),
    ('Dans un chiffrement symétrique d’un fichier :', ['la même clef chiffre et déchiffre', 'la clef peut être conservée sans risque dans le même dossier que le fichier chiffré', 'la perte de la clef rend le fichier illisible', 'la clef est le maillon faible'], [0, 2, 3],
     'Tout repose sur un unique secret, qu’il faut stocker et transmettre à part.'),
]
EN['IA4.1.3'] = [
    ('The .env file:', ['contains the secrets of the project', 'is listed in .gitignore so that it is not versioned', 'is shared with collaborators in the repository', 'comes with a .env.example file without real values'], [0, 1, 3],
     'The example file documents the secrets required without exposing them.'),
    ('In symmetric encryption of a file:', ['the same key encrypts and decrypts', 'the key can safely be kept in the same folder as the encrypted file', 'losing the key makes the file unreadable', 'the key is the weak link'], [0, 2, 3],
     'Everything rests on a single secret, which must be stored and transmitted separately.'),
]

FR['IA4.2.1'] = [
    ('Un environnement virtuel Python :', ['isole les bibliothèques d’un projet de celles du système', 'se crée avec la commande python -m venv .venv', 'doit être activé avant d’installer les dépendances', 'est partagé automatiquement entre tous les projets'], [0, 1, 2],
     'Chaque projet a son propre environnement, ce qui évite les conflits de versions.'),
    ('Le fichier requirements.txt :', ['recense les bibliothèques et leurs versions', 's’obtient avec la commande pip freeze', 'contient les clefs d’API', 'permet de recréer le même environnement sur une autre machine'], [0, 1, 3],
     'Il assure la reproductibilité du projet ; les secrets, eux, restent dans le fichier .env.'),
]
EN['IA4.2.1'] = [
    ('A Python virtual environment:', ['isolates the libraries of a project from those of the system', 'is created with the command python -m venv .venv', 'must be activated before installing the dependencies', 'is automatically shared between all projects'], [0, 1, 2],
     'Each project has its own environment, which avoids version conflicts.'),
    ('The requirements.txt file:', ['lists the libraries and their versions', 'is obtained with the command pip freeze', 'contains the API keys', 'makes it possible to recreate the same environment on another machine'], [0, 1, 3],
     'It ensures the reproducibility of the project; secrets stay in the .env file.'),
]

FR['IA4.2.3'] = [
    ('Lors du découpage d’un document avant un RAG, un chevauchement entre fragments successifs :', ['évite de couper une idée entre deux fragments', 'augmente un peu le nombre de tokens à traiter', 'rend inutile le calcul des plongements', 'est interdit par les fournisseurs'], [0, 1],
     'La taille et le chevauchement des fragments arbitrent entre précision, contexte et coût.'),
    ('Face aux limites de débit d’une API, on :', ['espace les requêtes', 'réessaie après un délai croissant en cas d’échec', 'envoie les requêtes plus vite', 'change de clef à chaque requête'], [0, 1],
     'Les fournisseurs plafonnent le nombre de requêtes et de tokens par minute : le programme doit s’y adapter.'),
]
EN['IA4.2.3'] = [
    ('When splitting a document before RAG, an overlap between successive chunks:', ['avoids cutting an idea between two chunks', 'slightly increases the number of tokens to process', 'makes computing the embeddings unnecessary', 'is forbidden by providers'], [0, 1],
     'The size and overlap of the chunks trade off precision, context and cost.'),
    ('Faced with the rate limits of an API, one:', ['spaces out the requests', 'retries after an increasing delay in case of failure', 'sends the requests faster', 'changes key at each request'], [0, 1],
     'Providers cap the number of requests and tokens per minute: the program must adapt to them.'),
]

FR['IA4.3.1'] = [
    ('La différence entre un assistant et un agent tient à ce que :', ['l’assistant répond, l’agent accomplit une tâche', 'l’agent enchaîne des étapes et déclenche des actions', 'l’agent n’utilise pas de modèle de langage', 'l’assistant agit sans être sollicité'], [0, 1],
     'L’agent consulte des sources, écrit, envoie : il agit, souvent à partir d’un déclencheur.'),
    ('Dans N8N, un enchaînement (workflow) :', ['est un graphe de nœuds reliés', 'commence par un nœud déclencheur, par exemple un webhook', 'ne peut pas appeler de modèle de langage', 'peut être auto-hébergé gratuitement'], [0, 1, 3],
     'N8N réagence sous forme graphique les concepts étudiés en code.'),
    ('L’assistant documentaire construit dans N8N :', ['calcule le plongement de la question', 'récupère les fragments les plus pertinents dans une base vectorielle', 'transmet la question et les fragments au modèle', 'répond sans consulter aucun document'], [0, 1, 2],
     'C’est la logique du RAG, exprimée par des nœuds.'),
]
EN['IA4.3.1'] = [
    ('The difference between an assistant and an agent is that:', ['the assistant answers, the agent carries out a task', 'the agent chains steps and triggers actions', 'the agent does not use a language model', 'the assistant acts without being asked'], [0, 1],
     'The agent consults sources, writes, sends: it acts, often from a trigger.'),
    ('In N8N, a workflow:', ['is a graph of connected nodes', 'starts with a trigger node, for instance a webhook', 'cannot call a language model', 'can be self-hosted for free'], [0, 1, 3],
     'N8N rearranges in graphical form the concepts studied in code.'),
    ('The document assistant built in N8N:', ['computes the embedding of the question', 'retrieves the most relevant chunks from a vector database', 'passes the question and the chunks to the model', 'answers without consulting any document'], [0, 1, 2],
     'This is the logic of RAG, expressed through nodes.'),
]

FR['IA4.3.2'] = [
    ('Un agent traite 3 000 requêtes par mois, chacune coûtant 0,002 $. Son coût d’API mensuel vaut :', ['0,6 $', '6 $', '60 $', '600 $'], [1],
     'On a 3 000 × 0,002 = 6 $ : un coût unitaire infime devient tangible à grande échelle.'),
    ('Pour éviter qu’un agent défectueux ne produise une facture démesurée, on :', ['pose un plafond de dépense assorti d’alertes', 'supprime la journalisation', 'augmente la température', 'surveille la consommation de tokens'], [0, 3],
     'Un enchaînement qui boucle ou un afflux de requêtes peut sinon faire exploser le coût.'),
]
EN['IA4.3.2'] = [
    ('An agent handles 3,000 requests per month, each costing $0.002. Its monthly API cost is:', ['$0.6', '$6', '$60', '$600'], [1],
     'We have 3,000 × 0.002 = $6: a tiny unit cost becomes tangible at scale.'),
    ('To prevent a faulty agent from producing an excessive bill, one:', ['sets a spending cap with alerts', 'removes logging', 'increases the temperature', 'monitors token consumption'], [0, 3],
     'Otherwise, a looping workflow or a surge of requests can make the cost explode.'),
]
