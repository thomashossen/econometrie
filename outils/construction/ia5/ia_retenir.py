"""Cours d'intelligence artificielle : points « À retenir » des pages dont le LaTeX n'a pas d'encadré
« Ce qu'il faut retenir » (les autres pages reprennent le leur, voir render.synthese_vers_retenir).
Français (FR) et anglais (EN), structures parallèles."""

FR = {
    'B.1.3': [
        'L’intelligence artificielle est un champ de recherche : elle regroupe une approche symbolique, qui programme des règles, et une approche qui apprend à partir de données.',
        'L’apprentissage automatique est le sous-ensemble de l’IA qui apprend des données ; l’apprentissage profond en est la sous-famille fondée sur des réseaux de neurones à nombreuses couches.',
        'Le traitement automatique du langage se définit par son objet, la langue, et non par sa méthode.',
        'L’IA générative se définit par son geste, produire un contenu nouveau ; pour le texte, elle repose sur la prédiction du mot suivant, et produit donc le vraisemblable plutôt que le vrai.',
    ],
    'IA3.1.1': [
        'L’IA locale repose sur des modèles à poids ouverts, dont le fichier des paramètres est publié ; « poids ouverts » ne signifie pas logiciel libre, et la licence doit être lue avant tout usage commercial.',
        'Un moteur d’inférence, comme llama.cpp, charge les poids en mémoire et calcule les tokens ; le format GGUF réunit dans un seul fichier les poids et les métadonnées du modèle.',
        'Le choix d’un modèle dépend de la tâche (langue, code, raisonnement) et de la taille que le matériel peut accueillir.',
    ],
    'IA3.1.2': [
        'L’IA locale garantit la confidentialité : les données ne quittent pas la machine, ce qui neutralise le risque de transfert vers un tiers.',
        'Elle ne dispense pas des autres obligations du RGPD : un traitement de données personnelles reste un traitement, avec sa base légale et ses principes.',
        'Son coût est fixe, celui du matériel et de l’énergie, au lieu de croître avec le volume d’usage ; elle fonctionne hors ligne.',
        'Elle sert la souveraineté numérique et la stabilité des réponses : un modèle local ne change pas tant qu’on ne le remplace pas.',
    ],
    'IA3.2.1': [
        'Ollama encapsule le moteur llama.cpp dans une interface en ligne de commande simple et s’installe en quelques minutes sous macOS, Linux et Windows.',
        'Quelques commandes suffisent : ollama run pour dialoguer, ollama pull pour télécharger ou mettre à jour, ollama list pour lister, ollama rm pour supprimer.',
        'Un modelfile dérive un modèle personnalisé d’un modèle existant, par un prompt système et des paramètres comme la température.',
    ],
    'IA3.2.2': [
        'Open WebUI offre à un modèle local une interface web proche des assistants grand public ; on l’installe proprement avec Docker.',
        'Des applications de bureau comme LM Studio ou GPT4All rendent l’IA locale accessible sans ligne de commande.',
        'La qualité des réponses dépend du modèle choisi et de sa quantification, non de l’outil qui l’exécute.',
    ],
    'IA3.3.1': [
        'La génération augmentée par récupération (RAG) fournit au modèle, avec la question, les passages de documents qui s’y rapportent.',
        'Les embeddings permettent de retrouver les passages proches du sens de la question ; le système indexe d’abord les documents découpés en passages, puis récupère les plus pertinents à chaque question.',
        'Le découpage des documents conditionne la pertinence de la récupération.',
        'Le RAG réduit les fabrications sans les supprimer : la récupération peut échouer et le modèle s’écarter du contexte ; une consigne stricte et la citation des sources limitent ce risque.',
    ],
    'IA3.3.2': [
        'L’ingénierie de l’invite et le réglage des paramètres d’inférence sont les leviers d’adaptation les plus immédiats.',
        'L’ajustement fin, rendu accessible par LoRA et QLoRA, apprend au modèle un comportement (style, format, ton) plutôt que des connaissances, qui relèvent du RAG.',
        'L’appel d’outils fait du modèle un agent capable d’agir ; avec des outils locaux, il conserve la confidentialité de l’IA locale.',
    ],
}

EN = {
    'B.1.3': [
        'Artificial intelligence is a field of research: it brings together a symbolic approach, which programs rules, and an approach that learns from data.',
        'Machine learning is the subset of AI that learns from data; deep learning is its sub-family based on neural networks with many layers.',
        'Natural language processing is defined by its object, language, not by its method.',
        'Generative AI is defined by what it does, producing new content; for text, it relies on next-token prediction, and therefore produces what is plausible rather than what is true.',
    ],
    'IA3.1.1': [
        'Local AI relies on open-weight models, whose parameter file is published; “open weights” does not mean open source, and the licence must be read before any commercial use.',
        'An inference engine, such as llama.cpp, loads the weights into memory and computes the tokens; the GGUF format brings together the model’s weights and metadata in a single file.',
        'The choice of a model depends on the task (language, code, reasoning) and on the size the hardware can accommodate.',
    ],
    'IA3.1.2': [
        'Local AI guarantees confidentiality: the data does not leave the machine, which neutralises the risk of transfer to a third party.',
        'It does not exempt from the other GDPR obligations: processing personal data remains processing, with its legal basis and principles.',
        'Its cost is fixed, that of the hardware and energy, instead of growing with the volume of use; it works offline.',
        'It serves digital sovereignty and the stability of answers: a local model does not change as long as it is not replaced.',
    ],
    'IA3.2.1': [
        'Ollama wraps the llama.cpp engine in a simple command-line interface and installs in a few minutes on macOS, Linux and Windows.',
        'A few commands are enough: ollama run to chat, ollama pull to download or update, ollama list to list, ollama rm to delete.',
        'A modelfile derives a customised model from an existing model, through a system prompt and parameters such as temperature.',
    ],
    'IA3.2.2': [
        'Open WebUI gives a local model a web interface close to consumer assistants; it is installed cleanly with Docker.',
        'Desktop applications such as LM Studio or GPT4All make local AI accessible without the command line.',
        'The quality of the answers depends on the chosen model and its quantization, not on the tool that runs it.',
    ],
    'IA3.3.1': [
        'Retrieval-augmented generation (RAG) provides the model, together with the question, with the passages of documents that relate to it.',
        'Embeddings make it possible to find the passages close to the meaning of the question; the system first indexes the documents split into chunks, then retrieves the most relevant ones for each question.',
        'The way documents are split determines the relevance of retrieval.',
        'RAG reduces fabrications without eliminating them: retrieval can fail and the model can stray from the context; a strict instruction and citing the sources limit this risk.',
    ],
    'IA3.3.2': [
        'Prompt engineering and tuning the inference parameters are the most immediate levers of adaptation.',
        'Fine-tuning, made accessible by LoRA and QLoRA, teaches the model a behaviour (style, format, tone) rather than knowledge, which is a matter for RAG.',
        'Tool calling turns the model into an agent able to act; with local tools, it keeps the confidentiality of local AI.',
    ],
}
