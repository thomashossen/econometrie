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

Les chapitres 2, 3 et 4 forment le cœur du cours : le modèle de régression linéaire simple, le modèle de régression linéaire multiple et les tests statistiques. L'objectif est d'acquérir le niveau requis pour suivre sans difficulté les cours d'économétrie de master les plus exigeants. Tous les résultats y sont démontrés : savoir d'où vient une formule est le meilleur moyen de savoir quand on a le droit de s'en servir, et quand on ne l'a pas.

Le chapitre 1 rassemble les rappels de mathématiques et de probabilités sur lesquels tout le reste s'appuie ; chaque rappel y est suivi d'un court exercice corrigé. Le chapitre 5 (endogénéité, variables instrumentales, maximum de vraisemblance) prolonge le cours au niveau M1, pour ceux qui poursuivront en master. Les exercices corrigés sont placés dans les pages du cours, au plus près des notions qu'ils mettent en œuvre, et les tables statistiques sont réunies en annexe.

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
\item \textbf{Lever les hypothèses de Gauss-Markov.} Autocorrélation des erreurs, fréquente en séries temporelles, et hétéroscédasticité, fréquente quand les individus sont hétérogènes : moindres carrés généralisés, modèle autorégressif d'ordre 1, moindres carrés pondérés (section \lien{3.5} et exercice d'examen de la page \lien{A.2.4}).
\item \textbf{Multicolinéarité et interprétation.} Moindres carrés sous contrainte et régression \emph{ridge} (section \lien{3.6}), effets de seuil, variables dichotomiques, variables d'interaction, doubles différences et modèle de probabilité linéaire (sections \lien{3.7} et \lien{3.8}), puis le modèle logit de l'exercice de la page \lien{A.2.5}.
\item \textbf{Tests statistiques.} Principe d'un test, tests de normalité, test de Student et test de Fisher (sections \lien{4.1} et \lien{4.2}), puis tests d'absence d'autocorrélation, d'homoscédasticité et de détection de la multicolinéarité (sections \lien{4.3} à \lien{4.5}).
\item \textbf{Sujets types.} Les exercices d'examen, placés dans les pages des chapitres 2 à 4 et regroupés sur la page \href{../exercices.html}{Exercices}, préparent à l'épreuve : interprétation d'une sortie de régression, exercices calculatoires mettant en œuvre des tests de Student et de Fisher. Chaque énoncé est tiré au hasard, avec son corrigé.
\end{enumerate}

\subsection*{Évaluation}

Les modalités d'évaluation dépendent de la formation dans laquelle le cours est suivi ; la page \href{../revisions.html}{Révisions} détaille le programme de chaque épreuve. Les exercices d'examen relèvent de trois types, tous représentés parmi les exercices d'examen du site : la lecture et le commentaire d'une sortie de régression produite par \texttt{R} ou par \texttt{Python} ; un exercice calculatoire sur un modèle linéaire, avec des valeurs numériques à déterminer et des tests à mener ; un exercice théorique, où il s'agit de démontrer des résultats du niveau des preuves du cours.

\subsection*{Comment utiliser ce site}

Chaque page correspond à une sous-section du cours. Les démonstrations sont repliées pour ne pas interrompre la lecture : un clic les déplie, et un bouton en haut de page les déplie toutes. Les termes soulignés en pointillés affichent leur définition au survol ou au toucher ; ils sont tous repris dans le \href{../glossaire.html}{glossaire}. En fin de page, on trouve les points à retenir, le vocabulaire de la page, des exercices corrigés qui reprennent toutes ses notions, des questions de compréhension corrigées, des exercices d'entraînement dont les valeurs changent à chaque tirage et, le cas échéant, un générateur d'exercices d'examen. Chaque énoncé généré a un numéro (la \emph{seed}), inscrit dans l'adresse de la page : la partager, c'est partager exactement le même énoncé. La recherche porte sur tout le cours.

\subsection*{Les langages R et Python}

L'économétrie se pratique sur ordinateur, et les sorties de régression du cours sont produites par le langage \texttt{R}, l'un des langages de référence de la science des données. Savoir lire une sortie de régression est indispensable ; savoir écrire le code qui la produit est un atout. Le cours d'économétrie appliquée apprend à coder en partant de zéro (chapitre \lien{A.5}) : prise en main du langage, régressions et séries temporelles, puis une étude complète, de la question de recherche jusqu'aux tests, sur les déterminants de la réussite des nations aux Jeux olympiques. Chaque programme y est donné en \texttt{R} et en \texttt{Python}, au choix du lecteur.
"""),
    dict(course='data-mining', fichier='a-propos-du-cours.html',
         titre='Présentation du cours de data mining',
         tex=r"""
Ce cours poursuit deux objectifs. Le premier est de comprendre ce que recouvre aujourd'hui l'intelligence artificielle, en croisant l'histoire, l'informatique, la psychologie et la philosophie. Le second est de savoir mettre en pratique les principales méthodes d'analyse des données et d'apprentissage, qui servent dans tout métier où l'on travaille avec des données.

\subsection*{Ce que vous saurez faire}

\begin{itemize}
\item Expliquer la différence entre intelligence artificielle faible et forte, et les principes de l'apprentissage supervisé et non supervisé.
\item Comprendre le fonctionnement des arbres de décision, des forêts aléatoires, des machines à vecteurs de support et des réseaux de neurones.
\item Compléter et interpréter un tableau d'analyse de la variance à un ou deux facteurs, avec les tests de Levene, de Shapiro-Wilk et de Tukey.
\item Réaliser une analyse en composantes principales à la main et en interpréter les sorties : éboulis des valeurs propres, cercle des corrélations, plans factoriels, contributions et qualités de représentation.
\item Réaliser et interpréter une analyse factorielle des correspondances, et lire une analyse des correspondances multiples.
\item Réaliser une classification ascendante hiérarchique à la main, construire le dendrogramme et choisir le nombre de classes.
\end{itemize}

\subsection*{Progression conseillée}

\begin{enumerate}
\item \textbf{Comprendre l'intelligence artificielle.} \emph{Machine learning}, traitement automatique du langage, intelligence faible et intelligence forte ; rôle du langage et de l'expérience sensori-motrice dans le développement cognitif, et pourquoi il est si difficile d'encoder une « vraie » intelligence dans une machine ; informatique affective (chapitre \lien{B.1}).
\item \textbf{L'apprentissage supervisé.} Arbres de décision, simples à lire mais peu robustes, puis forêts aléatoires, appliqués à la classification d'espèces de fleurs ; machines à vecteurs de support et notion de séparabilité linéaire ; réseaux de neurones (chapitre \lien{B.2}).
\item \textbf{L'analyse de la variance.} Repérer rapidement les liens entre une variable quantitative et des variables qualitatives ; l'ANOVA lue comme un cas particulier de régression linéaire multiple ; théorie complète à un facteur et grandes lignes à deux facteurs (chapitre \lien{B.3}), puis exercices d'application.
\item \textbf{L'analyse en composantes principales.} Réduire la dimension d'un jeu de données pour l'analyser simplement et visuellement ; application aux profils des participants d'un décathlon (chapitre \lien{B.4}), puis une ACP réalisée à la main.
\item \textbf{L'analyse des correspondances.} Tableaux de contingence, écart à l'indépendance, analyse factorielle des correspondances (chapitre \lien{B.5}) et son extension aux questionnaires, l'analyse des correspondances multiples (chapitre \lien{B.6}).
\item \textbf{La classification ascendante hiérarchique.} Distances entre classes (Ward, minimum, maximum), dendrogramme, choix du nombre de classes, et une classification réalisée à la main (chapitre \lien{B.7}).
\end{enumerate}

\subsection*{Évaluation}

Les exercices d'examen portent sur les méthodes d'analyse des données : analyse de la variance, analyse en composantes principales, analyse factorielle des correspondances et classification ascendante hiérarchique. La page \href{../revisions.html}{Révisions} précise celles qui sont au programme ; les exercices d'examen à seed, placés dans les pages des méthodes concernées, en donnent autant d'exemples corrigés qu'on le souhaite. Le code \texttt{R} ou \texttt{Python} qui accompagne chaque méthode est donné à titre d'illustration : il n'est pas exigé, mais il permet à ceux qui le souhaitent de mettre en œuvre eux-mêmes chaque technique.
"""),
    dict(course='econometrie-appliquee', fichier='a-propos-du-cours.html',
         titre='Présentation du cours d’économétrie appliquée',
         tex=r"""
Ce cours a une vocation pratique. Son premier chapitre apprend à programmer en partant de zéro, en \texttt{R} ou en \texttt{Python} au choix, jusqu'à une étude économétrique complète. Le second applique les outils de l'économétrie et de l'intelligence artificielle aux marchés financiers à travers le \emph{trading} algorithmique : chaque notion y est mise en œuvre en \texttt{R} ou en \texttt{Python} sur des données de cours réelles.

\subsection*{Ce que vous saurez faire}

\begin{itemize}
\item Importer, décrire et représenter un jeu de données, estimer une régression linéaire et un modèle de série temporelle, en \texttt{R} comme en \texttt{Python}.
\item Mener une étude économétrique complète, de la question de recherche aux tests de spécification, et en rédiger les conclusions.
\item Lire un graphique en bougies japonaises et comprendre la vente à découvert et l'effet de levier.
\item Calculer et interpréter les principaux indicateurs techniques : bandes de Bollinger, MACD et RSI.
\item Passer de données horaires à des données journalières, hebdomadaires ou mensuelles, et représenter les indicateurs sur le graphique d'un actif.
\item Construire une stratégie, en tenant compte des frais et du type d'ordre (au marché ou à cours limité), puis l'évaluer par un \emph{backtest}.
\item Juger un \emph{backtest} à l'aide des indicateurs de \emph{money management} : \emph{value at risk}, \emph{expected shortfall}, \emph{drawdown} et \emph{run-up}, selon le profil de risque de l'investisseur.
\end{itemize}

\subsection*{Progression conseillée}

\begin{enumerate}
\item \textbf{Programmer pour l'économétrie.} Prise en main du langage, régressions linéaires et séries temporelles, puis une étude complète sur les Jeux olympiques de Tokyo (chapitre \lien{A.5}) ; l'exercice placé à la fin de la section \lien{A.5.3} reprend toute la démarche sur un nouveau jeu de données.
\item \textbf{Les enjeux du trading algorithmique.} Bougies japonaises, vente à découvert, effet de levier, et un premier indicateur technique, les bandes de Bollinger (section \lien{B.9.1}).
\item \textbf{Les indicateurs techniques en pratique.} Agréger des cours horaires à l'échelle de la journée, de la semaine ou du mois ; calculer et représenter les bandes de Bollinger, le MACD (indicateur de tendance) et le RSI (indicateur de force du marché).
\item \textbf{Construire un algorithme de trading.} Choix des paramètres, frais de transaction, ordres au marché et ordres à cours limité ; code d'un \emph{backtest} sur un exemple simple, la stratégie des trois soldats (section \lien{B.9.2}).
\item \textbf{Évaluer une stratégie.} Critères d'un bon \emph{backtest} et indicateurs de \emph{money management} (section \lien{B.9.3}).
\end{enumerate}

\subsection*{Avertissement}

Les stratégies étudiées ont une visée pédagogique. Les performances passées ne préjugent pas des performances futures, et rien dans ce cours ne constitue un conseil en investissement.
"""),
]
