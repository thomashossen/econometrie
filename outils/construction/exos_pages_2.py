"""Exercices corrigés ajoutés lors du second audit (décembre 2026) : pages obtenues par les derniers découpages,
pages de data mining sans exercice corrigé et nouveaux exercices. Même format que exos_pages.E (exos_pages
les ajoute à sa liste)."""

E = []


def ex(page, titre, enonce, corrige, titre_en, enonce_en, corrige_en):
    E.append(dict(page=page, titre=titre, enonce=enonce.strip(), corrige=corrige.strip(), titre_en=titre_en,
                  enonce_en=enonce_en.strip(), corrige_en=corrige_en.strip()))


ex('B.1.1', 'une exposition au langage sans expérience du monde',
   r"""(a) Selon le cours, quelles sont les deux étapes du développement cognitif de l'enfant sur lesquelles s'appuie l'acquisition du langage ? Que lui apporte chacune ?

(b) On estime qu'un enfant entend de l'ordre de 10 millions de mots par an. Un modèle de langage est entraîné sur \(10^{13}\) tokens, que l'on assimile ici à des mots. Combien d'années d'exposition d'un enfant cela représente-t-il ?

(c) Malgré cet écart, pourquoi la théorie de la cognition incarnée conduit-elle à douter que le modèle comprenne le langage comme l'enfant ?""",
   r"""(a) La première étape est l'expérience sensori-motrice : l'enfant découvre le monde par ses sens et ses gestes, et associe les mots aux objets et aux actions qu'il manipule. La seconde est le jeu symbolique : en faisant « comme si », l'enfant apprend qu'un signe peut représenter autre chose que lui-même, ce qui est le principe même du langage.

(b) On divise la taille du corpus par l'exposition annuelle : \(10^{13}/10^{7}=10^{6}\). Le modèle a « lu » l'équivalent d'un million d'années d'exposition d'un enfant au langage.

(c) Selon la cognition incarnée, le sens des mots est ancré dans l'expérience du corps et du monde : le mot « chaud » renvoie à une sensation vécue. Le modèle n'a que des textes, aussi nombreux soient-ils : il apprend les relations entre les mots, pas leur ancrage dans une expérience. Une exposition un million de fois plus grande ne compense pas l'absence de corps et de monde, ce qui explique les limites de sa compréhension.""",
   'exposure to language without experience of the world',
   r"""(a) According to the course, which two stages of the child's cognitive development does language acquisition rely on? What does each bring?

(b) A child is estimated to hear about 10 million words a year. A language model is trained on \(10^{13}\) tokens, treated here as words. How many years of a child's exposure does this represent?

(c) Despite this gap, why does the theory of embodied cognition lead to doubt that the model understands language as the child does?""",
   r"""(a) The first stage is sensorimotor experience: the child discovers the world through the senses and gestures, and associates words with the objects and actions handled. The second is symbolic play: by playing “as if”, the child learns that a sign can stand for something other than itself, which is the very principle of language.

(b) The corpus size is divided by the yearly exposure: \(10^{13}/10^{7}=10^{6}\). The model has “read” the equivalent of a million years of a child's exposure to language.

(c) According to embodied cognition, the meaning of words is anchored in the experience of the body and the world: the word “hot” refers to a lived sensation. The model only has texts, however many: it learns the relations between words, not their anchoring in an experience. An exposure a million times larger does not make up for the absence of a body and a world, which explains the limits of its understanding.""")

ex('IA2.2.3', 'le coût d’un modèle surdimensionné',
   r"""Une entreprise doit classer 1 000 000 de courts messages de clients. Chaque requête compte 60 tokens d'entrée et 5 tokens de sortie. Un petit modèle coûte 0,15 dollar le million de tokens d'entrée et 0,60 dollar le million de tokens de sortie ; un grand modèle, 3 dollars et 15 dollars.

(a) Calculer le coût total du classement avec chacun des deux modèles.

(b) La même entreprise prépare une analyse juridique ponctuelle : 20 000 tokens d'entrée et 2 000 tokens de sortie. Calculer le coût avec le grand modèle. Quel critère doit l'emporter pour cette requête ?

(c) En déduire le principe de choix illustré par ces deux cas.""",
   r"""(a) Le classement consomme \(1\,000\,000\times 60=60\) millions de tokens d'entrée et \(1\,000\,000\times 5=5\) millions de tokens de sortie. Avec le petit modèle : \(60\times 0{,}15+5\times 0{,}60=9+3=12\) dollars. Avec le grand modèle : \(60\times 3+5\times 15=180+75=255\) dollars, soit plus de 20 fois plus, pour une tâche simple que le petit modèle accomplit bien.

(b) Le coût vaut \(0{,}02\times 3+0{,}002\times 15=0{,}06+0{,}03=0{,}09\) dollar. Pour une requête unique et exigeante, dont dépend une décision importante, le coût est négligeable : c'est la qualité du raisonnement qui doit l'emporter.

(c) On retient le modèle le moins puissant suffisant pour la tâche : un petit modèle pour les volumes importants de tâches simples, où le coût s'additionne, et un grand modèle pour les tâches rares et complexes, où la qualité prime.""",
   'the cost of an oversized model',
   r"""A company must classify 1,000,000 short customer messages. Each request has 60 input tokens and 5 output tokens. A small model costs 0.15 dollar per million input tokens and 0.60 dollar per million output tokens; a large model, 3 dollars and 15 dollars.

(a) Compute the total cost of the classification with each of the two models.

(b) The same company prepares a one-off legal analysis: 20,000 input tokens and 2,000 output tokens. Compute the cost with the large model. Which criterion should prevail for this request?

(c) Deduce the choice principle illustrated by these two cases.""",
   r"""(a) The classification consumes \(1\,000\,000\times 60=60\) million input tokens and \(1\,000\,000\times 5=5\) million output tokens. With the small model: \(60\times 0{,}15+5\times 0{,}60=9+3=12\) dollars. With the large model: \(60\times 3+5\times 15=180+75=255\) dollars, more than 20 times as much, for a simple task the small model handles well.

(b) The cost is \(0{,}02\times 3+0{,}002\times 15=0{,}06+0{,}03=0{,}09\) dollar. For a single demanding request, on which an important decision depends, the cost is negligible: the quality of the reasoning must prevail.

(c) The least powerful sufficient model for the task is retained: a small model for large volumes of simple tasks, where costs add up, and a large model for rare complex tasks, where quality comes first.""")

ex('B.2.1lp2', 'un filtre anti-spam bayésien naïf',
   r"""Un filtre classe les messages en spams (S) ou non (N). Dans l'échantillon d'apprentissage, 40 % des messages sont des spams. Le mot « gratuit » figure dans 50 % des spams et dans 5 % des autres messages ; le mot « réunion » figure dans 2 % des spams et dans 20 % des autres. Un nouveau message contient les deux mots.

(a) Sous l'hypothèse du classifieur bayésien naïf, et en ne tenant compte que de ces deux mots, calculer \(\pi_kf_k(\textbf{x})\) pour chacune des deux classes.

(b) En déduire la probabilité a posteriori que le message soit un spam, puis la décision du filtre.

(c) Dans un autre échantillon, le mot « réunion » n'a été observé dans aucun des 500 spams. Que se passerait-il sans correction ? Proposer un remède.""",
   r"""(a) Sous l'hypothèse naïve, les mots sont indépendants au sein de chaque classe : la probabilité d'observer les deux mots dans une classe est le produit de leurs probabilités dans cette classe. On la multiplie par la probabilité a priori de la classe :
\[\pi_Sf_S(\textbf{x})=0{,}4\times 0{,}5\times 0{,}02=0{,}004\qquad\pi_Nf_N(\textbf{x})=0{,}6\times 0{,}05\times 0{,}20=0{,}006\]
(b) La formule de Bayes divise chaque quantité par leur somme :
\[\mathbb{P}(S\,|\,\textbf{x})=\dfrac{0{,}004}{0{,}004+0{,}006}=0{,}4\]
Cette probabilité est inférieure à \(0{,}5\) : le filtre classe le message comme non spam. Les deux mots se compensent exactement : « gratuit » est dix fois plus fréquent dans les spams (\(0{,}5/0{,}05=10\)), « réunion » dix fois moins (\(0{,}02/0{,}20=0{,}1\)). Leur effet conjoint multiplie la cote a priori par \(10\times 0{,}1=1\), si bien que la probabilité a posteriori reste égale à la probabilité a priori, \(0{,}4\).

(c) La probabilité estimée de « réunion » dans un spam serait \(0/500=0\) : le produit des probabilités serait nul pour tout message contenant ce mot, qui serait toujours classé non spam, quels que soient ses autres mots. On applique un lissage de Laplace, qui ajoute une observation fictive de chaque issue : la probabilité estimée devient \((0+1)/(500+2)\approx 0{,}002\), petite mais non nulle.""",
   'a naive Bayes spam filter',
   r"""A filter classifies messages as spam (S) or not (N). In the training sample, 40% of the messages are spam. The word “free” appears in 50% of spam messages and in 5% of the others; the word “meeting” appears in 2% of spam messages and in 20% of the others. A new message contains both words.

(a) Under the naive Bayes assumption, and taking only these two words into account, compute \(\pi_kf_k(\textbf{x})\) for each of the two classes.

(b) Deduce the posterior probability that the message is spam, then the decision of the filter.

(c) In another sample, the word “meeting” was observed in none of the 500 spam messages. What would happen without correction? Propose a remedy.""",
   r"""(a) Under the naive assumption, words are independent within each class: the probability of observing both words in a class is the product of their probabilities in that class. It is multiplied by the prior probability of the class:
\[\pi_Sf_S(\textbf{x})=0{,}4\times 0{,}5\times 0{,}02=0{,}004\qquad\pi_Nf_N(\textbf{x})=0{,}6\times 0{,}05\times 0{,}20=0{,}006\]
(b) Bayes' formula divides each quantity by their sum:
\[\mathbb{P}(S\,|\,\textbf{x})=\dfrac{0{,}004}{0{,}004+0{,}006}=0{,}4\]
This probability is below \(0{,}5\): the filter classifies the message as not spam. The two words exactly offset each other: “free” is ten times more frequent in spam (\(0{,}5/0{,}05=10\)), “meeting” ten times less (\(0{,}02/0{,}20=0{,}1\)). Their joint effect multiplies the prior odds by \(10\times 0{,}1=1\), so that the posterior probability remains equal to the prior probability, \(0{,}4\).

(c) The estimated probability of “meeting” in a spam message would be \(0/500=0\): the product of probabilities would be zero for any message containing this word, which would always be classified as not spam, whatever its other words. Laplace smoothing is applied, which adds one fictitious observation of each outcome: the estimated probability becomes \((0+1)/(500+2)\approx 0{,}002\), small but nonzero.""")

ex('B.2.2p1', 'choisir le premier découpage d’un arbre',
   r"""Un nœud contient 10 clients, dont 5 ont résilié leur contrat (classe 1) et 5 non (classe 0). On envisage deux découpages :

- Selon l'ancienneté : 4 clients de moins de 2 ans, qui ont tous résilié, et 6 clients de 2 ans et plus, dont 1 a résilié ;
- Selon l'âge : 5 clients de moins de 40 ans, dont 3 ont résilié, et 5 clients de 40 ans et plus, dont 2 ont résilié.

(a) Calculer l'indice de Gini du nœud.

(b) Calculer, pour chaque découpage, l'impureté moyenne des deux nœuds fils, pondérée par leurs effectifs. Quel découpage l'algorithme retient-il ?

(c) Quelle classe chaque feuille du découpage retenu prédit-elle, et quel est le taux d'erreur sur ces 10 clients ?""",
   r"""(a) L'indice de Gini d'un nœud vaut \(1-\sum_kp_k^2\), où \(p_k\) est la proportion de la classe \(k\) dans le nœud. Ici \(p_0=p_1=0{,}5\), d'où \(1-0{,}25-0{,}25=0{,}5\), la valeur maximale avec deux classes.

(b) Pour l'ancienneté, le nœud de gauche ne contient que des résiliations : il est pur, d'indice 0. Le nœud de droite contient 1 résiliation sur 6, d'indice \(1-\left(\frac{1}{6}\right)^2-\left(\frac{5}{6}\right)^2=1-\frac{1}{36}-\frac{25}{36}=\frac{10}{36}\approx 0{,}278\). On pondère par les effectifs, 4 et 6 sur 10 :
\[0{,}4\times 0+0{,}6\times 0{,}278\approx 0{,}167\]
Pour l'âge, les deux nœuds contiennent 3 et 2 résiliations sur 5, d'indice \(1-0{,}6^2-0{,}4^2=0{,}48\) chacun, d'où une impureté moyenne de \(0{,}48\). L'ancienneté fait passer l'impureté de \(0{,}5\) à \(0{,}167\), l'âge seulement à \(0{,}48\) : l'algorithme retient le découpage selon l'ancienneté, qui réduit le plus l'impureté.

(c) Chaque feuille prédit sa classe majoritaire : la feuille des moins de 2 ans prédit la résiliation, celle des 2 ans et plus la fidélité. Seul le client de 2 ans et plus qui a résilié est mal classé : le taux d'erreur vaut \(1/10=10\) %.""",
   'choosing the first split of a tree',
   r"""A node contains 10 customers, 5 of whom have cancelled their contract (class 1) and 5 not (class 0). Two splits are considered:

- By seniority: 4 customers with less than 2 years, who all cancelled, and 6 customers with 2 years or more, 1 of whom cancelled;
- By age: 5 customers under 40, 3 of whom cancelled, and 5 customers aged 40 or over, 2 of whom cancelled.

(a) Compute the Gini index of the node.

(b) Compute, for each split, the average impurity of the two child nodes, weighted by their sizes. Which split does the algorithm retain?

(c) Which class does each leaf of the retained split predict, and what is the error rate on these 10 customers?""",
   r"""(a) The Gini index of a node is \(1-\sum_kp_k^2\), where \(p_k\) is the proportion of class \(k\) in the node. Here \(p_0=p_1=0{,}5\), hence \(1-0{,}25-0{,}25=0{,}5\), the maximum value with two classes.

(b) For seniority, the left node only contains cancellations: it is pure, with index 0. The right node contains 1 cancellation out of 6, with index \(1-\left(\frac{1}{6}\right)^2-\left(\frac{5}{6}\right)^2=1-\frac{1}{36}-\frac{25}{36}=\frac{10}{36}\approx 0{,}278\). Weighting by the sizes, 4 and 6 out of 10:
\[0{,}4\times 0+0{,}6\times 0{,}278\approx 0{,}167\]
For age, the two nodes contain 3 and 2 cancellations out of 5, with index \(1-0{,}6^2-0{,}4^2=0{,}48\) each, hence an average impurity of \(0{,}48\). Seniority brings the impurity from \(0{,}5\) down to \(0{,}167\), age only to \(0{,}48\): the algorithm retains the split by seniority, which reduces impurity the most.

(c) Each leaf predicts its majority class: the leaf of customers with less than 2 years predicts cancellation, that of 2 years or more loyalty. Only the customer with 2 years or more who cancelled is misclassified: the error rate is \(1/10=10\)%.""")

ex('B.3.1p3', 'comparer trois itinéraires',
   r"""On mesure le temps de trajet, en minutes, de 10 trajets sur chacun de trois itinéraires A, B et C. Les moyennes valent 30, 34 et 41 minutes, et le carré moyen intra-groupes vaut 16.

(a) Calculer la somme des carrés inter-groupes, la statistique de Fisher, et conclure au niveau de confiance 95 % (le quantile à 95 % de la loi de Fisher à 2 et 27 degrés de liberté vaut environ 3,35).

(b) Le test de Tukey déclare deux moyennes différentes au niveau 5 % lorsque leur écart dépasse \(q\sqrt{\text{CM}_{\text{intra}}/m}\), où \(m\) est l'effectif de chaque groupe et \(q\approx 3{,}51\) ici. Quels itinéraires diffèrent ?""",
   r"""(a) La moyenne générale vaut \((30+34+41)/3=35\). La somme des carrés inter-groupes pondère les écarts au carré des moyennes à la moyenne générale par l'effectif de chaque groupe, 10 :
\[\text{SC}_{\text{inter}}=10\times\left((30-35)^2+(34-35)^2+(41-35)^2\right)=10\times(25+1+36)=620\]
Avec 3 groupes, elle a 2 degrés de liberté, d'où un carré moyen inter-groupes de \(620/2=310\). La statistique vaut \(\widehat{F}=310/16\approx 19{,}4\), bien supérieure à \(3{,}35\) : on rejette l'égalité des trois temps moyens.

(b) Le seuil vaut \(3{,}51\times\sqrt{16/10}\approx 3{,}51\times 1{,}265\approx 4{,}44\) minutes. On compare les trois écarts à ce seuil : \(34-30=4\), inférieur à \(4{,}44\), donc A et B ne diffèrent pas significativement ; \(41-30=11\) et \(41-34=7\) le dépassent, donc C diffère de A et de B. L'itinéraire C est plus lent que les deux autres, entre lesquels on ne peut pas trancher.""",
   'comparing three routes',
   r"""The travel time, in minutes, of 10 trips on each of three routes A, B and C is measured. The means are 30, 34 and 41 minutes, and the within-group mean square is 16.

(a) Compute the between-group sum of squares, the Fisher statistic, and conclude at the 95% confidence level (the 95% quantile of the Fisher distribution with 2 and 27 degrees of freedom is about 3.35).

(b) Tukey's test declares two means different at the 5% level when their gap exceeds \(q\sqrt{\text{CM}_{\text{intra}}/m}\), where \(m\) is the size of each group and \(q\approx 3{,}51\) here. Which routes differ?""",
   r"""(a) The overall mean is \((30+34+41)/3=35\). The between-group sum of squares weights the squared gaps between the means and the overall mean by the size of each group, 10:
\[\text{SC}_{\text{inter}}=10\times\left((30-35)^2+(34-35)^2+(41-35)^2\right)=10\times(25+1+36)=620\]
With 3 groups, it has 2 degrees of freedom, hence a between-group mean square of \(620/2=310\). The statistic is \(\widehat{F}=310/16\approx 19{,}4\), well above \(3{,}35\): the equality of the three mean times is rejected.

(b) The threshold is \(3{,}51\times\sqrt{16/10}\approx 3{,}51\times 1{,}265\approx 4{,}44\) minutes. The three gaps are compared with this threshold: \(34-30=4\), below \(4{,}44\), so A and B do not differ significantly; \(41-30=11\) and \(41-34=7\) exceed it, so C differs from A and from B. Route C is slower than the other two, between which no conclusion can be drawn.""")

ex('B.3.2p3', 'lire une interaction sur les moyennes par case',
   r"""Une expérience croise deux facteurs : la consigne de mémorisation (lecture simple ou image mentale) et l'âge des participants (jeunes ou âgés). Les scores moyens de rappel valent 12 pour les jeunes avec lecture simple, 16 pour les jeunes avec image mentale, 10 pour les âgés avec lecture simple et 11 pour les âgés avec image mentale. Les quatre cases ont le même effectif.

(a) Calculer l'effet de la consigne d'image mentale chez les jeunes, puis chez les âgés. Que vaut la différence entre ces deux effets ?

(b) Décrire le graphique des moyennes par case, avec une courbe par groupe d'âge. Que suggère-t-il ?

(c) L'interaction est significative. Pourquoi ne peut-on pas résumer l'effet de la consigne par un seul nombre ?""",
   r"""(a) Chez les jeunes, l'image mentale fait passer le score de 12 à 16, soit un effet de \(+4\) ; chez les âgés, de 10 à 11, soit un effet de \(+1\). La différence entre les deux effets vaut \(4-1=3\) : c'est la mesure de l'interaction dans un plan à deux niveaux par facteur. Sans interaction, l'effet de la consigne serait le même dans les deux groupes, et cette différence serait nulle.

(b) On place la consigne en abscisse et le score en ordonnée. La courbe des jeunes va de 12 à 16, celle des âgés de 10 à 11 : elles ne sont pas parallèles, et s'écartent quand on passe à l'image mentale. Le graphique suggère une interaction : la consigne profite surtout aux jeunes.

(c) L'effet principal de la consigne est la moyenne des effets dans les deux groupes, \((4+1)/2=2{,}5\). Ce nombre ne décrit aucun des deux groupes : il surestime l'effet chez les âgés et le sous-estime chez les jeunes. Lorsque l'interaction est significative, on décrit donc l'effet de la consigne séparément dans chaque groupe d'âge.""",
   'reading an interaction on the cell means',
   r"""An experiment crosses two factors: the memorisation instruction (simple reading or mental image) and the age of the participants (young or old). The mean recall scores are 12 for young people with simple reading, 16 for young people with mental image, 10 for older people with simple reading and 11 for older people with mental image. The four cells have the same size.

(a) Compute the effect of the mental image instruction among young people, then among older people. What is the difference between these two effects?

(b) Describe the plot of cell means, with one curve per age group. What does it suggest?

(c) The interaction is significant. Why can the effect of the instruction not be summed up by a single number?""",
   r"""(a) Among young people, the mental image raises the score from 12 to 16, an effect of \(+4\); among older people, from 10 to 11, an effect of \(+1\). The difference between the two effects is \(4-1=3\): this is the measure of the interaction in a design with two levels per factor. Without interaction, the effect of the instruction would be the same in both groups, and this difference would be zero.

(b) The instruction is placed on the horizontal axis and the score on the vertical axis. The curve of young people goes from 12 to 16, that of older people from 10 to 11: they are not parallel, and they move apart when moving to the mental image. The plot suggests an interaction: the instruction mainly benefits young people.

(c) The main effect of the instruction is the mean of the effects in the two groups, \((4+1)/2=2{,}5\). This number describes neither group: it overestimates the effect among older people and underestimates it among young people. When the interaction is significant, the effect of the instruction is therefore described separately in each age group.""")


# ---------------------------------------------------------------------------- pages recoupées (décembre 2026)
ex('B.1.2b', 'ce que l’on peut savoir de l’expérience d’autrui',
   r"""(a) Un assistant vocal répond « je suis content pour vous » lorsqu'il détecte un sourire. Cette réponse relève-t-elle de la conscience phénoménale ? Justifier.

(b) Dans l'expérience de pensée de la chambre de Marie, Marie connaît tous les faits physiques sur le rouge. Que montre le fait qu'elle semble apprendre quelque chose en voyant une tomate ?

(c) Un constructeur affirme que son robot « ressent » de la joie, parce qu'il en reproduit toutes les expressions. Pourquoi aucun critère fondé sur le seul comportement ne permet-il de trancher ?""",
   r"""(a) Non. La réponse résulte d'une chaîne de traitement : détection d'un signal (le sourire), classement dans une catégorie (la joie), choix d'une réponse adaptée. Rien dans cette chaîne n'exige que la machine vive quoi que ce soit : la conscience phénoménale désigne l'expérience subjective, l'effet que cela fait d'éprouver la joie, et non la capacité à la reconnaître ou à la nommer.

(b) Si Marie apprend quelque chose, c'est qu'il existe une connaissance qui ne se réduit pas aux faits physiques qu'elle maîtrisait déjà : la connaissance de ce que cela fait de voir du rouge. L'expérience ne se transmet pas par une description, aussi complète soit-elle.

(c) Le comportement est observable, l'expérience ne l'est pas : deux systèmes peuvent produire exactement les mêmes expressions, l'un en éprouvant quelque chose, l'autre sans rien éprouver. Une reproduction parfaite des expressions montre que la machine imite bien, pas qu'elle ressent ; c'est pourquoi l'on parle d'émotions simulées.""",
   'what can be known about the experience of others',
   r"""(a) A voice assistant answers “I am happy for you” when it detects a smile. Does this answer fall under phenomenal consciousness? Justify.

(b) In the thought experiment of Mary's room, Mary knows all the physical facts about red. What does the fact that she seems to learn something when she sees a tomato show?

(c) A manufacturer claims that its robot “feels” joy, because it reproduces all its expressions. Why can no criterion based on behaviour alone settle the question?""",
   r"""(a) No. The answer results from a processing chain: detection of a signal (the smile), classification into a category (joy), choice of a suitable answer. Nothing in this chain requires the machine to live anything: phenomenal consciousness refers to subjective experience, what it is like to feel joy, not to the ability to recognise or name it.

(b) If Mary learns something, there is a knowledge that cannot be reduced to the physical facts she already mastered: the knowledge of what it is like to see red. Experience is not passed on by a description, however complete.

(c) Behaviour is observable, experience is not: two systems can produce exactly the same expressions, one feeling something, the other feeling nothing. A perfect reproduction of the expressions shows that the machine imitates well, not that it feels; this is why one speaks of simulated emotions.""")

ex('A.5.2p2b', 'tester une valeur particulière d’un coefficient',
   r"""Une régression estimée sur \(n=43\) observations avec \(k=2\) régresseurs donne \(\widehat{b}_0=38{,}1\) avec une erreur-type de \(1{,}2\), et \(\widehat{b}_1=2{,}6\) avec une erreur-type de \(0{,}25\). Les quantiles de la loi de Student à 40 degrés de liberté valent \(1{,}684\) à 95 %, \(2{,}423\) à 99 % et \(2{,}704\) à \(99{,}5\) %.

(a) Tester \((H_0):b_1=2\) contre \((H_1):b_1>2\) au niveau de 1 %, puis de 5 %.

(b) Tester \((H_0):b_0=35\) contre \((H_1):b_0\ne 35\) au niveau de 1 %.

(c) Le test de White donne une \(p\)-value de \(0{,}35\). Que peut-on en conclure au seuil de 5 % ?""",
   r"""(a) Le nombre de degrés de liberté vaut \(n-k-1=43-2-1=40\). La statistique de test vaut \(t=(2{,}6-2)/0{,}25=2{,}4\). Pour un test unilatéral à droite au niveau de 1 %, on compare \(t\) au quantile d'ordre 99 %, \(2{,}423\) : comme \(2{,}4<2{,}423\), on ne rejette pas \((H_0)\), de justesse. Au niveau de 5 %, le seuil est \(1{,}684\) : comme \(2{,}4>1{,}684\), on rejette \((H_0)\). La \(p\)-value, \(1-F(2{,}4)\), vaut environ \(0{,}011\) : elle est comprise entre 1 % et 5 %, ce qui résume les deux conclusions.

(b) La statistique vaut \(|t|=|38{,}1-35|/1{,}2\approx 2{,}58\). Pour un test bilatéral au niveau de 1 %, on la compare au quantile d'ordre \(99{,}5\) %, \(2{,}704\) : comme \(2{,}58<2{,}704\), on ne rejette pas \((H_0)\). La \(p\)-value, \(2(1-F(2{,}58))\), vaut environ \(0{,}014\).

(c) La \(p\)-value, \(0{,}35\), dépasse largement 5 % : on ne rejette pas l'hypothèse d'homoscédasticité. Les erreurs-types usuelles peuvent donc être utilisées, sans que le test ait prouvé l'homoscédasticité : il n'a simplement pas trouvé de raison de l'écarter.""",
   'testing a particular value of a coefficient',
   r"""A regression estimated on \(n=43\) observations with \(k=2\) regressors gives \(\widehat{b}_0=38.1\) with a standard error of \(1.2\), and \(\widehat{b}_1=2.6\) with a standard error of \(0.25\). The quantiles of the Student distribution with 40 degrees of freedom are \(1.684\) at 95 %, \(2.423\) at 99 % and \(2.704\) at \(99.5\) %.

(a) Test \((H_0):b_1=2\) against \((H_1):b_1>2\) at the 1 % level, then at the 5 % level.

(b) Test \((H_0):b_0=35\) against \((H_1):b_0\ne 35\) at the 1 % level.

(c) The White test gives a \(p\)-value of \(0.35\). What can be concluded at the 5 % threshold?""",
   r"""(a) The number of degrees of freedom is \(n-k-1=43-2-1=40\). The test statistic is \(t=(2.6-2)/0.25=2.4\). For a right-tailed test at the 1 % level, \(t\) is compared with the quantile of order 99 %, \(2.423\): since \(2.4<2.423\), \((H_0)\) is not rejected, narrowly. At the 5 % level, the threshold is \(1.684\): since \(2.4>1.684\), \((H_0)\) is rejected. The \(p\)-value, \(1-F(2.4)\), is about \(0.011\): it lies between 1 % and 5 %, which sums up both conclusions.

(b) The statistic is \(|t|=|38.1-35|/1.2\approx 2.58\). For a two-sided test at the 1 % level, it is compared with the quantile of order \(99.5\) %, \(2.704\): since \(2.58<2.704\), \((H_0)\) is not rejected. The \(p\)-value, \(2(1-F(2.58))\), is about \(0.014\).

(c) The \(p\)-value, \(0.35\), is well above 5 %: the homoskedasticity assumption is not rejected. The usual standard errors can therefore be used, without the test having proved homoskedasticity: it simply found no reason to discard it.""")

ex('A.5.1p4', 'choisir et lire un graphique',
   r"""Une enquête porte sur 500 salariés : salaire mensuel, ancienneté en années, service (cinq services) et salaire mensuel moyen de l'entreprise de 2015 à 2025.

(a) Quel graphique choisir pour chacune des questions suivantes : comment se répartissent les salaires ? Les salaires diffèrent-ils d'un service à l'autre ? Le salaire augmente-t-il avec l'ancienneté ? Comment le salaire moyen a-t-il évolué ?

(b) L'histogramme des salaires est très étalé vers la droite. Quelle transformation en facilite la lecture, et pourquoi ?

(c) On régresse le salaire sur l'ancienneté. Le graphique des résidus en fonction des valeurs prédites forme un entonnoir qui s'élargit vers la droite. Qu'en conclure, et que faire ?""",
   r"""(a) La répartition des salaires se représente par un histogramme, éventuellement complété d'une boîte à moustaches. La comparaison entre services se fait avec cinq boîtes à moustaches côte à côte, une par service : elles montrent à la fois les médianes, les dispersions et les valeurs atypiques. La relation entre salaire et ancienneté, deux variables quantitatives, se représente par un nuage de points, sur lequel on peut tracer la droite des moindres carrés. L'évolution du salaire moyen de 2015 à 2025 se représente par une courbe, avec les années en abscisse.

(b) On représente le logarithme du salaire. Un salaire étalé vers la droite compte quelques valeurs très élevées, qui écrasent le reste de l'histogramme ; le logarithme rapproche les grandes valeurs et étale les petites, si bien que la forme de la distribution devient lisible. Les écarts se lisent alors en pourcentage.

(c) La dispersion des résidus augmente avec les valeurs prédites : la variance des perturbations n'est pas constante, c'est de l'hétéroscédasticité. Les moindres carrés restent sans biais, mais leurs erreurs-types usuelles sont fausses. On peut le confirmer par un test de Breusch-Pagan ou de White, puis utiliser des erreurs-types robustes, ou régresser le logarithme du salaire, dont la dispersion varie souvent moins.""",
   'choosing and reading a graph',
   r"""A survey covers 500 employees: monthly wage, seniority in years, department (five departments) and the firm's average monthly wage from 2015 to 2025.

(a) Which graph should be chosen for each of the following questions: how are wages distributed? Do wages differ from one department to another? Does the wage increase with seniority? How has the average wage changed?

(b) The histogram of wages is strongly skewed to the right. Which transformation makes it easier to read, and why?

(c) The wage is regressed on seniority. The plot of residuals against fitted values forms a funnel that widens to the right. What can be concluded, and what should be done?""",
   r"""(a) The distribution of wages is represented by a histogram, possibly completed by a box plot. The comparison between departments is made with five box plots side by side, one per department: they show the medians, the dispersions and the atypical values at the same time. The relationship between wage and seniority, two quantitative variables, is represented by a scatter plot, on which the least squares line can be drawn. The change in the average wage from 2015 to 2025 is represented by a line chart, with the years on the horizontal axis.

(b) The logarithm of the wage is represented. A wage skewed to the right has a few very high values, which crush the rest of the histogram; the logarithm brings the large values closer and spreads out the small ones, so that the shape of the distribution becomes readable. Differences are then read in percentages.

(c) The dispersion of the residuals increases with the fitted values: the variance of the disturbances is not constant, this is heteroskedasticity. Least squares remain unbiased, but their usual standard errors are wrong. This can be confirmed by a Breusch-Pagan or White test, then robust standard errors can be used, or the logarithm of the wage can be regressed, whose dispersion often varies less.""")

ex('B.1.3p1', 'des règles écrites aux règles apprises',
   r"""(a) Pour chacun des systèmes suivants, dire s'il relève du paradigme symbolique ou de l'apprentissage automatique : un système expert de diagnostic fondé sur 2 000 règles écrites par des médecins ; un filtre anti-spam entraîné sur 100 000 courriels classés ; un correcteur orthographique fondé sur un dictionnaire et des règles de grammaire ; un système de recommandation de films qui apprend des notes des utilisateurs.

(b) Un réseau de neurones reçoit une image de \(28\times 28\) pixels, comporte deux couches cachées de 100 neurones, puis une couche de sortie de 10 neurones, un par chiffre. Chaque neurone est relié à tous ceux de la couche précédente et possède un biais. Combien de paramètres le réseau compte-t-il ?

(c) Pourquoi ce réseau relève-t-il de l'apprentissage profond, et que gagne-t-on par rapport à des règles écrites à la main ?""",
   r"""(a) Le système expert et le correcteur fondé sur un dictionnaire et des règles relèvent du paradigme symbolique : des humains ont écrit les connaissances que la machine applique. Le filtre anti-spam et le système de recommandation relèvent de l'apprentissage automatique : leurs règles de décision sont estimées à partir d'exemples, courriels classés ou notes des utilisateurs.

(b) L'image compte \(28\times 28=784\) pixels. La première couche cachée a \(784\times 100\) poids et 100 biais, soit 78 500 paramètres ; la seconde, \(100\times 100+100=10~100\) ; la couche de sortie, \(100\times 10+10=1~010\). Le réseau compte donc \(78~500+10~100+1~010=89~610\) paramètres, tous estimés à partir des données.

(c) Le réseau empile plusieurs couches cachées : c'est ce qui définit l'apprentissage profond. Chaque couche construit, à partir de la précédente, une représentation plus abstraite de l'image, des traits aux formes puis aux chiffres. Personne ne saurait écrire les règles qui reconnaissent un chiffre manuscrit, tant les écritures varient ; le réseau les apprend à partir d'exemples. La contrepartie est le besoin de nombreux exemples étiquetés et une règle de décision difficile à interpréter.""",
   'from written rules to learned rules',
   r"""(a) For each of the following systems, say whether it falls under the symbolic paradigm or machine learning: an expert diagnostic system based on 2,000 rules written by doctors; a spam filter trained on 100,000 classified e-mails; a spell checker based on a dictionary and grammar rules; a film recommendation system that learns from users' ratings.

(b) A neural network receives a \(28\times 28\)-pixel image, has two hidden layers of 100 neurons, then an output layer of 10 neurons, one per digit. Each neuron is connected to all those of the previous layer and has a bias. How many parameters does the network have?

(c) Why does this network fall under deep learning, and what is gained compared with rules written by hand?""",
   r"""(a) The expert system and the spell checker based on a dictionary and rules fall under the symbolic paradigm: humans wrote the knowledge that the machine applies. The spam filter and the recommendation system fall under machine learning: their decision rules are estimated from examples, classified e-mails or users' ratings.

(b) The image has \(28\times 28=784\) pixels. The first hidden layer has \(784\times 100\) weights and 100 biases, that is 78,500 parameters; the second, \(100\times 100+100\), that is 10,100; the output layer, \(100\times 10+10\), that is 1,010. The network thus has 78,500 + 10,100 + 1,010 = 89,610 parameters, all estimated from the data.

(c) The network stacks several hidden layers: this is what defines deep learning. Each layer builds, from the previous one, a more abstract representation of the image, from strokes to shapes then to digits. No one could write the rules that recognise a handwritten digit, so much does handwriting vary; the network learns them from examples. The counterpart is the need for many labelled examples and a decision rule that is hard to interpret.""")
