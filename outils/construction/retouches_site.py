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

# Intelligence artificielle, page 1.3 : l'avant-propos du cours d'IA (ia_source.py), à la fin de l'ancien chapitre 1 de data mining
import ia_source as _IA
_B2 = '\\section{Les principaux modèles de \\emph{machine learning} supervisé}'
R.append(('chap98_intro_ia.tex', _B2, _IA.avant_propos() + _B2))

# 4.5.1 : la note de bas de page « Exercice facultatif » (rang de X, de XᵀX et matrice des corrélations) est retirée :
# l'exercice figure, corrigé, en bas de la page 3.1.3
R.append(('chap04_tests_statistiques.tex', "\\footnote{\\textbf{Exercice facultatif}\\vspace{1pt} (jusqu'à trois points bonus sur la note de TD; à rédiger individuellement). Soit $k$ un entier naturel non nul et $n$ un entier naturel au moins égal à $k+1$. \\vspace{1pt}Soit $\\textbf{X}$ une matrice à $n$ lignes et $k$ colonnes. On note $\\textbf{X}_1,\\ldots,\\textbf{X}_k$ les vecteurs formant les colonnes de $\\textbf{X}$. \\vspace{-4pt}Pour tout entier $j$ compris entre 1 et $k$, on note $m_j$ la moyenne empirique du vecteur $\\textbf{X}_j$ et $s_j$ la racine carrée de la variance empirique du vecteur $\\textbf{X}_j$, puis on pose\\vspace{-2pt} $\\textbf{X}^*_j:=\\frac{\\textbf{X}_j-m_j}{s_j}$ (vecteur centré et réduit). Soit $\\textbf{X}^*$ la matrice à $n$ lignes et $K$ colonnes formée par les colonnes $\\textbf{X}^*_1,\\ldots,\\textbf{X}^*_k$.\\vspace{1pt} Soit $\\textbf{1}$ le vecteur colonne à $n$ lignes ne contenant que des 1. On suppose que la famille $(\\textbf{1},\\textbf{X}_1,\\ldots,\\textbf{X}_k)$ est indépendante. \n\\begin{enumerate}[leftmargin=*]\n\\item Montrer que $\\textbf{X}^*$ est\\vspace{-1pt} de rang $k$ si, et seulement si, $\\textbf{X}$ est de rang $k$. \n\\item Montrer, sans utiliser les formules sur la transposition matricielle, \\vspace{-1pt} que la matrice $\\textbf{X}^T\\textbf{X}$ est symétrique. \n\\item Montrer que, si $\\textbf{X}$ est de rang $K$, alors $\\textbf{X}^T\\textbf{X}$ est inversible. \\vspace{-2pt}\n\\item Montrer qu'on a \\vspace{-4pt}$\\text{rg}(\\textbf{X}^T\\textbf{X})\\leq\\min\\left(\\text{rg}(\\textbf{X}^T),\\text{rg}(\\textbf{X})\\right)$. \n\\item Montrer que, si $\\textbf{X}^T\\textbf{X}$ est inversible, alors \\vspace{-2pt} $\\textbf{X}$ est de rang $K$. \n\\item Montrer\\vspace{-1pt} que la matrice $\\textbf{R}$ des corrélations entre les vecteurs $\\textbf{X}_1,\\ldots,\\textbf{X}_k$ est proportionnelle à $\\left(\\textbf{X}^*\\right)^T\\textbf{X}^*$. \n\\item En déduire que $\\textbf{X}$ est de rang $k$ si, et seulement si, $\\textbf{R}$ est inversible. \n\\end{enumerate}}", ''))

# Data mining, chapitre 1 : l'accroche renvoyait aux deux parties sur l'IA, devenues le cours d'intelligence
# artificielle ; l'apprentissage non supervisé (ACP, analyses des correspondances, CAH) est traité dans ce cours
R.append(('chap98_intro_ia.tex',
          "Les deux parties précédentes traitaient des enjeux et nouvelles frontières de l'intelligence artificielle. À notre échelle, comprendre les programmes qui permettent de répondre à ces nouveaux besoins dépassent le cadre de ce cours. C'est pourquoi nous nous focaliserons à présent sur l'intelligence artificielle appliqué au traitement de données numériques ou catégoriques. Nous traiterons ainsi des principaux modèles d'apprentissage statistique (\\emph{machine learning}, ML).",
          "Le cours d'intelligence artificielle en a présenté les notions fondamentales, puis les modèles génératifs, leurs usages et leur encadrement. Ce cours s'intéresse à un autre versant de l'intelligence artificielle: le traitement de données numériques ou catégorielles, où il s'agit de prédire, de classer ou de résumer des observations plutôt que de produire du texte. Ce premier chapitre présente les principaux modèles d'apprentissage statistique (\\emph{machine learning}, ML) supervisé."))
R.append(('chap98_intro_ia.tex',
          "Les algorithmes d'apprentissage non supervisé sont complexes et leur étude dépassent le cadre de ce cours. Aussi, nous nous concentrerons sur les algorithmes d'apprentissage supervisé:",
          "Les méthodes non supervisées d'analyse des données -- analyse en composantes principales, analyses des correspondances, classification ascendante hiérarchique -- font l'objet des chapitres~\\lien{B.4} à~\\lien{B.7}; les algorithmes plus complexes, comme ceux des systèmes de recommandation, dépassent le cadre de ce cours. Ce chapitre se concentre sur les algorithmes d'apprentissage supervisé:"))

# Données des exercices : hébergées sur le site (assets/donnees) plutôt que sur un espace de stockage personnel
R.append(('chap97_exercices.tex', "En cliquant sur le lien \\url{LIEN-PERSONNEL}, on trouvera",
          "En cliquant sur le lien \\href{../assets/donnees/ozone.txt}{ozone.txt}, on trouvera"))
R.append(('chap97_exercices.tex', '\\begin{description}\n\\item Bernard, A.B., \\&{} Busse, M.R. (2004). Who wins the Olympics: Economic resources and medal totals. \\emph{Review of Economics and Statistics}, {86}, 413-417.\n\\newpage \n\\item Krishna, A., \\&{} Haglund, E. (2008). Why do some countries win more olympic medals? Lessons for social mobility and poverty reduction. \\emph{Economic and Political Weekly}, {43} (28), 143-151. \n\\item Wahl, A. (2004). Sport et politique, toute une histoire! \\emph{Outre-Terre}, {8}, 13-20.\n\\item {Lien vers la BDD:} \\url{LIEN-PERSONNEL}\n\\end{description}',
          ''))  # Étude des JO : la liste des références est retirée de la page (elles figurent dans la présentation du cours)
R.append(('chap98_intro_ia.tex', "En cliquant sur le lien \\url{LIEN-PERSONNEL}, vous trouverez les cours boursières horaires de plus de 150~cryptomonnaies disponibles sur Binance",
          "Les données utilisées sont les cours horaires de plus de 150~cryptomonnaies cotées sur Binance"))
R.append(('chap98_intro_ia.tex', "Chaque colonne est séparée par une virgule, tandis que le séparateur décimal est le point (à l'américaine).",
          "Chaque colonne est séparée par une virgule, tandis que le séparateur décimal est le point (à l'américaine). Le fichier du Bitcoin, \\href{../assets/donnees/BTCUSDT_1h.csv}{BTCUSDT\\_1h.csv}, est téléchargeable depuis ce site."))

# Étude des JO : appels liés à leur source (même présentation que le cours d'intelligence artificielle)
R.append(('chap97_exercices.tex', 'Bernard \\&{} Busse (2004)', '\\citet{Bernard2004}'))
R.append(('chap97_exercices.tex', 'Krishna \\&{} Haglund (2008)', '\\citet{Krishna2008}'))
R.append(('chap97_exercices.tex', 'Wahl (2004)', '\\citet{Wahl2004}'))

# Bibliographie : même présentation qu'en intelligence artificielle ; faits corrigés
R.append(('chap97_exercices.tex', '\\bigskip\n\\textbf{Références bibliographiques}\n', ''))
R.append(('chap98_intro_ia.tex', 'test HSD (honest standard deviation) de Tukey', 'test HSD (\\emph{honestly significant difference}) de Tukey'))
R.append(('chap05_master.tex', "Card (1999), dans son ouvrage dédié à l'économie du travail,",
          "Card (1999), dans sa contribution au \\emph{Handbook of labor economics},"))
# data mining : l'AFC et l'ACM sont étudiées dans ce cours même ; les k-means ont désormais leur page (6.4)
R.append(('chap98_intro_ia.tex', " (ACM) qui seront étudiées en cours d'analyse des données en master.", ' (ACM).'))
R.append(('chap98_intro_ia.tex', 'méthode des centres mobiles (dont la théorie dépasse le cadre de notre cours)',
          'méthode des centres mobiles (présentée à la section suivante)'))
# data mining 6.1.2 : la définition de l'ACM est à la section suivante (6.2), dont elle forme la première page
R.append(('chap98_intro_ia.tex', "que nous poserons à la sous-section suivante comme", "que nous poserons à la section suivante comme"))
# ANOVA à un facteur : la somme des carrés factorielle pondère chaque écart de moyenne par l'effectif du groupe
R.append(('chap98_intro_ia.tex', "&=\\left(\\overline{\\textbf{Y}}_1-\\overline{\\textbf{Y}}\\right)^2+\\cdots+\\left(\\overline{\\textbf{Y}}_k-\\overline{\\textbf{Y}}\\right)^2=\\dsum{j=1}{k}\\left(\\overline{\\textbf{Y}}_j-\\overline{\\textbf{Y}}\\right)^2",
          "&=\\dsum{j=1}{k}\\dsum{i_j=1}{n_j}\\left(\\overline{\\textbf{Y}}_j-\\overline{\\textbf{Y}}\\right)^2=\\dsum{j=1}{k}n_j\\left(\\overline{\\textbf{Y}}_j-\\overline{\\textbf{Y}}\\right)^2"))

# 3.2.3 Matrices de projection et typologie des points : trois sous-sous-parties, dont la distance de Cook ;
# calcul de la trace de la matrice de projection corrigé (X n'est pas inversible : on utilise Tr(AB)=Tr(BA))
R += [
    (C3, "\\subsection{Matrices de projection et typologie des points}\\label{THESEC}\n\n",
         "\\subsection{Matrices de projection et typologie des points}\\label{THESEC}\n\n\\subsubsection{Les matrices de projection}\n\n"),
    (C3, "\nPar ailleurs, la décomposition $\\widehat{\\textbf{Y}}=\\textbf{H}_{\\textbf{X}}{\\textbf{Y}}$ permet d'obtenir une typologie",
         "\n\\subsubsection{Levier et typologie des points}\n\nPar ailleurs, la décomposition $\\widehat{\\textbf{Y}}=\\textbf{H}_{\\textbf{X}}{\\textbf{Y}}$ permet d'obtenir une typologie"),
    (C3, "&=\\text{Tr}\\left(\\textbf{X}(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\right)\\\\\n&=\\text{Tr}\\left(\\textbf{X}\\left(\\textbf{X}^{-1}\\left(\\textbf{X}^T\\right)^{-1}\\right)\\textbf{X}^T\\right)\\\\\n&=\\text{Tr}\\left(\\left(\\textbf{X}\\textbf{X}^{-1}\\right)\\left(\\left(\\textbf{X}^T\\right)^{-1}\\textbf{X}^T\\right)\\right)\\\\\n",
         "&=\\text{Tr}\\left(\\textbf{X}(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\right)\\\\\n&=\\text{Tr}\\left((\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\textbf{X}\\right)\\\\\n"),
    (C3, "&=\\text{Tr}\\left(\\textbf{I}_{k+1}\\textbf{I}_{k+1}\\right)\\\\\n&=\\text{Tr}(\\textbf{I}_{k+1})\\\\\n",
         "&=\\text{Tr}(\\textbf{I}_{k+1})\\\\\n"),
]
R += [
    (C3, "et Tr l'opérateur trace matricielle, on a:",
         "et Tr l'opérateur trace matricielle, qui vérifie $\\text{Tr}(\\textbf{A}\\textbf{B})=\\text{Tr}(\\textbf{B}\\textbf{A})$ pour toutes matrices $\\textbf{A}$ et $\\textbf{B}$ dont les produits sont définis, on a:"),
    (C3, "(\\emph{rule of thumb}, en anglais).\\label{GRODWA}\n",
         "(\\emph{rule of thumb}, en anglais).\\label{GRODWA}\n\n" + open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'plus', 'cook.tex'), encoding='utf-8').read()),
]

# Data mining, chapitre 6 : la classification non supervisée ne se limite plus à la CAH (k-means, silhouette, règles d'association)
R.append(('chap98_intro_ia.tex', "\\section{Introduction à la classification non-supervisée: la classification ascendante hiérarchique (CAH)}",
          "\\section{Introduction à la classification non supervisée}"))

# 1.2.1 Calcul matriciel : « Matrices par blocs » devient une sous-sous-partie, comme les autres notions de la page,
# et les indices des blocs sont corrigés (A_{1,2}, A_{2,2}, B_{1,2}, B_{2,2}, dimensions des blocs de C)
C1 = 'chap01_prise_de_vue.tex'
R += [
    (C1, "\\textbf{Matrices par blocs.} Une \\emph{matrice par blocs}", "\\paragraph{Matrices par blocs.} Une \\emph{matrice par blocs}"),
    (C1, "$\\textbf{A}_{1,1}$ une matrice à $n_1$ lignes et $p_1$ colonnes, $\\textbf{A}_{2,1}$ une matrice à $n_1$ lignes et $p_2$ colonnes,",
         "$\\textbf{A}_{1,1}$ une matrice à $n_1$ lignes et $p_1$ colonnes, $\\textbf{A}_{1,2}$ une matrice à $n_1$ lignes et $p_2$ colonnes,"),
    (C1, "$\\textbf{B}_{1,1}$ est une matrice à $n_1$ lignes et $p_1$ colonnes, $\\textbf{B}_{2,1}$ une matrice à $n_1$ lignes et $p_2$ colonnes,",
         "$\\textbf{B}_{1,1}$ est une matrice à $n_1$ lignes et $p_1$ colonnes, $\\textbf{B}_{1,2}$ une matrice à $n_1$ lignes et $p_2$ colonnes,"),
    (C1, "\\textbf{A}_{1,1}&\\textbf{A}_{1,2}\\\\\\hline\\textbf{A}_{2,1}&\\textbf{A}_{2,1}\n\\end{array}\\right)^T",
         "\\textbf{A}_{1,1}&\\textbf{A}_{1,2}\\\\\\hline\\textbf{A}_{2,1}&\\textbf{A}_{2,2}\n\\end{array}\\right)^T"),
    (C1, "\\textbf{A}_{1,1}&\\textbf{A}_{1,2}\\\\\\hline\\textbf{A}_{2,1}&\\textbf{A}_{2,1}\n\\end{array}\\right)}_{\\text{$n_1+n_2$ lignes, $p_1+p_2$ colonnes}}+",
         "\\textbf{A}_{1,1}&\\textbf{A}_{1,2}\\\\\\hline\\textbf{A}_{2,1}&\\textbf{A}_{2,2}\n\\end{array}\\right)}_{\\text{$n_1+n_2$ lignes, $p_1+p_2$ colonnes}}+"),
    (C1, "\\textbf{B}_{1,1}&\\textbf{B}_{1,2}\\\\\\hline\\textbf{B}_{2,1}&\\textbf{B}_{2,1}\n", "\\textbf{B}_{1,1}&\\textbf{B}_{1,2}\\\\\\hline\\textbf{B}_{2,1}&\\textbf{B}_{2,2}\n"),
    (C1, "\\textbf{A}_{2,1}+\\textbf{B}_{2,1}&\\textbf{A}_{2,1}+\\textbf{B}_{2,2}", "\\textbf{A}_{2,1}+\\textbf{B}_{2,1}&\\textbf{A}_{2,2}+\\textbf{B}_{2,2}"),
    (C1, "$\\textbf{C}_{1,2}$ une matrice à $p_2$ lignes et $m_1$ colonnes, $\\textbf{C}_{2,1}$ une matrice à $p_1$ lignes et $m_2$ colonnes et $\\textbf{C}_{2,2}$ une matrice à $p_2$ lignes et $m_2$ colonnes où $m_1$ et $m_2$ son des entiers naturels)",
         "$\\textbf{C}_{1,2}$ une matrice à $p_1$ lignes et $m_2$ colonnes, $\\textbf{C}_{2,1}$ une matrice à $p_2$ lignes et $m_1$ colonnes et $\\textbf{C}_{2,2}$ une matrice à $p_2$ lignes et $m_2$ colonnes (où $m_1$ et $m_2$ sont des entiers naturels)"),
]

# Data mining : le chapitre 1 est coupé en deux (pages_site.SCISSIONS). Le chapitre 1 devient « Fondements du machine
# learning supervisé » ; le chapitre 2 « Les principaux modèles de machine learning supervisés » (dm/modeles.tex)
R += [
    ('chap98_intro_ia.tex', _B2, '\\section{Fondements du \\emph{machine learning} supervisé}'),
    ('chap98_intro_ia.tex', "Ce premier chapitre présente les principaux modèles d'apprentissage statistique (\\emph{machine learning}, ML) supervisé.",
     "Ce premier chapitre présente les fondements de l'apprentissage statistique (\\emph{machine learning}, ML) supervisé, dont le chapitre~\\lien{B.2m} décrit les principaux modèles."),
    ('chap98_intro_ia.tex', "Ce chapitre se concentre sur les algorithmes d'apprentissage supervisé:",
     "Les deux premiers chapitres se concentrent sur les algorithmes d'apprentissage supervisé:"),
]

# 4.1.3 : test de Jarque-Bera ; 4.2.3 : test RESET de Ramsey ; 3.6.3 : régression lasso (décembre 2026)
_JB = r"""Le test de \citet{JarqueBera1980}, très employé en économétrie, procède autrement : plutôt que de comparer toute la distribution des observations à la loi normale, il en vérifie deux propriétés, la symétrie et l'épaisseur des queues. On note $\overline{X}$ la moyenne empirique des observations et, pour tout entier $r$ au moins égal à 2, $m_r:=\frac{1}{n}\sum_{i=1}^n\left(X_i-\overline{X}\right)^r$ leur moment centré empirique d'ordre $r$. Le \emph{coefficient d'asymétrie} empirique $S:=m_3/m_2^{3/2}$ est nul pour une distribution symétrique, et le \emph{coefficient d'aplatissement} empirique $K:=m_4/m_2^2$ vaut 3 pour une loi normale.

\begin{prop}[Test de Jarque-Bera]
On suppose que les observations $X_1,\ldots,X_n$ sont indépendantes et de même loi. On veut tester l'hypothèse nulle $(H_0)$ selon laquelle elles suivent une loi normale contre l'hypothèse alternative $(H_1)$ selon laquelle elles n'en suivent pas. Sous l'hypothèse nulle, la statistique suivante suit asymptotiquement une loi du $\chi^2$ à deux degrés de liberté :
$$\text{JB}:=\dfrac{n}{6}\left(S^2+\dfrac{(K-3)^2}{4}\right)$$
On rejette donc la normalité au niveau $\alpha$ si, et seulement si, JB dépasse le quantile d'ordre $1-\alpha$ de cette loi, qui vaut 5,99 pour $\alpha=5~\%$.
\end{prop}

Sous l'hypothèse de normalité, $\sqrt{n}\,S$ et $\sqrt{n}\,(K-3)$ sont asymptotiquement indépendantes et suivent des lois normales centrées de variances respectives 6 et 24 : JB est la somme des carrés de deux variables asymptotiquement normales centrées réduites, ce qui explique la loi du $\chi^2$ à deux degrés de liberté, présentée à la sous-section~\lien{4.2.1}. Par exemple, pour $n=200$ résidus dont le coefficient d'asymétrie vaut 0,4 et le coefficient d'aplatissement 3,8, on obtient $\text{JB}=\frac{200}{6}\left(0{,}16+\frac{0{,}64}{4}\right)\approx 10{,}7$, valeur supérieure à 5,99 : on rejette la normalité au niveau de 5~\%. Le test étant asymptotique, la loi du $\chi^2$ approche mal celle de JB dans les petits échantillons, où l'on préfère le test de Shapiro-Wilk. En \texttt{R}, la commande \texttt{jarque.bera.test(df\$res)} du package \texttt{tseries} réalise le test ; en \texttt{Python}, c'est la fonction \texttt{jarque\_bera} de \texttt{scipy.stats}.

"""

_RESET = r"""Une application courante du test de Fisher porte sur la forme fonctionnelle du modèle. Le test RESET (\emph{regression equation specification error test}) de \citet{Ramsey1969} examine si des fonctions non linéaires des régresseurs améliorent significativement l'ajustement, ce qui signalerait une relation mal spécifiée ou une variable omise.

\begin{prop}[Test RESET de Ramsey]
Soit $q$ un entier au moins égal à 2. On estime par les MCO le modèle $Y_i=b_0+b_1X_{1,i}+\cdots+b_kX_{k,i}+u_i$ et l'on note $\widehat{Y}_i$ ses valeurs ajustées. On estime ensuite le modèle augmenté des puissances de ces valeurs ajustées :
$$Y_i=b_0+b_1X_{1,i}+\cdots+b_kX_{k,i}+\gamma_2\widehat{Y}_i^2+\cdots+\gamma_q\widehat{Y}_i^q+v_i$$
Le test RESET est le test de Fisher de l'hypothèse nulle $(H_0):\gamma_2=\cdots=\gamma_q=0$, qui compte $p=q-1$ contraintes. Sous l'hypothèse nulle et les hypothèses du modèle linéaire gaussien, la statistique suit une loi de Fisher à $q-1$ et $n-(k+1)-(q-1)$ degrés de liberté.
\end{prop}

Les puissances de $\widehat{Y}_i$ combinent les carrés, les cubes et les produits croisés des régresseurs sans les ajouter un à un, ce qui économise des degrés de liberté. Le plus souvent, on retient $q=3$, c'est-à-dire le carré et le cube. Par exemple, avec $n=50$ observations et $k=2$ régresseurs, si la somme des carrés des résidus vaut 120 dans le modèle initial et 96 dans le modèle augmenté avec $q=3$, on obtient :
$$\widehat{F}=\dfrac{120-96}{96}\times\dfrac{50-3-2}{2}=5{,}625$$
Cette valeur dépasse le quantile d'ordre 0,95 de la loi de Fisher à 2 et 45 degrés de liberté, qui vaut environ 3,20 : on rejette la forme linéaire au niveau de 5~\%. Un rejet ne dit pas quelle forme retenir : on essaie alors une transformation logarithmique, un terme quadratique ou une interaction, puis on refait le test. En \texttt{R}, la commande \texttt{resettest(reg, power = 2:3)} du package \texttt{lmtest} réalise le test ; en \texttt{Python}, c'est la fonction \texttt{linear\_reset} de \texttt{statsmodels.stats.diagnostic}.

"""

_LASSO = r"""

L'estimateur \emph{ridge} est aussi la solution d'un problème de minimisation : le gradient de $\textbf{b}\mapsto\Vert\textbf{Y}-\textbf{X}\textbf{b}\Vert^2+\lambda\Vert\textbf{b}\Vert^2$ vaut $-2\textbf{X}^T\left(\textbf{Y}-\textbf{X}\textbf{b}\right)+2\lambda\textbf{b}$, et il s'annule si, et seulement si, $\left(\textbf{X}^T\textbf{X}+\lambda\textbf{I}_{k+1}\right)\textbf{b}=\textbf{X}^T\textbf{Y}$. La somme des carrés des résidus y est pénalisée par le carré de la norme euclidienne des coefficients. \citet{Tibshirani1996} propose de la pénaliser par la somme de leurs valeurs absolues : c'est la régression \emph{lasso} (\emph{least absolute shrinkage and selection operator}). Les régresseurs sont alors centrés et réduits, pour que la pénalité traite toutes les variables de la même façon, et la constante n'est pas pénalisée. Dans la suite, on suppose la variable expliquée et les régresseurs centrés : le modèle ne comporte pas de constante, et la matrice $\textbf{X}$ a $k$ colonnes.

\begin{defi}[Régression \emph{lasso}]
Soit $\lambda$ un réel strictement positif. L'estimateur \emph{lasso} est défini par :
$$\widehat{\textbf{b}}_{\emph{lasso}}\in\underset{\textbf{b}\in\mathbb{R}^k}{\text{arg min}}\left(\Vert\textbf{Y}-\textbf{X}\textbf{b}\Vert^2+\lambda\dsum{j=1}{k}\vert b_j\vert\right)$$
\end{defi}

Contrairement à l'estimateur \emph{ridge}, l'estimateur \emph{lasso} n'a pas, en général, d'expression explicite, car la valeur absolue n'est pas dérivable en 0 : on le calcule par des algorithmes itératifs. Le cas de régresseurs orthonormés éclaire toutefois la différence entre les deux pénalités.

\begin{prop}[\emph{Ridge} et \emph{lasso} pour des régresseurs orthonormés]
On suppose que $\textbf{X}^T\textbf{X}=\textbf{I}_k$ et l'on note $\widehat{b}_j$ la $j$-ème coordonnée de l'estimateur des MCO $\widehat{\textbf{b}}=\textbf{X}^T\textbf{Y}$. Alors, pour tout entier $j$ compris entre 1 et $k$, l'estimateur \emph{ridge} associé à la pénalité $\lambda\Vert\textbf{b}\Vert^2$ a pour $j$-ème coordonnée $\widehat{b}_j/(1+\lambda)$, et l'estimateur \emph{lasso} a pour $j$-ème coordonnée :
$$\widehat{b}_{j,\emph{lasso}}=\text{signe}\left(\widehat{b}_j\right)\max\left(\vert\widehat{b}_j\vert-\dfrac{\lambda}{2}\,,\,0\right)$$
\end{prop}

\begin{proof}
\begin{itemize}[leftmargin=*]
\item \textsc{Séparation.} Comme $\textbf{X}^T\textbf{X}=\textbf{I}_k$ et $\textbf{X}^T\textbf{Y}=\widehat{\textbf{b}}$, on a, pour tout $\textbf{b}$ de $\mathbb{R}^k$, $\Vert\textbf{Y}-\textbf{X}\textbf{b}\Vert^2=\Vert\textbf{Y}\Vert^2-2\textbf{b}^T\widehat{\textbf{b}}+\textbf{b}^T\textbf{b}=\Vert\textbf{Y}\Vert^2+\sum_{j=1}^k\left(b_j^2-2b_j\widehat{b}_j\right)$. Les deux critères pénalisés se séparent donc en $k$ problèmes à une seule variable.
\item \textsc{\emph{Ridge}.} La fonction $b\mapsto(1+\lambda)b^2-2b\widehat{b}_j$ est minimale lorsque sa dérivée $2(1+\lambda)b-2\widehat{b}_j$ s'annule, soit en $b=\widehat{b}_j/(1+\lambda)$.
\item \textsc{\emph{Lasso}.} La fonction $f:b\mapsto b^2-2b\widehat{b}_j+\lambda\vert b\vert$ est strictement convexe. Sur $]0,+\infty[$, sa dérivée $2b-2\widehat{b}_j+\lambda$ s'annule en $\widehat{b}_j-\lambda/2$, qui appartient à cet intervalle si, et seulement si, $\widehat{b}_j>\lambda/2$. De même, sur $]-\infty,0[$, la dérivée $2b-2\widehat{b}_j-\lambda$ s'annule en $\widehat{b}_j+\lambda/2$, qui est négatif si, et seulement si, $\widehat{b}_j<-\lambda/2$. Si $\vert\widehat{b}_j\vert\leq\lambda/2$, la dérivée est positive sur $]0,+\infty[$ et négative sur $]-\infty,0[$, et le minimum est atteint en 0. Ces trois cas donnent la formule annoncée.
\end{itemize}
\end{proof}

La régression \emph{ridge} réduit tous les coefficients dans la même proportion, sans en annuler aucun ; le \emph{lasso} les réduit tous d'une même quantité et annule ceux dont l'estimation des MCO est petite en valeur absolue. Il opère ainsi une \emph{sélection de variables} : plus $\lambda$ est grand, moins le modèle retenu compte de régresseurs. Par exemple, avec $\lambda=1$ et des estimations des MCO égales à 2, $-0{,}3$ et 0,8, la régression \emph{ridge} donne 1, $-0{,}15$ et 0,4, tandis que le \emph{lasso} donne 1,5, 0 et 0,3. Comme pour la régression \emph{ridge}, on choisit $\lambda$ par validation croisée (page~\lien{B.2.1a} du cours de data mining). La pénalité \emph{elastic net}, somme pondérée des deux, combine la sélection opérée par le \emph{lasso} et la stabilité de la régression \emph{ridge} lorsque des régresseurs sont très corrélés. En \texttt{R}, la fonction \texttt{glmnet} du package du même nom estime ces modèles (\texttt{alpha = 1} pour le \emph{lasso}, \texttt{alpha = 0} pour la régression \emph{ridge}), et \texttt{cv.glmnet} choisit $\lambda$ par validation croisée ; en \texttt{Python}, ce sont les classes \texttt{Lasso} et \texttt{LassoCV} de \texttt{sklearn.linear\_model}."""

R += [
    (Q, "Parfois, le fait de supposer les perturbations normales quoi qu'il en soit", _JB + "Parfois, le fait de supposer les perturbations normales quoi qu'il en soit"),
    (Q, "\\section{Tester l'absence d'autocorrélation entre les erreurs}", _RESET + "\\section{Tester l'absence d'autocorrélation entre les erreurs}"),
    (C3, "alors on privilégiera la régression \\emph{ridge}.\n", "alors on privilégiera la régression \\emph{ridge}." + _LASSO + "\n"),
]
R.append((C3, "\\subsection{La régression \\emph{ridge}}", "\\subsection{Les régressions \\emph{ridge} et \\emph{lasso}}"))


# Économétrie appliquée 2.1.1 : seuil de perte d'une vente à découvert (30 000 euros plus 5 % font 31 500, non 32 500),
# et c'est une hausse du cours qui fait perdre le vendeur à découvert
R.append(('chap98_intro_ia.tex', "Mon SL sera donc fixé à $(1+0.05)\\times 30~000=32~500$~euros.", "Mon SL sera donc fixé à $(1+0.05)\\times 30~000=31~500$~euros."))
R.append(('chap98_intro_ia.tex', "pour une quantité de 10~BTC au prix de 32~500~euros. Ainsi, en cas de retournement du marché à la baisse, j’aurais perdu $10\\times(32~500-30~000)=15~000$~euros.",
          "pour une quantité de 10~BTC au prix de 31~500~euros. Ainsi, en cas de retournement du marché à la hausse, j’aurais perdu $10\\times(31~500-30~000)=15~000$~euros."))
# Économétrie appliquée 2.1.3 : la moyenne mobile arithmétique d'ordre T porte sur T valeurs, de X_{t-T+1} à X_t
R.append(('chap98_intro_ia.tex', "${\\overline{X}_t^{(T)}:=\\dfrac{X_{t}+X_{t-1}+\\cdots+X_{t-T}}{T}}$", "${\\overline{X}_t^{(T)}:=\\dfrac{X_{t}+X_{t-1}+\\cdots+X_{t-T+1}}{T}}$"))


# Harmonisation des notations et coquilles (décembre 2026)
# 4.3 : processus autorégressif d'ordre 1 des perturbations, u_t dépend de u_{t-1} (et non de u_{t+1})
R.append((Q, "u_t=\\rho u_{t+1}+v_t", "u_t=\\rho u_{t-1}+v_t"))
# Réseaux de neurones : la combinaison linéaire se termine par b_n X_n
R.append((B, "$b_0+b_1X_1+\\cdots+b_2X_n$", "$b_0+b_1X_1+\\cdots+b_nX_n$"))
# Quantiles : notation du chapitre 4, t_alpha est la valeur dépassée avec la probabilité alpha (quantile d'ordre 1-alpha)
R.append((B, "\\chi^2_{1-\\alpha}", "\\chi^2_{\\alpha}"))
R.append(('chap99_annexes.tex', "t_{1-\\alpha,n}", "t_{\\alpha,n}"))
R.append(('chap99_annexes.tex', "k_{1-\\alpha,n}", "k_{\\alpha,n}"))
# Estimateur de la variance des perturbations : noté \widehat{\sigma^2} dans tout le cours
R.append(('chap05_master.tex', "\\widehat{\\sigma}^2\n&=\\dfrac{n}{n-K}", "\\widehat{\\sigma^2}\n&=\\dfrac{n}{n-K}"))
R.append((A, "On peut alors l'estimateur $\\widehat{\\sigma}^2$ de la variance", "On peut alors calculer l'estimateur $\\widehat{\\sigma^2}$ de la variance"))
# Matrice de variance-covariance d'un vecteur aléatoire : notée Omega dans tout le cours (comme celle des perturbations)
R.append((Q, "\\bm\\Sigma", "\\bm\\Omega"))
R.append(('chap05_master.tex', "\\bm\\Sigma", "\\bm\\Omega"))
R.append((A, "\\bm\\Sigma", "\\bm\\Omega"))
# 2.4 : dans le calcul de cos(theta), la norme de Y chapeau moins Y barre (le LaTeX écrivait Y_i surmonté d'une barre)
R.append(('chap02_modele_lineaire_simple.tex', "\\overline{Y_i}", "\\widehat{Y_i}"))

# Notations communes, appliquées par convert.py après les retouches (expressions régulières, toutes les occurrences) :
# la moyenne empirique s'écrit avec la lettre en gras sous la barre.
NOTATIONS = [
    ('*', r'\\overline\{([XYZ])\}', r'\\overline{\\textbf{\1}}'),
    ('chap02_modele_lineaire_simple.tex', r'\\overline\{f\(X\)\^2\}', r'\\overline{f(\\textbf{X})^2}'),
    ('chap03_modele_lineaire_multiple.tex', r'\\overline\{h\}', r'\\overline{\\textbf{h}}'),
]

# 1.4.3 : espérance et matrice de variances-covariances d'un vecteur aléatoire sur deux lignes mathématiques
# (la ligne unique débordait), coordonnées X_i en maigre comme dans le texte
R.append((C1, '$$\\!\\!\\!\\!\\!\\!\\!\\!\\!\\E{\\textbf{X}}:=\\begin{pmatrix}\n\\E{X_1}\\\\\\vdots\\\\\\E{X_n}\n\\end{pmatrix}\\quad\\text{et}\\quad\\Var{\\textbf{X}}\n:=\\begin{pmatrix}\n\\textbf{Var}(\\textbf{X}_1)&\\textbf{Cov}(\\textbf{X}_1,\\textbf{X}_2)&\\cdots&\\textbf{Cov}(\\textbf{X}_1,\\textbf{X}_{n-1})&\\textbf{Cov}(\\textbf{X}_1,\\textbf{X}_n)\\\\\n\\textbf{Cov}(\\textbf{X}_2,\\textbf{X}_1)&\\textbf{Var}(\\textbf{X}_2)&\\cdots&\\textbf{Cov}(\\textbf{X}_2,\\textbf{X}_{n-1})&\\textbf{Cov}(\\textbf{X}_2,\\textbf{X}_n)\\\\\n\\vdots&&\\ddots&&\\vdots\\\\\n\\textbf{Cov}(\\textbf{X}_{n-1},\\textbf{X}_1)&\\textbf{Cov}(\\textbf{X}_{n-1},\\textbf{X}_2)&\\cdots&\\textbf{Var}(\\textbf{X}_{n-1})&\\textbf{Cov}(\\textbf{X}_{n-1},\\textbf{X}_n)\\\\\n\\textbf{Cov}(\\textbf{X}_n,\\textbf{X}_1)&\\textbf{Cov}(\\textbf{X}_n,\\textbf{X}_2)&\\cdots&\\textbf{Cov}(\\textbf{X}_n,\\textbf{X}_{n-1})&\\textbf{Var}(\\textbf{X}_n)\\\\\n\\end{pmatrix}$$',
          '$$\\E{\\textbf{X}}:=\\begin{pmatrix}\n\\E{X_1}\\\\\\vdots\\\\\\E{X_n}\n\\end{pmatrix}$$\n$$\\Var{\\textbf{X}}:=\\begin{pmatrix}\n\\Var{X_1}&\\Cov{X_1,X_2}&\\cdots&\\Cov{X_1,X_{n-1}}&\\Cov{X_1,X_n}\\\\\n\\Cov{X_2,X_1}&\\Var{X_2}&\\cdots&\\Cov{X_2,X_{n-1}}&\\Cov{X_2,X_n}\\\\\n\\vdots&&\\ddots&&\\vdots\\\\\n\\Cov{X_{n-1},X_1}&\\Cov{X_{n-1},X_2}&\\cdots&\\Var{X_{n-1}}&\\Cov{X_{n-1},X_n}\\\\\n\\Cov{X_n,X_1}&\\Cov{X_n,X_2}&\\cdots&\\Cov{X_n,X_{n-1}}&\\Var{X_n}\n\\end{pmatrix}$$'))

# 3.6 : « On a, après réécriture des termes, … » (la formule ne précède plus la proposition)
R.append(('chap03_modele_lineaire_multiple.tex', 'On a\\vspace{-2pt} $\\Var{\\widehat{\\textbf{b}}_{\\text{MCC}}}=\\Var{\\widehat{\\textbf{b}}_{\\text{MCO}}}-\\sigma^2\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}\\textbf{R}^T\\left(\\textbf{R}\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}\\textbf{R}^T\\right)^{-1}\\textbf{R}\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}$ après réécriture des termes.',
          'On a, après réécriture des termes, $\\Var{\\widehat{\\textbf{b}}_{\\text{MCC}}}=\\Var{\\widehat{\\textbf{b}}_{\\text{MCO}}}-\\sigma^2\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}\\textbf{R}^T\\left(\\textbf{R}\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}\\textbf{R}^T\\right)^{-1}\\textbf{R}\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}$.'))

# 3.3.2 : la proposition sur la variance des estimateurs des MCO est placée juste avant sa démonstration, en tête de la partie
# « Calcul de la matrice de variance » ; les deux phrases de transition qui l'en séparaient sont retirées
R.append(('chap03_modele_lineaire_multiple.tex', "\n\\vspace{-15pt}\n\\begin{prop}[Variance des estimateurs des MCO]\\label{varmcomco}\n\\strut\n\\vspace{-30pt}\n\nSoit $k$ un entier naturel non nul. On considère une modélisation linéaire multiple utilisant $k+1$ variables quantitatives $X_1,\\ldots,X_k$ et $Y$, dont on dispose de $n$ observations conjointes $(X_{1,1},\\ldots,X_{k,1},Y_1),\\ldots,(X_{1,n},\\ldots,X_{k,n},Y_n)$, $n$ étant un entier au moins égal à $k+1$. Autrement dit, on suppose qu'il existe $k+1$ réels $b_0,\\ldots,b_k$  tels que, pour tout entier naturel $i$ compris entre 1 et $n$, on ait $g(Y_i)=b_0+b_1f_1(X_{1,i})+\\cdots+b_kf_k(X_{k,i})+u_i$, où $f_1,\\ldots,f_k$ et $g$ sont $k+1$ fonctions réelles et $u_i$ est une variable aléatoire d'espérance nulle (première hypothèse de Gauss-Markov). On suppose par ailleurs que, pour tous entiers $i$ et $j$ distincts compris entre 1 et $n$, on a $\\Cov{u_i,u_j}=0$ (deuxième hypothèse de Gauss-Markov) et qu'il existe un réel strictement positif $\\sigma$ tel que, pour tout entier naturel $i$ compris entre 1 et $n$, on ait $\\Var{u_i}=\\sigma^2$ (troisième hypothèse de Gauss-Markov: homoscédasticité).  On suppose enfin la quatrième hypothèse de Gauss-Markov vérifiée (absence de multicolinéarité). On note  $\\widehat{\\textbf{b}}:=(\\widehat{b}_0,\\ldots,\\widehat{b}_k)^T$  le vecteur des estimateurs des moindres carrés ordinaires des paramètres $b_0,\\ldots,b_k$.  Posons, pour tout entier naturel $i$ compris entre 1 et $n$, ${\\widehat{g(Y_i)}:=\\widehat{b}_0+\\widehat{b}_1f_1(X_{1,i})+\\cdots+\\widehat{b}_kf_k(X_{k,i})}$ la valeur estimée de $g(Y_i)$ selon la méthode des moindres carrés ordinaires, et ${\\widehat{u}_i:=g(Y_i)-\\widehat{g(Y_i)}}$ le résidu correspondant. On pose alors $f(\\textbf{X})$ la matrice suivante:\n$$f(\\textbf{X}):=\\begin{pmatrix}\n1&f_1(X_{1,1})&\\cdots&f_k(X_{k,1})\\\\\n1&f_1(X_{1,2})&\\cdots&f_k(X_{k,2})\\\\\n\\vdots&\\vdots&&\\vdots\\\\\n1&f_1(X_{1,n-1})&\\cdots&f_k(X_{k,n-1})\\\\\n1&f_1(X_{1,n})&\\cdots&f_k(X_{k,n})\n\\end{pmatrix}$$\nAlors la matrice $f(\\textbf{X})^Tf(\\textbf{X})$ est inversible en vertu de la quatrième hypothèse de Gauss-Markov, et on a (en notant $\\cdot^T$ l'opérateur de transposition matricielle):\n$$\\begin{pmatrix}\n\\textbf{Var}(\\widehat{b}_0)&\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_1)&\\cdots&\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_{k-1})&\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_k)\\\\\n\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_1)&\\textbf{Var}(\\widehat{b}_1)&\\cdots&\\textbf{Cov}(\\widehat{b}_1,\\widehat{b}_{k-1})&\\textbf{Cov}(\\widehat{b}_1,\\widehat{b}_k)\\\\\n\\vdots&&\\ddots&&\\vdots\\\\\n\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_{k-1})&\\textbf{Cov}(\\widehat{b}_1,\\widehat{b}_{k-1})&\\cdots&\\textbf{Var}(\\widehat{b}_{k-1})&\\textbf{Cov}(\\widehat{b}_{k-1},\\widehat{b}_k)\\\\\n\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_k)&\\textbf{Cov}(\\widehat{b}_1,\\widehat{b}_k)&\\cdots&\\textbf{Cov}(\\widehat{b}_{k-1},\\widehat{b}_{k})&\\textbf{Var}(\\widehat{b}_k)\\\\\n\\end{pmatrix}=\\sigma^2\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}$$\nOn note alors $\\textbf{Var}(\\widehat{\\textbf{b}})=\\sigma^2\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}$, et on appelle $\\textbf{Var}(\\widehat{\\textbf{b}})$ la \\emph{matrice de variance-covariance} du vecteur aléatoire $\\widehat{\\textbf{b}}$.\n\\end{prop}\n\n\\newpage\nAvant de prouver ce résultat, il nous faut mentionner quelques propriétés de linéarité sur l'espérance des vecteurs et matrices aléatoires:",
          '\n'))
R.append(('chap03_modele_lineaire_multiple.tex', "Ainsi, les propriétés de linéarité de l'espérance se prolongent bien des variables aléatoires réelles vers les vecteurs aléatoires réels et les matrices aléatoires réelles. Cela nous permet de prouver beaucoup plus aisément la proposition précédente:",
          "Ainsi, les propriétés de linéarité de l'espérance se prolongent bien des variables aléatoires réelles vers les vecteurs aléatoires réels et les matrices aléatoires réelles.\n\n\\begin{prop}[Variance des estimateurs des MCO]\\label{varmcomco}\n\\strut\n\\vspace{-30pt}\n\nSoit $k$ un entier naturel non nul. On considère une modélisation linéaire multiple utilisant $k+1$ variables quantitatives $X_1,\\ldots,X_k$ et $Y$, dont on dispose de $n$ observations conjointes $(X_{1,1},\\ldots,X_{k,1},Y_1),\\ldots,(X_{1,n},\\ldots,X_{k,n},Y_n)$, $n$ étant un entier au moins égal à $k+1$. Autrement dit, on suppose qu'il existe $k+1$ réels $b_0,\\ldots,b_k$  tels que, pour tout entier naturel $i$ compris entre 1 et $n$, on ait $g(Y_i)=b_0+b_1f_1(X_{1,i})+\\cdots+b_kf_k(X_{k,i})+u_i$, où $f_1,\\ldots,f_k$ et $g$ sont $k+1$ fonctions réelles et $u_i$ est une variable aléatoire d'espérance nulle (première hypothèse de Gauss-Markov). On suppose par ailleurs que, pour tous entiers $i$ et $j$ distincts compris entre 1 et $n$, on a $\\Cov{u_i,u_j}=0$ (deuxième hypothèse de Gauss-Markov) et qu'il existe un réel strictement positif $\\sigma$ tel que, pour tout entier naturel $i$ compris entre 1 et $n$, on ait $\\Var{u_i}=\\sigma^2$ (troisième hypothèse de Gauss-Markov: homoscédasticité).  On suppose enfin la quatrième hypothèse de Gauss-Markov vérifiée (absence de multicolinéarité). On note  $\\widehat{\\textbf{b}}:=(\\widehat{b}_0,\\ldots,\\widehat{b}_k)^T$  le vecteur des estimateurs des moindres carrés ordinaires des paramètres $b_0,\\ldots,b_k$.  Posons, pour tout entier naturel $i$ compris entre 1 et $n$, ${\\widehat{g(Y_i)}:=\\widehat{b}_0+\\widehat{b}_1f_1(X_{1,i})+\\cdots+\\widehat{b}_kf_k(X_{k,i})}$ la valeur estimée de $g(Y_i)$ selon la méthode des moindres carrés ordinaires, et ${\\widehat{u}_i:=g(Y_i)-\\widehat{g(Y_i)}}$ le résidu correspondant. On pose alors $f(\\textbf{X})$ la matrice suivante:\n$$f(\\textbf{X}):=\\begin{pmatrix}\n1&f_1(X_{1,1})&\\cdots&f_k(X_{k,1})\\\\\n1&f_1(X_{1,2})&\\cdots&f_k(X_{k,2})\\\\\n\\vdots&\\vdots&&\\vdots\\\\\n1&f_1(X_{1,n-1})&\\cdots&f_k(X_{k,n-1})\\\\\n1&f_1(X_{1,n})&\\cdots&f_k(X_{k,n})\n\\end{pmatrix}$$\nAlors la matrice $f(\\textbf{X})^Tf(\\textbf{X})$ est inversible en vertu de la quatrième hypothèse de Gauss-Markov, et on a (en notant $\\cdot^T$ l'opérateur de transposition matricielle):\n$$\\begin{pmatrix}\n\\textbf{Var}(\\widehat{b}_0)&\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_1)&\\cdots&\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_{k-1})&\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_k)\\\\\n\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_1)&\\textbf{Var}(\\widehat{b}_1)&\\cdots&\\textbf{Cov}(\\widehat{b}_1,\\widehat{b}_{k-1})&\\textbf{Cov}(\\widehat{b}_1,\\widehat{b}_k)\\\\\n\\vdots&&\\ddots&&\\vdots\\\\\n\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_{k-1})&\\textbf{Cov}(\\widehat{b}_1,\\widehat{b}_{k-1})&\\cdots&\\textbf{Var}(\\widehat{b}_{k-1})&\\textbf{Cov}(\\widehat{b}_{k-1},\\widehat{b}_k)\\\\\n\\textbf{Cov}(\\widehat{b}_0,\\widehat{b}_k)&\\textbf{Cov}(\\widehat{b}_1,\\widehat{b}_k)&\\cdots&\\textbf{Cov}(\\widehat{b}_{k-1},\\widehat{b}_{k})&\\textbf{Var}(\\widehat{b}_k)\\\\\n\\end{pmatrix}=\\sigma^2\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}$$\nOn note alors $\\textbf{Var}(\\widehat{\\textbf{b}})=\\sigma^2\\left(f(\\textbf{X})^Tf(\\textbf{X})\\right)^{-1}$, et on appelle $\\textbf{Var}(\\widehat{\\textbf{b}})$ la \\emph{matrice de variance-covariance} du vecteur aléatoire $\\widehat{\\textbf{b}}$.\n\\end{prop}"))

# Lemme des valeurs propres de l'ACP : X a n lignes et k colonnes, donc X^T X agit sur R^k et XX^T sur R^n
R.append(('chap98_intro_ia.tex', r"Alors on dispose d'un vecteur $\textbf{u}$ de $\R^n$ non nul vérifiant $\textbf{X}^T\textbf{Xu}=\lambda\textbf{u}$.",
          r"Alors on dispose d'un vecteur $\textbf{u}$ de $\R^k$ non nul vérifiant $\textbf{X}^T\textbf{Xu}=\lambda\textbf{u}$."))
R.append(('chap98_intro_ia.tex', r"Alors on dispose d'un vecteur $\textbf{v}$ de $\R^k$ non nul vérifiant $\textbf{X}\textbf{X}^T\textbf{v}=\mu\textbf{v}$.",
          r"Alors on dispose d'un vecteur $\textbf{v}$ de $\R^n$ non nul vérifiant $\textbf{X}\textbf{X}^T\textbf{v}=\mu\textbf{v}$."))

# Data mining 6.4 : la partie « Une méthode pour chaque type de données » rejoint, transformée, la fiche 6.5
# (dm/fiche5.tex), à la demande de l'auteur (décembre 2026)
R.append(('chap98_intro_ia.tex', "Prenons un peu de hauteur, car nous voici parvenus au terme d'un long parcours. Nous avons désormais, pour chaque configuration de données, une méthode explicative et, le plus souvent, une méthode exploratoire qui vient l'éclairer.\n\n\\begin{center}\n\\small\n\\begin{tabular}{lll}\n\\hline\n\\textbf{Nature des variables} & \\textbf{Démarche explicative} & \\textbf{Démarche exploratoire}\\\\\n\\hline\nQuantitatives entre elles & Régression linéaire multiple & ACP\\\\\nUne quantitative, des qualitatives & ANOVA et tests \\emph{post hoc} & --\\\\\nDeux qualitatives & Test du $\\chi^2$ d'indépendance & AFC\\\\\nPlus de deux qualitatives & -- & ACM\\\\\n\\hline\n\\end{tabular}\n\\normalsize\n\\end{center}\n\nCe tableau appelle deux remarques. La première est que la colonne de droite s'est construite selon un principe unique, que nous avons décliné trois fois: former un nuage de points pondéré, le munir de la métrique adaptée à la nature des données (euclidienne réduite en ACP, du $\\chi^2$ en AFC et en ACM), en chercher les directions de plus grande inertie, et projeter. C'est toujours le même théorème spectral qui travaille, et les preuves de la partie sur l'ACP nous ont servi jusqu'au bout. La seconde est que la case en bas à gauche est vide, ce qui n'est pas un oubli: il n'existe pas de test global simple de l'indépendance mutuelle de $s$ variables qualitatives, et c'est précisément pourquoi l'ACM, méthode exploratoire, est ici l'outil principal et non l'auxiliaire.\n\nIl reste toutefois quelque chose à faire de ces analyses. Toutes fournissent, au bout du compte, un tableau de coordonnées: les composantes principales des individus en ACP, celles des modalités en AFC, celles des répondants en ACM. Or ces coordonnées sont des variables \\emph{quantitatives}, peu nombreuses et non corrélées entre elles, qui résument l'essentiel de l'information contenue dans les données de départ. Rien n'empêche donc de les utiliser comme point de départ d'une nouvelle analyse — et notamment de chercher à regrouper les individus en classes homogènes, ce qu'aucune des méthodes précédentes ne sait faire. C'est l'objet de la classification, dont nous allons maintenant étudier la principale méthode, la classification ascendante hiérarchique. On retiendra dès à présent que l'enchaînement \\og analyse factorielle puis classification sur les coordonnées factorielles\\fg{} est la démarche standard de l'analyse des données appliquée: elle combine le débruitage opéré par la projection et le pouvoir de synthèse de la typologie, et c'est ainsi que se construisent, en pratique, les segmentations de clientèle comme les typologies de ménages.\n\n\n", ''))

# Data mining 2.5.1 : rôle exact des paramètres size, decay et maxit de nnet, expliqués à la page 2.5.2 (décembre 2026)
R.append(('chap98_intro_ia.tex', "Le paramètre \\texttt{size} donne le nombre maximal de couches neuronales cachées, tandis que les paramètres \\texttt{decay} et \\texttt{maxit} sont spécifiques à l'algorithme SGD (en l'occurrence, sur le \\emph{package} \\texttt{nnet}, à l'une de ses variantes, la méthode de Broyden-Fletcher-Goldfarb-Shanno): nous ne nous éterniserons pas sur ces deux derniers paramètres, totalement en dehors de portée de ce cours (retenez juste que des valeurs acceptables de \\texttt{decay}, à la louche, sont inférieures à 0,5 et que \\texttt{maxit} doit de préférence être au moins égal à 50).", "Le paramètre \\texttt{size} donne le nombre de neurones de l'unique couche cachée, tandis que les paramètres \\texttt{decay} et \\texttt{maxit} règlent l'apprentissage : le premier pénalise les poids trop grands, le second borne le nombre d'itérations de l'algorithme d'optimisation, ici la méthode de Broyden-Fletcher-Goldfarb-Shanno, plus élaborée que la descente de gradient. La page suivante explique ces réglages ; retenons pour l'instant que des valeurs acceptables de \\texttt{decay} sont inférieures à 0,5 et que \\texttt{maxit} doit de préférence être au moins égal à 50."))

# Scission du chapitre 3 (décembre 2026) : renvois aux chapitres. L'interprétation des modèles (3.7 du LaTeX) reste au
# chapitre 3, dont le chapitre suivant n'est plus celui des tests (chapitre 5) ; la multicolinéarité (3.6) passe au
# chapitre 4, si bien que la proposition KFC (moindres carrés sous contrainte) est citée au chapitre 4
R.append(('chap98_intro_ia.tex', "proposition~\\ref{KFC} page~\\pageref{KFC} du chapitre 3 et proposition~\\ref{54} page~\\pageref{54} du chapitre 4", "proposition~\\ref{KFC} page~\\pageref{KFC} du chapitre 4 et proposition~\\ref{54} page~\\pageref{54} du chapitre 5"))
R.append(('chap02_modele_lineaire_simple.tex', "cas particulier du test de Fisher-Snedecor que nous étudierons au chapitre~4.", "cas particulier du test de Fisher-Snedecor que nous étudierons au chapitre~5."))
R.append(('chap02_modele_lineaire_simple.tex', "pour réaliser certains tests statistiques (voir chapitre 4).", "pour réaliser certains tests statistiques (voir chapitre 5)."))
R.append(('chap03_modele_lineaire_multiple.tex', "pour réaliser certains tests statistiques (voir chapitre 4).", "pour réaliser certains tests statistiques (voir chapitre 5)."))
R.append(('chap05_master.tex', "Les résultats du chapitre~4, eux aussi, se prolongent", "Les résultats du chapitre~5, eux aussi, se prolongent"))
R.append(('chap05_master.tex', "comme aux chapitres~3 et 4)", "comme aux chapitres~3 à 5)"))
R.append(('chap03_modele_lineaire_multiple.tex', "(test de significativité de Student, voir chapitre suivant)", "(test de significativité de Student, voir chapitre 5)"))
R.append(('chap03_modele_lineaire_multiple.tex', "(on étudiera des tests statistiques dédiés dans le chapitre suivant pour donner", "(on étudiera des tests statistiques dédiés au chapitre 5 pour donner"))
# data mining 4.1.3 (6 décembre 2026) : formules à la taille du texte. La définition de Z (compilée en image à cause de
# blockarray) ne contient plus le produit YD, trop large, qui la faisait réduire ; Z'Z/n est donné par son terme général
# au lieu du produit de deux grandes matrices, qui débordait ; indices de la formule suivante dans l'ordre de Z ; lignes
# de Z étiquetées L'_1, L'_i, L'_n comme celles de X (le LaTeX écrivait L'_j et L'_k)
R.append(('chap98_intro_ia.tex', "$$\\begin{aligned}\n\\textbf{Z}\n&:=\\begin{blockarray}{cccccc}\n\\textbf{C}'_1 & \\cdots & \\textbf{C}'_j & \\cdots & \\textbf{C}'_k& \\\\\n\\downarrow &  & \\downarrow &  & \\downarrow& \\\\\n\\begin{block}{(ccccc)c}\n  \\dfrac{X_{1,1}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,1}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots& \\dfrac{X_{k,1}-\\overline{\\textbf{X}}_k}{s_k}&\\leftarrow \\textbf{L}'_1  \\\\\n  \\vdots &  & \\vdots &  &  \\vdots&\\vdots \\\\\n  \\dfrac{X_{1,i}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,i}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots & \\dfrac{X_{k,i}-\\overline{\\textbf{X}}_k}{s_k}&\\leftarrow \\textbf{L}'_j  \\\\\n  \\vdots &  & \\vdots &  & \\vdots &\\vdots \\\\\n  \\dfrac{X_{1,n}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,n}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots & \\dfrac{X_{k,n}-\\overline{\\textbf{X}}_k}{s_k}&\\leftarrow \\textbf{L}'_k  \\\\\n\\end{block}\n\\end{blockarray}\\\\\n&=\\begin{pmatrix}\n  X_{1,1}-\\overline{\\textbf{X}}_1 & \\cdots & X_{j,1}-\\overline{\\textbf{X}}_j & \\cdots& X_{k,1}-\\overline{\\textbf{X}}_k  \\\\\n  \\vdots &  & \\vdots &  &  \\vdots \\\\\n  X_{1,i}-\\overline{\\textbf{X}}_1 & \\cdots & X_{j,i}-\\overline{\\textbf{X}}_j & \\cdots & X_{k,i}-\\overline{\\textbf{X}}_k  \\\\\n  \\vdots &  & \\vdots &  & \\vdots  \\\\\n  X_{1,n}-\\overline{\\textbf{X}}_1 & \\cdots & X_{j,n}-\\overline{\\textbf{X}}_j & \\cdots & X_{k,n}-\\overline{\\textbf{X}}_k  \\\\\n\\end{pmatrix}\\underbrace{\\begin{pmatrix}\n\\dfrac{1}{s_1}&0&0&\\cdots&0\\\\\n0&\\dfrac{1}{s_2}&0&\\cdots&0\\\\\n\\vdots&\\ddots&\\ddots&&\\vdots\\\\\n0&\\cdots&0&\\dfrac{1}{s_{k-1}}&0\\\\\n0&\\cdots&0&0&\\dfrac{1}{s_k}\n\\end{pmatrix}}_{=:\\textbf{D}}=\\textbf{YD}=\\left(\\textbf{X}-\\textbf{1}\\textbf{X}_G^T\\right)\\textbf{D}\n\\end{aligned}$$",
          "$$\\textbf{Z}:=\\begin{blockarray}{cccccc}\n\\textbf{C}'_1 & \\cdots & \\textbf{C}'_j & \\cdots & \\textbf{C}'_k& \\\\\n\\downarrow &  & \\downarrow &  & \\downarrow& \\\\\n\\begin{block}{(ccccc)c}\n  \\dfrac{X_{1,1}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,1}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots& \\dfrac{X_{k,1}-\\overline{\\textbf{X}}_k}{s_k}&\\leftarrow \\textbf{L}'_1  \\\\\n  \\vdots &  & \\vdots &  &  \\vdots&\\vdots \\\\\n  \\dfrac{X_{1,i}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,i}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots & \\dfrac{X_{k,i}-\\overline{\\textbf{X}}_k}{s_k}&\\leftarrow \\textbf{L}'_i  \\\\\n  \\vdots &  & \\vdots &  & \\vdots &\\vdots \\\\\n  \\dfrac{X_{1,n}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,n}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots & \\dfrac{X_{k,n}-\\overline{\\textbf{X}}_k}{s_k}&\\leftarrow \\textbf{L}'_n  \\\\\n\\end{block}\n\\end{blockarray}$$\nOn note $\\textbf{D}$ la matrice diagonale des inverses des écarts-types :\n$$\\textbf{D}:=\\begin{pmatrix}\n\\dfrac{1}{s_1}&0&0&\\cdots&0\\\\\n0&\\dfrac{1}{s_2}&0&\\cdots&0\\\\\n\\vdots&\\ddots&\\ddots&&\\vdots\\\\\n0&\\cdots&0&\\dfrac{1}{s_{k-1}}&0\\\\\n0&\\cdots&0&0&\\dfrac{1}{s_k}\n\\end{pmatrix}$$\nOn a donc $\\textbf{Z}=\\textbf{YD}=\\left(\\textbf{X}-\\textbf{1}\\textbf{X}_G^T\\right)\\textbf{D}$, où $\\textbf{Y}$ est la matrice des données centrées."))
R.append(('chap98_intro_ia.tex', "On note alors qu'on a:\n$$\\begin{aligned}\n\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\!\\dfrac{\\textbf{Z}^T\\textbf{Z}}{n}\n&=\\!\\dfrac{1}{n}\\begin{pmatrix}\n  \\dfrac{X_{1,1}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{1,i}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots& \\dfrac{X_{1,n}-\\overline{\\textbf{X}}_1}{s_1} \\\\\n  \\vdots &  & \\vdots &  &  \\vdots \\\\\n  \\dfrac{X_{j,1}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots & \\dfrac{X_{j,i}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots & \\dfrac{X_{j,n}-\\overline{\\textbf{X}}_j}{s_j}  \\\\\n  \\vdots &  & \\vdots &  & \\vdots  \\\\\n  \\dfrac{X_{k,1}-\\overline{\\textbf{X}}_k}{s_k} & \\cdots & \\dfrac{X_{k,i}-\\overline{\\textbf{X}}_k}{s_k} & \\cdots & \\dfrac{X_{k,n}-\\overline{\\textbf{X}}_k}{s_k} \\\\\n\\end{pmatrix}\\begin{pmatrix}\n  \\dfrac{X_{1,1}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,1}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots& \\dfrac{X_{k,1}-\\overline{\\textbf{X}}_k}{s_k} \\\\\n  \\vdots &  & \\vdots &  &  \\vdots \\\\\n  \\dfrac{X_{1,i}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,i}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots & \\dfrac{X_{k,i}-\\overline{\\textbf{X}}_k}{s_k}  \\\\\n  \\vdots &  & \\vdots &  & \\vdots  \\\\\n  \\dfrac{X_{1,n}-\\overline{\\textbf{X}}_1}{s_1} & \\cdots & \\dfrac{X_{j,n}-\\overline{\\textbf{X}}_j}{s_j} & \\cdots & \\dfrac{X_{k,n}-\\overline{\\textbf{X}}_k}{s_k} \\\\\n\\end{pmatrix}\\\\\n&=\\!\\dfrac{1}{n}\\begin{pmatrix}\n\\dfrac{1}{s_i^2}\\!\\!\\dsum{i=1}{n}(X_{i,1}\\!-\\!\\overline{\\textbf{X}}_1)^2&\\dfrac{1}{s_1s_2}\\!\\!\\dsum{i=1}{n}(X_{i,1}\\!-\\!\\overline{\\textbf{X}}_1)(X_{i,2}\\!-\\!\\overline{\\textbf{X}}_2)&\\cdots&\\dfrac{1}{s_1s_k}\\!\\!\\dsum{i=1}{n}(X_{i,1}\\!-\\!\\overline{\\textbf{X}}_1)(X_{i,k}\\!-\\!\\overline{\\textbf{X}}_k)\\\\\n\\dfrac{1}{s_1s_2}\\!\\!\\dsum{i=1}{n}(X_{i,1}\\!-\\!\\overline{\\textbf{X}}_1)(X_{i,2}\\!-\\!\\overline{\\textbf{X}}_2)&\\dfrac{1}{s_2^2}\\!\\!\\dsum{i=1}{n}(X_{i,2}\\!-\\!\\overline{\\textbf{X}}_2)^2&\\cdots&\\dfrac{1}{s_2s_k}\\!\\!\\dsum{i=1}{n}(X_{i,2}\\!-\\!\\overline{\\textbf{X}}_2)(X_{i,k}\\!-\\!\\overline{\\textbf{X}}_k)\\\\\n\\vdots&\\vdots&\\ddots&\\vdots\\\\\n\\dfrac{1}{s_1s_{k\\!-\\!1}}\\!\\!\\dsum{i=1}{n}(X_{i,1}\\!-\\!\\overline{\\textbf{X}}_1)(X_{i,k\\!-\\!1}\\!-\\!\\overline{\\textbf{X}}_{k\\!-\\!1})&\\dfrac{1}{s_2s_{k\\!-\\!1}}\\!\\!\\dsum{i=1}{n}(X_{i,2}\\!-\\!\\overline{\\textbf{X}}_2)(X_{i,k\\!-\\!1}\\!-\\!\\overline{\\textbf{X}}_{k\\!-\\!1})&\\cdots&\\dfrac{1}{s_{k\\!-\\!1}s_k}\\!\\!\\dsum{i=1}{n}(X_{i,k\\!-\\!1}\\!-\\!\\overline{\\textbf{X}}_{k\\!-\\!1})(X_{i,k}\\!-\\!\\overline{\\textbf{X}}_{k})\\\\\n\\dfrac{1}{s_1s_k}\\!\\!\\dsum{i=1}{n}(X_{i,1}\\!-\\!\\overline{\\textbf{X}}_1)(X_{i,k}\\!-\\!\\overline{\\textbf{X}}_k)&\\dfrac{1}{s_2s_k}\\!\\!\\dsum{i=1}{n}(X_{i,2}\\!-\\!\\overline{\\textbf{X}}_2)(X_{i,k}\\!-\\!\\overline{\\textbf{X}}_k)&\\cdots&\\dfrac{1}{s_k^2}\\!\\!\\dsum{i=1}{n}(X_{i,k}\\!-\\!\\overline{\\textbf{X}}_k)^2\n\\end{pmatrix}\n\\end{aligned}$$",
          "Le terme de la ligne $j$ et de la colonne $j'$ de la matrice $\\textbf{Z}^T\\textbf{Z}/n$ est le produit scalaire des colonnes $j$ et $j'$ de $\\textbf{Z}$, divisé par $n$ :\n$$\\left(\\dfrac{\\textbf{Z}^T\\textbf{Z}}{n}\\right)_{j,j'}=\\dfrac{1}{n}\\dsum{i=1}{n}\\dfrac{X_{j,i}-\\overline{\\textbf{X}}_j}{s_j}\\times\\dfrac{X_{j',i}-\\overline{\\textbf{X}}_{j'}}{s_{j'}}$$"))
R.append(('chap98_intro_ia.tex', '$$\\dfrac{1}{s_is_j}\\left(\\dfrac{1}{n}\\dsum{\\ell=1}{n}(X_{\\ell,i}-\\overline{\\textbf{X}}_i)(X_{\\ell,j}-\\overline{\\textbf{X}}_j)\\right)',
          '$$\\dfrac{1}{s_is_j}\\left(\\dfrac{1}{n}\\dsum{\\ell=1}{n}(X_{i,\\ell}-\\overline{\\textbf{X}}_i)(X_{j,\\ell}-\\overline{\\textbf{X}}_j)\\right)'))
# data mining 4.4 (6 décembre 2026) : la mise en pratique de l'ACP devient une section de trois pages ; l'encadré « Application
# informatique » est fermé puis rouvert aux limites des parties (dm_parties.TITRES), la CAH est renvoyée au chapitre 7, « Yu » est Yurkov
R.append(('chap98_intro_ia.tex', "names(decathlon2) <- toupper(names(decathlon2))\n\\end{lstlisting}\n\nDans ce jeu de données, les variables n'ont pas les unités",
          "names(decathlon2) <- toupper(names(decathlon2))\n\\end{lstlisting}\n\\end{code}\n\n\\begin{code}\nDans ce jeu de données, les variables n'ont pas les unités"))
R.append(('chap98_intro_ia.tex', "\\includegraphics[width=7cm]{02_r/scree}\n\\end{center}\n\nLe problème est qu'on aimerait bien voir",
          "\\includegraphics[width=7cm]{02_r/scree}\n\\end{center}\n\\end{code}\n\n\\begin{code}\nLe problème est qu'on aimerait bien voir"))
R.append(('chap98_intro_ia.tex', '(type classification ascendante hiérarchique) que nous étudierons justement à la partie suivante. On aimerait maintenant faire de même avec le nuage des individus.',
          '(type classification ascendante hiérarchique), que nous étudierons au chapitre~\\lien{B.7}.\n\\end{code}\n\n\\begin{code}\nOn aimerait maintenant faire de même avec le nuage des individus.'))
R.append(('chap98_intro_ia.tex', 'Hernu et Yu au saut à la perche',
          'Hernu et Yurkov au saut à la perche'))

# Ton neutre (6 décembre 2026) : plus de première personne du singulier dans le cours (« si je réalise ma régression »,
# « mon produit », « je short sell »…) ; on écrit « on » ou l'on fait agir un trader. Coquilles corrigées au passage
R.append(('chap03_modele_lineaire_multiple.tex', "si je réalise ma régression exclusivement sur les femmes plutôt que sur l'échantillon complet, obtiendrai-je des estimations totalement différentes?",
          "si l'on réalise la régression exclusivement sur les femmes plutôt que sur l'échantillon complet, obtient-on des estimations totalement différentes?"))
R.append(('chap03_modele_lineaire_multiple.tex', "(l'agent va-t-il acheter ou pas mon produit? L'électeur va-t-il voter ou pas pour mon parti?)",
          "(le consommateur va-t-il acheter ou non tel produit? L'électeur va-t-il voter ou non pour tel parti?)"))
R.append(('chap05_master.tex', "compte tenu que l'échantillon que j'ai obtenu, quel est le paramètre le plus vraisemblable qui m'ait permis d'obtenir celui-ci?",
          "compte tenu de l'échantillon obtenu, quelle valeur du paramètre rend cet échantillon le plus vraisemblable?"))
R.append(('chap05_master.tex', "Par exemple, si je lance dix fois un dé, qu'on note $p$ la probabilité d'obtenir 6, et que j'ai obtenu les dix fois le chiffre 6,",
          "Par exemple, si l'on lance dix fois un dé, qu'on note $p$ la probabilité d'obtenir 6 et qu'on obtient les dix fois le chiffre 6,"))
R.append(('chap97_exercices.tex', "Par exemple, si j'écris \\texttt{M = 2.0} puis que je demande \\texttt{M + 3},",
          "Par exemple, si l'on écrit \\texttt{M = 2.0} puis qu'on demande \\texttt{M + 3},"))
R.append(('chap98_intro_ia.tex', "Donnons un exemple sur le Bitcoin: je \\emph{short sell} 1~BTC à 40~000~euros car j'anticipe que son cours va chuter à 30~000~euros (c'est comme si j'empruntais 1~BTC au courtier (\\emph{broker}); je suis donc endetté de 1~BTC, mais j'ai 40~000~euros en échange). Deux cas sont alors possibles: si le BTC chute à 30~000 euros (c'est le cas favorable), je n'ai besoin que de 30~000 euros pour liquider ma dette et je gagne 10~000~euros; en revanche, si le BTC remonte à 50~000~euros (cas défavorable), j'ai besoin de 50~000~euros pour liquider ma dette et je perds 10~000~euros. Et si le cours remonte trop, ma position peut même être liquidée, ce qui me fait perdre tout l'argent que j'ai engagé dans mon portefeuille.",
          "Donnons un exemple sur le Bitcoin: un \\emph{trader} vend à découvert 1~BTC à 40~000~euros, car il anticipe que son cours va chuter à 30~000~euros (c'est comme s'il empruntait 1~BTC au courtier, ou \\emph{broker}: il doit donc 1~BTC, mais dispose de 40~000~euros en échange). Deux cas sont alors possibles: si le BTC chute à 30~000~euros (cas favorable), il n'a besoin que de 30~000~euros pour rembourser sa dette et gagne 10~000~euros; en revanche, si le BTC remonte à 50~000~euros (cas défavorable), il a besoin de 50~000~euros pour rembourser sa dette et perd 10~000~euros. Et si le cours remonte trop, sa position peut même être liquidée, ce qui lui fait perdre tout l'argent engagé dans son portefeuille."))
R.append(('chap98_intro_ia.tex', "si l'on ne dispose que de 4~000~euros sur mon compte,", "si l'on ne dispose que de 4~000~euros sur son compte,"))
R.append(('chap98_intro_ia.tex', "l'idée du SL est en effet de choisis en fonction", "l'idée du SL est en effet de choisir en fonction"))
R.append(('chap98_intro_ia.tex', "Supposons que j’achète 10~BTC (on dit que je suis \\emph{long} de 10~BTC) à 30~000~euros. Je parie donc sur une hausse du titre et souhaite par ailleurs m’autoriser une perte maximum de 5~\\%.",
          "Supposons qu'un \\emph{trader} achète 10~BTC (on dit qu'il est \\emph{long} de 10~BTC) à 30~000~euros. Il parie donc sur une hausse du titre et souhaite par ailleurs s'autoriser une perte maximale de 5~\\%."))
R.append(('chap98_intro_ia.tex', "Inversement, supposons que je vende à découvert 10~BTC (on dit que je suis \\emph{shorte} 10~BTC) à 30~000~euros. Je parie donc sur une baisse du titre et souhaite par ailleurs m’autoriser une perte maximum de 5~\\%.",
          "Inversement, supposons qu'il vende à découvert 10~BTC (on dit qu'il est \\emph{short} de 10~BTC) à 30~000~euros. Il parie donc sur une baisse du titre et souhaite par ailleurs s'autoriser une perte maximale de 5~\\%."))
R.append(('chap98_intro_ia.tex', "Mon SL sera donc fixé à", "Son SL sera donc fixé à"))
R.append(('chap98_intro_ia.tex', "après avoir initié une position à l’achat, je place dans le marché un ordre", "après avoir ouvert une position à l’achat, il place sur le marché un ordre"))
R.append(('chap98_intro_ia.tex', "après avoir initié une position à la vente, je place dans le marché un ordre", "après avoir ouvert une position à la vente, il place sur le marché un ordre"))
R.append(('chap98_intro_ia.tex', "j’aurais perdu $10\\times", "il perdra au plus $10\\times"))
R.append(('chap98_intro_ia.tex', "Ce qui compte, ce n'est pas tant ce que j'accepte de perdre, c'est si la perte que je ne souhaite pas dépasser est compatible avec la structure du marché.",
          "Ce qui compte, ce n'est pas tant la perte que l'on accepte de subir, c'est la compatibilité de ce seuil avec la structure du marché."))
R.append(('chap98_intro_ia.tex', "Si j'ai une stratégie d'investissement (horizon supérieur à trois mois), parier", "Pour une stratégie d'investissement (horizon supérieur à trois mois), parier"))
R.append(('chap98_intro_ia.tex', "pendant la durée de notre position relève du miracle.", "pendant toute la durée de la position relève du miracle."))
R.append(('chap98_intro_ia.tex', "Une question se pose alors: si je repère un signal alors que je suis déjà en position (dans notre cas, si on observe quatre bougies vertes successives ou plus), dois-je renforcer ma position en achetant une nouvelle unité, ou dois-je au contraire ne rien faire tant que je ne suis pas sorti de ma position en cours? Il convient alors de noter que, si j'achète une nouvelle unité alors que j'en ai déjà acheté une, je me retrouve avec une position \\emph{long} de deux unités: j'ai donc doublé mon exposition au risque.",
          "Une question se pose alors: si un signal apparaît alors que l'on est déjà en position (dans notre cas, si l'on observe quatre bougies vertes successives ou plus), faut-il renforcer la position en achetant une nouvelle unité, ou au contraire ne rien faire tant que la position en cours n'est pas soldée? Il convient alors de noter qu'en achetant une nouvelle unité alors qu'on en détient déjà une, on se retrouve avec une position \\emph{long} de deux unités: l'exposition au risque est donc doublée."))
R.append(('chap98_intro_ia.tex', "Imaginons que ma VaR à 99~\\%{} vaille 1200~dollars. Dans 1~\\%{} des cas, je perdrai donc sur une journée plus que 1200~dollars.",
          "Imaginons que la VaR à 99~\\%{} d'une stratégie vaille 1200~dollars. Dans 1~\\%{} des cas, la stratégie perdra donc plus de 1200~dollars sur une journée."))
R.append(('chap98_intro_ia.tex', "\\og si j'étais rentré au pire moment de la stratégie et sorti au pire moment, combien aurais-je perdu?\\fg",
          "\\og en entrant au pire moment de la stratégie et en sortant au pire moment, combien aurait-on perdu?\\fg"))
R.append(('chap98_intro_ia.tex', "\\og si j'étais rentré au meilleur moment de la stratégie et sorti au meilleur moment, combien aurais-je gagné?\\fg",
          "\\og en entrant au meilleur moment de la stratégie et en sortant au meilleur moment, combien aurait-on gagné?\\fg"))
R.append(('chap98_intro_ia.tex', "(on ne le commentera pas ces lignes et vous pouvez reprendre le code comme tel; essayez seulement de comprendre ce que fait chaque ligne, cela constituera un excellent entraînement pour faire de vous un futur \\og codeur\\fg)",
          "(on ne commentera pas ces lignes, qui peuvent être reprises telles quelles; comprendre ce que fait chacune d'elles constitue toutefois un excellent entraînement à la programmation)"))
