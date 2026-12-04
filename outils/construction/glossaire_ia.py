"""Glossaire du cours d'intelligence artificielle : définitions du glossaire du LaTeX (ia_source.py),
au format de glossaire.G : (id, terme, anglais, formes reconnues dans le texte, page, définition).

Les formes reconnues sont choisies pour ne pas se confondre avec des mots courants des autres cours
(« transformer », « inférence » statistique, « logit » de l'économétrie…).
"""
import re

import ia_source as IA

# libellé du LaTeX -> (id, terme affiché, anglais, formes, page)
TERMES = {
    'Agent (IA agentique).': ('agent-ia', 'Agent (IA agentique)', 'AI agent', ['IA agentique'], 'IA4.3.1'),
    "\\emph{AI Act} (Règlement européen sur l'intelligence artificielle).": ('ai-act', 'AI Act (règlement européen sur l’intelligence artificielle)', 'AI Act', ['AI Act'], 'IA2.2.2'),
    'Ajustement fin (\\emph{fine-tuning}).': ('ajustement-fin', 'Ajustement fin', 'fine-tuning', ['ajustement fin', 'fine-tuning'], 'IA3.3.2'),
    'API (interface de programmation).': ('api', 'API (interface de programmation)', 'application programming interface (API)', ['API', 'interface de programmation'], 'IA2.3.2'),
    'Apprentissage automatique (\\emph{machine learning}).': ('apprentissage-automatique', 'Apprentissage automatique', 'machine learning', ['apprentissage automatique'], 'B.1.3'),
    'Apprentissage profond (\\emph{deep learning}).': ('apprentissage-profond', 'Apprentissage profond', 'deep learning', ['apprentissage profond', 'deep learning'], 'B.1.3'),
    "Attention (mécanisme d').": ('attention', 'Attention (mécanisme d’)', 'attention mechanism', ['mécanisme d’attention', "mécanisme d'attention", 'attention multi-têtes'], 'IA3'),
    'Auto-critique.': ('auto-critique', 'Auto-critique', 'self-critique', ['auto-critique'], 'IA4.1.1'),
    'Base vectorielle.': ('base-vectorielle', 'Base vectorielle', 'vector database', ['base vectorielle', 'bases vectorielles'], 'IA3.3.1'),
    'Chaîne de pensée (\\emph{chain-of-thought}).': ('chaine-pensee', 'Chaîne de pensée', 'chain of thought', ['chaîne de pensée', 'chain-of-thought'], 'IA2.1.2'),
    "Chaîne d'invites (\\emph{prompt chaining}).": ('chaine-invites', 'Chaîne d’invites', 'prompt chaining', ['chaîne d’invites', "chaîne d'invites", 'prompt chaining'], 'IA4.1.1'),
    'Clef API (\\emph{API key}).': ('clef-api', 'Clef API', 'API key', ['clef API', 'clef d’API', "clef d'API"], 'IA2.3.2'),
    'Consigne système (\\emph{system prompt}).': ('consigne-systeme', 'Consigne système', 'system prompt', ['consigne système', 'prompt système'], 'IA4.1.2'),
    'Contexte (fenêtre de).': ('fenetre-contexte', 'Fenêtre de contexte', 'context window', ['fenêtre de contexte'], 'IA2.1.2'),
    "Coût (facturation à l'usage).": ('facturation-usage', 'Facturation à l’usage', 'pay-as-you-go pricing', ['facturation à l’usage', "facturation à l'usage"], 'IA2.2.1'),
    'Dorsale et façade (\\emph{backend} et \\emph{frontend}).': ('dorsale-facade', 'Dorsale et façade', 'backend and frontend', ['dorsale', 'backend', 'frontend'], 'IA4.2.2'),
    '\\emph{Embedding} (plongement vectoriel).': ('embedding', 'Embedding (plongement vectoriel)', 'embedding', ['embedding', 'embeddings', 'plongement vectoriel'], 'IA3.3.1'),
    'Environnement virtuel (\\emph{virtual environment}).': ('environnement-virtuel', 'Environnement virtuel', 'virtual environment', ['environnement virtuel'], 'IA4.2.1'),
    '\\emph{Few-shot} et \\emph{zero-shot}.': ('few-shot', 'Few-shot et zero-shot', 'few-shot and zero-shot prompting', ['few-shot', 'zero-shot'], 'IA4.1.1'),
    "Fichier d'environnement (\\texttt{.env}).": ('fichier-env', 'Fichier d’environnement (.env)', 'environment file (.env)', ['fichier d’environnement', "fichier d'environnement"], 'IA4.1.3'),
    'GGUF.': ('gguf', 'GGUF', 'GGUF', ['GGUF'], 'IA3.1.1'),
    'Git (versionnement).': ('git', 'Git (versionnement)', 'Git (version control)', ['versionnement'], 'IA4.2.2'),
    'Hallucination.': ('hallucination', 'Hallucination', 'hallucination', ['hallucination', 'hallucinations'], 'IA2.1.2'),
    'IA générative (IAG).': ('ia-generative', 'IA générative', 'generative AI', ['IA générative', 'intelligence artificielle générative'], 'B.1.3'),
    'IA locale.': ('ia-locale', 'IA locale', 'local AI', ['IA locale', 'intelligence artificielle locale'], 'IA3.1.1'),
    'Inférence.': ('inference-modele', 'Inférence (d’un modèle)', 'inference', ['moteur d’inférence', "moteur d'inférence"], 'IA3'),
    'Intelligence artificielle.': ('intelligence-artificielle', 'Intelligence artificielle', 'artificial intelligence', ['intelligence artificielle'], 'B.1.3'),
    'Invite (\\emph{prompt}).': ('invite', 'Invite (prompt)', 'prompt', ['prompt', 'prompts'], 'IA4.1.1'),
    'Latence.': ('latence', 'Latence', 'latency', ['latence'], 'IA2.2.3'),
    'llama.cpp.': ('llama-cpp', 'llama.cpp', 'llama.cpp', ['llama.cpp'], 'IA3.1.1'),
    '\\emph{Logit}.': ('logit-score', 'Logit (score d’un token)', 'logit', ['logits'], 'IA2.3.1'),
    'LoRA et QLoRA.': ('lora', 'LoRA et QLoRA', 'LoRA and QLoRA', ['LoRA', 'QLoRA'], 'IA3.3.2'),
    'LLM (grand modèle de langage).': ('llm', 'LLM (grand modèle de langage)', 'large language model (LLM)', ['LLM', 'grand modèle de langage', 'grands modèles de langage'], 'B.1.3'),
    'MCP (protocole de contexte de modèle).': ('mcp', 'MCP (protocole de contexte de modèle)', 'model context protocol (MCP)', ['MCP'], 'IA4.3.3'),
    'Modalité et multimodalité.': ('multimodalite', 'Modalité et multimodalité', 'modality and multimodality', ['multimodal', 'multimodaux', 'multimodale', 'multimodalité'], 'IA2.1.1'),
    'Modèle propriétaire et à poids ouverts.': ('poids-ouverts', 'Modèle propriétaire et à poids ouverts', 'proprietary and open-weight models', ['poids ouverts', 'modèles propriétaires', 'modèle propriétaire'], 'IA2.1.1'),
    'N8N.': ('n8n', 'N8N', 'N8N', ['N8N'], 'IA4.3.1'),
    'Ollama.': ('ollama', 'Ollama', 'Ollama', ['Ollama'], 'IA3.2.1'),
    'Plafond de dépense (et garde-fous de coût).': ('plafond-depense', 'Plafond de dépense', 'spending cap', ['plafond de dépense', 'plafonds de dépense'], 'IA2.2.1'),
    'Power Automate.': ('power-automate', 'Power Automate', 'Power Automate', ['Power Automate'], 'IA4.3.3'),
    'Quantification.': ('quantification', 'Quantification (d’un modèle)', 'quantization', ['quantification'], 'IA3.1.3'),
    'RAG (génération augmentée par récupération).': ('rag', 'RAG (génération augmentée par récupération)', 'retrieval-augmented generation (RAG)', ['RAG', 'génération augmentée par récupération'], 'IA3.3.1'),
    'ReAct.': ('react', 'ReAct', 'ReAct', ['ReAct'], 'IA4.3.3'),
    'RGPD.': ('rgpd', 'RGPD', 'GDPR', ['RGPD'], 'IA2.2.2'),
    '\\emph{Softmax}.': ('softmax', 'Softmax', 'softmax', ['softmax'], 'IA2.3.1'),
    'Supervision humaine.': ('supervision-humaine', 'Supervision humaine', 'human oversight', ['supervision humaine'], 'IA2.3.3'),
    'Température.': ('temperature', 'Température (d’un modèle)', 'temperature', ['température basse', 'température élevée', 'température nulle'], 'IA2.3.1'),
    '\\emph{Token} et tokenisation.': ('token', 'Token et tokenisation', 'token and tokenization', ['token', 'tokens', 'tokenisation'], 'IA2.1.2'),
    '\\emph{Top-p} et \\emph{top-k}.': ('top-p', 'Top-p et top-k', 'top-p and top-k', ['top-p', 'top-k'], 'IA2.3.1'),
    'Transformer.': ('transformer', 'Transformer (architecture)', 'Transformer', ['architecture Transformer'], 'B.1.3'),
    'VRAM (mémoire vidéo).': ('vram', 'VRAM (mémoire vidéo)', 'VRAM (video memory)', ['VRAM'], 'IA3.1.3'),
    '\\emph{Webhook}.': ('webhook', 'Webhook', 'webhook', ['webhook', 'webhooks'], 'IA4.3.1'),
}
# déjà au glossaire du site (data mining) : non repris
DEJA = {'Réseau de neurones.'}

OCR = ('ocr', 'OCR (reconnaissance optique de caractères)', 'optical character recognition (OCR)',
       ['OCR', 'reconnaissance optique de caractères'], 'IA2.1.2',
       'Technique qui extrait le texte contenu dans une image – document scanné, photographie d’une page, formulaire rempli à la main – pour le rendre exploitable par un programme. Elle relève de la compréhension d’images, et non de leur génération ; certains modèles multimodaux y excellent, notamment pour les documents qui mêlent texte, colonnes et tableaux.')


def _plat(s):
    s = IA.citations(s, 'fr')
    s = re.sub(r'\\href\{[^{}]*\}\{([^{}]*)\}', r'\1', s)
    s = re.sub(r'\\og\s*(\{\})?\s*', '«\u00a0', s)
    s = re.sub(r'\s*\\fg\s*(\{\})?', '\u00a0»', s)
    for _ in range(3):
        s = re.sub(r'\\(?:emph|textit|texttt|textbf|text)\{([^{}]*)\}', r'\1', s)
    s = s.replace('\\_', '_').replace('\\%', '%').replace('\\ldots', '…').replace('\\oe ', 'œ').replace('\\oe{}', 'œ')
    s = re.sub(r'\$([^$]*)\$', r'\\(\1\\)', s)
    s = s.replace('---', '—').replace(' -- ', ' – ').replace('--', '–').replace('~', '\u00a0')
    s = re.sub(r'(?<!\\)[{}]', '', s)
    s = s.replace("'", '’')
    return re.sub(r'\s+', ' ', s).strip()


def entrees():
    g = IA.glossaire_brut()
    out = []
    vus = set()
    for m in re.finditer(r'\\noindent\\textbf\{(.*?)\}\\enspace\s*(.*?)(?=\n\s*\n|\\noindent\\textbf|\Z)', g, re.S):
        lab, df = m.group(1), m.group(2)
        if lab in DEJA:
            continue
        if lab not in TERMES:
            raise SystemExit('glossaire IA : terme sans correspondance ' + lab)
        gid, terme, en, formes, page = TERMES[lab]
        out.append((gid, terme, en, formes, page, _plat(df)))
        vus.add(lab)
    manque = set(TERMES) - vus
    if manque:
        raise SystemExit('glossaire IA : termes absents du LaTeX %s' % manque)
    out.append(OCR)
    return out
