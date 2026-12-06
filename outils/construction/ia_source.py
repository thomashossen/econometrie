"""Cours « Intelligence artificielle » : lecture du LaTeX de l'auteur (ia/Introduction_IA.tex).

Le cours compte quatre chapitres :
- chapitre 1 : l'ancien chapitre 1 de data mining (B.1), complété par l'avant-propos du LaTeX
  (« De l'intelligence artificielle à l'IA générative », page B.1.3) ;
- chapitres 2 à 4 : les trois sections du LaTeX, numérotées IA2, IA3, IA4 (sections IA2.1…,
  sous-sections IA2.1.1…), et la conclusion en IA4.4.

Ce module applique au LaTeX les remarques de relecture (RETOUCHES), convertit ses encadrés vers
ceux du site (focus, point de vigilance, débat, « Ce qu'il faut retenir », code) et extrait les QCM,
les mises en pratique et le glossaire. convert.py lit les chapitres par chapitre(), render.py et
comprehension.py les données par qcm() et pratiques().
"""
import os
import re

import texparse as T

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ICI, 'ia', 'Introduction_IA.tex')

# ---------------------------------------------------------------------------
# Remarques de relecture : remplacements littéraux (ancien, nouveau), tous vérifiés
# ---------------------------------------------------------------------------
RETOUCHES = [
    # chapitre 2 -----------------------------------------------------------------
    ("la différence entre usage en ligne et accès par interface de programmation (API), et",
     "la différence entre usage en ligne et accès par interface de programmation (API, c'est-à-dire un point d'accès qui permet à un programme, et non plus à un humain, d'envoyer des requêtes au modèle et d'en recevoir les réponses), et"),
    ("Aussi, cette section sera organisée en trois sous-sections.", "Aussi, ce chapitre est organisé en trois sections."),
    ("\\noindent Cette première sous-section recense", "\\noindent Cette première section recense"),
    ("C'est précisément l'alignement géométrique de ces vecteurs au sein du même espace géométrique",
     "C'est précisément l'alignement de ces vecteurs au sein du même espace géométrique"),
    ("L'extension de ce paradigme aux données purement visuelles",
     "\\end{focus}\n\n\\begin{focus}[la représentation des images en \\emph{tokens}: le \\emph{Vision Transformer}]\nL'extension de ce paradigme aux données purement visuelles"),
    ("Perplexity en a fait sa spécialité, jusqu'à une interface financière aux données sourcées.",
     "Perplexity en a fait sa spécialité, et propose même une interface consacrée à la finance, dont les réponses s'appuient sur des données de marché citées."),
    ("que la sous-section suivante outillera par une grille explicite", "que la sous-section \\lien{IA2.2.3} outillera par une grille explicite"),
    ("sur lesquelles la sous-section suivante reviendra", "sur lesquelles la section \\lien{IA2.2} reviendra"),
    ("impose une vigilance d'un type nouveau. Déléguer", "impose une vigilance d'un type nouveau: déléguer"),
    ("ce qu'on peut leur confier en confiance", "ce qu'on peut leur confier sans crainte"),
    ("gravitera naturellement vers Copilot, tandis qu'une organisation équipée de Google Workspace s'orientera vers Gemini, car",
     "se tournera le plus souvent vers Copilot, et une organisation équipée de Google Workspace vers Gemini -- sans que ce soit une règle, puisque certaines organisations retiennent les outils d'IA d'un autre éditeur que celui de leur suite bureautique --, car"),
    ("autant d'exigences que la sous-section suivante examinera en détail", "autant d'exigences que la sous-section \\lien{IA2.2.2} examinera en détail"),
    ("\\noindent Le panorama dressé, cette deuxième section aborde", "\\noindent Le panorama dressé, cette deuxième section aborde"),
    ("selon une logique économique radicalement différente que la sous-section suivante détaille.",
     "selon une logique économique radicalement différente, que les paragraphes suivants détaillent."),
    ("et l'on ne saurait, par la seule frappe d'un humain, consommer assez de \\emph{tokens} pour qu'une facturation à l'usage devienne avantageuse.",
     "et un utilisateur, même très actif, consomme en dialoguant trop peu de \\emph{tokens} pour que la facturation à l'usage lui revienne moins cher que le forfait."),
    ("ce que la première sous-section a esquissé à travers ses tableaux indicatifs", "ce que la section \\lien{IA2.1} a esquissé à travers ses tableaux indicatifs"),
    ("la logique d'adéquation que cette section a développée pour le choix individuel", "la logique d'adéquation que ce chapitre a développée pour le choix individuel"),
    ("\\noindent Cette dernière section passe de la stratégie à la technique.", "\\noindent Cette dernière section passe de la stratégie à la technique."),
    ("Le modèle encode ainsi sans puissance de calcul supplémentaire nécessaire significative, au sein même du calcul d'attention, la notion \\og ces deux \\emph{tokens} sont distants de $k$ positions\\fg, propriété qui se transpose naturellement à des contextes plus longs que ceux vus à l'entraînement.",
     "Le modèle encode ainsi, au sein même du calcul d'attention et sans puissance de calcul supplémentaire significative, l'idée \\og ces deux \\emph{tokens} sont distants de $k$ positions\\fg, propriété qui se transpose naturellement à des contextes plus longs que ceux vus à l'entraînement."),
    # limites de l'interface en ligne : liste
    ("Ce mode atteint cependant ses limites dès qu'on sort de l'usage interactif humain. Il est conçu pour",
     "Ce mode atteint cependant ses limites dès qu'on sort de l'usage interactif humain:\n\\begin{itemize}\n\\item il est conçu pour"),
    ("ou intégrer le modèle dans une chaîne logicielle. Il offre en outre", "ou intégrer le modèle dans une chaîne logicielle;\n\\item il offre en outre"),
    ("encadré par des quotas pensés pour l'humain. Enfin, il ne permet pas", "encadré par des quotas pensés pour l'humain;\n\\item enfin, il ne permet pas"),
    ("ni de l'insérer dans un flux de travail outillé. Ces limites", "ni de l'insérer dans un flux de travail outillé.\n\\end{itemize}\nCes limites"),
    ("que la sous-section suivante aborde.", "que la sous-section \\lien{IA2.3.3} aborde."),
    # trois bonnes pratiques : liste
    ("à un petit nombre de \\textbf{bonnes pratiques} transversales. La première concerne",
     "à un petit nombre de \\textbf{bonnes pratiques} transversales:\n\\begin{itemize}\n\\item la première concerne"),
    ("une condition de soutenabilité de l'usage à l'échelle. La deuxième pratique", "une condition de soutenabilité de l'usage à l'échelle;\n\\item la deuxième pratique"),
    ("mais à la rigueur de son intégration:", "mais à \\emph{la rigueur de son intégration}:"),
    ("d'un système de production digne de confiance. La troisième pratique", "d'un système de production digne de confiance;\n\\item la troisième pratique"),
    ("mais la condition d'un usage à la fois efficace et responsable. La maîtrise technique culmine",
     "mais la condition d'un usage à la fois efficace et responsable.\n\\end{itemize}\nLa maîtrise technique culmine"),
    ("À défaut, l'interface en ligne reste le bon choix", "À défaut, ce qui est le cas dans la plupart des situations courantes, l'interface en ligne reste le bon choix"),
    # chapitre 3 -----------------------------------------------------------------
    ("\\noindent Comme on l'a déjà expliqué dans la section précédente,", "\\noindent Comme on l'a déjà expliqué au chapitre précédent,"),
    ("que l'on propage de la sortie vers l'entrée: $\\frac{\\partial \\mathcal{L}}{\\partial W^{[l]}}=\\frac{\\partial \\mathcal{L}}{\\partial a^{[l]}}\\cdot\\frac{\\partial a^{[l]}}{\\partial z^{[l]}}\\cdot\\frac{\\partial z^{[l]}}{\\partial W^{[l]}}$,  où",
     "que l'on propage de la sortie vers l'entrée:\n\\[\\frac{\\partial \\mathcal{L}}{\\partial W^{[l]}}=\\frac{\\partial \\mathcal{L}}{\\partial a^{[l]}}\\cdot\\frac{\\partial a^{[l]}}{\\partial z^{[l]}}\\cdot\\frac{\\partial z^{[l]}}{\\partial W^{[l]}}\\]\noù"),
    ("soit $m_t=\\beta_1 m_{t-1}+(1-\\beta_1)\\,g_t$ et $v_t=\\beta_2 v_{t-1}+(1-\\beta_2)\\,g_t^{2}$,  puis, après correction du biais d'initialisation ($\\widehat{m}_t=m_t/(1-\\beta_1^{t})$ et $\\widehat{v}_t=v_t/(1-\\beta_2^{t})$), met à jour le paramètre selon la dynamique $\\theta_{t+1}=\\theta_t-\\frac{\\eta}{\\sqrt{\\widehat{v}_t}+\\epsilon}\\,\\widehat{m}_t-\\eta\\lambda\\theta_t.$ Le premier terme",
     "soit, en notant $g_t$ le gradient à l'itération $t$:\n\\[\\begin{cases} m_t=\\beta_1 m_{t-1}+(1-\\beta_1)\\,g_t\\\\ v_t=\\beta_2 v_{t-1}+(1-\\beta_2)\\,g_t^{2}\\end{cases}\\]\npuis corrige le biais d'initialisation:\n\\[\\widehat{m}_t=\\frac{m_t}{1-\\beta_1^{t}}\\qquad \\widehat{v}_t=\\frac{v_t}{1-\\beta_2^{t}}\\]\net met à jour le paramètre selon la dynamique:\n\\[\\theta_{t+1}=\\theta_t-\\frac{\\eta}{\\sqrt{\\widehat{v}_t}+\\epsilon}\\,\\widehat{m}_t-\\eta\\lambda\\theta_t\\]\nLe premier terme"),
    ("longuement étudiée à la section~2,", "longuement étudiée au chapitre~\\lien{IA3},"),
    ("Le moteur d'inférence ne manipule pas les poids dans n'importe quel format.",
     "\n\n\\begin{focus}[le format GGUF et l'accélération matérielle]\nLe moteur d'inférence ne manipule pas les poids dans n'importe quel format."),
    ("à condition que la mémoire vive de la carte le permette. Le bloc ci-dessous illustre",
     "à condition que la mémoire vive de la carte le permette.\n\\end{focus}\n\nLe bloc ci-dessous illustre"),
    ("attachées au {traitement} lui-même: licéité, minimisation, information des personnes",
     "attachées au {traitement} lui-même: licéité (une base légale et une finalité légitime pour chaque traitement), minimisation (ne traiter que les données strictement nécessaires), information des personnes"),
    ("à réserver aux machines les plus contraintes.",
     "à réserver aux machines les plus contraintes. Cette perte s'explique par la sensibilité des réseaux de neurones à de petites variations de leurs poids: chaque arrondi introduit une légère erreur, et ces erreurs se propagent et s'accumulent d'une couche à l'autre jusqu'à modifier la distribution des \\emph{tokens} produits."),
    ("Sous les codes \\texttt{Q4} et \\texttt{Q8} se cache",
     "Pourquoi s'intéresser à la mécanique de la quantification? Parce qu'elle explique ce que l'on gagne et ce que l'on perd en choisissant \\texttt{Q4} plutôt que \\texttt{Q8}, et pourquoi la compression naïve des très grands modèles a longtemps échoué. Sous les codes \\texttt{Q4} et \\texttt{Q8} se cache"),
    ("définit une consigne permanente -- le \\emph{prompt} système -- qui oriente",
     "définit une consigne permanente -- le \\textbf{\\emph{prompt} système} -- qui oriente"),
    ("# relance pull = met a jour", "# relance pull = met à jour"),
    ("\\noindent Les fondements posés, cette sous-section passe à la pratique.", "\\noindent Les fondements posés, cette section passe à la pratique."),
    ("\\subsubsection{Intégration applicative}\n\n",
     "\\subsubsection{Intégration applicative}\n\nLes interfaces graphiques conviennent à l'usage quotidien; pour intégrer l'IA locale dans un programme, il faut passer par son interface de programmation. "),
    ("Pour le développeur, le langage", "Une fois l'API comprise, reste à l'appeler depuis un programme. Pour le développeur, le langage"),
    ("Sous la couche de confort qu'offre Ollama", "Ces trois voies reposent toutes sur Ollama; pour les usages qui en dépassent les limites, il faut descendre d'un niveau. Sous la couche de confort qu'offre Ollama"),
    ("Le bloc ci-dessous présente les trois approches sur un même exemple minimal.",
     "Le bloc ci-dessous présente les trois approches sur un même exemple minimal: envoyer au modèle local \\texttt{mistral} le message \\og Bonjour!\\fg{} et afficher sa réponse. Seule change la manière d'appeler le modèle; le résultat est le même."),
    ("\\noindent La troisième sous-section dépasse l'usage interactif", "\\noindent La troisième section dépasse l'usage interactif"),
    ("Le mécanisme repose sur la notion d'",
     "Encore faut-il savoir quels passages retrouver, et c'est là qu'interviennent les \\emph{embeddings}: ils permettent de chercher dans les documents ce qui correspond au \\emph{sens} de la question, et non seulement à ses mots. Le mécanisme repose sur la notion d'"),
    ("\\textbf{Chroma} et \\textbf{FAISS} sont les plus répandues",
     "\\textbf{Chroma} (une base de données vectorielle libre, utilisable depuis Python) et \\textbf{FAISS} (une bibliothèque libre de recherche de similarité, développée par Meta) sont les plus répandues"),
    ("Enfin, le \\textbf{découpage} des documents en passages mérite un soin particulier",
     "\n\nReste un point qui conditionne l'efficacité de tout RAG local: le \\textbf{découpage} des documents en passages, qui mérite un soin particulier"),
    ("Le second levier, que nous avons déjà étudié dans la section précédente,", "Le second levier, que nous avons déjà étudié en \\lien{IA2.3.1},"),
    ("afin d'obtenir des réponses sobres et reproductibles.",
     "afin d'obtenir des réponses sobres et stables d'une exécution à l'autre (la température basse réduit la variabilité, elle ne garantit pas l'exactitude)."),
    ("que nous détaillerons davantage dans la sous-section~3.3.", "que nous détaillerons davantage dans la section~\\lien{IA4.3}."),
    ("elle est plus sûre pour les données, pas nécessairement plus exacte dans ses réponses.",
     "elle est plus sûre à l'aune de la confidentialité des données, pas nécessairement quant à l'exactitude de ses réponses."),
    ("L'autonomie de l'IA locale a donc pour contrepartie la responsabilité de l'utilisateur.",
     "L'autonomie de l'IA locale a donc pour contrepartie la responsabilité de l'utilisateur: ces garanties sont indispensables à tout usage maîtrisé de l'IA dans un cadre professionnel."),
    ("\\item L'AI Act module les obligations", "\\item L'\\emph{AI Act} module les obligations"),
    # chapitre 4 -----------------------------------------------------------------
    ("Trois sous-sections structurent ce parcours.", "Trois sections structurent ce parcours."),
    ("Cette première session est donc consacrée", "Cette section est donc consacrée"),
    ("le pont naturel vers le travail en Python abordé dès la deuxième sous-section.", "le pont naturel vers le travail en Python abordé dès la section \\lien{IA4.2}."),
    ("On distingue communément cinq éléments dont la présence améliore presque toujours la qualité de la réponse: le \\textbf{rôle} (qui?), qui assigne",
     "On distingue communément cinq éléments dont la présence améliore presque toujours la qualité de la réponse:\n\\begin{itemize}\n\\item le \\textbf{rôle} (qui?), qui assigne"),
    ("(\\og tu es un juriste spécialisé en droit du travail\\fg); la \\textbf{tâche} (quoi?)",
     "(\\og tu es un juriste spécialisé en droit du travail\\fg);\n\\item la \\textbf{tâche} (quoi?)"),
    ("\\og classe\\fg, \\og compare\\fg); le \\textbf{contexte}", "\\og classe\\fg, \\og compare\\fg);\n\\item le \\textbf{contexte}"),
    ("(le public visé, l'objectif, les contraintes); le \\textbf{format}", "(le public visé, l'objectif, les contraintes);\n\\item le \\textbf{format}"),
    ("(une liste, un tableau, un courriel, un objet structuré); et enfin les \\textbf{exemples}", "(une liste, un tableau, un courriel, un objet structuré);\n\\item et enfin les \\textbf{exemples}"),
    ("(et peuvent également présenter de mauvais exemples à ne pas suivre). Tous ces points",
     "(et peuvent également présenter de mauvais exemples à ne pas suivre).\n\\end{itemize}\nUn moyen mnémotechnique comme \\og RoTaCoFoEx\\fg{} (rôle, tâche, contexte, format, exemples) aide à n'en oublier aucun. Tous ces points"),
    ("\\og n'invente aucun chiffre\\fg", "\\og n'utilise que les chiffres du rapport\\fg"),
    ("n'invente aucun chiffre; signale les manques.", "n'utilise que les chiffres du rapport; signale les manques."),
    ("ChatGPT orchestre alors un entretien de cadrage méthodique.",
     "ChatGPT pose alors une série de questions ciblées (public, objectif, format, contraintes) avant de rédiger la consigne. Ces échanges préalables consomment des \\emph{tokens}, mais ce surcoût, ponctuel, est vite amorti si la consigne obtenue est réutilisée."),
    ("(par exemple, l'usage de balises XML claires,",
     "(par exemple, l'usage de balises XML claires -- des repères comme \\texttt{<contexte>}\\ldots\\texttt{</contexte>} qui délimitent les parties de la consigne --,"),
    ("relève déjà de la deuxième session:", "relève déjà de la section \\lien{IA4.2}:"),
    ("# Appel d'un modèle (détaillé en session 2).", "# Appel d'un modèle (détaillé en section 4.2)."),
    ("rappelé dans le cours sur le choix des modèles.", "rappelé au chapitre \\lien{IA2}."),
    ("un paragraphe dense aéré pour une lecture rapide.", "un paragraphe dense aéré pour une lecture rapide, \\emph{etc}."),
    ("réduit les biais les plus visibles, mais ne les supprime pas.",
     "réduit les biais les plus visibles, mais ne les supprime pas, et peut même en introduire de nouveaux par surcorrection."),
    ("l'ensemble des réponses ultérieures s'y conforme sans qu'il faille la rappeler.",
     "l'ensemble des réponses ultérieures s'y conforme sans qu'il faille la rappeler. Elle n'est pas gratuite pour autant: la consigne système est renvoyée au modèle avec chaque requête et consomme donc des \\emph{tokens} d'entrée à chaque appel, coût que la mise en cache du contexte permet de réduire."),
    ("Elle prépare directement la deuxième session,", "Elle prépare directement la section \\lien{IA4.2},"),
    ("Le même fait, transposé en trois registres, illustre la plasticité décrite plus haut: seuls changent le vocabulaire, le niveau de détail et l'angle, jamais la véracité du fond. C'est précisément là que la vigilance s'impose, car une transposition trop libre pourrait, par exemple, minimiser à tort un impact réel auprès des utilisateurs; la relecture sur le fond garde donc tout son rôle.",
     "Le même fait, transposé en trois registres, illustre la plasticité décrite plus haut: seuls doivent changer le vocabulaire, le niveau de détail et l'angle. La vigilance s'impose pourtant, et l'exemple lui-même le montre: le troisième registre parle d'une mise à jour \\og décalée de quelques jours\\fg{} alors que le report est de deux semaines. En voulant rassurer, la transposition a minimisé l'impact réel; seule une relecture sur le fond, par quelqu'un qui connaît le fait brut, permet de repérer ce glissement."),
    ("Une mise à jour prevue est décalée de quelques jours.", "Une mise à jour prévue est décalée de quelques jours."),
    ("étudié en détail dans les deux sections précédentes,", "étudié en détail aux chapitres \\lien{IA2} et \\lien{IA3},"),
    ("fait la jonction entre les deux premières sessions.", "fait la jonction entre les sections \\lien{IA4.1} et \\lien{IA4.2}."),
    ("que la deuxième session reprendra méthodiquement,", "que la section \\lien{IA4.2} reprendra méthodiquement,"),
    ("Là où la première session a montré comment dialoguer avec un modèle et comment protéger ce dialogue, la deuxième montrera",
     "Là où la section \\lien{IA4.1} a montré comment dialoguer avec un modèle et comment protéger ce dialogue, la section \\lien{IA4.2} montrera"),
    ("\\noindent La première sous-section a montré comment dialoguer avec un modèle", "\\noindent La section \\lien{IA4.1} a montré comment dialoguer avec un modèle"),
    ("que cette sous-section expose pas à pas", "que cette section expose pas à pas"),
    ("on introduit ensuite la séparation entre dorsale et façade,",
     "on introduit ensuite la séparation entre dorsale (\\emph{backend}, la partie du programme qui s'exécute sur le serveur et fait les calculs) et façade (\\emph{frontend}, la page que l'utilisateur voit dans son navigateur),"),
    ("ne doit pas s'effrayer de cette sous-section:", "ne doit pas s'effrayer de cette section:"),
    ("les notions de la sous-section précédente:", "les notions de la section \\lien{IA4.1}:"),
    ("Le réflexe à prendre est d'activer l'environnement virtuel à chaque session de travail sur le projet, avant toute autre opération;",
     "\\emph{Le réflexe à prendre est d'activer l'environnement virtuel à chaque session de travail sur le projet, avant toute autre opération};"),
    ("développée au fil de cette session,", "développée au fil de cette section,"),
    ("l'application que cette session construit pas à pas.", "l'application que cette section construit pas à pas."),
    ("En Python, le cadre logiciel {FastAPI} permet", "En Python, le cadre logiciel {FastAPI} (une bibliothèque libre et gratuite) permet"),
    ("Ce rôle revient à \\myind{Uvicorn}, que l'on lance", "Ce rôle revient à \\myind{Uvicorn}, un serveur web léger écrit en Python, que l'on lance"),
    ("ce que réalise la sous-section suivante.", "ce que réalise la sous-section \\lien{IA4.2.3}."),
    ("conformément aux principes de la première session,", "conformément aux principes de la section \\lien{IA4.1},"),
    ("ont été étudiés dans le cours sur le choix des modèles et ne sont ici que rappelés.", "ont été étudiés en \\lien{IA2.3.1} et ne sont ici que rappelés."),
    ("comme le développe le cours dédié.", "comme le développe le chapitre \\lien{IA3}."),
    ("ainsi que le rappelle le cours sur le choix des modèles à propos du traitement de masse.", "ainsi que le rappelle la sous-section \\lien{IA2.3.3} à propos du traitement de masse."),
    ("Pour un usage documentaire, on fixe une {température basse}", "Pour un assistant qui doit répondre fidèlement à partir de documents, on fixe une {température basse}"),
    ("-- mécanique approfondie dans le cours sur l'IA locale.", "-- mécanique approfondie en \\lien{IA3.3.1}."),
    ("de réessayer avec recul exponentiel,", "de réessayer avec la technique du recul exponentiel,"),
    ("\\noindent Les deux premières sous-sessions ont conduit du dialogue à l'application codée en Python.",
     "\\noindent Les sections \\lien{IA4.1} et \\lien{IA4.2} ont conduit du dialogue à l'application codée en Python."),
    ("Là où l'application de la sous-section précédente", "Là où l'application de la section \\lien{IA4.2}"),
    ("\\myind{N8N} est un outil d'\\textbf{orchestration} qui permet",
     "\\myind{N8N} est un logiciel libre d'\\textbf{orchestration}, utilisable dans le navigateur et installable sur sa propre machine, qui permet"),
    ("exactement comme le point d'entrée FastAPI de la sous-section précédente,", "exactement comme le point d'entrée FastAPI de la section \\lien{IA4.2},"),
    ("l'architecture conçue en code à la session précédente.", "l'architecture conçue en code en section \\lien{IA4.2}."),
    ("La parenté avec le travail de la sous-section n'est pas fortuite", "La parenté avec le travail de la section \\lien{IA4.2} n'est pas fortuite"),
    ("l'architecture de génération augmentée vue à la sous-section précédente.", "l'architecture de génération augmentée vue en section \\lien{IA4.2}."),
    ("exactement l'appel API codé à la sous-section précédente,", "exactement l'appel API codé en section \\lien{IA4.2},"),
    ("tout comme on interrogeait le point d'entrée FastAPI à la sous-section précédente.", "tout comme on interrogeait le point d'entrée FastAPI en section \\lien{IA4.2}."),
    ("exactement les appels codés à la sous-section --", "exactement les appels codés en section \\lien{IA4.2} --"),
    ("l'architecture de génération augmentée de la sous-section précédente --", "l'architecture de génération augmentée de la section \\lien{IA4.2} --"),
    ("vers laquelle la dernière sous-section fait transition.", "vers laquelle le chapitre \\lien{IA3} a ouvert la voie."),
    ("traitée dans le cours sur l'économie de l'usage,", "traitée en \\lien{IA2.2.2},"),
    ("déjà rencontrée à la première session;", "déjà rencontrée en section \\lien{IA4.1};"),
    # conclusion -----------------------------------------------------------------
    ("L'avant-propos a posé le vocabulaire", "La section \\lien{B.1.3} a posé le vocabulaire"),
    ("La première section a appris à \\textbf{choisir}", "Nous avons d'abord appris à \\textbf{choisir}"),
    ("La deuxième a appris à", "Nous avons ensuite appris à"),
    ("La troisième, enfin, a appris à", "Nous avons enfin appris à"),
    ("bâtir un projet Python autour d'un modèle, et orchestrer un agent capable d'agir, du \\emph{prompt} jusqu'au déploiement.",
     "bâtir un projet Python autour d'un modèle, orchestrer un agent capable d'agir, puis mettre en ligne un site qui se met à jour de lui-même, du \\emph{prompt} jusqu'au déploiement."),
    ("mais ne décharge jamais de la responsabilité finale", "mais ne décharge en aucun cas de la responsabilité finale"),
    # chapitre de l'IA responsable (décembre 2026) : renvoi dans le quatrième principe
    ("le choix du compte, la protection des secrets et des clefs. Le cinquième",
     "le choix du compte, la protection des secrets et des clefs; le chapitre~\\lien{IAR} a montré que cette conformité se construit et se documente, de la mesure des biais à la qualification de chaque système au regard du règlement européen sur l'IA. Le cinquième"),
    ("à charge, désormais, de les mettre en \\oe uvre.", "à charge, désormais, pour chacun de les mettre en \\oe uvre."),
]

# Paragraphe du découpage en 4.2.3 (trop proche de 3.3.1) : version courte, renvoyant à 3.3.1
RAG_423_DEBUT = "Par exemple, la \\textbf{génération augmentée par récupération}, dont on rappelle"
RAG_423 = (
    "La génération augmentée par récupération, présentée en \\lien{IA3.3.1}, en offre un bon exemple. On en rappelle seulement "
    "le point de départ: un document est souvent trop volumineux pour être fourni en entier au modèle, si bien qu'on le découpe "
    "en {fragments} (\\emph{\\textbf{chunks}}) pour ne transmettre que les plus pertinents pour la question posée. Reste à préciser "
    "ce que la section \\lien{IA3.3} laissait de côté: la manière de découper. Deux paramètres en gouvernent l'effet. La {taille} "
    "des fragments arbitre entre précision et contexte: des fragments trop petits isolent des bribes dépourvues de leur contexte, "
    "tandis que des fragments trop grands diluent l'information pertinente dans du texte superflu et coûtent davantage. "
    "Le \\textbf{chevauchement} (\\emph{overlap}) fait empiéter légèrement chaque fragment sur le suivant, afin qu'une information "
    "située à la frontière de deux fragments ne soit pas tronquée. En pratique, on respecte autant que possible les frontières "
    "naturelles du texte -- paragraphes, phrases -- plutôt qu'une coupe arbitraire au caractère près, et l'on ajuste ces réglages "
    "empiriquement, selon la nature des documents et la qualité des réponses observées. L'encadré ci-dessous donne une "
    "implémentation simple de ce découpage, par fenêtres glissantes avec chevauchement; la recherche des fragments par "
    "similarité de sens (\\emph{embeddings}) reste celle décrite en \\lien{IA3.3.1}.")

# Étude de cas (remarque de relecture : rendre la grille de décision concrète)
ETUDE_CAS = r"""
\begin{focus}[une étude de cas: une petite entreprise et trois besoins]
Une société de conseil de quinze personnes, équipée de Microsoft~365, veut gagner du temps sur trois tâches: rédiger les comptes rendus de réunion, répondre aux demandes de devis, et extraire chaque mois les montants de quelque 800~factures fournisseurs reçues en PDF scanné. Appliquons la grille de décision du tableau~\ref{tab:grille}, besoin par besoin.
\begin{itemize}
\item \textbf{Comptes rendus.} Tâche intermédiaire et interactive, sur des données internes peu sensibles, déjà présentes dans l'écosystème de l'entreprise (réunions Teams, documents partagés): l'assistant intégré, Microsoft~365 Copilot, est le choix naturel, à condition de raisonner en coût complet (environ 30~dollars par poste et par mois, en plus de la licence existante) et de ne l'attribuer qu'aux collaborateurs qui en ont réellement l'usage.
\item \textbf{Devis.} Rédaction courante à partir d'un modèle de document: une formule intermédiaire d'abonnement suffit, mais il faut passer par une formule d'entreprise dès lors que les devis contiennent des données de clients, pour bénéficier de l'engagement de non-réutilisation des données.
\item \textbf{Factures.} Tâche simple et répétitive, en volume, avec reconnaissance de caractères (OCR): c'est un traitement par API, avec un petit modèle multimodal, à température nulle et en lots. Avec environ 1\,500~\emph{tokens} d'entrée et 200~\emph{tokens} de sortie par facture, 800~factures représentent 1,2~million de \emph{tokens} d'entrée et 160\,000 de sortie par mois, soit moins d'un dollar avec un petit modèle, et deux fois moins en traitement par lots. On le vérifie sur un échantillon de factures avant de généraliser, et l'on pose un plafond de dépense sur le compte d'API. Si les factures contenaient des données très sensibles, un modèle local doté d'OCR éviterait tout transfert.
\end{itemize}
La solution n'est donc pas un outil unique, mais un portefeuille: chaque besoin reçoit l'outil le moins puissant qui suffit, et le budget se raisonne en coût complet plutôt qu'en prix d'appel.
\end{focus}
"""

# Avant-propos : l'encadré « Savoir lire et utiliser ce cours » passe dans la présentation du cours
SAVOIR_LIRE = re.compile(r'\\begin\{(alertbox|vigilance)\}\[Savoir lire et utiliser ce cours\].*?\\end\{\1\}', re.S)

# Mots sans accents dans les commentaires et les titres des codes
ACCENTS_CODE = [
    ('# 1. Base documentaire decoupée en passages', '# 1. Base documentaire découpée en passages'),
    ('# 3. A la requête', '# 3. À la requête'),
    ('le passage retrouve dans le prompt', 'le passage retrouvé dans le prompt'),
    ('# cle factice', '# clef factice'),
    ('Docker Desktop installe et démarre', 'Docker Desktop installé et démarré'),
    ('Le premier compte crée devient administrateur', 'Le premier compte créé devient administrateur'),
    ('{Un modelfile pour un assistant de redaction administrative}', '{Un modelfile pour un assistant de rédaction administrative}'),
    ('{Exécuter un modele directement avec llama.cpp}', '{Exécuter un modèle directement avec llama.cpp}'),
    ('# Verifier que l\'installation a réussi', '# Vérifier que l\'installation a réussi'),
    ('une icône de lama apparait', 'une icône de lama apparaît'),
    ('# même modele, quantif.', '# même modèle, quantif.'),
    ('# INVITE STRUCTUREE', '# INVITE STRUCTURÉE'),
    ('# Etape ', '# Étape '),
    ('# On accede au secret', '# On accède au secret'),
    ('n\'apparait jamais dans le code', 'n\'apparaît jamais dans le code'),
    ('"""Genère une clef secrète', '"""Génère une clef secrète'),
    ('A conserver hors du depot', 'À conserver hors du dépôt'),
    ('chiffre vers {fichier_chiffre}', 'chiffré vers {fichier_chiffre}'),
    ('dechiffre vers {fichier_restaure}', 'déchiffré vers {fichier_restaure}'),
    ('# secrets reels', '# secrets réels'),
    ('# modèle des secrets (versionné)', '# modèle des secrets (versionné)'),
    ('# 1. Verifier l\'outillage', '# 1. Vérifier l\'outillage'),
    ('# 2. Creer le projet', '# 2. Créer le projet'),
    ('(l\'interpreteur repond)', '(l\'interpréteur répond)'),
    ('(on est au bon endroit)', '(on est au bon endroit)'),
    ('# le prompt prefixe desormais (.venv)', '# le prompt est désormais préfixé par (.venv)'),
    ('# 4. Installer les dependances et les figer', '# 4. Installer les dépendances et les figer'),
    ('# 5. Esquisser la structure', '# 5. Esquisser la structure'),
    ('Noeud', 'Nœud'),
    ('noeuds', 'nœuds'),
    ('"Réponds uniquement a partir du contexte fourni."', '"Réponds uniquement à partir du contexte fourni."'),
    ('# Cas : agent documentaire sollicite 3000 fois par mois', '# Cas : agent documentaire sollicité 3000 fois par mois'),
    ('# Variante : réduire les fragments de 4 a 2', '# Variante : réduire les fragments de 4 à 2'),
    ('choisir un modele adéquat', 'choisir un modèle adéquat'),
    ('# La dorsale (DORSALE) traite', '# La DORSALE traite'),
]

LIGNE_COMMENTEE = re.compile(r'(?m)^[ \t]*%.*\n?')


def _lire():
    return open(SOURCE, encoding='utf-8').read()


def _groupe(s, i):
    """s[i] == '{' : (contenu, fin)."""
    return T.read_group(s, i)


def _pratiques_brutes(src):
    """Les trois « mises en pratique » (commentées dans le LaTeX) : énoncé, corrigé (code), conclusion."""
    out = []
    for m in re.finditer(r'%\\begin\{focus\}\[[Mm]ise en pratique[^\]]*session (\d)\]\n(.*?)(?=\n[^%]|\Z)', src, re.S):
        bloc = '\n'.join(l[1:] if l.startswith('%') else l for l in m.group(2).split('\n'))
        enonce = bloc.split('\\end{focus}')[0].strip()
        code = re.search(r'\\begin\{codebox\}\{[^\n]*\}\n(.*?)\\end\{codebox\}', bloc, re.S)
        fin = re.search(r'\\noindent (.*)', bloc, re.S)
        out.append(dict(session=int(m.group(1)), enonce=enonce, code=code.group(1).rstrip('\n') if code else '',
                        fin=fin.group(1).strip() if fin else ''))
    return out


def _convertir_codebox(s):
    out, i = [], 0
    pat = re.compile(r'\\begin\{codebox\}\{')
    while True:
        m = pat.search(s, i)
        if not m:
            out.append(s[i:])
            break
        out.append(s[i:m.start()])
        titre, j = _groupe(s, m.end() - 1)
        k = s.index('\\end{codebox}', j)
        code = s[j:k].strip('\n')
        out.append('\\begin{codeia}[%s]\n\\begin{lstlisting}\n%s\n\\end{lstlisting}\n\\end{codeia}' % (titre, code))
        i = k + len('\\end{codebox}')
    return ''.join(out)


def _remplacer_cmd(s, nom, gabarit):
    """\\nom{x} -> gabarit % x (accolades équilibrées)."""
    out, i = [], 0
    pat = re.compile(r'\\' + nom + r'\{')
    while True:
        m = pat.search(s, i)
        if not m:
            out.append(s[i:])
            break
        out.append(s[i:m.start()])
        x, j = _groupe(s, m.end() - 1)
        out.append(gabarit % x)
        i = j
    return ''.join(out)


def _colonnes(spec):
    spec = re.sub(r'>\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', '', spec)
    spec = re.sub(r'p\{[^}]*\}', 'l', spec)
    n = len(re.findall(r'[lcrX]', spec))
    return 'l' * n


def _tables(s):
    def rep(m):
        corps = s_ = m.group(0)
        i = corps.index('\\begin{tabularx}') + len('\\begin{tabularx}')
        _w, i = _groupe(corps, i)
        spec, i = _groupe(corps, i)
        return '\\begin{tabular}{%s}' % _colonnes(spec) + corps[i:].replace('\\end{tabularx}', '\\end{tabular}')
    s = re.sub(r'\\begin\{tabularx\}.*?\\end\{tabularx\}', rep, s, flags=re.S)
    s = re.sub(r'\\begin\{tabular\}\{(p\{[^}]*\}\s*)+\}', lambda m: '\\begin{tabular}{%s}' % _colonnes(m.group(0)[15:-1]), s)
    s = re.sub(r'\\renewcommand\{\\arraystretch\}\{[^}]*\}', '', s)
    s = re.sub(r'\\setlength\{\\tabcolsep\}\{[^}]*\}', '', s)
    s = re.sub(r'\\(toprule|midrule|bottomrule)', r'\\hline', s)
    return s


def _environnements(s):
    # focus : approfondissements mathématiques (« [avancé] ») repliés
    def focus(m):
        titre, j = T.read_optional(s_[0], m.end())
        return m.group(0), titre, j
    out, i = [], 0
    pat = re.compile(r'\\begin\{focus\}')
    src = s
    while True:
        m = pat.search(src, i)
        if not m:
            out.append(src[i:])
            break
        out.append(src[i:m.start()])
        titre, j = T.read_optional(src, m.end())
        k = src.index('\\end{focus}', j)
        corps = src[j:k]
        titre = titre or ''
        if 'avancé' in titre:
            titre = re.sub(r'\s*\\texttt\{\[avancé\]\}', '', titre).strip()
            out.append('\\begin{focusplus}[%s]%s\\end{focusplus}' % (titre, corps))
        else:
            out.append('\\begin{focus}[%s]%s\\end{focus}' % (titre, corps))
        i = k + len('\\end{focus}')
    s = ''.join(out)
    s = re.sub(r'\\begin\{alertbox\}(?!\[)', r'\\begin{vigilance}[Point de vigilance]', s)
    s = s.replace('\\begin{alertbox}', '\\begin{vigilance}').replace('\\end{alertbox}', '\\end{vigilance}')
    s = re.sub(r'\\begin\{debat\}\{', '\\\\begin{debat}ZZDEBAT{', s)
    out, i = [], 0
    while True:
        k = s.find('\\begin{debat}ZZDEBAT{', i)
        if k < 0:
            out.append(s[i:])
            break
        out.append(s[i:k])
        titre, j = _groupe(s, k + len('\\begin{debat}ZZDEBAT'))
        out.append('\\begin{debat}[%s]\n' % titre)
        i = j
    s = ''.join(out)
    s = s.replace('\\begin{retenir}', '\\begin{synthese}').replace('\\end{retenir}', '\\end{synthese}')
    s = _remplacer_cmd(s, 'myind', '\\textbf{%s}')
    s = _tables(s)
    s = re.sub(r'\\markboth\{[^{}]*\}\{[^{}]*\}', '', s)
    s = re.sub(r'\\(?:sub)*section\*?\{(?:Avant-propos|Conclusion|Glossaire)[^\n]*\n', lambda m: m.group(0), s)
    return s


def _qcm(bloc_ex, bloc_co):
    """(titre, [(question, [options], [indices justes], explication)])."""
    titre = re.match(r'\\begin\{exercices\}\[([^\]]*)\]', bloc_ex).group(1)
    items = []
    corps = bloc_ex[bloc_ex.index('\\begin{qcm}') + 11:bloc_ex.index('\\end{qcm}')]
    for q in re.split(r'\n\\item\s', '\n' + corps.strip())[1:]:
        enonce, reste = q.split('\\begin{choix}', 1)
        opts = [o.strip() for o in re.split(r'\\item\s', reste.split('\\end{choix}')[0])[1:]]
        items.append([enonce.strip(), opts])
    cor = bloc_co[bloc_co.index('\\begin{corrige}') + 15:bloc_co.rindex('\\end{corrige}')]
    for m in re.finditer(r'\\textbf\{Q(\d+) -+ ([^}]*)\}\s*(.*?)(?=\\par\\smallskip|\\textbf\{Q\d|\Z)', cor, re.S):
        k = int(m.group(1)) - 1
        lettres = re.findall(r'\(([a-h])\)', m.group(2))
        items[k] += [[ord(x) - 97 for x in lettres], m.group(3).strip()]
    return titre, [tuple(x) for x in items]


# Figures de l'avant-propos : étiquettes qui se chevauchaient une fois rendues
RETOUCHES += [('  \\node[align=center] at (-0.85,0) {\\bfseries Traitement\\\\ \\bfseries du langage\\\\(NLP)};\n  \\node[align=center] at (3.6,0) {\\bfseries Apprentissage\\\\ \\bfseries automatique\\\\(ML)};', '  \\node[align=center] at (-1.0,-0.2) {\\bfseries Traitement\\\\ \\bfseries du langage\\\\(NLP)};\n  \\node[align=center] at (3.8,-0.2) {\\bfseries Apprentissage\\\\ \\bfseries automatique\\\\(ML)};'), ('  \\node[align=center, font=\\footnotesize] at (1.4,0) {NLP moderne\\\\(statistique,\\\\neuronal)};\n  \\node[align=center, font=\\scriptsize\\itshape] at (-0.5,1.5) {NLP symbolique\\\\(règles écrites à la main)};\n  \\node[align=center, font=\\scriptsize\\itshape] at (3.15,1.5) {Vision, audio,\\\\prévision, fraude\\ldots};', '  \\node[align=center, font=\\scriptsize] at (1.4,0) {NLP\\\\moderne\\\\(statistique,\\\\neuronal)};\n  \\node[align=center, font=\\scriptsize\\itshape] at (-0.95,1.35) {NLP symbolique\\\\(règles écrites\\\\à la main)};\n  \\node[align=center, font=\\scriptsize\\itshape] at (3.75,1.35) {Vision, audio,\\\\prévision,\\\\fraude\\ldots};'), ("  \\node[align=center, font=\\scriptsize] at (8.75,1.35) {Distribution sur le vocabulaire\\\\ $\\rightarrow$ on \\emph{tire} un \\emph{token}, on l'ajoute, on recommence};", "  \\node[align=center, font=\\scriptsize] at (8.3,2.0) {Distribution sur le vocabulaire\\\\ $\\rightarrow$ on \\emph{tire} un \\emph{token}, on l'ajoute, on recommence};")]


# Panorama de l'IA mis à jour en décembre 2026 (modèles, abonnements, tarifs d'API)
RETOUCHES += [
    ("Anthropic, par exemple, distingue mi-2026 trois gammes -- {Haiku}, {Sonnet} et {Opus} -- par ordre croissant de puissance, de latence et de coût; OpenAI propose des variantes de GPT plus ou moins rapides et plus ou moins orientées vers le raisonnement; Google sépare ses modèles {Flash}, optimisés pour la vitesse et le faible coût, de ses modèles {Pro}, plus capables mais plus onéreux.",
     "Anthropic, par exemple, distingue en décembre 2026 quatre gammes -- {Haiku}, {Sonnet}, {Opus} et, au-dessus, {Fable} -- par ordre croissant de puissance, de latence et de coût; OpenAI décline sa famille GPT-6 en trois modèles, {Luna} (rapide et économique), {Sol} (généraliste) et {Astra} (raisonnement de pointe); Google sépare ses modèles {Flash}, optimisés pour la vitesse et le faible coût, de ses modèles Gemini~4 ({Hydrogen}, {Neon} et {Carbon}), plus capables mais plus onéreux."),
    ("(par exemple GPT-5.5, Gemini~3.1~Pro ou Claude Opus~4.8 mi-2026)",
     "(par exemple GPT-6.1 Sol, Gemini~4 Carbon ou Claude Opus~5.5 en décembre 2026)"),
    ("À la mi-2026, la génération d'images dans ChatGPT repose sur un modèle dédié",
     "En décembre 2026, la génération d'images dans ChatGPT repose sur un modèle dédié"),
    ("Mi-2026, la famille Gemini de Google est fréquemment citée",
     "En décembre 2026, la famille Gemini de Google est fréquemment citée"),
    ("\\textbf{Modèles souvent cités (mi-2026)}", "\\textbf{Modèles souvent cités (décembre 2026)}"),
    ("Modèles à poids ouverts en local (Llama)", "Modèles à poids ouverts en local (Llama, Mistral, Qwen, gpt-oss)"),
    ("À la mi-2026, une structure commune se dégage nettement chez les principaux fournisseurs",
     "En décembre 2026, une structure commune se dégage nettement chez les principaux fournisseurs"),
    ("située autour de 24~euros par mois,", "située autour de 20~dollars hors taxes par mois (24~euros toutes taxes comprises),"),
    ("Ainsi ChatGPT propose une formule {Plus} à environ 20~dollars et des formules {Pro} à 100 puis 200~dollars; Claude une formule {Pro} à 20~dollars et une formule {Max} échelonnée de 100 à 200~dollars; Gemini une formule {AI~Pro} à environ 20~dollars et une formule {AI~Ultra} autour de 100~dollars; Perplexity une formule \\emph{Pro} à 20~dollars et une formule {Max} à 200~dollars (montant hors TVA à chaque fois).",
     "Ainsi ChatGPT propose une formule d'entrée {Go} à 8~dollars, une formule {Plus} à 20~dollars et trois formules {Pro} à 100, 200 et 500~dollars; Claude une formule {Pro} à 20~dollars, une formule {Max} à 100~dollars et une formule {Ultra} à 200~dollars; Google une formule {AI~Plus} à 8~dollars, une formule {AI~Pro} à 20~dollars et deux formules {AI~Ultra} à 100 et 200~dollars; Perplexity une formule \\emph{Pro} à 20~dollars et une formule {Max} à 200~dollars (montants hors taxes à chaque fois)."),
    ("ChatGPT (OpenAI)   & Oui & Plus: environ 20 euros & Pro: environ 200 euros \\\\\nClaude (Anthropic) & Oui & Pro: environ 20 euros  & Max: de 100 à 200 euros \\\\\nGemini (Google)    & Oui & AI~Pro: environ 20 euros & AI~Ultra: environ 200 euros \\\\\nPerplexity         & Oui & Pro: environ 20 euros  & Max: environ 200 euros \\\\\nCopilot (Microsoft)& Chat gratuit & Pro: environ 20 euros (individuel) & Entreprise: environ 30 euros par poste + licence Office 365 \\\\",
     "ChatGPT (OpenAI)   & Oui & Go: 8 dollars; Plus: 20 dollars & Pro: 100, 200 ou 500 dollars \\\\\nClaude (Anthropic) & Oui & Pro: 20 dollars & Max: 100 dollars; Ultra: 200 dollars \\\\\nGemini (Google)    & Oui & AI~Plus: 8 dollars; AI~Pro: 20 dollars & AI~Ultra: 100 ou 200 dollars \\\\\nPerplexity         & Oui & Pro: 20 dollars & Max: 200 dollars \\\\\nCopilot (Microsoft)& Chat gratuit & Microsoft~365 Premium: 20 dollars (individuel) & Microsoft~365 Pro: 100 dollars; entreprise: 18 à 30 dollars par poste en plus de la licence Microsoft~365 \\\\"),
    ("\\caption{Ordres de grandeur des prix mensuels des abonnements grand public et professionnels (mi-2026)}",
     "\\caption{Prix mensuels des abonnements grand public et professionnels, hors taxes (décembre 2026)}"),
    ("Mi-2026, le modèle {Sonnet}~4.6 de Claude est facturé environ 3~dollars par million de \\emph{tokens} d'entrée et 15~dollars par million en sortie, le modèle {Opus}~4.8 environ 5~dollars et 25~dollars, tandis que le modèle de pointe d'OpenAI, GPT~5.5 se situe autour de 5~dollars et 30~dollars, et un modèle {Pro} de Gemini autour de 2~dollars et 12~dollars.",
     "En décembre 2026, le modèle {Sonnet}~5.5 de Claude est facturé 2~dollars par million de \\emph{tokens} d'entrée et 10~dollars par million en sortie, le modèle {Opus}~5.5 4~dollars et 20~dollars, tandis que le modèle généraliste d'OpenAI, GPT-6.1 Sol, se situe à 2~dollars et 10~dollars, son modèle de pointe GPT-6 Astra à 10~dollars et 50~dollars, et le modèle Gemini~4 Carbon de Google à 4~dollars et 20~dollars."),
    ("# Tarifs indicatifs ($ / million de tokens)\n# 1. Modèle standard de gamme intermédiaire\nTARIF_E_STD = 3.0\nTARIF_S_STD = 15.0\n# 2. Petit modèle économique (open-source optimisé, etc.)\nTARIF_E_ECO = 0.5\nTARIF_S_ECO = 1.5",
     "# Tarifs indicatifs ($ / million de tokens, décembre 2026)\n# 1. Modèle standard de gamme intermédiaire\nTARIF_E_STD = 2.0\nTARIF_S_STD = 10.0\n# 2. Petit modèle économique (open-source optimisé, etc.)\nTARIF_E_ECO = 0.1\nTARIF_S_ECO = 0.5"),
    ("À la mi-2026, ces formules d'entreprise se situent typiquement autour de 25 à 40~dollars par poste et par mois",
     "En décembre 2026, ces formules d'entreprise se situent typiquement autour de 20 à 40~dollars par poste et par mois"),
    ("son tarif d'environ 30~dollars par utilisateur et par mois s'{ajoute}",
     "son tarif d'environ 30~dollars par utilisateur et par mois pour les grandes organisations (18 à 21~dollars pour les structures de moins de 300 postes) s'{ajoute}"),
    ("{GPT 5.3 Instant}, {Gemini 3.5 Flash}, {Claude 4.5 Haiku}, {Llama 3.1 8B}",
     "{GPT-6 Luna}, {Gemini 3.8 Flash}, {Claude Haiku 5.5}, petits modèles {Qwen} ou {Gemma}"),
    ("GPT 5.5, Claude 4.6 Sonnet, {Gemini 3.5 Thinking}", "{GPT-6.1 Sol}, {Claude Sonnet 5.5}, {Gemini 4 Neon}"),
    ("GPT~5.5 Thinking, {Claude 4.8 Opus}, recherche approfondie activée",
     "{GPT-6 Pro} (modèle Astra), {Claude Opus 5.5}, {Gemini 4 Carbon}, recherche approfondie activée"),
    ("{Gemini 3.1 Pro}, {Claude 4.6 Sonnet}, GPT 5.5 Thinking", "{Gemini 4 Carbon}, {Claude Sonnet 5.5}, {GPT-6.1 Sol}"),
    ("{Midjourney}, {DALL-E} (via ChatGPT), NanoBanana (via Gemini)", "{Midjourney}, {GPT Image} (via ChatGPT), {Nano Banana} (via Gemini)"),
    ("{Llama 3.3 70B} (en local via Ollama), instances privées {Azure OpenAI}",
     "{gpt-oss}, {Qwen} ou {Mistral} en local via Ollama, instances privées {Azure OpenAI}"),
    ("\\caption{Grille de décision: du profil de la requête aux choix précis des modèles et outils}",
     "\\caption{Grille de décision: du profil de la requête aux choix précis des modèles et outils (décembre 2026)}"),
    ("\\myind{DeepSeek-R1} met l'accent sur le raisonnement explicite, utile pour la logique et les mathématiques.",
     "\\myind{DeepSeek-R1} met l'accent sur le raisonnement explicite, utile pour la logique et les mathématiques. Les modèles {gpt-oss} d'OpenAI, de 20 et 120~milliards de paramètres, offrent un raisonnement réglable sous licence permissive."),
    ("DeepSeek-R1 & variable & Raisonnement explicite, logique et mathématiques \\\\",
     "DeepSeek-R1 & variable & Raisonnement explicite, logique et mathématiques \\\\\ngpt-oss (OpenAI) & 20 et 120 milliards & Raisonnement réglable, licence permissive \\\\"),
    ("une formule coûtant une vingtaine d'euros par mois qui est le standard professionnel, des formules intensives à 100 euros mensuels minimum)",
     "une formule coûtant une vingtaine de dollars par mois qui est le standard professionnel, des formules intensives de 100 à 500 dollars par mois)"),
    ("pour un tarif typique de 25 à 40~dollars par poste,", "pour un tarif typique de 20 à 40~dollars par poste,"),
    ("\\caption{Repères indicatifs sur quelques familles de modèles à poids ouverts}",
     "\\caption{Repères indicatifs sur quelques familles de modèles à poids ouverts (décembre 2026)}"),
]

# Dates restées à « mi-2026 » dans le panorama et la conclusion du cours
RETOUCHES += [
    ("Mi-2026, ChatGPT s'appuie sur un modèle d'images dédié", "En décembre 2026, ChatGPT s'appuie sur un modèle d'images dédié"),
    ("pour l'état du marché mi-2026", "pour l'état du marché en décembre 2026"),
    ("l'état décrit est celui de mi-2026, et il aura changé", "l'état décrit est celui de décembre 2026, et il aura changé"),
]

_CACHE = {}


# figure « L'impact de la température et du top-p » déplacée à la fin de 3.3.1.3, « Le top-p sur un exemple »
# (plus/ajout_ill_IA231.tex), à la demande de l'auteur (6 décembre 2026)
RETOUCHES += [("\\begin{figure}[h!]\n\\centering\n\\begin{tikzpicture}[scale=1.3, >=stealth]\n    \\fill[gray!15] (3.0, 0) rectangle (6.5, 4.5);\n    \\node[gray, align=center, font=\\small] at (4.75, 2.5) {Zone coupée\\\\et éliminée\\\\par le \\emph{top-p}};\n\n    \\draw[->, thick] (0,0) -- (7,0) node[right, text width=4.5cm] {Vocabulaire ordonné\\\\(par \\emph{logit} décroissant)};\n    \\draw[->, thick] (0,0) -- (0,5) node[above] {Probabilité de choix du \\emph{token}};\n    \n    \\draw[domain=0.05:6.5, smooth, variable=\\x, blue, ultra thick] plot ({\\x}, {4.6*exp(-\\x*2.5)});\n    \\node[blue, align=center, font=\\small] at (1.25, 3.6) {Température basse: \\\\ pic pointu\\\\(kurtosis élevé)};\n    \n    \\draw[domain=0.05:6.5, smooth, variable=\\x, red, ultra thick] plot ({\\x}, {1.8*exp(-\\x*0.4)});\n    \\node[red, align=center, font=\\small] at (1.8, 1.75) {Température élevée: \\\\ courbe aplatie\\\\(kurtosis faible)};\n    \n    \n    \\draw[black, ultra thick, dotted] (3.0, 0) -- (3.0, 4.5);\n    \\node[black, above, font=\\bfseries\\small] at (3.0, 4.6) {Seuil \\emph{top-p}};\n\\end{tikzpicture}\n\\caption{L'impact de la température et du \\emph{top-p} sur le choix des \\emph{tokens}}\n\\end{figure}", '')]


def _preparer():
    if _CACHE:
        return _CACHE
    src = _lire()
    pratiques = _pratiques_brutes(src)
    corps = src[src.index('\\section*{Avant-propos'):src.index('\\section*{Glossaire}')]
    glossaire = src[src.index('\\section*{Glossaire}'):src.index('\\printindex') if '\\printindex' in src else len(src)]
    corps = LIGNE_COMMENTEE.sub('', corps)
    for a, b in ACCENTS_CODE:
        corps = corps.replace(a, b)
    manquants = []
    for a, b in RETOUCHES:
        if a not in corps:
            manquants.append(a[:70])
        corps = corps.replace(a, b)
    if RAG_423_DEBUT in corps:
        i = corps.index(RAG_423_DEBUT)
        j = corps.index('\n', i)
        corps = corps[:i] + RAG_423 + corps[j:]
    else:
        manquants.append(RAG_423_DEBUT)
    # étude de cas après la grille de décision
    marque = '\\label{tab:grille}\n\\end{table}\n'
    if marque in corps:
        corps = corps.replace(marque, marque + ETUDE_CAS, 1)
    else:
        manquants.append(marque)
    # exemple « invite vague / invite structurée » juste après la figure de la structure d'un prompt
    m = re.search(r'\\begin\{codebox\}\{Exemple: d\'une invite vague à une invite structurée\}.*?\\end\{codebox\}\s*\\noindent [^\n]*\n', corps, re.S)
    fig = '\\caption{La structure d\'un bon \\emph{prompt}}\n\\end{figure}\n'
    if m and fig in corps:
        bloc = m.group(0)
        corps = corps.replace(bloc, '')
        corps = corps.replace(fig, fig + '\n' + bloc + '\n', 1)
    else:
        manquants.append('déplacement de l\'exemple d\'invite')
    if manquants:
        print('IA : RETOUCHES SANS EFFET', manquants)
    corps = _convertir_codebox(corps)
    corps = T.strip_comments(corps)
    corps = _environnements(corps)
    corps = SAVOIR_LIRE.sub('', corps)
    _CACHE.update(corps=corps, pratiques=pratiques, glossaire=glossaire)
    return _CACHE


def _decaler(texte):
    """Niveaux de titre du LaTeX (section > sous-section > sous-sous-section) vers ceux du site."""
    texte = re.sub(r'\\section(\*?)(?=[\[{])', r'\\chapter\1', texte)
    texte = re.sub(r'\\subsection(\*?)(?=[\[{])', r'\\section\1', texte)
    texte = re.sub(r'\\subsubsection(\*?)(?=[\[{])', r'\\subsection\1', texte)
    return texte


def _chapitres():
    if 'chapitres' in _CACHE:
        return _CACHE['chapitres'], _CACHE['qcm']
    c = _preparer()['corps']
    i2 = c.index('\\section{Choisir et exploiter')
    i3 = c.index('\\section{Introduction à l\'IA générative locale}')
    i4 = c.index('\\section[De l\'invite au déploiement')
    ic = c.index('\\section*{Conclusion}')
    av = c[:i2]
    conclusion = c[ic:].replace('\\section*{Conclusion}', '\\section{Conclusion}', 1)
    morceaux = {'IA2': c[i2:i3], 'IA3': c[i3:i4],
                'IA4': re.sub(r'\\newpage\s*\\addcontentsline\{toc\}\{section\}\{Conclusion\}\s*$', '\n', c[i4:ic])}
    chapitres, qcm = {}, {}
    for cle, t in morceaux.items():
        t = _decaler(t)
        # QCM : rattachés à la sous-section (page) qui les précède
        sec = sub = 0
        out, pos = [], 0
        pat = re.compile(r'\\(chapter|section|subsection)\*?(?:\[[^\]]*\])?\{|\\begin\{exercices\}')
        for m in pat.finditer(t):
            if m.group(0).startswith('\\begin{exercices}'):
                fin_ex = t.index('\\end{exercices}', m.start()) + len('\\end{exercices}')
                deb_co = t.index('\\begin{corrige}', fin_ex)
                fin_co = t.index('\\end{corrige}', deb_co) + len('\\end{corrige}')
                titre, items = _qcm(t[m.start():fin_ex], t[deb_co:fin_co])
                num = '%s.%d.%d' % (cle, sec, sub) if sub else '%s.%d' % (cle, sec)
                qcm.setdefault(num, []).append((titre, items))
                out.append(t[pos:m.start()])
                pos = fin_co
            elif m.group(1) == 'section':
                sec, sub = sec + 1, 0
            elif m.group(1) == 'subsection':
                sub += 1
        out.append(t[pos:])
        chapitres[cle] = ''.join(out)
    # chapitre 5 (déployer un site via GitHub et Render), rédigé pour le site aux niveaux de titre du site
    # (ia5/ch5.tex), suivi de la conclusion du cours : une section sans sous-section
    ch5 = T.strip_comments(open(os.path.join(ICI, 'ia5', 'ch5.tex'), encoding='utf-8').read())
    concl = _decaler(conclusion.replace('\\section{', '\\subsection{', 1))
    chapitres['IA5'] = ch5.rstrip() + '\n\n' + concl.replace('\\section{Conclusion}', '\\section{Conclusion du cours}', 1)
    # chapitre des fondements (tokens, plongements, Transformer, entraînement, génération), rédigé pour le site
    # (iaf/chF.tex) : chapitre 2 du cours, avant le choix des modèles
    chapitres['IAF'] = T.strip_comments(open(os.path.join(ICI, 'iaf', 'chF.tex'), encoding='utf-8').read())
    # chapitre de l'IA responsable (principes, AI Act, RGPD, droit d'auteur, responsabilité), rédigé pour le site
    # (iar/chR.tex) : chapitre 5 du cours, entre l'IA locale et l'invite (décembre 2026)
    chapitres['IAR'] = T.strip_comments(open(os.path.join(ICI, 'iar', 'chR.tex'), encoding='utf-8').read())
    _CACHE['chapitres'], _CACHE['qcm'], _CACHE['avant'] = chapitres, qcm, av
    return chapitres, qcm


def chapitre(cle):
    """Source LaTeX (au format des chapitres du cours) du chapitre IA2, IA3 ou IA4."""
    return _chapitres()[0][cle]


def avant_propos():
    """Page 1.3 : l'avant-propos du LaTeX, sous forme de sous-section du chapitre 1."""
    _chapitres()
    av = _CACHE['avant']
    av = re.sub(r'\\section\*\{Avant-propos[^\n]*\n', '', av)
    av = SAVOIR_LIRE.sub('', av)
    av = re.sub(r'\\newpage|\\addcontentsline\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}', '', av)
    return '\\subsection{De l\'intelligence artificielle à l\'IA générative}\n\n' + av.strip() + '\n\n'


def qcm():
    """{page: [(titre, [(question, options, justes, explication)])]}"""
    return _chapitres()[1]


def pratiques():
    return _preparer()['pratiques']


def glossaire_brut():
    return _preparer()['glossaire']


if __name__ == '__main__':
    ch, q = _chapitres()
    for k, v in ch.items():
        print(k, len(v), 'sections', len(re.findall(r'\\section\{', v)), 'sous-sections', len(re.findall(r'\\subsection\{', v)))
    for k, v in q.items():
        print('QCM', k, [(t, len(i)) for t, i in v])
    print('pratiques', [(p['session'], len(p['code'])) for p in pratiques()])
    print(avant_propos()[:300])


# ---------------------------------------------------------------------------
# Références bibliographiques (bibliographie du LaTeX)
# ---------------------------------------------------------------------------
UE_FR = 'Parlement européen et Conseil de l’Union européenne'
UE_EN = 'European Parliament and Council of the European Union'
BIBLIO = {
    'Vaswani2017': ('Vaswani et al.', '2017', 'https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf',
                    'Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L. et Polosukhin, I. (2017). Attention is all you need. Advances in Neural Information Processing Systems (NeurIPS).'),
    'Wei2022': ('Wei et al.', '2022', 'https://openreview.net/pdf?id=_VjQlMeSB_J',
                'Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E. H., Le, Q. V. et Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. NeurIPS.'),
    'Lewis2020RAG': ('Lewis et al.', '2020', 'https://proceedings.neurips.cc/paper_files/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf',
                     'Lewis, P., Perez, E., Piktus, A. et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. NeurIPS.'),
    'Dettmers2022': ('Dettmers et al.', '2022', 'https://proceedings.neurips.cc/paper_files/paper/2022/file/c3ba4962c05c49636d4c6206a97e9c8a-Paper-Conference.pdf',
                     'Dettmers, T., Lewis, M., Belkada, Y. et Zettlemoyer, L. (2022). LLM.int8(): 8-bit matrix multiplication for transformers at scale. NeurIPS.'),
    'Dettmers2023QLoRA': ('Dettmers et al.', '2023', 'https://arxiv.org/pdf/2305.14314',
                          'Dettmers, T., Pagnoni, A., Holtzman, A. et Zettlemoyer, L. (2023). QLoRA: efficient finetuning of quantized LLMs. NeurIPS.'),
    'Gerganov2023Llamacpp': ('Gerganov', '2023', 'https://github.com/ggml-org/llama.cpp',
                             'Gerganov, G. (2023). llama.cpp: LLM inference in C/C++.'),
    'Sennrich2016': ('Sennrich et al.', '2016', 'https://doi.org/10.18653/v1/P16-1162',
                     'Sennrich, R., Haddow, B. et Birch, A. (2016). Neural machine translation of rare words with subword units. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (p. 1715-1725).'),
    'Mikolov2013': ('Mikolov et al.', '2013', 'https://arxiv.org/abs/1301.3781',
                    'Mikolov, T., Chen, K., Corrado, G. et Dean, J. (2013). Efficient estimation of word representations in vector space. arXiv:1301.3781.'),
    'Kaplan2020': ('Kaplan et al.', '2020', 'https://arxiv.org/abs/2001.08361',
                   'Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B., Chess, B., Child, R., Gray, S., Radford, A., Wu, J. et Amodei, D. (2020). Scaling laws for neural language models. arXiv:2001.08361.'),
    'Hoffmann2022': ('Hoffmann et al.', '2022', 'https://arxiv.org/abs/2203.15556',
                     'Hoffmann, J., Borgeaud, S., Mensch, A. et al. (2022). Training compute-optimal large language models. Advances in Neural Information Processing Systems (NeurIPS).'),
    'Ouyang2022': ('Ouyang et al.', '2022', 'https://arxiv.org/abs/2203.02155',
                   'Ouyang, L., Wu, J., Jiang, X. et al. (2022). Training language models to follow instructions with human feedback. Advances in Neural Information Processing Systems (NeurIPS).'),
    'Rafailov2023': ('Rafailov et al.', '2023', 'https://arxiv.org/abs/2305.18290',
                     'Rafailov, R., Sharma, A., Mitchell, E., Ermon, S., Manning, C. D. et Finn, C. (2023). Direct preference optimization: your language model is secretly a reward model. Advances in Neural Information Processing Systems (NeurIPS).'),
    'Holtzman2020': ('Holtzman et al.', '2020', 'https://openreview.net/pdf?id=rygGQyrFvH',
                     'Holtzman, A., Buys, J., Du, L., Forbes, M. et Choi, Y. (2020). The curious case of neural text degeneration. ICLR.'),
    'Hu2021LoRA': ('Hu et al.', '2021', 'https://arxiv.org/pdf/2106.09685',
                   'Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L. et Chen, W. (2021). LoRA: low-rank adaptation of large language models. arXiv:2106.09685.'),
    'Jiang2023Mistral': ('Jiang et al.', '2023', 'https://arxiv.org/pdf/2310.06825',
                         'Jiang, A. Q., Sablayrolles, A., Mensch, A. et al. (2023). Mistral 7B. arXiv:2310.06825.'),
    'OllamaDocs': ('Ollama', '2024', 'https://docs.ollama.com/', 'Ollama (2024). Documentation officielle.'),
    'RGPD2016': (UE_FR, '2016', 'https://eur-lex.europa.eu/eli/reg/2016/679/oj',
                 'Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l’égard du traitement des données à caractère personnel (RGPD).'),
    'AIAct2024': (UE_FR, '2024', 'https://eur-lex.europa.eu/eli/reg/2024/1689/oj',
                  'Règlement (UE) 2024/1689 du 13 juin 2024 établissant des règles harmonisées concernant l’intelligence artificielle (AI Act).'),
    'Reimers2019SBERT': ('Reimers et Gurevych', '2019', 'https://aclanthology.org/D19-1410.pdf',
                         'Reimers, N. et Gurevych, I. (2019). Sentence-BERT: sentence embeddings using siamese BERT-networks. EMNLP.'),
    'Touvron2023Llama': ('Touvron et al.', '2023', 'https://arxiv.org/pdf/2302.13971',
                         'Touvron, H., Lavril, T., Izacard, G. et al. (2023). LLaMA: open and efficient foundation language models. arXiv:2302.13971.'),
}

# Chapitre 1 (pages 1.1 et 1.2) : références vérifiées, voir biblio_ia1.py
import biblio_ia1 as _B1  # noqa: E402
BIBLIO.update(_B1.ENTREES)
BIBLIO.update(_B1.AUTRES)
import biblio_cours as _BC  # noqa: E402
BIBLIO.update(_BC.ENTREES)
# Chapitre 6 (l'IA responsable) : textes juridiques, normes et articles, voir biblio_iar.py
import biblio_iar as _BIAR  # noqa: E402
BIBLIO.update(_BIAR.ENTREES)


def _auteur(cle, lang):
    a = BIBLIO[cle][0]
    if lang == 'en':
        a = _BIAR.AUTEURS_EN.get(a, a)
        a = re.sub(r' et (?=[A-Z])', ' and ', a.replace(UE_FR, UE_EN))
    return a


def citations(s, lang='fr'):
    """\\cite{A} -> lien « Auteur (année) » ; \\citep{A,B} -> « (Auteur, année ; Auteur, année) »."""
    if '\\cite' not in s:
        return s

    def un(cle, paren):
        cle = cle.strip()
        if cle not in BIBLIO:
            return cle
        a, an, url = _auteur(cle, lang), BIBLIO[cle][1], BIBLIO[cle][2]
        txt = '%s, %s' % (a, an) if paren else '%s (%s)' % (a, an)
        return '\\href{%s}{%s}' % (url, txt) if url else txt

    def forme(m):
        cles = [k.strip() for k in m.group(1).split(',')]
        texte = m.group(2)
        an = BIBLIO[cles[0]][1]
        if len(cles) == 1:
            url = BIBLIO[cles[0]][2]
            txt = '%s (%s)' % (texte, an)
            return '\\href{%s}{%s}' % (url, txt) if url else txt
        noms = texte.split('-')
        return '-'.join('\\href{%s}{%s}' % (BIBLIO[k][2], n) if BIBLIO[k][2] else n
                        for k, n in zip(cles, noms)) + ' (%s)' % an

    s = re.sub(r'\\citeforme\{([^}]*)\}\{([^}]*)\}', forme, s)
    s = re.sub(r'\\citep\{([^}]*)\}', lambda m: '(' + ('; ' if lang == 'en' else ' ; ').join(un(k, True) for k in m.group(1).split(',')) + ')', s)
    s = re.sub(r'\\citet?\{([^}]*)\}', lambda m: ', '.join(un(k, False) for k in m.group(1).split(',')), s)
    return s
