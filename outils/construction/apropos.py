"""Pages « Présentation » de chaque cours (rédigées pour le site, en LaTeX).

\\lien{2.5} produit un lien vers la page du cours qui porte ce numéro.
Ce texte remplace l'avant-propos du PDF : il est volontairement neutre
(aucun établissement, aucune adresse, aucune modalité propre à une formation).
"""

PAGES = [
    dict(course='econometrie', fichier='a-propos-du-cours.html',
         titre='Présentation du cours d’économétrie',
         tex=r"""
Ce cours est une introduction complète et rigoureuse à l'économétrie, c'est-à-dire à l'art de confronter un modèle économique aux données pour en estimer les paramètres, en tester les hypothèses et en tirer des prévisions. Il s'adresse aux étudiants de fin de licence et de master qui veulent comprendre les méthodes de régression, et pas seulement les appliquer.

\subsection*{Objectif du cours}

Les chapitres 2 à 5 forment le cœur du cours : le modèle de régression linéaire simple, le modèle de régression linéaire multiple, ses prolongements et les tests statistiques. L'objectif est d'acquérir le niveau requis pour suivre sans difficulté les cours d'économétrie de master les plus exigeants. Tous les résultats y sont démontrés : savoir d'où vient une formule est le meilleur moyen de savoir quand on a le droit de s'en servir, et quand on ne l'a pas.

Le chapitre 1 rassemble les rappels de mathématiques et de probabilités sur lesquels tout le reste s'appuie ; chaque rappel y est suivi d'un court exercice corrigé. Les chapitres 6 (théorie asymptotique, endogénéité, variables instrumentales, méthode des moments généralisés, maximum de vraisemblance), 7 (séries temporelles) et 8 (régression de Poisson, modèles Tobit et de Heckman, logit multinomial et ordonné, régression quantile, bootstrap, modèles de durée, saisonnalité) prolongent le cours au niveau M1, pour ceux qui poursuivront en master. Les exercices corrigés sont placés dans les pages du cours, au plus près des notions qu'ils mettent en œuvre, et les tables statistiques sont réunies en annexe.

\subsection*{Ce que vous saurez faire}

\begin{itemize}
\item Estimer un modèle linéaire simple ou multiple par les moindres carrés ordinaires, et interpréter ses coefficients : modèles en niveau ou en logarithme, élasticités, effets marginaux, variables dichotomiques et variables d'interaction.
\item Mesurer la qualité d'un ajustement (coefficient de détermination, $R^2$ ajusté) et en connaître les limites.
\item Vérifier les hypothèses du modèle : normalité des erreurs, absence d'autocorrélation, homoscédasticité, absence de multicolinéarité.
\item Tester la significativité d'un coefficient (test de Student) ou d'un ensemble de contraintes (test de Fisher), et construire des intervalles de confiance.
\item Corriger un modèle dont les hypothèses ne tiennent pas : moindres carrés généralisés et quasi-généralisés, moindres carrés pondérés, moindres carrés sous contrainte, régression \emph{ridge}.
\item Lire et commenter une sortie de régression produite par \texttt{R} ou par \texttt{Python}.
\end{itemize}

\subsection*{Progression conseillée}

\begin{enumerate}
\item \textbf{Rappels.} Probabilités (espérance, variance, formules de Kœnig-Huygens, corrélation linéaire), analyse (exponentielle et logarithme, dérivées partielles, optimisation à plusieurs variables) et algèbre linéaire (calcul matriciel, valeurs et vecteurs propres, diagonalisation, produit scalaire, projection orthogonale) : chapitre 1.
\item \textbf{Les moindres carrés ordinaires dans le modèle simple.} Points de vue algébrique et géométrique, linéarité des estimateurs, passage de la droite par le point moyen, orthogonalité des résidus, équation d'analyse de la variance et coefficient de détermination, égal dans ce seul cas au carré du coefficient de corrélation : sections \lien{2.2} et \lien{2.3}, puis l'exercice de la page \lien{A.1.3}.
\item \textbf{Le théorème de Gauss-Markov.} Les estimateurs des moindres carrés ordinaires sont, parmi les estimateurs linéaires sans biais, ceux de variance minimale ; estimation de cette variance et erreurs-types : sections \lien{2.4} et \lien{2.5}, puis les exercices des pages \lien{A.1.1} et \lien{A.1.2}. On termine le chapitre 2 par les modèles sans constante et l'interprétation économique des coefficients (section \lien{2.6}).
\item \textbf{Le modèle multiple sous forme matricielle.} Biais d'omission, estimateurs des moindres carrés ordinaires sous forme matricielle, matrices de projection, théorème de Gauss-Markov dans le cas multiple : sections \lien{3.1} à \lien{3.4}, puis les exercices des pages \lien{A.2.1} et \lien{A.2.3}.
\item \textbf{Interprétation et comparaison des modèles.} Modèles sans constante, effets marginaux et effets de seuil, limites du coefficient de détermination, $R^2$ ajusté et critères d'information (section \lien{3.7}), qui concluent le chapitre 3.
\item \textbf{Lever les hypothèses de Gauss-Markov.} Autocorrélation des erreurs, fréquente en séries temporelles, et hétéroscédasticité, fréquente quand les individus sont hétérogènes : moindres carrés généralisés, modèle autorégressif d'ordre 1, moindres carrés pondérés (section \lien{3.5} et exercice d'examen de la page \lien{A.2.4}), au début du chapitre 4.
\item \textbf{La quasi-multicolinéarité.} Estimations instables et moyens d'y remédier : moindres carrés sous contrainte, régressions \emph{ridge} et \emph{lasso} (section \lien{3.6}).
\item \textbf{Variables qualitatives.} Variables dichotomiques, variables d'interaction, doubles différences et modèle de probabilité linéaire (section \lien{3.8}), puis les modèles logit et probit (section \lien{3.9}) et l'exercice de la page \lien{A.2.5}.
\item \textbf{Tests statistiques.} Principe d'un test, tests de normalité de Shapiro-Wilk et de Jarque-Bera, test de Student, test de Fisher et test RESET de la forme fonctionnelle (sections \lien{4.1} et \lien{4.2}), puis tests d'absence d'autocorrélation, d'homoscédasticité et de détection de la multicolinéarité (sections \lien{4.3} à \lien{4.5}).
\item \textbf{Fiches de révision.} Les conclusions des chapitres 2 à 5 (sections \lien{2.7}, \lien{3.6f}, \lien{3.10} et \lien{4.6}) résument chacune leur chapitre : hypothèses, formules, tableaux des tests, méthodes types et erreurs fréquentes.
\item \textbf{Pour aller plus loin.} Au niveau M1, théorie asymptotique, endogénéité, méthode des moments généralisés et maximum de vraisemblance (chapitre 6), séries temporelles : stationnarité, processus ARMA, tests de racine unitaire, cointégration, modèles VAR et GARCH (chapitre 7), puis compléments : comptages, variables censurées, sélection, logit multinomial et ordonné, régression quantile, bootstrap, modèles de durée et saisonnalité (chapitre 8).
\item \textbf{Sujets types.} Les exercices d'examen, placés dans les pages des chapitres 2 à 5 et regroupés sur la page \href{../exercices.html}{Exercices}, préparent à l'épreuve : interprétation d'une sortie de régression, exercices calculatoires mettant en œuvre des tests de Student et de Fisher. Chaque énoncé est tiré au hasard, avec son corrigé.
\end{enumerate}

\subsection*{Évaluation}

Les modalités d'évaluation dépendent de la formation dans laquelle le cours est suivi ; la page \href{../revisions.html}{Révisions} détaille le programme de chaque épreuve. Les exercices d'examen relèvent de trois types, tous représentés parmi les exercices d'examen du site : la lecture et le commentaire d'une sortie de régression produite par \texttt{R} ou par \texttt{Python} ; un exercice calculatoire sur un modèle linéaire, avec des valeurs numériques à déterminer et des tests à mener ; un exercice théorique, où il s'agit de démontrer des résultats du niveau des preuves du cours.

\subsection*{Comment utiliser ce site}

Chaque page correspond à une sous-section du cours. Les démonstrations sont repliées pour ne pas interrompre la lecture : un clic les déplie, et un bouton en haut de page les déplie toutes. Les termes soulignés en pointillés affichent leur définition au survol ou au toucher ; ils sont tous repris dans le \href{../glossaire.html}{glossaire}. En fin de page, on trouve les points à retenir, des exercices corrigés qui reprennent toutes ses notions, des questions de compréhension corrigées, des exercices d'entraînement dont les valeurs changent à chaque tirage et, le cas échéant, un problème d'examen dont l'énoncé est tiré au hasard. Chaque énoncé tiré a un numéro (la \emph{seed}), inscrit dans l'adresse de la page : la partager, c'est partager exactement le même énoncé. La recherche porte sur tout le cours.

\subsection*{Les langages R et Python}

L'économétrie se pratique sur ordinateur, et les sorties de régression du cours sont produites par le langage \texttt{R}, l'un des langages de référence de la science des données. Savoir lire une sortie de régression est indispensable ; savoir écrire le code qui la produit est un atout. Le cours d'économétrie appliquée apprend à coder en partant de zéro (chapitre \lien{A.5}) : prise en main du langage, régressions et séries temporelles, puis une étude complète, de la question de recherche jusqu'aux tests, sur les déterminants de la réussite des nations aux Jeux olympiques. Chaque programme y est donné en \texttt{R} et en \texttt{Python}, au choix du lecteur.
"""),
    dict(course='intelligence-artificielle', fichier='a-propos-du-cours.html',
         titre='Présentation du cours d’intelligence artificielle',
         tex=r"""
Ce cours part d'une question simple -- que recouvre au juste l'intelligence artificielle? -- pour aboutir à des compétences très concrètes: choisir un modèle d'IA générative adapté à une tâche, en maîtriser le coût et les risques, l'exécuter sur sa propre machine, bâtir autour de lui une application, voire un agent, et mettre cette application en ligne. Il ne suppose aucune connaissance technique préalable: les notions de programmation sont introduites pas à pas, et les blocs de code sont là pour être lus et compris, non appris par cœur.

\subsection*{Ce que vous saurez faire}

\begin{itemize}
\item Distinguer intelligence artificielle, apprentissage automatique, apprentissage profond, traitement du langage et IA générative, et expliquer pourquoi un modèle génératif produit le vraisemblable plutôt que le vrai.
\item Expliquer le fonctionnement d'un grand modèle de langage: \emph{tokens}, plongements, mécanisme d'attention, pré-entraînement, alignement et génération.
\item Choisir un modèle et un mode d'accès (abonnement, API, compte d'entreprise, exécution locale) selon la tâche, le budget, la confidentialité des données et le cadre réglementaire (RGPD, \emph{AI Act}).
\item Estimer le coût d'un usage à partir du nombre de \emph{tokens}, et régler les paramètres de génération (température, \emph{top-p}, longueur maximale).
\item Installer et faire tourner un modèle à poids ouverts sur sa machine avec Ollama, dimensionner le matériel et choisir un niveau de quantification.
\item Identifier les risques d'un système d'IA, en mesurer les biais et qualifier les obligations qui s'y attachent au regard du règlement européen sur l'IA, du RGPD, du droit d'auteur et du droit de la responsabilité.
\item Rédiger des invites structurées, les enchaîner et les améliorer, en adaptant le contenu à son public.
\item Mettre en place un projet Python (environnement virtuel, gestion des secrets, Git), appeler un modèle par API et construire un système de génération augmentée par récupération.
\item Concevoir un agent qui utilise des outils, en évaluer le coût et en organiser la supervision.
\item Mettre un site en ligne gratuitement avec GitHub, GitHub Actions et Render, en protéger les secrets et l'entretenir.
\end{itemize}

\subsection*{Progression conseillée}

\begin{enumerate}
\item \textbf{Ce que recouvre l'intelligence artificielle.} Langage et interaction entre l'homme et la machine, IA faible et IA forte, puis les définitions qui structurent tout le cours: apprentissage automatique, apprentissage profond, traitement du langage et IA générative (chapitre \lien{B.1}).
\item \textbf{Les fondements de l'IA générative.} \emph{Tokens} et plongements, mécanisme d'attention et architecture Transformer, pré-entraînement et lois d'échelle, ajustement et alignement, génération de texte et hallucinations (chapitre \lien{IAF}).
\item \textbf{Choisir et exploiter les grands modèles d'IA générative.} Panorama des modèles et de leurs usages, économie de l'usage et gouvernance, paramètres de génération et accès par API (chapitre \lien{IA2}).
\item \textbf{L'IA générative locale.} Fondements et enjeux, mise en œuvre avec Ollama, génération augmentée par récupération, ajustement fin et gouvernance (chapitre \lien{IA3}).
\item \textbf{L'IA responsable : principes, droit et conformité.} Risques et principes, mesure et correction des biais, explicabilité et documentation, règlement européen sur l'IA (pratiques interdites, haut risque, transparence, modèles à usage général, sanctions), RGPD, droit d'auteur, responsabilité, normes et cadres internationaux (chapitre \lien{IAR}).
\item \textbf{De l'invite au déploiement.} Ingénierie de l'invite, création d'un projet Python qui appelle un modèle, IA agentique et évaluation des coûts (chapitre \lien{IA4}).
\item \textbf{Déployer un site via GitHub et Render.} Git et GitHub, automatisation par GitHub Actions, hébergement gratuit sur Render, configuration et secrets, déploiement pas à pas, entretien et diagnostic d'un site en ligne (chapitre \lien{IA5}).
\end{enumerate}

\subsection*{Comment lire ce cours}

Le cours se lit à deux niveaux. Le parcours essentiel -- le texte de chaque page, les points \og À retenir\fg{} et les questions de compréhension en bas de page -- suffit à en maîtriser la substance. Le parcours approfondi y ajoute les encadrés \og Focus\fg, qui approfondissent une notion, et les approfondissements mathématiques, repliés par défaut, que l'on peut sauter sans rompre le fil. Les encadrés \og Point de vigilance\fg{} signalent une erreur fréquente, les encadrés \og Débat\fg{} une question ouverte, sans réponse unique. Les questions de compréhension du cours peuvent comporter une ou plusieurs bonnes réponses; chaque section se termine par une série de questions qui en reprend l'ensemble, et chaque section des chapitres~\lien{IA4} et~\lien{IA5} par une mise en pratique corrigée.

Les noms de modèles, les tarifs et les tableaux comparatifs donnent des repères datés de décembre 2026, appelés à évoluer: ce qui compte est la méthode de choix, plus durable que les produits. Les termes techniques soulignés en pointillés renvoient au \href{../glossaire.html}{glossaire}.

\subsection*{Références}

\begin{itemize}
\item \href{https://proceedings.neurips.cc/paper_files/paper/2022/file/c3ba4962c05c49636d4c6206a97e9c8a-Paper-Conference.pdf}{Dettmers, T., Lewis, M., Belkada, Y. et Zettlemoyer, L. (2022). LLM.int8(): 8-bit matrix multiplication for transformers at scale. NeurIPS.}
\item \href{https://arxiv.org/pdf/2305.14314}{Dettmers, T., Pagnoni, A., Holtzman, A. et Zettlemoyer, L. (2023). QLoRA: efficient finetuning of quantized LLMs. NeurIPS.}
\item \href{https://github.com/ggml-org/llama.cpp}{Gerganov, G. (2023). llama.cpp: LLM inference in C/C++.}
\item \href{https://arxiv.org/abs/2203.15556}{Hoffmann, J., Borgeaud, S., Mensch, A. et al. (2022). Training compute-optimal large language models. NeurIPS.}
\item \href{https://openreview.net/pdf?id=rygGQyrFvH}{Holtzman, A., Buys, J., Du, L., Forbes, M. et Choi, Y. (2020). The curious case of neural text degeneration. ICLR.}
\item \href{https://arxiv.org/pdf/2106.09685}{Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L. et Chen, W. (2021). LoRA: low-rank adaptation of large language models. arXiv:2106.09685.}
\item \href{https://arxiv.org/pdf/2310.06825}{Jiang, A. Q., Sablayrolles, A., Mensch, A. et al. (2023). Mistral 7B. arXiv:2310.06825.}
\item \href{https://arxiv.org/abs/2001.08361}{Kaplan, J., McCandlish, S., Henighan, T. et al. (2020). Scaling laws for neural language models. arXiv:2001.08361.}
\item \href{https://proceedings.neurips.cc/paper_files/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf}{Lewis, P., Perez, E., Piktus, A. et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. NeurIPS.}
\item \href{https://arxiv.org/abs/1301.3781}{Mikolov, T., Chen, K., Corrado, G. et Dean, J. (2013). Efficient estimation of word representations in vector space. arXiv:1301.3781.}
\item \href{https://docs.ollama.com/}{Ollama (2024). Documentation officielle.}
\item \href{https://arxiv.org/abs/2203.02155}{Ouyang, L., Wu, J., Jiang, X. et al. (2022). Training language models to follow instructions with human feedback. NeurIPS.}
\item \href{https://arxiv.org/abs/2305.18290}{Rafailov, R., Sharma, A., Mitchell, E., Ermon, S., Manning, C. D. et Finn, C. (2023). Direct preference optimization: your language model is secretly a reward model. NeurIPS.}
\item \href{https://aclanthology.org/D19-1410.pdf}{Reimers, N. et Gurevych, I. (2019). Sentence-BERT: sentence embeddings using siamese BERT-networks. EMNLP.}
\item \href{https://eur-lex.europa.eu/eli/reg/2016/679/oj}{Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l’égard du traitement des données à caractère personnel (RGPD).}
\item \href{https://eur-lex.europa.eu/eli/reg/2024/1689/oj}{Règlement (UE) 2024/1689 du 13 juin 2024 établissant des règles harmonisées concernant l’intelligence artificielle (AI Act).}
\item \href{https://doi.org/10.18653/v1/P16-1162}{Sennrich, R., Haddow, B. et Birch, A. (2016). Neural machine translation of rare words with subword units. ACL.}
\item \href{https://arxiv.org/pdf/2302.13971}{Touvron, H., Lavril, T., Izacard, G. et al. (2023). LLaMA: open and efficient foundation language models. arXiv:2302.13971.}
\item \href{https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf}{Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L. et Polosukhin, I. (2017). Attention is all you need. Advances in Neural Information Processing Systems (NeurIPS).}
\item \href{https://openreview.net/pdf?id=_VjQlMeSB_J}{Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E. H., Le, Q. V. et Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. NeurIPS.}
\end{itemize}
"""),
    dict(course='data-mining', fichier='a-propos-du-cours.html',
         titre='Présentation du cours de data mining',
         tex=r"""
Ce cours a pour objectif de savoir mettre en pratique les principales méthodes d'apprentissage et d'analyse des données, qui servent dans tout métier où l'on travaille avec des données. Ce que recouvre l'intelligence artificielle, son histoire et ses enjeux sont présentés dans le cours d'\href{../intelligence-artificielle/a-propos-du-cours.html}{intelligence artificielle}.

\subsection*{Ce que vous saurez faire}

\begin{itemize}
\item Expliquer les principes de l'apprentissage supervisé et non supervisé.
\item Préparer des données : valeurs manquantes, valeurs aberrantes et encodage des variables qualitatives.
\item Comprendre le fonctionnement des $k$ plus proches voisins, de l'analyse discriminante, du classifieur bayésien naïf, des arbres de décision, des forêts aléatoires, du \emph{boosting}, des machines à vecteurs de support et des réseaux de neurones, régulariser une régression par la régression \emph{ridge} ou le \emph{lasso}, et interpréter un modèle par l'importance des variables, la dépendance partielle et les valeurs de Shapley.
\item Compléter et interpréter un tableau d'analyse de la variance à un ou deux facteurs, avec les tests de Levene, de Shapiro-Wilk et de Tukey.
\item Réaliser une analyse en composantes principales à la main et en interpréter les sorties : éboulis des valeurs propres, cercle des corrélations, plans factoriels, contributions et qualités de représentation.
\item Réaliser et interpréter une analyse factorielle des correspondances, et lire une analyse des correspondances multiples.
\item Réaliser une classification ascendante hiérarchique à la main, construire le dendrogramme et choisir le nombre de classes, puis comparer le résultat à ceux des $k$-\emph{means} et de DBSCAN.
\end{itemize}

\subsection*{Progression conseillée}

\begin{enumerate}
\item \textbf{Les fondements de l'apprentissage supervisé.} Préparation des données, principes de l'apprentissage, évaluation d'un modèle par validation croisée et courbe ROC, régularisation par les régressions \emph{ridge} et \emph{lasso}, puis \emph{boosting} (chapitre \lien{B.2}).
\item \textbf{Les principaux modèles supervisés.} $k$ plus proches voisins ; analyse discriminante et classifieur bayésien naïf ; arbres de décision, simples à lire mais peu robustes, puis forêts aléatoires, appliqués à la classification d'espèces de fleurs ; machines à vecteurs de support et notion de séparabilité linéaire ; réseaux de neurones ; interprétation des modèles : importance par permutation, dépendance partielle et valeurs de Shapley (chapitre \lien{B.2m}).
\item \textbf{L'analyse de la variance.} Repérer rapidement les liens entre une variable quantitative et des variables qualitatives ; l'ANOVA lue comme un cas particulier de régression linéaire multiple ; théorie complète à un facteur et grandes lignes à deux facteurs (chapitre \lien{B.3}), puis exercices d'application.
\item \textbf{L'analyse en composantes principales.} Réduire la dimension d'un jeu de données pour l'analyser simplement et visuellement ; application aux profils des participants d'un décathlon (chapitre \lien{B.4}), puis une ACP réalisée à la main.
\item \textbf{L'analyse des correspondances.} Tableaux de contingence, écart à l'indépendance, analyse factorielle des correspondances (chapitre \lien{B.5}) et son extension aux questionnaires, l'analyse des correspondances multiples (chapitre \lien{B.6}).
\item \textbf{La classification non supervisée.} Distances entre classes (Ward, minimum, maximum), dendrogramme, choix du nombre de classes, et une classification réalisée à la main ; $k$-\emph{means}, indice de silhouette, classification par densité avec DBSCAN et règles d'association (chapitre \lien{B.7}).
\end{enumerate}

\subsection*{Évaluation}

Les exercices d'examen portent sur les méthodes d'analyse des données : analyse de la variance, analyse en composantes principales, analyse factorielle des correspondances et classification ascendante hiérarchique. La page \href{../revisions.html}{Révisions} précise celles qui sont au programme ; les exercices d'examen à seed, placés dans les pages des méthodes concernées, en donnent autant d'exemples corrigés qu'on le souhaite. Le code \texttt{R} ou \texttt{Python} qui accompagne chaque méthode est donné à titre d'illustration : il n'est pas exigé, mais il permet à ceux qui le souhaitent de mettre en œuvre eux-mêmes chaque technique.
"""),
    dict(course='econometrie-appliquee', fichier='a-propos-du-cours.html',
         titre='Présentation du cours d’économétrie appliquée',
         tex=r"""
Ce cours a une vocation pratique. Son premier chapitre apprend à programmer en partant de zéro, en \texttt{R} ou en \texttt{Python} au choix, jusqu'à une étude économétrique complète. Le second applique les outils de l'économétrie et de l'intelligence artificielle aux marchés financiers à travers le \emph{trading} algorithmique : chaque notion y est mise en œuvre en \texttt{R} ou en \texttt{Python} sur des données de cours réelles. Le troisième présente les données de panel et les méthodes d'évaluation des politiques publiques, des effets fixes aux doubles différences, appliquées à des données réelles sur la mortalité routière aux États-Unis. Le quatrième présente les méthodes quasi expérimentales d'évaluation. Le cinquième apprend à trouver et à collecter avec \texttt{Python} des données publiques réelles, gratuites et accessibles sans compte : ventes immobilières, diagnostics énergétiques, cours de marché, taux officiels, statistique publique et données locales.

\subsection*{Ce que vous saurez faire}

\begin{itemize}
\item Importer, décrire et représenter un jeu de données, estimer une régression linéaire et un modèle de série temporelle, en \texttt{R} comme en \texttt{Python}.
\item Mener une étude économétrique complète, de la question de recherche aux tests de spécification, et en rédiger les conclusions.
\item Lire un graphique en bougies japonaises et comprendre la vente à découvert et l'effet de levier.
\item Calculer et interpréter les principaux indicateurs techniques : bandes de Bollinger, MACD et RSI.
\item Passer de données horaires à des données journalières, hebdomadaires ou mensuelles, et représenter les indicateurs sur le graphique d'un actif.
\item Construire une stratégie, en tenant compte des frais et du type d'ordre (au marché ou à cours limité), puis l'évaluer par un \emph{backtest}.
\item Juger un \emph{backtest} à l'aide des indicateurs de \emph{money management} : \emph{value at risk}, \emph{expected shortfall}, \emph{drawdown} et \emph{run-up}, selon le profil de risque de l'investisseur.
\item Estimer un modèle à effets fixes ou à effets aléatoires sur des données de panel, avec des erreurs-types groupées, et choisir entre les deux par le test de Hausman.
\item Évaluer une politique par la méthode des doubles différences et vérifier l'hypothèse des tendances parallèles par une étude d'événement.
\item Estimer un effet par les variables instrumentales, une régression sur discontinuité, un appariement sur le score de propension ou un contrôle synthétique, en discutant les hypothèses de chaque méthode.
\item Trouver des données publiques, les collecter avec \texttt{Python} par fichiers, API ou moissonnage, en respecter les conditions d'utilisation et en contrôler la qualité.
\end{itemize}

\subsection*{Progression conseillée}

\begin{enumerate}
\item \textbf{Programmer pour l'économétrie.} Prise en main du langage, régressions linéaires et séries temporelles, puis une étude complète sur les Jeux olympiques de Tokyo (chapitre \lien{A.5}) ; l'exercice placé à la fin de la section \lien{A.5.3} reprend toute la démarche sur un nouveau jeu de données.
\item \textbf{Les enjeux du trading algorithmique.} Bougies japonaises, vente à découvert, effet de levier, et un premier indicateur technique, les bandes de Bollinger (section \lien{B.9.1}).
\item \textbf{Les indicateurs techniques en pratique.} Agréger des cours horaires à l'échelle de la journée, de la semaine ou du mois ; calculer et représenter les bandes de Bollinger, le MACD (indicateur de tendance) et le RSI (indicateur de force du marché).
\item \textbf{Construire un algorithme de trading.} Choix des paramètres, frais de transaction, ordres au marché et ordres à cours limité ; code d'un \emph{backtest} sur un exemple simple, la stratégie des trois soldats (section \lien{B.9.2}).
\item \textbf{Évaluer une stratégie.} Critères d'un bon \emph{backtest} et indicateurs de \emph{money management} (section \lien{B.9.3}).
\item \textbf{Les données de panel.} Hétérogénéité inobservée, différences premières, effets fixes et effets aléatoires, test de Hausman (sections \lien{EA.3.1} et \lien{EA.3.2}).
\item \textbf{Évaluer une politique.} Résultats potentiels, doubles différences, modèle à double effet fixe et étude d'événement (sections \lien{EA.3.3} et \lien{EA.3.4}).
\item \textbf{Les méthodes quasi expérimentales.} Variables instrumentales et effet local du traitement, régression sur discontinuité, appariement sur le score de propension, contrôle synthétique (chapitre \lien{EA.4}).
\item \textbf{Les données publiques.} Requêtes, API et moissonnage ; ventes immobilières, diagnostics énergétiques et loyers ; cours de marché et taux officiels ; statistique publique et données locales (chapitre \lien{EA.5}).
\end{enumerate}

\subsection*{Avertissement}

Les stratégies étudiées ont une visée pédagogique. Les performances passées ne préjugent pas des performances futures, et rien dans ce cours ne constitue un conseil en investissement.
"""),
]


# Cours d'intelligence artificielle : la liste des références est celle de toutes les sources citées dans
# le cours (ia_source.BIBLIO, chapitre 1 compris), liées à leur source
import re as _re  # noqa: E402
import ia_source as _IA  # noqa: E402
import biblio_ia1 as _B1  # noqa: E402
for _p in PAGES:
    if _p['course'] == 'intelligence-artificielle':
        _p['tex'] = _re.sub(r'(\\subsection\*\{Références\}\s*)\\begin\{itemize\}.*?\\end\{itemize\}',
                            lambda m: m.group(1) + _B1.liste([k for k in _IA.BIBLIO if (k not in _B1.AUTRES and k not in _IA._BC.ENTREES) or k in _IA._BIAR.PARTAGEES], _IA.BIBLIO), _p['tex'], flags=_re.S)

# Cours d'économétrie, de data mining et d'économétrie appliquée : même traitement, la page de
# présentation se termine par la liste des références citées dans le cours (biblio_cours.COURS)
import biblio_cours as _BC  # noqa: E402
for _p in PAGES:
    if _p['course'] in _BC.COURS:
        _p['tex'] = _p['tex'].rstrip('\n') + '\n\n\\subsection*{Références}\n\n' + \
            _B1.liste(_BC.COURS[_p['course']], _IA.BIBLIO) + '\n'
