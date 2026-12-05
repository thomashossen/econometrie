"""Cours d'intelligence artificielle, chapitres 1 à 3 : exercices corrigés ajoutés pour le site (en fin de
page), en français et en anglais, structures parallèles."""

FIN, FIN_EN, TITRES, TITRES_EN = {}, {}, {}, {}

FIN['B.1.3'] = [(
    r"""Pour chacun des systèmes suivants, dire s'il relève de l'approche symbolique ou de l'apprentissage automatique, s'il appartient au traitement automatique du langage et s'il est génératif.

(a) Un filtre qui classe les courriels en « indésirable » ou « légitime », entraîné sur des milliers de courriels étiquetés.

(b) Un système expert qui diagnostique les pannes d'une machine à partir de règles rédigées par des techniciens.

(c) Un assistant conversationnel fondé sur un grand modèle de langage, qui répond en français à des questions.

(d) Un système qui recommande des films à partir de l'historique de visionnage des abonnés.""",
    r"""(a) Apprentissage automatique, puisque le filtre apprend à partir d'exemples étiquetés ; traitement automatique du langage, puisqu'il porte sur des textes ; non génératif : il classe, il ne produit pas de contenu nouveau.

(b) Approche symbolique : les règles sont écrites par des experts et appliquées mécaniquement. Ni traitement du langage ni génération.

(c) Apprentissage automatique, plus précisément apprentissage profond ; traitement automatique du langage ; génératif, puisqu'il produit un texte nouveau en prédisant le token suivant.

(d) Apprentissage automatique, puisque les recommandations sont apprises des historiques ; ni traitement du langage, ni génération : le système classe des films existants.

Ces quatre cas montrent que les trois notions se croisent sans s'emboîter : l'apprentissage automatique désigne une méthode, le traitement du langage un objet, l'IA générative un geste.""")]
TITRES['B.1.3'] = ['situer des systèmes dans les familles de l’IA']
FIN_EN['B.1.3'] = [(
    r"""For each of the following systems, state whether it falls under the symbolic approach or machine learning, whether it belongs to natural language processing and whether it is generative.

(a) A filter that classifies emails as "spam" or "legitimate", trained on thousands of labelled emails.

(b) An expert system that diagnoses the failures of a machine from rules written by technicians.

(c) A conversational assistant based on a large language model, which answers questions in English.

(d) A system that recommends films from the viewing history of subscribers.""",
    r"""(a) Machine learning, since the filter learns from labelled examples; natural language processing, since it deals with texts; not generative: it classifies, it does not produce new content.

(b) Symbolic approach: the rules are written by experts and applied mechanically. Neither language processing nor generation.

(c) Machine learning, more precisely deep learning; natural language processing; generative, since it produces a new text by predicting the next token.

(d) Machine learning, since the recommendations are learned from viewing histories; neither language processing nor generation: the system ranks existing films.

These four cases show that the three notions intersect without being nested: machine learning refers to a method, language processing to an object, generative AI to an action.""")]
TITRES_EN['B.1.3'] = ['placing systems within the families of AI']

FIN['IA2.2.1'] = [(
    r"""Une entreprise veut résumer chaque mois 20 000 avis de clients. Chaque requête envoie environ 600 tokens (consigne et avis) et reçoit un résumé d'environ 150 tokens. Deux modèles sont envisagés : un modèle standard facturé 3 $ par million de tokens d'entrée et 15 $ par million de tokens de sortie, et un modèle économique facturé 0,5 $ et 1,5 $.

(a) Calculer le coût d'une requête et le coût mensuel avec chacun des deux modèles.

(b) Quelle part du coût du modèle standard provient des tokens de sortie ? Que devient le coût mensuel si l'on limite les résumés à 80 tokens ?

(c) Pourquoi un abonnement à 20 $ par mois ne permet-il pas de réaliser ce traitement ?""",
    r"""(a) Avec le modèle standard, une requête coûte \(600\times 3/10^6+150\times 15/10^6=0{,}0018+0{,}00225=0{,}00405\) $, soit \(20\,000\times 0{,}00405=81\) $ par mois. Avec le modèle économique, elle coûte \(600\times 0{,}5/10^6+150\times 1{,}5/10^6=0{,}0003+0{,}000225=0{,}000525\) $, soit \(10{,}5\) $ par mois.

(b) Les tokens de sortie coûtent \(0{,}00225\) $ sur \(0{,}00405\) $, soit environ 56 % du coût, alors qu'ils ne représentent que 20 % des tokens. Avec des résumés de 80 tokens, la sortie coûte \(80\times 15/10^6=0{,}0012\) $, la requête \(0{,}003\) $ et le mois 60 $ : une baisse d'environ 26 %. Demander des sorties courtes est le premier levier d'économie.

(c) L'abonnement donne accès à l'application, pour un usage humain et interactif, avec des quotas de messages. Traiter automatiquement 20 000 avis suppose un script qui appelle le modèle : c'est l'usage de l'API, facturée au token.""")]
TITRES['IA2.2.1'] = ['estimer le coût d’un traitement par l’API']
FIN_EN['IA2.2.1'] = [(
    r"""A company wants to summarise 20,000 customer reviews each month. Each request sends about 600 tokens (instruction and review) and receives a summary of about 150 tokens. Two models are considered: a standard model charged $3 per million input tokens and $15 per million output tokens, and an economy model charged $0.5 and $1.5.

(a) Compute the cost of one request and the monthly cost with each of the two models.

(b) What share of the cost of the standard model comes from the output tokens? What does the monthly cost become if the summaries are limited to 80 tokens?

(c) Why does a subscription at $20 a month not make it possible to carry out this processing?""",
    r"""(a) With the standard model, a request costs \(600\times 3/10^6+150\times 15/10^6=0.0018+0.00225=0.00405\) dollars, that is \(20\,000\times 0.00405=81\) dollars a month. With the economy model, it costs \(600\times 0.5/10^6+150\times 1.5/10^6=0.0003+0.000225=0.000525\) dollars, that is \(10.5\) dollars a month.

(b) The output tokens cost \(0.00225\) dollars out of \(0.00405\), that is about 56 % of the cost, whereas they make up only 20 % of the tokens. With summaries of 80 tokens, the output costs \(80\times 15/10^6=0.0012\) dollars, the request \(0.003\) dollars and the month $60: a fall of about 26 %. Asking for short outputs is the first lever for savings.

(c) The subscription gives access to the application, for human and interactive use, with message quotas. Automatically processing 20,000 reviews requires a script that calls the model: this is the use of the API, charged per token.""")]
TITRES_EN['IA2.2.1'] = ['estimating the cost of processing through the API']

FIN['IA2.3.1'] = [(
    r"""Après le contexte « Le ciel est », un modèle attribue les logits \(2\), \(1\), \(0\) et \(-1\) aux tokens « bleu », « gris », « clair » et « vert ».

(a) Calculer la probabilité de chaque token à la température \(T=1\).

(b) Recommencer avec \(T=0{,}5\) puis \(T=2\). Comment évolue la probabilité du token le plus probable ?

(c) Avec un top-p de \(0{,}9\), quels tokens restent candidats à \(T=1\) ? à \(T=0{,}5\) ? Donner les probabilités renormalisées.

(d) Montrer que le rapport des probabilités de deux tokens vaut \(\exp\left((z_i-z_j)/T\right)\). Qu'en déduit-on sur l'ordre des tokens et sur le cas où \(T\) tend vers 0 ?""",
    r"""(a) On calcule \(e^2\approx 7{,}389\), \(e^1\approx 2{,}718\), \(e^0=1\) et \(e^{-1}\approx 0{,}368\), de somme \(11{,}475\). Les probabilités valent \(0{,}644\) pour « bleu », \(0{,}237\) pour « gris », \(0{,}087\) pour « clair » et \(0{,}032\) pour « vert ».

(b) À \(T=0{,}5\), les logits divisés par \(T\) valent \(4\), \(2\), \(0\) et \(-2\) : les probabilités deviennent \(0{,}865\), \(0{,}117\), \(0{,}016\) et \(0{,}002\). À \(T=2\), ils valent \(1\), \(0{,}5\), \(0\) et \(-0{,}5\) : les probabilités deviennent \(0{,}455\), \(0{,}276\), \(0{,}167\) et \(0{,}102\). La probabilité du token le plus probable passe de \(0{,}644\) à \(0{,}865\) quand la température baisse, et à \(0{,}455\) quand elle monte : la distribution se concentre ou s'aplanit.

(c) À \(T=1\), les probabilités cumulées valent \(0{,}644\), \(0{,}881\) puis \(0{,}968\) : il faut trois tokens pour atteindre \(0{,}9\). Le noyau est formé de « bleu », « gris » et « clair », de probabilités renormalisées \(0{,}644/0{,}968\approx 0{,}665\), \(0{,}245\) et \(0{,}090\). À \(T=0{,}5\), les cumuls valent \(0{,}865\) puis \(0{,}982\) : seuls « bleu » et « gris » restent, avec \(0{,}881\) et \(0{,}119\).

(d) Les deux probabilités ont le même dénominateur, qui se simplifie : \(P(x_i)/P(x_j)=\exp(z_i/T)/\exp(z_j/T)=\exp\left((z_i-z_j)/T\right)\). La température ne change donc pas l'ordre des tokens, seulement l'écart entre leurs probabilités. Quand \(T\) tend vers 0, ce rapport tend vers \(+\infty\) dès que \(z_i>z_j\) : toute la probabilité se concentre sur le token de plus grand logit, et le tirage devient déterministe.""")]
TITRES['IA2.3.1'] = ['calculer une distribution softmax et le noyau du top-p']
FIN_EN['IA2.3.1'] = [(
    r"""After the context "The sky is", a model assigns the logits \(2\), \(1\), \(0\) and \(-1\) to the tokens "blue", "grey", "clear" and "green".

(a) Compute the probability of each token at temperature \(T=1\).

(b) Do the same with \(T=0.5\) then \(T=2\). How does the probability of the most likely token change?

(c) With a top-p of \(0.9\), which tokens remain candidates at \(T=1\)? at \(T=0.5\)? Give the renormalised probabilities.

(d) Show that the ratio of the probabilities of two tokens equals \(\exp\left((z_i-z_j)/T\right)\). What can be deduced about the order of the tokens and about the case where \(T\) tends to 0?""",
    r"""(a) We compute \(e^2\approx 7.389\), \(e^1\approx 2.718\), \(e^0=1\) and \(e^{-1}\approx 0.368\), which sum to \(11.475\). The probabilities are \(0.644\) for "blue", \(0.237\) for "grey", \(0.087\) for "clear" and \(0.032\) for "green".

(b) At \(T=0.5\), the logits divided by \(T\) are \(4\), \(2\), \(0\) and \(-2\): the probabilities become \(0.865\), \(0.117\), \(0.016\) and \(0.002\). At \(T=2\), they are \(1\), \(0.5\), \(0\) and \(-0.5\): the probabilities become \(0.455\), \(0.276\), \(0.167\) and \(0.102\). The probability of the most likely token rises from \(0.644\) to \(0.865\) when the temperature falls, and drops to \(0.455\) when it rises: the distribution concentrates or flattens.

(c) At \(T=1\), the cumulative probabilities are \(0.644\), \(0.881\) then \(0.968\): three tokens are needed to reach \(0.9\). The nucleus consists of "blue", "grey" and "clear", with renormalised probabilities \(0.644/0.968\approx 0.665\), \(0.245\) and \(0.090\). At \(T=0.5\), the cumulative values are \(0.865\) then \(0.982\): only "blue" and "grey" remain, with \(0.881\) and \(0.119\).

(d) The two probabilities have the same denominator, which cancels out: \(P(x_i)/P(x_j)=\exp(z_i/T)/\exp(z_j/T)=\exp\left((z_i-z_j)/T\right)\). The temperature therefore does not change the order of the tokens, only the gap between their probabilities. When \(T\) tends to 0, this ratio tends to \(+\infty\) as soon as \(z_i>z_j\): all the probability concentrates on the token with the largest logit, and the draw becomes deterministic.""")]
TITRES_EN['IA2.3.1'] = ['computing a softmax distribution and the top-p nucleus']

FIN['IA3.1.3'] = [(
    r"""Un ordinateur portable dispose d'une carte graphique de 8 Go de mémoire vidéo. On hésite entre trois modèles à poids ouverts de 8, 14 et 32 milliards de paramètres. On compte environ 20 % de mémoire en plus des poids pour le contexte et le moteur d'exécution.

(a) Calculer la mémoire occupée par les poids de chaque modèle en 16 bits et en 4 bits.

(b) Quels modèles tiennent entièrement dans la carte en 4 bits ? Que se passe-t-il pour les autres ?

(c) Le modèle de 8 milliards de paramètres tient-il en 8 bits ? en 5 bits ? Quel réglage recommander ?

(d) Pourquoi la mémoire nécessaire augmente-t-elle quand on soumet de longs documents au modèle ?""",
    r"""(a) Des poids codés sur \(b\) bits occupent \(N\times b/8\) gigaoctets pour \(N\) milliards de paramètres. En 16 bits : 16, 28 et 64 Go. En 4 bits : 4, 7 et 16 Go.

(b) Avec le surcoût de 20 %, il faut environ \(4{,}8\) Go, \(8{,}4\) Go et \(19{,}2\) Go en 4 bits. Seul le modèle de 8 milliards de paramètres tient entièrement dans la carte. Pour les deux autres, le moteur peut répartir une partie du modèle sur la mémoire vive, mais au prix d'un ralentissement important.

(c) En 8 bits, les poids occupent 8 Go, soit \(9{,}6\) Go avec le surcoût : le modèle ne tient pas. En 5 bits, ils occupent 5 Go, soit 6 Go avec le surcoût : il tient, avec une marge pour le contexte. On recommande donc le modèle de 8 milliards de paramètres quantifié sur 4 ou 5 bits, le second perdant un peu moins de qualité.

(d) Le contexte de la conversation est conservé en mémoire pendant la génération : son empreinte, modeste pour des échanges courts, croît avec la longueur des textes traités et peut faire sortir de la carte un modèle qui y tenait.""")]
TITRES['IA3.1.3'] = ['dimensionner un modèle pour une carte de 8 Go']
FIN_EN['IA3.1.3'] = [(
    r"""A laptop has a graphics card with 8 GB of video memory. Three open-weight models of 8, 14 and 32 billion parameters are being considered. About 20 % of memory must be added to the weights for the context and the runtime engine.

(a) Compute the memory taken up by the weights of each model at 16 bits and at 4 bits.

(b) Which models fit entirely in the card at 4 bits? What happens to the others?

(c) Does the 8-billion-parameter model fit at 8 bits? at 5 bits? Which setting should be recommended?

(d) Why does the memory required increase when long documents are submitted to the model?""",
    r"""(a) Weights coded on \(b\) bits take up \(N\times b/8\) gigabytes for \(N\) billion parameters. At 16 bits: 16, 28 and 64 GB. At 4 bits: 4, 7 and 16 GB.

(b) With the 20 % overhead, about \(4.8\) GB, \(8.4\) GB and \(19.2\) GB are needed at 4 bits. Only the 8-billion-parameter model fits entirely in the card. For the other two, the engine can spread part of the model over the system memory, but at the cost of a major slowdown.

(c) At 8 bits, the weights take up 8 GB, that is \(9.6\) GB with the overhead: the model does not fit. At 5 bits, they take up 5 GB, that is 6 GB with the overhead: it fits, with a margin for the context. The 8-billion-parameter model quantised to 4 or 5 bits is therefore recommended, the latter losing a little less quality.

(d) The context of the conversation is kept in memory during generation: its footprint, modest for short exchanges, grows with the length of the texts processed and can push out of the card a model that used to fit.""")]
TITRES_EN['IA3.1.3'] = ['sizing a model for an 8 GB card']

FIN['IA3.3.1'] = [(
    r"""Dans un espace de plongement simplifié à trois dimensions, une question a pour vecteur \(q=(1,2,2)\) et quatre passages ont pour vecteurs \(A=(2,1,2)\), \(B=(0,3,4)\), \(C=(2,-2,1)\) et \(D=(2,4,4)\).

(a) Calculer la similarité cosinus entre la question et chaque passage. Quels sont les deux passages transmis au modèle si \(k=2\) ?

(b) Classer les passages selon leur distance euclidienne à la question. Pourquoi le classement diffère-t-il ?

(c) Montrer que, si tous les vecteurs sont de norme 1, les deux classements coïncident.""",
    r"""(a) On a \(\|q\|=3\), \(\|A\|=3\), \(\|B\|=5\), \(\|C\|=3\) et \(\|D\|=6\). Les produits scalaires valent \(q\cdot A=8\), \(q\cdot B=14\), \(q\cdot C=0\) et \(q\cdot D=18\). Les similarités cosinus valent donc \(8/9\approx 0{,}889\) pour \(A\), \(14/15\approx 0{,}933\) pour \(B\), \(0\) pour \(C\) et \(18/18=1\) pour \(D\). Avec \(k=2\), on transmet \(D\) et \(B\).

(b) Les distances valent \(\|q-A\|=\sqrt{2}\approx 1{,}41\), \(\|q-B\|=\sqrt{6}\approx 2{,}45\), \(\|q-D\|=3\) et \(\|q-C\|=\sqrt{18}\approx 4{,}24\). Le passage \(D\), de même direction que la question mais deux fois plus long, est le plus similaire au sens du cosinus mais seulement troisième selon la distance : le cosinus ne dépend que de la direction des vecteurs, la distance dépend aussi de leur longueur.

(c) Si \(\|u\|=\|v\|=1\), on a \(\|u-v\|^2=\|u\|^2+\|v\|^2-2\,u\cdot v=2-2\cos(u,v)\). La distance est alors une fonction décroissante de la similarité cosinus, et les deux classements coïncident : c'est pourquoi de nombreux modèles de plongement renvoient des vecteurs normés.""")]
TITRES['IA3.3.1'] = ['classer des passages par similarité cosinus']
FIN_EN['IA3.3.1'] = [(
    r"""In a simplified three-dimensional embedding space, a question has vector \(q=(1,2,2)\) and four passages have vectors \(A=(2,1,2)\), \(B=(0,3,4)\), \(C=(2,-2,1)\) and \(D=(2,4,4)\).

(a) Compute the cosine similarity between the question and each passage. Which two passages are passed to the model if \(k=2\)?

(b) Rank the passages by their Euclidean distance to the question. Why does the ranking differ?

(c) Show that, if all the vectors have norm 1, the two rankings coincide.""",
    r"""(a) We have \(\|q\|=3\), \(\|A\|=3\), \(\|B\|=5\), \(\|C\|=3\) and \(\|D\|=6\). The dot products are \(q\cdot A=8\), \(q\cdot B=14\), \(q\cdot C=0\) and \(q\cdot D=18\). The cosine similarities are therefore \(8/9\approx 0.889\) for \(A\), \(14/15\approx 0.933\) for \(B\), \(0\) for \(C\) and \(18/18=1\) for \(D\). With \(k=2\), \(D\) and \(B\) are passed on.

(b) The distances are \(\|q-A\|=\sqrt{2}\approx 1.41\), \(\|q-B\|=\sqrt{6}\approx 2.45\), \(\|q-D\|=3\) and \(\|q-C\|=\sqrt{18}\approx 4.24\). Passage \(D\), with the same direction as the question but twice as long, is the most similar in the cosine sense but only third by distance: the cosine depends only on the direction of the vectors, the distance also depends on their length.

(c) If \(\|u\|=\|v\|=1\), then \(\|u-v\|^2=\|u\|^2+\|v\|^2-2\,u\cdot v=2-2\cos(u,v)\). The distance is then a decreasing function of the cosine similarity, and the two rankings coincide: this is why many embedding models return normalised vectors.""")]
TITRES_EN['IA3.3.1'] = ['ranking passages by cosine similarity']

FIN['IA3.3.2'] = [(
    r"""Une mairie veut installer sur ses propres serveurs un assistant fondé sur un modèle local. Il doit :

(a) répondre aux questions des habitants sur les règlements municipaux, régulièrement modifiés ;

(b) rédiger toujours ses réponses dans un style administratif sobre, selon une formule de politesse fixe ;

(c) donner les horaires d'ouverture de la piscine du jour, enregistrés dans une base de données.

Pour chaque besoin, indiquer le levier le plus adapté parmi l'ingénierie de l'invite et le réglage des paramètres, la génération augmentée par récupération, l'ajustement fin et l'appel d'outils, en justifiant.""",
    r"""(a) La génération augmentée par récupération : les règlements sont découpés en passages, plongés et stockés ; à chaque question, on transmet au modèle les passages pertinents. Une modification des règlements se traite en réindexant les documents, sans toucher au modèle. L'ajustement fin conviendrait mal : il apprend un comportement plutôt que des faits, et devrait être refait à chaque changement.

(b) D'abord une consigne système qui fixe le registre et la formule de politesse, avec une température basse pour des réponses stables. Si cela ne suffit pas, un ajustement fin léger de type LoRA, sur quelques centaines d'exemples de réponses, inculque durablement ce style.

(c) L'appel d'outils : le modèle ne connaît pas les horaires du jour, il doit appeler une fonction qui interroge la base et renvoie le résultat, qu'il reformule ensuite. Si la base est hébergée par la mairie, les données restent locales.""")]
TITRES['IA3.3.2'] = ['choisir entre invite, RAG, ajustement fin et appel d’outils']
FIN_EN['IA3.3.2'] = [(
    r"""A town hall wants to install on its own servers an assistant based on a local model. It must:

(a) answer residents' questions about municipal regulations, which are regularly amended;

(b) always write its answers in a plain administrative style, with a fixed closing formula;

(c) give the day's opening hours of the swimming pool, stored in a database.

For each need, state the most suitable lever among prompt engineering and parameter settings, retrieval-augmented generation, fine-tuning and tool calling, with a justification.""",
    r"""(a) Retrieval-augmented generation: the regulations are split into passages, embedded and stored; for each question, the relevant passages are passed to the model. An amendment to the regulations is handled by re-indexing the documents, without touching the model. Fine-tuning would be ill-suited: it teaches a behaviour rather than facts, and would have to be redone at each change.

(b) First a system prompt that sets the register and the closing formula, with a low temperature for stable answers. If this is not enough, a light LoRA fine-tuning, on a few hundred example answers, instils this style durably.

(c) Tool calling: the model does not know the day's opening hours, it must call a function that queries the database and returns the result, which it then rephrases. If the database is hosted by the town hall, the data remain local.""")]
TITRES_EN['IA3.3.2'] = ['choosing between prompt, RAG, fine-tuning and tool calling']
