"""Retouches du texte du cours propres au site : chaque code R y a son équivalent Python.

Le PDF du cours ne contient que du R ; sur le site, chaque encadré de code bascule de R à Python.
Ces remplacements (littéraux) adaptent le texte en conséquence : titres sans « sous R », mentions
de R complétées par Python. Chaque entrée : (fichier, ancien, nouveau). Le texte ancien doit se
trouver dans le fichier (après corrections) ; convert.py signale toute retouche sans effet.
"""

A = 'chap97_exercices.tex'
B = 'chap98_intro_ia.tex'
Q = 'chap04_tests_statistiques.tex'

R = [
    # ------------------------------------------------------------------ Apprendre à coder (A.5)
    (A, r"\section[Apprendre à coder en langage \texttt{R} (option \emph{international track})]{Apprendre à coder en langage \texttt{R}}",
        r"\section[Apprendre à coder en R et en Python]{Apprendre à coder en R et en Python}"),
    (A, r"Dans ce cours, nous choisissons de mettre en œuvre les techniques d'économétrie grâce au langage \texttt{R}, plus accessible que le langage \texttt{Python} pour les non-initiés. Le logiciel",
        r"Dans ce cours, nous mettons en œuvre les techniques d'économétrie avec deux langages, au choix du lecteur : \texttt{R}, souvent jugé plus accessible pour les non-initiés, et \texttt{Python}, le langage le plus répandu en science des données. Chaque encadré de code propose une bascule de l'un à l'autre. Le logiciel"),
    (A, r"\texttt{R} constitue un environnement qui permet de faire des analyses statistiques et de construire des graphiques. ",
        r"\texttt{R} constitue un environnement qui permet de faire des analyses statistiques et de construire des graphiques. \texttt{Python} s'installe lui aussi gratuitement, par exemple avec la distribution Anaconda (\url{https://www.anaconda.com/}), qui fournit d'emblée les bibliothèques utilisées dans ce cours : \texttt{numpy}, \texttt{pandas}, \texttt{matplotlib}, \texttt{scipy}, \texttt{statsmodels} et \texttt{scikit-learn}. "),
    (A, r"Contrairement aux logiciels de statistiques classiques (les plus connus étant Jamovi, Stata, SAS, SPSS et Statistica), le langage \texttt{R} donne",
        r"Contrairement aux logiciels de statistiques classiques (les plus connus étant Jamovi, Stata, SAS, SPSS et Statistica), les langages \texttt{R} et \texttt{Python} donnent"),
    (A, r"Sans ses bibliothèques additionnelles, \texttt{R} n'est donc ni plus ni moins qu'une grosse calculatrice.",
        r"Sans ses bibliothèques additionnelles, \texttt{R} n'est donc ni plus ni moins qu'une grosse calculatrice (il en va de même de \texttt{Python}, dont les bibliothèques s'installent par la commande \texttt{pip install nom\_de\_la\_bibliotheque} et s'appellent par \texttt{import})."),
    (A, r"\subsection{Prise en main du langage \texttt{R}}", r"\subsection{Prise en main de R et de Python}"),
    (A, r"\texttt{R} est un langage informatique qui gère plusieurs types de données.",
        r"\texttt{R} et \texttt{Python} sont des langages informatiques qui gèrent plusieurs types de données."),
    (A, r"ou bien fausses (valeur \texttt{FALSE}),", r"ou bien fausses (valeur \texttt{FALSE} ; \texttt{True} et \texttt{False} en \texttt{Python}),"),
    (A, r"De façon générale, le type d'une donnée \texttt{X} sur \texttt{R} s'obtient par la commande \texttt{class(X)}.",
        r"De façon générale, le type d'une donnée \texttt{X} s'obtient par la commande \texttt{class(X)} en \texttt{R}, \texttt{type(X)} en \texttt{Python}."),
    (A, r"\texttt{R} comprend la variable nommée \texttt{bonjour} et non une chaîne de caractères. Ainsi, si la variable \texttt{bonjour} n'a pas été définie au préalable, \texttt{R} renverra une erreur.",
        r"le programme comprend la variable nommée \texttt{bonjour} et non une chaîne de caractères. Ainsi, si la variable \texttt{bonjour} n'a pas été définie au préalable, le programme renverra une erreur."),
    (A, r"on n'utilise pas comme nom des commandes \texttt{R} (\texttt{if}, \texttt{while}, etc.).",
        r"on n'utilise pas comme nom des mots réservés du langage (\texttt{if}, \texttt{while}, etc.)."),
    (A, r"on utilise alors la commande \texttt{cat(X,Y)}.", r"on utilise alors la commande \texttt{cat(X,Y)} en \texttt{R}, \texttt{print(X, Y)} en \texttt{Python}."),
    (A, r"Tapez sur la console les commandes qui suivent. Que remarquez-vous quant à la nature des variables en présence pour \texttt{R}?",
        r"Tapez sur la console les commandes qui suivent. Que remarquez-vous quant à la nature des variables en présence ?"),
    (A, r"Pour la gestion de l'arithmétique et des opérations de base, \texttt{R} fonctionne comme une calculatrice;",
        r"Pour la gestion de l'arithmétique et des opérations de base, \texttt{R} comme \texttt{Python} fonctionnent comme une calculatrice;"),
    (A, r"alors \texttt{R} renverra le réel \texttt{5.0}.", r"alors le programme renverra le réel \texttt{5.0}."),
    (A, r"Exécutez sur la console les commandes suivantes pour comprendre comment \texttt{R} traite les opérations arithmétiques",
        r"Exécutez sur la console les commandes suivantes pour comprendre comment le langage traite les opérations arithmétiques"),
    (A, r"On peut parfois réaliser des opérations sur \texttt{R} entre deux variables", r"On peut parfois réaliser des opérations entre deux variables"),
    (A, r"pour comprendre comment \texttt{R} traite les opérations logiques", r"pour comprendre comment le langage traite les opérations logiques"),
    (A, r"pour comprendre comment \texttt{R} comprend les chaînes de caractères", r"pour comprendre comment le langage comprend les chaînes de caractères"),
    (A, r"on dit que le langage \texttt{R} est sensible à la casse (à l'instar du langage \texttt{Python} mais à la différence du langage \texttt{HTML} par exemple).",
        r"on dit que les langages \texttt{R} et \texttt{Python} sont sensibles à la casse (à la différence du langage \texttt{HTML} par exemple)."),
    (A, r"Examinons maintenant comment traiter les bases de données sous \texttt{R}.", r"Examinons maintenant comment traiter les bases de données en \texttt{R} et en \texttt{Python} (avec la bibliothèque \texttt{pandas})."),
    (A, r"peinent à être appelés convenablement par \texttt{R})", r"peinent à être appelés convenablement par le programme)"),
    (A, r"les données sont \og mal lues\fg{} par \texttt{R}", r"les données sont \og mal lues\fg{} par le programme"),
    (A, r'''Par exemple, \texttt{as.numeric("3.0")} force \texttt{R} à convertir la chaîne de caractères \texttt{3.0} en le réel 3, tandis que \texttt{as.character(42)} force \texttt{R} à convertir le nombre 42 en la chaîne de caractères \texttt{42}.''',
        r'''Par exemple, \texttt{as.numeric("3.0")} (\texttt{float("3.0")} en \texttt{Python}) convertit la chaîne de caractères \texttt{3.0} en le réel 3, tandis que \texttt{as.character(42)} (\texttt{str(42)} en \texttt{Python}) convertit le nombre 42 en la chaîne de caractères \texttt{42}.'''),
    (A, r"il suffit alors d'employer la syntaxe \og\texttt{db\$X <- [opérations permettant de définir la colonne X]}\fg.",
        r'''il suffit alors d'employer la syntaxe \og\texttt{db\$X <- [opérations permettant de définir la colonne X]}\fg{} en \texttt{R}, \og\texttt{db["X"] = [opérations]}\fg{} en \texttt{Python}.'''),
    (A, r"Le langage \texttt{R} propose également un ersatz de commandes \texttt{SQL}, au travers du \emph{package} \texttt{dplyr}.",
        r"Le langage \texttt{R} propose également un ersatz de commandes \texttt{SQL}, au travers du \emph{package} \texttt{dplyr} ; en \texttt{Python}, la bibliothèque \texttt{pandas} offre les mêmes opérations (\texttt{groupby}, \texttt{agg})."),
    (A, r"Mais cela ne nous indique pas ce qui doit être affiché par \texttt{R}:", r"Mais cela ne nous indique pas ce qui doit être affiché :"),
    (A, r"\subsubsection{Utilisation de \texttt{R} pour les statistiques élémentaires}", r"\subsubsection{Statistiques élémentaires avec R et Python}"),
    (A, r"Le langage \texttt{R} a avant tout été développé pour les statistiques. Il est donc tout à fait naturel que de nombreux éléments de statistiques descriptives puissent être produits grâce à \texttt{R}.",
        r"Le langage \texttt{R} a avant tout été développé pour les statistiques, et \texttt{Python} dispose avec \texttt{pandas}, \texttt{scipy} et \texttt{statsmodels} d'outils équivalents. Il est donc tout à fait naturel que de nombreux éléments de statistiques descriptives puissent être produits avec l'un ou l'autre langage."),
    (A, r"Quand on étudie une série statistique \texttt{X} sous \texttt{R} (", r"Quand on étudie une série statistique \texttt{X} en \texttt{R} ("),
    (A, r"(essayez donc avec la base des données boursières horaires de l'Ethereum). ",
        r"(essayez donc avec la base des données boursières horaires de l'Ethereum). En \texttt{Python}, une colonne \texttt{X} d'une table \texttt{pandas} offre les mêmes résultats avec \texttt{X.mean()}, \texttt{X.median()}, \texttt{X.std()}, \texttt{X.quantile([0, 0.25, 0.5, 0.75, 1])} et \texttt{X.describe()}. "),
    (A, r"\subsection{Régressions linéaires et séries temporelles sous \texttt{R}}", r"\subsection{Régressions linéaires et séries temporelles}"),
    (A, r"La première étape va être de créer la base de données sur \texttt{R}.", r"La première étape va être de créer la base de données."),
    (A, r"\texttt{X\_1}, \ldots, \texttt{X\_k} sous \texttt{R}).",
        r"\texttt{X\_1}, \ldots, \texttt{X\_k} en \texttt{R} ; en \texttt{Python}, la fonction \texttt{ols} de \texttt{statsmodels} reprend la même écriture par formule)."),
    (A, r"La première étape est de créer la base de données sur \texttt{R}.", r"La première étape est de créer la base de données."),
    (A, r"ce que l'on peut encoder sous \texttt{R}:", r"ce que l'on peut encoder ainsi:"),
    (A, r"du fait des arrondis réalisés par \texttt{R},", r"du fait des arrondis réalisés par l'ordinateur,"),
    (A, r"a été mal lue par \texttt{R}, qui l'interprète comme un nombre.", r"a été mal lue par le programme, qui l'interprète comme un nombre."),
    (A, r"montrons comment \texttt{R}, grâce au \emph{package} \texttt{stargazer}, permet d'obtenir directement une table de régression correctement mise en forme,",
        r"montrons comment \texttt{R}, grâce au \emph{package} \texttt{stargazer}, permet d'obtenir directement une table de régression correctement mise en forme (en \texttt{Python}, la fonction \texttt{summary\_col} de \texttt{statsmodels} joue ce rôle),"),
    (A, r"Il s'implémente en langage \texttt{R} à l'aide du \emph{package} \texttt{lmtest}.",
        r"Il s'implémente en \texttt{R} à l'aide du \emph{package} \texttt{lmtest}, en \texttt{Python} avec la fonction \texttt{het\_white} de \texttt{statsmodels}."),
    (A, r"\texttt{R} propose justement de mettre en {\oe}uvre le test de Breusch-Godfrey au travers du \emph{package} \texttt{lmtest}:",
        r"\texttt{R} propose justement de mettre en {\oe}uvre le test de Breusch-Godfrey au travers du \emph{package} \texttt{lmtest} (en \texttt{Python}, fonction \texttt{acorr\_breusch\_godfrey} de \texttt{statsmodels}):"),
    (A, r"Heureusement, \texttt{R} offre une fonction", r"Heureusement, \texttt{R} (comme \texttt{Python}, avec la bibliothèque \texttt{pmdarima}) offre une fonction"),

    # ------------------------------------------------------------------ Tests (chapitre 4)
    (Q, r"Ainsi, en langage \texttt{R}, si les résidus sont conservés sur une colonne \texttt{res} d'une table (\emph{data frame}) \texttt{df}, alors on réalise le test de Shapiro-Wilk par la commande \texttt{shapiro.test(df\$res)}, tandis que le test de Kolmogorov-Smirnov se réalise par la commande \texttt{ks.test(df\$res)}.",
        r"Ainsi, en \texttt{R}, si les résidus sont conservés sur une colonne \texttt{res} d'une table (\emph{data frame}) \texttt{df}, alors on réalise le test de Shapiro-Wilk par la commande \texttt{shapiro.test(df\$res)}, tandis que le test de Kolmogorov-Smirnov se réalise par la commande \texttt{ks.test(df\$res)} ; en \texttt{Python}, les fonctions \texttt{shapiro} et \texttt{kstest} de \texttt{scipy.stats} jouent le même rôle."),

    # ------------------------------------------------------------------ Data mining et trading (annexe B)
    (B, r"Le logiciel \texttt{R} dispose d'une base de données préembarquée, nommée \og \texttt{iris}\fg,",
        r"Les logiciels \texttt{R} et \texttt{Python} (bibliothèque \texttt{scikit-learn}) disposent d'une base de données préembarquée, nommée \og \texttt{iris}\fg,"),
    (B, r"une bonne pratique à respecter: on nettoie la mémoire de \texttt{R} et on fixe son répertoire de travail,",
        r"une bonne pratique à respecter: on nettoie la mémoire (en \texttt{Python}, on repart d'une session neuve) et on fixe son répertoire de travail,"),
    (B, r"Toujours le même réflexe avant de commencer à coder: on nettoie la mémoire de \texttt{R} et on fixe",
        r"Toujours le même réflexe avant de commencer à coder: on nettoie la mémoire et on fixe"),
    (B, r"Le \emph{package} \texttt{partykit} de $\texttt{R}$ contient une base de données préembarquée de 14~lignes nommée \og \texttt{WeatherPlay}\fg,",
        r"Le \emph{package} \texttt{partykit} de \texttt{R} contient une base de données préembarquée de 14~lignes nommée \og \texttt{WeatherPlay}\fg{} (en \texttt{Python}, on la saisit directement),"),
    (B, r"pour savoir comment implémenter un SVM sur \texttt{R})", r"pour savoir comment implémenter un SVM en \texttt{R} ou en \texttt{Python})"),
    (B, r"On commence par définir sur \texttt{R} notre base de données (fictive)", r"On commence par définir notre base de données (fictive)"),
    (B, r"Lorsque \texttt{R} exécute le code ci-dessus,", r"Lorsqu'on exécute le code ci-dessus,"),
    (B, r"\texttt{R} nous permet alors d'obtenir le tableau ANOVA ci-dessous.", r"On obtient alors le tableau ANOVA ci-dessous."),
    (B, r"Nous nous contenterons de savoir comment les implémenter sur \texttt{R},", r"Nous nous contenterons de savoir comment les implémenter en \texttt{R} et en \texttt{Python},"),
    (B, r"On repère alors dans la sortie \texttt{R} quelles sont", r"On repère alors dans la sortie du logiciel quelles sont"),
    (B, r"\texttt{R} réalise  le test de normalité des erreurs", r"Le logiciel réalise le test de normalité des erreurs"),
    (B, r"\texttt{R} renvoie alors la sortie suivante.", r"On obtient alors la sortie suivante."),
    (B, r"qui permet de réaliser des graphiques plus complexes et plus esthétiques sur \texttt{R}",
        r"qui permet de réaliser des graphiques plus complexes et plus esthétiques en \texttt{R} (en \texttt{Python}, la bibliothèque \texttt{seaborn} joue ce rôle)"),
    (B, r"Pour réaliser une ACP, \texttt{R} dispose de deux \emph{packages}: \texttt{FactoMineR} (attention à la casse) et \texttt{factoextra}.",
        r"Pour réaliser une ACP, \texttt{R} dispose de deux \emph{packages}: \texttt{FactoMineR} (attention à la casse) et \texttt{factoextra} ; en \texttt{Python}, quelques lignes de \texttt{numpy} suffisent à diagonaliser la matrice des corrélations."),
    (B, r"En réalité, \texttt{R} met en œuvre la méthode de la CAH,", r"En réalité, le \emph{package} \texttt{FactoMineR} met en œuvre la méthode de la CAH,"),
    (B, r"\texttt{R}, au travers du \emph{package} \texttt{FactoMineR}, trouve cependant automatiquement", r"Le \emph{package} \texttt{FactoMineR} trouve cependant automatiquement"),
    (B, r"comment les encoder sur \texttt{R}.", r"comment les encoder en \texttt{R} ou en \texttt{Python}."),
    (B, r"nettoyer la mémoire de $\texttt{R}$ avant de se mettre au travail", r"nettoyer la mémoire avant de se mettre au travail"),
    (B, r"pour forcer \texttt{R} à la lire comme telle", r"pour forcer le programme à la lire comme telle"),
    (B, r"charge à vous d'en convertir le code en langage \texttt{R}.", r"charge à vous d'en convertir le code en \texttt{R} ou en \texttt{Python}."),
    (B, r"un futur \og \texttt{R}-codeur\fg", r"un futur \og codeur\fg"),
    (B, r"s'exprime par le symbole \og\&\fg{} sous \texttt{R}.", r"s'exprime par le symbole \og\&\fg{} en \texttt{R} comme en \texttt{Python} (avec \texttt{pandas})."),
    (B, r"s'exprime par le symbole \og |\fg{} sous \texttt{R}.", r"s'exprime par le symbole \og |\fg{} en \texttt{R} comme en \texttt{Python} (avec \texttt{pandas})."),

    # ------------------------------------------------------------------ intertitres (phrases en gras -> \subsubsection)
    (B, "\\textbf{Tout d’abord, si le langage se développe initialement chez l’enfant au travers de l'expérience sensorimotrice (Wellsby \\&{} Pexman, 2014), ce développement, pour être abouti, doit être complété par le jeu symbolique (Creaghe \\emph{et al.}, 2020).}",
        "\\subsubsection{De l'expérience sensorimotrice au jeu symbolique}\n\nTout d’abord, si le langage se développe initialement chez l’enfant au travers de l'expérience sensorimotrice (Wellsby \\&{} Pexman, 2014), ce développement, pour être abouti, doit être complété par le jeu symbolique (Creaghe \\emph{et al.}, 2020)."),
    (B, '\\textbf{Les déterminants du langage demeurent toutefois complexes (Wellsby \\&{} Pexman, 2014; Creaghe \\emph{et al.}, 2020), ce qui explique pourquoi les maximes de la conversation sont si dures à suivre pour la machine (Saygin \\&{} Cicekli, 2002).}',
        '\\subsubsection{Des maximes de la conversation difficiles à suivre pour une machine}\n\nLes déterminants du langage demeurent toutefois complexes (Wellsby \\&{} Pexman, 2014; Creaghe \\emph{et al.}, 2020), ce qui explique pourquoi les maximes de la conversation sont si dures à suivre pour la machine (Saygin \\&{} Cicekli, 2002).'),
    (B, "\\textbf{De la difficulté d'informatiser les émotions}",
        "\\subsubsection{De la difficulté d'informatiser les émotions}"),
    (B, '\\textbf{De la difficulté de mimer la conscience phénoménale sur les machines}',
        '\\subsubsection{De la difficulté de mimer la conscience phénoménale sur les machines}'),
    (B, "\\textbf{Comment doter une machine d'émotions?}",
        "\\subsubsection{Comment doter une machine d'émotions?}"),
    (B, "\\textbf{Vers l'empathie artificielle?}",
        "\\subsubsection{Vers l'empathie artificielle?}"),
    (B, "\\textbf{Les indicateurs d'aide au \\emph{money management}: l'exemple des bandes de Bollinger}",
        "\\subsubsection{Les indicateurs d'aide au \\emph{money management}: l'exemple des bandes de Bollinger}"),
    (B, "\\textbf{Les indicateurs de tendance: l'exemple du MACD}",
        "\\subsubsection{Les indicateurs de tendance: l'exemple du MACD}"),
    (B, "\\textbf{Les indicateurs d'intensité du marché: l'exemple du RSI}",
        "\\subsubsection{Les indicateurs d'intensité du marché: l'exemple du RSI}"),
    (B, '\\textbf{Le choix des \\emph{features}}',
        '\\subsubsection{Le choix des \\emph{features}}'),
    (B, '\\textbf{La prise en compte des différents frais}',
        '\\subsubsection{La prise en compte des différents frais}'),
    (B, '\\textbf{Encoder et \\emph{backtester} la stratégie}',
        '\\subsubsection{Encoder et \\emph{backtester} la stratégie}'),
    (B, '\\textbf{\\emph{Value at risk} (VaR) et \\emph{expected shortfall} (ES)}',
        '\\subsubsection{\\emph{Value at risk} (VaR) et \\emph{expected shortfall} (ES)}'),
    (B, '\\textbf{\\emph{Drawdown} et \\emph{run-up}}',
        '\\subsubsection{\\emph{Drawdown} et \\emph{run-up}}'),
    (B, "\\textbf{Les critères d'évaluation d'un bon \\emph{backtest}}",
        "\\subsubsection{Les critères d'évaluation d'un bon \\emph{backtest}}"),
    (B, "\\textbf{Exemple d'analyse d'un \\emph{backtest}}",
        "\\subsubsection{Exemple d'analyse d'un \\emph{backtest}}"),
    (B, r'\textbf{Références bibliographiques}', r'\subsubsection{Références bibliographiques}'),
    # ------------------------------------------------------------------ déterminants (1.2) : formules centrées
    ('chap01_prise_de_vue.tex', "On retient en particulier le calcul du déterminant pour les matrices carrées d'ordre 2 et d'ordre 3. On a:\n\\begin{itemize}[leftmargin=*]\n\\item $\\text{det}\\left(\\begin{pmatrix}\\color{red}{a}&\\color{blue}{b}\\\\\\color{blue}{c}&\\color{red}{d}\\end{pmatrix}\\right)={\\color{red}{ad}}-{\\color{blue}{bc}}$: si $ad-bc\\ne 0$, alors on a $\\begin{pmatrix}a&b\\\\c&d\n\\end{pmatrix}^{-1}=\\dfrac{1}{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\n\\end{pmatrix}$\n\\item $\\text{det}\\left(\\begin{pmatrix}\\color{red}{a}&\\color{blue}{b}&\\color{green!50!black!50}{c}\\\\\\color{green!50!black!50}{d}&\\color{red}{e}&\\color{blue}{f}\\\\\\color{blue}{g}&\\color{green!50!black!50}{h}&\\color{red}{i}\\end{pmatrix}\\right)={{\\color{red}{aei}}+{\\color{blue}{bfg}}+{\\color{green!50!black!50}{cdh}}-{\\color{red}{a}\\color{blue}{f}\\color{green!50!black!50}{h}}-{\\color{red}{b}\\color{blue}{d}\\color{green!50!black!50}{i}}-{\\color{red}{c}\\color{blue}{e}\\color{green!50!black!50}{g}}}$.\n\\end{itemize}",
        "On retient en particulier le calcul du déterminant pour les matrices carrées d'ordre 2 et d'ordre 3. On a:\n$$\\text{det}\\begin{pmatrix}\\color{#b3261e}{a}&\\color{#2448c7}{b}\\\\\\color{#2448c7}{c}&\\color{#b3261e}{d}\\end{pmatrix}={\\color{#b3261e}{ad}}-{\\color{#2448c7}{bc}}\\qquad\\qquad\\text{det}\\begin{pmatrix}\\color{#b3261e}{a}&\\color{#2448c7}{b}&\\color{#1f7a4d}{c}\\\\\\color{#1f7a4d}{d}&\\color{#b3261e}{e}&\\color{#2448c7}{f}\\\\\\color{#2448c7}{g}&\\color{#1f7a4d}{h}&\\color{#b3261e}{i}\\end{pmatrix}={\\color{#b3261e}{aei}}+{\\color{#2448c7}{bfg}}+{\\color{#1f7a4d}{cdh}}-{\\color{#b3261e}{a}\\color{#2448c7}{f}\\color{#1f7a4d}{h}}-{\\color{#b3261e}{b}\\color{#2448c7}{d}\\color{#1f7a4d}{i}}-{\\color{#b3261e}{c}\\color{#2448c7}{e}\\color{#1f7a4d}{g}}$$\nDe plus, pour une matrice carrée d'ordre 2 définie comme ci-dessus, si $ad-bc\\neq 0$, alors cette matrice est inversible et on a:\n$$\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}^{-1}=\\dfrac{1}{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}$$"),
    # ------------------------------------------------------------------ chapitre 2 : intertitres (a), (b)… -> \subsubsection
] + [('chap02_modele_lineaire_simple.tex', '\\textsc{(%s) %s.} ' % (l, t), '\\subsubsection{%s}\n\n' % t) for l, t in [
    ('a', "Effet d'une dilatation de la variable dépendante"), ('b', "Effet d'une dilatation du régresseur"),
    ('c', "Effet d'une translation de la variable dépendante"), ('d', "Effet d'une translation du régresseur"),
    ('a', "Le modèle log-niveau"), ('b', "Le modèle niveau-log"), ('c', "Le modèle log-log")]] + [
    ('chap02_modele_lineaire_simple.tex', "\\label{secsec}\n\nComment interpréter la pente de la droite de régression",
        "\\label{secsec}\n\n\\subsubsection{Le modèle niveau-niveau}\n\nComment interpréter la pente de la droite de régression"),
    ('chap03_modele_lineaire_multiple.tex', "\\section{Conclusion sur le modèle linéaire multiple}",
        "\\section{Les modèles logit et probit}\n\nLorsque la variable expliquée est dichotomique, le modèle de probabilité linéaire présente les défauts mis en évidence dans la sous-section \\lien{3.8.4}. Les modèles logit et probit y remédient en faisant passer l'indice linéaire $\\textbf{x}_i^T\\textbf{b}$ par une fonction de répartition. Cette section présente ces deux modèles, l'interprétation de leurs coefficients par les rapports de cotes et les effets marginaux, puis leur estimation par maximum de vraisemblance et la mesure de la qualité de l'ajustement.\n\n\\section{Conclusion sur le modèle linéaire multiple}"),
    ('chap03_modele_lineaire_multiple.tex', "Reprenons le premier exercice relatif au modèle de régression simple (sous-section~\\ref{ex1simple}), à savoir celui où l'on estimait",
        "Reprenons l'exercice d'examen sur le modèle de régression linéaire simple (\\ref{ex1simple}), dans sa version consacrée aux ventes d'engrais (seed 1), où l'on estimait"),
]

# Chapitre 1 : notions complémentaires (limites, convolution, conditionnement, théorème central limite)
from retouches_ch1 import R_CH1  # noqa: E402
R += R_CH1

# 3.7.2 Interprétation des effets marginaux : trois sous-sous-parties
C3 = 'chap03_modele_lineaire_multiple.tex'
R += [
    (C3, "\\subsection{Interprétation des effets marginaux}\n\n",
         "\\subsection{Interprétation des effets marginaux}\n\n\\subsubsection{Interprétation usuelle des effets marginaux}\n\n"),
    (C3, "\nL'autre point qui interroge résulte du malaise", "\n\\subsubsection{Lien avec la dérivation}\n\nL'autre point qui interroge résulte du malaise"),
    (C3, "\nLes plus attentifs auront remarqué une subtilité:", "\n\\subsubsection{Effet d'une variable quadratique}\n\nLes plus attentifs auront remarqué une subtilité:"),
]

# Data mining 1.2 : note biographique retirée du site
R.append(('chap98_intro_ia.tex', "\\emph{Après une licence de psychologie au Mexique, Angela Sosa Huizar a étudié la psychologie de la cognition à l'Université Paris VIII. Aujourd'hui psychologue attitrée, elle s'est spécialisée dans l'étude de l'effet du cadre d'une part, et dans l'analyse des enjeux du \\emph{machine learning} d'autre part. Cette partie est inspirée de ses recherches sur l'informatique affective, réutilisées dans le présent cours avec son aimable autorisation.}\n\n", ''))


# Devoir final : titre sans « Vers le devoir final »
R.append(('chap97_exercices.tex', '\\subsection{Vers le devoir final: étude des Jeux olympiques de Tokyo de 2020}',
          '\\subsection{Étude des Jeux olympiques de Tokyo de 2020}'))
