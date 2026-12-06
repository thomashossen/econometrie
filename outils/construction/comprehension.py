"""Points à retenir et questions de compréhension, par page du cours.

Chaque page : dict(retenir=[...], qcm=[(question, [options], indice_bonne_reponse, explication), ...]).
Formules entre \\( \\). Les questions vrai/faux ont pour options ['Vrai', 'Faux'].
"""
VF = ['Vrai', 'Faux']

P = {}

# =============================================================================
# Chapitre 1 — Prise de vue et rappels
# =============================================================================
P['1.1.1'] = dict(
    retenir=['L’économétrie naît comme discipline en 1930, avec la création de la Société d’économétrie (Frisch, Roos, Fisher).',
             'Ses modèles, notamment macroéconométriques, servent d’instruments de simulation et d’aide à la décision.',
             'La finance est l’un des domaines où elle a connu le plus fort essor.'],
    qcm=[('En quelle année la Société d’économétrie a-t-elle été créée ?', ['1900', '1930', '1950', '1971'], 1,
          'Elle est fondée en 1930 par Ragnar Frisch, Charles Roos et Irving Fisher.'),
         ('À quoi servent principalement les modèles macroéconométriques ?', ['À décrire l’activité économique pour simuler des politiques et aider à la décision', 'À remplacer la théorie économique', 'À collecter les données de la comptabilité nationale', 'À fixer les taux d’intérêt'], 0,
          'Ils décrivent l’activité économique et servent d’instrument de simulation, donc d’aide à la décision.')])
P['1.1.2'] = dict(
    retenir=['L’économétrie teste des modèles théoriques : il faut d’abord une hypothèse économique, exprimée sous une forme testable.',
             'Elle se distingue du data mining, qui cherche le meilleur modèle à partir des données sans fondement théorique.',
             'Exemple de forme testable : la consommation est une fonction affine du revenu, \\(C=a+bR\\) ; \\(b\\) est la propension marginale à consommer.'],
    qcm=[('Pour l’économètre, d’où vient la forme du modèle ?', ['Des données : on choisit la forme qui s’ajuste le mieux', 'De la théorie économique, que les données servent à tester', 'Du logiciel d’estimation', 'Du hasard'], 1,
          'Le modèle est posé a priori à partir de la théorie ; l’économétrie teste ensuite sa vraisemblance sur les données.'),
         ('Chercher le meilleur modèle sur les données sans aucun fondement théorique relève de l’économétrie.', VF, 1,
          'C’est la démarche du data mining (fouille de données), que le cours distingue explicitement de l’économétrie.'),
         ('Dans \\(C=a+bR\\), comment s’interprète \\(b\\) ?', ['La consommation incompressible', 'La propension marginale à consommer', 'Le taux d’épargne moyen', 'L’élasticité du revenu à la consommation'], 1,
          'Une hausse d’une unité de revenu augmente la consommation de \\(b\\) unités : c’est la propension marginale à consommer.')])
P['1.1.3'] = dict(
    retenir=['Coupe transversale : plusieurs individus observés à une même date.',
             'Série temporelle : une même grandeur observée à des dates successives.',
             'Données de panel : les mêmes individus observés à plusieurs dates.'],
    qcm=[('Les PIB annuels de chaque pays de l’Union européenne en 2020 forment :', ['une série temporelle', 'une coupe transversale', 'des données de panel', 'un échantillon apparié'], 1,
          'Plusieurs individus (les pays) à une même date : c’est une coupe transversale.'),
         ('Les PIB annuels de chaque pays de l’Union européenne entre 1992 et 2020 forment :', ['une série temporelle', 'une coupe transversale', 'des données de panel', 'des données qualitatives'], 2,
          'Les mêmes individus suivis au cours du temps : ce sont des données de panel.'),
         ('Dans une série temporelle, l’ordre des observations n’a pas d’importance.', VF, 1,
          'L’ordre est essentiel : c’est lui qui permet d’étudier la dynamique et l’autocorrélation.')])
P['1.1.4'] = dict(
    retenir=['Le cours suppose acquis le calcul matriciel, l’analyse (fonctions de plusieurs variables, optimisation) et les probabilités de base.',
             'Ces rappels ne sont pas évalués à l’examen, mais ils sont indispensables pour comprendre les démonstrations.'],
    qcm=[('Les rappels du chapitre 1 sont-ils évalués à l’examen ?', ['Oui, comme le reste du cours', 'Non, mais ils sont indispensables pour suivre les démonstrations', 'Seulement au CC2', 'Seulement en data mining'], 1,
          'Le chapitre 1 est supposé acquis : il n’est pas interrogé, mais tout le cours s’appuie dessus.')])
P['1.2.1'] = dict(
    retenir=['Le produit \\(\\textbf{AB}\\) existe si le nombre de colonnes de \\(\\textbf{A}\\) est égal au nombre de lignes de \\(\\textbf{B}\\) ; il n’est pas commutatif en général.',
             r"""On a \((\textbf{AB})^T=\textbf{B}^T\textbf{A}^T\) et \((\textbf{AB})^{-1}=\textbf{B}^{-1}\textbf{A}^{-1}\) (l’ordre s’inverse).""",
             'Une matrice carrée est inversible si, et seulement si, son déterminant est non nul.'],
    qcm=[('Si \\(\\textbf{A}\\) est de taille \\(2\\times 3\\) et \\(\\textbf{B}\\) de taille \\(3\\times 4\\), la taille de \\(\\textbf{AB}\\) est :', ['\\(3\\times 3\\)', '\\(2\\times 4\\)', '\\(4\\times 2\\)', 'le produit n’existe pas'], 1,
          'On garde le nombre de lignes de \\(\\textbf{A}\\) et le nombre de colonnes de \\(\\textbf{B}\\).'),
         ('Que vaut \\((\\textbf{AB})^T\\) ?', ['\\(\\textbf{A}^T\\textbf{B}^T\\)', '\\(\\textbf{B}^T\\textbf{A}^T\\)', '\\(\\textbf{AB}\\)', '\\(\\textbf{BA}\\)'], 1,
          'La transposée d’un produit est le produit des transposées dans l’ordre inverse.'),
         ('Pour deux matrices carrées de même taille, on a toujours \\(\\textbf{AB}=\\textbf{BA}\\).', VF, 1,
          'Le produit matriciel n’est pas commutatif en général.'),
         ('La matrice \\(\\textbf{X}^T\\textbf{X}\\) est toujours :', ['diagonale', 'symétrique', 'inversible', 'triangulaire'], 1,
          r"""On a \((\textbf{X}^T\textbf{X})^T=\textbf{X}^T\textbf{X}\). Elle n’est inversible que si \(\textbf{X}\) est de plein rang colonne.""")])
P['1.2.2'] = dict(
    retenir=['\\(\\lambda\\) est valeur propre de \\(\\textbf{A}\\) si \\(\\det(\\textbf{A}-\\lambda\\textbf{I})=0\\) ; les vecteurs propres associés sont les solutions non nulles de \\((\\textbf{A}-\\lambda\\textbf{I})\\textbf{u}=\\textbf{0}\\).',
             'Le déterminant est le produit des valeurs propres, la trace en est la somme (avec multiplicités).',
             'Une matrice symétrique réelle est diagonalisable dans une base orthonormée de vecteurs propres : c’est le cœur de l’ACP.'],
    qcm=[('Une matrice \\(2\\times 2\\) a pour trace 5 et pour déterminant 6. Ses valeurs propres sont :', ['1 et 6', '2 et 3', '−2 et −3', '5 et 6'], 1,
          'Ce sont les racines de \\(\\lambda^2-5\\lambda+6=(\\lambda-2)(\\lambda-3)\\).'),
         ('Une matrice symétrique réelle est toujours diagonalisable.', VF, 0,
          'C’est le théorème spectral ; on peut même choisir une base orthonormée de vecteurs propres.'),
         ('Une matrice qui admet 0 pour valeur propre est :', ['inversible', 'non inversible', 'symétrique', 'diagonale'], 1,
          'Son déterminant, produit des valeurs propres, est nul.')])
P['1.2.3'] = dict(
    retenir=['Le rang d’une matrice est la dimension de l’espace engendré par ses colonnes.',
             'Un produit scalaire permet de définir orthogonalité, norme et projection orthogonale.',
             'Une matrice symétrique est (semi-)définie positive si \\(\\textbf{u}^T\\textbf{A}\\textbf{u}\\geq 0\\) pour tout \\(\\textbf{u}\\) ; c’est le cas des matrices de variance-covariance.'],
    qcm=[('Une matrice \\(\\textbf{X}\\) de taille \\(n\\times(k+1)\\) dont les colonnes sont linéairement indépendantes est de rang :', ['\\(n\\)', '\\(k+1\\)', '\\(k\\)', '1'], 1,
          'Le rang est le nombre de colonnes linéairement indépendantes : ici toutes, soit \\(k+1\\).'),
         ('Toute matrice de variance-covariance est semi-définie positive.', VF, 0,
          'Pour tout vecteur \\(\\textbf{u}\\), \\(\\textbf{u}^T\\textbf{V}\\textbf{u}\\) est la variance de \\(\\textbf{u}^T\\textbf{X}\\), donc positive.')])
P['1.3.1'] = dict(
    retenir=['Une fonction affine \\(x\\mapsto a+bx\\) a une pente constante \\(b\\).',
             '\\(\\ln\\) et \\(\\exp\\) sont réciproques ; \\(\\ln(xy)=\\ln x+\\ln y\\).',
             'Au voisinage de 0, \\(\\ln(1+x)\\approx x\\) et \\(\\mathrm{e}^x\\approx 1+x\\) : c’est ce qui permet de lire les coefficients des modèles en logarithme comme des pourcentages.'],
    qcm=[('Pour \\(x\\) proche de 0, \\(\\ln(1+x)\\) est proche de :', ['\\(1\\)', '\\(x\\)', '\\(x^2\\)', '\\(\\mathrm{e}^x\\)'], 1,
          'C’est le développement limité à l’ordre 1 : \\(\\ln(1+x)=x+o(x)\\).'),
         (r"""La quantité \(\ln(a\,b^c)\) vaut :""", ['\\(\\ln a+c\\ln b\\)', '\\(c\\ln(ab)\\)', '\\(\\ln a\\times c\\ln b\\)', '\\(\\ln a-c\\ln b\\)'], 0,
          'Le logarithme transforme produits en sommes et puissances en facteurs.')])
P['1.3.2'] = dict(
    retenir=['La dérivée partielle par rapport à une variable se calcule en tenant les autres fixes.',
             'Le gradient rassemble les dérivées partielles premières ; la matrice hessienne, les dérivées secondes.',
             'Pour une fonction de classe \\(\\mathcal C^2\\), la hessienne est symétrique (théorème de Schwarz).'],
    qcm=[('Pour \\(f(x,y)=x^2y+3y\\), \\(\\frac{\\partial f}{\\partial x}\\) vaut :', ['\\(2xy\\)', '\\(x^2+3\\)', '\\(2x\\)', '\\(2xy+3\\)'], 0,
          'On dérive par rapport à \\(x\\), \\(y\\) étant fixé : \\(3y\\) est une constante.'),
         ('Pour une fonction de classe \\(\\mathcal C^2\\), les dérivées croisées \\(\\frac{\\partial^2 f}{\\partial x\\partial y}\\) et \\(\\frac{\\partial^2 f}{\\partial y\\partial x}\\) sont égales.', VF, 0,
          'C’est le théorème de Schwarz ; la hessienne est donc symétrique.')])
P['1.3.3'] = dict(
    retenir=['Condition du premier ordre : en un extremum intérieur, toutes les dérivées partielles s’annulent.',
             'Condition du second ordre (deux variables) : hessien positif et \\(\\partial^2 f/\\partial x^2>0\\) donne un minimum ; hessien négatif donne un point selle.',
             'Sous contrainte, on annule les dérivées du lagrangien \\(\\mathcal L=f-\\lambda g\\).'],
    qcm=[('En un point critique, le hessien est négatif. Il s’agit :', ['d’un minimum', 'd’un maximum', 'd’un point selle', 'on ne peut pas conclure'], 2,
          'Un hessien strictement négatif signale un point selle.'),
         ('En un point critique, le hessien est positif et \\(\\partial^2f/\\partial x^2<0\\). Il s’agit :', ['d’un minimum', 'd’un maximum', 'd’un point selle', 'on ne peut pas conclure'], 1,
          'Hessien positif : c’est un extremum ; la dérivée seconde négative en fait un maximum.'),
         ('La condition du premier ordre suffit à garantir un minimum.', VF, 1,
          'Elle repère des points critiques, qui peuvent être des minima, des maxima ou des points selles ; il faut la condition du second ordre.')])
P['1.3.4'] = dict(
    retenir=['Pour optimiser sous contraintes d’égalité, on introduit un multiplicateur par contrainte et on annule toutes les dérivées du lagrangien.',
             'Le multiplicateur mesure la sensibilité de l’optimum à un relâchement de la contrainte.',
             'Ce sera l’outil des moindres carrés sous contrainte et de l’ACP.'],
    qcm=[('Avec deux contraintes d’égalité, combien de multiplicateurs de Lagrange introduit-on ?', ['1', '2', 'autant que de variables', 'aucun'], 1,
          'Un multiplicateur par contrainte.'),
         ('Quelle méthode du cours repose sur une optimisation sous contrainte ?', ['Les moindres carrés ordinaires', 'Les moindres carrés sous contrainte', 'Le test de Durbin-Watson', 'Le calcul du R²'], 1,
          'Les MCC minimisent la somme des carrés des résidus sous des contraintes linéaires sur les coefficients.')])
P['1.4.1'] = dict(
    retenir=['Une variable aléatoire associe un nombre à chaque issue d’une expérience aléatoire.',
             'Sa loi est décrite par sa fonction de répartition \\(F(x)=\\mathbb P(X\\leq x)\\), et par une densité si elle est à densité.',
             'Deux variables sont indépendantes si la loi du couple est le produit des lois.'],
    qcm=[('Une fonction de répartition est toujours :', ['décroissante', 'croissante', 'dérivable', 'à valeurs dans \\(\\mathbb R\\)'], 1,
          'Elle est croissante, continue à droite, de limite 0 en \\(-\\infty\\) et 1 en \\(+\\infty\\).'),
         ('Si \\(X\\) et \\(Y\\) sont indépendantes, alors \\(\\textbf{Cov}(X,Y)=0\\).', VF, 0,
          'L’indépendance implique la nullité de la covariance (la réciproque est fausse en général).')])
P['1.4.2'] = dict(
    retenir=['L’espérance est linéaire : \\(\\mathbb E[aX+bY+c]=a\\mathbb E[X]+b\\mathbb E[Y]+c\\).',
             '\\(\\textbf{Var}(aX+bY)=a^2\\textbf{Var}(X)+b^2\\textbf{Var}(Y)+2ab\\,\\textbf{Cov}(X,Y)\\).',
             'Kœnig-Huygens : \\(\\textbf{Var}(X)=\\mathbb E[X^2]-\\mathbb E[X]^2\\) ; pour un vecteur, \\(\\textbf{Var}(\\textbf{AX})=\\textbf{A}\\,\\textbf{Var}(\\textbf{X})\\,\\textbf{A}^T\\).'],
    qcm=[('Que vaut \\(\\textbf{Var}(2X+3)\\) si \\(\\textbf{Var}(X)=5\\) ?', ['13', '10', '20', '23'], 2,
          'La constante ne change pas la variance et le facteur passe au carré : \\(4\\times 5=20\\).'),
         ('Une covariance nulle implique l’indépendance.', VF, 1,
          'Faux en général : une covariance nulle traduit seulement l’absence de liaison linéaire.'),
         ('Pour un vecteur aléatoire \\(\\textbf{X}\\) et une matrice constante \\(\\textbf{A}\\), \\(\\textbf{Var}(\\textbf{AX})\\) vaut :', ['\\(\\textbf{A}\\,\\textbf{Var}(\\textbf{X})\\)', '\\(\\textbf{A}^T\\textbf{Var}(\\textbf{X})\\textbf{A}\\)', '\\(\\textbf{A}\\,\\textbf{Var}(\\textbf{X})\\,\\textbf{A}^T\\)', '\\(\\textbf{A}^2\\textbf{Var}(\\textbf{X})\\)'], 2,
          'C’est la formule utilisée pour calculer la variance des estimateurs des MCO.')])
P['1.4.3'] = dict(
    retenir=['\\(X_n\\) converge en probabilité vers \\(X\\) si \\(\\mathbb P(|X_n-X|>\\varepsilon)\\to 0\\) pour tout \\(\\varepsilon>0\\).',
             'Loi des grands nombres : la moyenne empirique converge en probabilité vers l’espérance.',
             'Un estimateur sans biais dont la variance tend vers 0 est convergent.'],
    qcm=[('Selon la loi des grands nombres, la moyenne empirique d’observations i.i.d. converge vers :', ['0', 'la variance', 'l’espérance', 'la médiane'], 2,
          'Elle converge (en probabilité) vers l’espérance commune des observations.'),
         ('Un estimateur sans biais dont la variance tend vers 0 quand \\(n\\) augmente est convergent.', VF, 0,
          'Par l’inégalité de Bienaymé-Tchebychev, il converge en probabilité vers le paramètre.')])

# =============================================================================
# Chapitre 2 — Régression linéaire simple
# =============================================================================
P['2.1.1'] = dict(
    retenir=['On commence toujours par représenter le nuage de points : il suggère la forme de la relation.',
             'Le modèle \\(Y_i=a+bX_i+u_i\\) est un choix du modélisateur, justifié par la théorie et l’allure des données.',
             r"""Ici, \(a\) est la valeur moyenne de \(Y\) quand \(X=0\) ; \(b\) est la variation moyenne de \(Y\) pour une unité de \(X\) en plus."""],
    qcm=[('Dans \\(Y_i=a+bX_i+u_i\\) (salaire et années d’études), \\(b\\) s’interprète comme :', ['le salaire moyen sans scolarité', 'le gain moyen de salaire pour une année d’études de plus', 'le salaire minimum', 'la corrélation entre salaire et études'], 1,
          '\\(b=\\mathbb E[Y_i|X_i=k+1]-\\mathbb E[Y_i|X_i=k]\\).'),
         ('Une estimation négative de \\(a\\) dans le modèle salaire-études doit faire douter du modèle.', VF, 0,
          r"""Ici, \(a\) est le salaire moyen d’une personne sans scolarité : une valeur négative n’a pas de sens économique.""")])
P['2.1.2'] = dict(
    retenir=['Le modèle théorique \\(Y=a+bX+u\\) est inobservable ; on estime \\(\\widehat{Y}=\\widehat a+\\widehat bX\\).',
             'On minimise la somme des carrés des erreurs, plutôt que leur somme (compensations) ou la somme des valeurs absolues (non dérivable).',
             'L’erreur \\(u_i\\) est inobservable ; le résidu \\(\\widehat u_i=Y_i-\\widehat Y_i\\) est observable.'],
    qcm=[('Pourquoi ne pas minimiser simplement la somme des erreurs ?', ['Parce qu’elle est toujours nulle', 'Parce que les erreurs positives et négatives se compensent', 'Parce qu’elle n’est pas définie', 'Parce qu’elle est trop longue à calculer'], 1,
          'Une somme nulle peut cacher d’énormes erreurs de signes opposés.'),
         ('Pourquoi préférer les carrés aux valeurs absolues ?', ['Les carrés sont toujours plus petits', 'La fonction carré est dérivable, ce qui permet d’écrire des conditions du premier ordre', 'Les valeurs absolues donnent un biais', 'C’est imposé par Gauss-Markov'], 1,
          'La valeur absolue n’est pas dérivable en 0 ; le carré l’est et garde la propriété « nul si et seulement si chaque erreur est nulle ».'),
         ('Le résidu \\(\\widehat u_i\\) et l’erreur \\(u_i\\) sont la même chose.', VF, 1,
          'L’erreur est théorique et inobservée ; le résidu se calcule après estimation.')])
P['2.1.3'] = dict(
    retenir=['Hypothèses de Gauss-Markov du modèle simple : \\(\\mathbb E[u_i]=0\\) ; \\(\\mathbb E[u_iu_j]=0\\) pour \\(i\\neq j\\) ; \\(\\textbf{Var}(u_i)=\\sigma^2\\) (homoscédasticité).',
             '« Linéaire » signifie linéaire en les paramètres : \\(g(Y_i)=a+bf(X_i)+u_i\\) est un modèle linéaire simple.',
             'L’absence de corrélation des erreurs est souvent violée en séries temporelles ; l’homoscédasticité est l’hypothèse la moins souvent vérifiée.'],
    qcm=[('Le modèle \\(\\ln(Y_i)=a+b\\ln(X_i)+u_i\\) est-il un modèle linéaire simple ?', ['Non, car il contient des logarithmes', 'Oui, car il est linéaire en les paramètres \\(a\\) et \\(b\\)', 'Seulement si \\(b=1\\)', 'Seulement si \\(X>0\\) et \\(Y>0\\) n’est pas exigé'], 1,
          'La linéarité porte sur les paramètres ; les variables peuvent être transformées.'),
         ('Régresser la consommation sur le revenu pour des ménages très hétérogènes risque de violer :', ['l’absence d’erreur en moyenne', 'l’homoscédasticité', 'la linéarité', 'l’absence de multicolinéarité'], 1,
          'La dispersion de la consommation est bien plus grande pour les hauts revenus : la variance des erreurs n’est pas constante.'),
         ('Quelle hypothèse est typiquement violée quand on étudie la pollution jour après jour ?', ['\\(\\mathbb E[u_i]=0\\)', 'L’absence de corrélation entre les erreurs', 'La linéarité en les paramètres', 'La positivité de \\(X\\)'], 1,
          'Un pic de pollution persiste le lendemain : les erreurs de deux jours successifs sont corrélées.')])
P['2.2.1'] = dict(
    retenir=['Moyenne empirique \\(\\overline{\\textbf{X}}=\\frac1n\\sum X_i\\) ; variance empirique \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=\\frac1n\\sum(X_i-\\overline{\\textbf{X}})^2\\).',
             'Kœnig-Huygens empirique : \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=\\overline{\\textbf{X}^2}-\\overline{\\textbf{X}}^2\\) et \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=\\overline{\\textbf{XY}}-\\overline{\\textbf{X}}\\,\\overline{\\textbf{Y}}\\).',
             'Les écarts à la moyenne sont de somme nulle : \\(\\sum(X_i-\\overline{\\textbf{X}})=0\\).'],
    qcm=[('Si \\(\\overline{\\textbf{X}^2}=20\\) et \\(\\overline{\\textbf{X}}=4\\), la variance empirique vaut :', ['16', '4', '20', '24'], 1,
          'Kœnig-Huygens : \\(20-4^2=4\\).'),
         ('Que vaut \\(\\sum_{i=1}^n(X_i-\\overline{\\textbf{X}})\\) ?', ['\\(n\\overline{\\textbf{X}}\\)', '0', '\\(\\widetilde{\\textbf{Var}}(\\textbf{X})\\)', 'cela dépend des données'], 1,
          r"""On a \(\sum X_i-n\overline{\textbf{X}}=0\) par définition de la moyenne.""")])
P['2.2.2'] = dict(
    retenir=['\\(\\widehat b=\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})/\\widetilde{\\textbf{Var}}(\\textbf{X})\\) et \\(\\widehat a=\\overline{\\textbf{Y}}-\\widehat b\\,\\overline{\\textbf{X}}\\).',
             'On les obtient en annulant les deux dérivées partielles de la somme des carrés (équations normales), puis en vérifiant que le hessien est positif.',
             'Il faut que la série \\(\\textbf{X}\\) ne soit pas constante, sinon \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=0\\).'],
    qcm=[('Si \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=6\\) et \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=3\\), \\(\\widehat b\\) vaut :', ['18', '0,5', '2', '3'], 2,
          '\\(\\widehat b=6/3=2\\).'),
         ('Le signe de \\(\\widehat b\\) est toujours celui de la covariance entre \\(\\textbf{X}\\) et \\(\\textbf{Y}\\).', VF, 0,
          'La variance au dénominateur est strictement positive.'),
         ('Pourquoi calcule-t-on le hessien dans la démonstration ?', ['Pour trouver \\(\\widehat a\\)', 'Pour vérifier que le point critique est bien un minimum', 'Pour montrer que les estimateurs sont sans biais', 'Pour calculer le R²'], 1,
          'La condition du premier ordre donne un point critique ; le hessien positif (et \\(2n>0\\)) assure que c’est un minimum.'),
         ('Que se passe-t-il si toutes les observations ont le même \\(X_i\\) ?', ['\\(\\widehat b=0\\)', r"""\(\widehat b\) n’est pas défini""", '\\(\\widehat a=0\\)', 'rien de particulier'], 1,
          'La variance empirique de \\(\\textbf{X}\\) est nulle : on ne peut pas diviser.')])
P['2.2.3'] = dict(
    retenir=['\\(\\widehat a\\) et \\(\\widehat b\\) sont des estimateurs linéaires : combinaisons linéaires des \\(Y_i\\).',
             'La droite des MCO passe par le point moyen \\((\\overline{\\textbf{X}},\\overline{\\textbf{Y}})\\) ; la moyenne des \\(\\widehat Y_i\\) est \\(\\overline{\\textbf{Y}}\\).',
             'Les points d’abscisse éloignée de \\(\\overline{\\textbf{X}}\\) pèsent le plus sur la pente (points influents) ; ceux de fort résidu sont aberrants.'],
    qcm=[('La droite des MCO (modèle avec constante) passe toujours par :', ['l’origine', 'le point moyen', 'le premier point', 'le point le plus éloigné'], 1,
          '\\(\\widehat a+\\widehat b\\,\\overline{\\textbf{X}}=\\overline{\\textbf{Y}}\\).'),
         ('Un point dont l’abscisse est très éloignée de la moyenne est dit :', ['aberrant', 'influent', 'centré', 'résiduel'], 1,
          'Son poids \\(\\beta_i\\), proportionnel à \\(X_i-\\overline{\\textbf{X}}\\), est grand : il a un fort effet de levier.'),
         ('Un point aberrant est un point mal reproduit par le modèle, c’est-à-dire de résidu élevé en valeur absolue.', VF, 0,
          'C’est la définition du cours ; combiné à un fort levier, il déforme la pente.')])
P['2.3.1'] = dict(
    retenir=['Géométriquement, \\(\\widehat{\\textbf{Y}}\\) est la projection orthogonale de \\(\\textbf{Y}\\) sur le plan engendré par \\(\\textbf{1}\\) et \\(\\textbf{X}\\).',
             'Minimiser la somme des carrés revient à minimiser la distance euclidienne entre \\(\\textbf{Y}\\) et ce plan.',
             'Les deux points de vue, algébrique et géométrique, donnent les mêmes estimateurs.'],
    qcm=[('Dans \\(\\mathbb R^n\\), \\(\\widehat{\\textbf{Y}}\\) est :', ['la projection orthogonale de \\(\\textbf{Y}\\) sur le plan engendré par \\(\\textbf{1}\\) et \\(\\textbf{X}\\)', 'la projection de \\(\\textbf{X}\\) sur \\(\\textbf{Y}\\)', 'le vecteur des résidus', 'un vecteur quelconque du plan'], 0,
          'C’est le point du plan le plus proche de \\(\\textbf{Y}\\) au sens euclidien.'),
         ('Les points de vue algébrique et géométrique peuvent donner des estimateurs différents.', VF, 1,
          'Ils sont équivalents : minimiser la somme des carrés, c’est minimiser une distance euclidienne.')])
P['2.3.2'] = dict(
    retenir=['Les résidus sont orthogonaux à \\(\\textbf{1}\\) et à \\(\\textbf{X}\\) : \\(\\sum\\widehat u_i=0\\) et \\(\\sum X_i\\widehat u_i=0\\).',
             'Équation d’analyse de la variance (avec constante) : \\(\\text{SCT}=\\text{SCE}+\\text{SCR}\\).',
             r"""On a \(R^2=\text{SCE}/\text{SCT}=1-\text{SCR}/\text{SCT}\), compris entre 0 et 1."""],
    qcm=[('Dans un modèle avec constante, la somme des résidus des MCO vaut :', ['1', '0', '\\(\\text{SCR}\\)', 'cela dépend de l’échantillon'], 1,
          'Le résidu est orthogonal au vecteur \\(\\textbf{1}\\).'),
         ('Si \\(\\text{SCT}=200\\) et \\(\\text{SCR}=50\\), le \\(R^2\\) vaut :', ['0,25', '0,75', '4', '150'], 1,
          '\\(R^2=1-50/200=0{,}75\\).'),
         ('L’équation \\(\\text{SCT}=\\text{SCE}+\\text{SCR}\\) vaut aussi pour un modèle sans constante.', VF, 1,
          'Elle repose sur l’orthogonalité des résidus au vecteur \\(\\textbf{1}\\), qui n’est plus garantie sans constante.')])
P['2.3.3'] = dict(
    retenir=['Dans le modèle simple avec constante, et seulement dans ce cas, \\(R^2\\) est le carré du coefficient de corrélation linéaire entre \\(\\textbf{X}\\) et \\(\\textbf{Y}\\).',
             'Un \\(R^2\\) élevé mesure la qualité de l’ajustement, pas la causalité.',
             'Corrélation n’est pas causalité : une troisième variable peut expliquer les deux.'],
    qcm=[('Si \\(r=-0{,}8\\) dans un modèle simple, \\(R^2\\) vaut :', ['−0,64', '0,64', '0,8', '−0,8'], 1,
          '\\(R^2=r^2=0{,}64\\).'),
         ('Un \\(R^2\\) proche de 1 prouve que \\(X\\) cause \\(Y\\).', VF, 1,
          'Il mesure l’ajustement linéaire ; la causalité relève de la théorie et de la spécification.'),
         ('La relation \\(R^2=r^2\\) vaut dans un modèle linéaire multiple.', VF, 1,
          'Elle est propre au modèle simple avec constante.')])
P['2.4.1'] = dict(
    retenir=['Sous \\(\\mathbb E[u_i]=0\\) (et \\(X\\) déterministe), \\(\\mathbb E[\\widehat a]=a\\) et \\(\\mathbb E[\\widehat b]=b\\) : les MCO sont sans biais.',
             'La preuve écrit \\(\\widehat b=b+\\sum\\beta_iu_i\\), puis utilise la linéarité de l’espérance.',
             'Sans biais signifie « juste en moyenne sur les échantillons possibles », pas « juste sur l’échantillon ».'],
    qcm=[('Quelle hypothèse suffit à l’absence de biais des MCO ?', ['L’homoscédasticité', 'L’absence de corrélation des erreurs', 'L’absence d’erreur en moyenne \\(\\mathbb E[u_i]=0\\)', 'La normalité des erreurs'], 2,
          'La preuve n’utilise que la linéarité de l’espérance et \\(\\mathbb E[u_i]=0\\).'),
         ('Un estimateur sans biais donne la vraie valeur du paramètre sur chaque échantillon.', VF, 1,
          'C’est vrai en moyenne : son espérance est égale au paramètre.')])
P['2.4.2'] = dict(
    retenir=['\\(\\textbf{Var}(\\widehat b)=\\sigma^2/\\sum(X_i-\\overline{\\textbf{X}})^2=\\sigma^2/(n\\,\\widetilde{\\textbf{Var}}(\\textbf{X}))\\).',
             'La précision augmente avec \\(n\\) et avec la dispersion des \\(X_i\\) ; elle baisse quand \\(\\sigma^2\\) augmente.',
             'Le calcul utilise l’absence de corrélation des erreurs et l’homoscédasticité.'],
    qcm=[('Pour estimer la pente plus précisément, il vaut mieux des \\(X_i\\) :', ['très proches les uns des autres', 'très dispersés', 'tous égaux', 'centrés en 0'], 1,
          'La variance de \\(\\widehat b\\) est inversement proportionnelle à \\(\\sum(X_i-\\overline{\\textbf{X}})^2\\).'),
         ('Si l’on quadruple la taille de l’échantillon (même dispersion des \\(X\\)), l’écart-type de \\(\\widehat b\\) :', ['est divisé par 4', 'est divisé par 2', 'ne change pas', 'est multiplié par 2'], 1,
          'La variance est divisée par 4, donc l’écart-type par 2.'),
         ('Le calcul de \\(\\textbf{Var}(\\widehat b)\\) du cours utilise l’hypothèse d’homoscédasticité.', VF, 0,
          'Sans elle, la variance prend une autre forme (voir les MCG au chapitre 4).')])
P['2.4.3'] = dict(
    retenir=['Théorème de Gauss-Markov : sous les hypothèses de Gauss-Markov, les MCO sont BLUE.',
             'BLUE : de variance minimale parmi les estimateurs linéaires et sans biais.',
             'Le théorème ne dit rien des estimateurs non linéaires ou biaisés.'],
    qcm=[('Que signifie BLUE ?', ['Biaisé mais de variance minimale', 'Meilleur estimateur linéaire sans biais', 'Estimateur du maximum de vraisemblance', 'Estimateur convergent'], 1,
          'Best Linear Unbiased Estimator : variance minimale parmi les linéaires sans biais.'),
         ('Le théorème de Gauss-Markov exige la normalité des erreurs.', VF, 1,
          'Il ne requiert que les hypothèses sur les deux premiers moments des erreurs.'),
         ('Si l’homoscédasticité est violée, les MCO :', ['deviennent biaisés', 'restent sans biais mais ne sont plus de variance minimale', 'ne sont plus définis', 'restent BLUE'], 1,
          'L’absence de biais ne dépend que de \\(\\mathbb E[u_i]=0\\) ; c’est l’optimalité qui est perdue.')])
P['2.5.1'] = dict(
    retenir=[r"""Ici, \(\widehat{\sigma^2}=\text{SCR}/(n-2)\) est l’estimateur sans biais de \(\sigma^2\) dans le modèle simple.""",
             'On divise par \\(n-2\\) car deux paramètres ont été estimés (deux degrés de liberté perdus).',
             'Diviser par \\(n\\) donnerait un estimateur biaisé vers le bas.'],
    qcm=[(r"""Modèle simple, \(n=22\), \(\text{SCR}=40\). La quantité \(\widehat{\sigma^2}\) vaut :""", ['\\(40/22\\)', '2', '\\(40/21\\)', '20'], 1,
          '\\(40/(22-2)=2\\).'),
         ('Pourquoi diviser par \\(n-2\\) ?', ['Par convention', 'Pour obtenir un estimateur sans biais, deux paramètres ayant été estimés', 'Pour que \\(R^2\\) soit entre 0 et 1', 'Parce que les deux premiers résidus sont nuls'], 1,
          '\\(\\mathbb E[\\text{SCR}]=(n-2)\\sigma^2\\).')])
P['2.5.2'] = dict(
    retenir=['L’erreur-type \\(\\widehat\\sigma_{\\widehat b}\\) de \\(\\widehat b\\) est la racine carrée de \\(\\widehat{\\sigma^2}/\\sum(X_i-\\overline{\\textbf{X}})^2\\).',
             'On remplace \\(\\sigma^2\\), inconnu, par son estimateur sans biais.',
             'C’est elle qui figure dans les tables de régression et sert aux tests.'],
    qcm=[('Avec \\(\\widehat{\\sigma^2}=4\\) et \\(\\sum(X_i-\\overline{\\textbf{X}})^2=100\\), l’erreur-type de \\(\\widehat b\\) vaut :', ['0,04', '0,2', '25', '0,02'], 1,
          '\\(\\sqrt{4/100}=0{,}2\\).'),
         ('L’erreur-type mesure la précision de l’estimation du coefficient.', VF, 0,
          'C’est l’estimation de l’écart-type de l’estimateur.')])
P['2.5.3'] = dict(
    retenir=[r"""On a \(\mathbb E[\widehat u_i]=0\), mais les résidus n’ont pas tous la même variance et sont corrélés entre eux, même si les erreurs ne le sont pas.""",
             r"""On a \(\textbf{Var}(\widehat u_i)=\sigma^2(1-h_i)\), où \(h_i=1/n+(X_i-\overline{\textbf{X}})^2/\sum_j(X_j-\overline{\textbf{X}})^2\) : elle est plus faible pour les points influents."""],
    qcm=[('Les résidus héritent exactement des propriétés des erreurs (même variance, non corrélés).', VF, 1,
          'Les résidus sont liés par les contraintes d’orthogonalité : ils sont corrélés et de variances inégales.'),
         ('Pour un point très influent, la variance du résidu est :', ['plus grande', 'plus petite', 'la même', 'nulle'], 1,
          'La droite passe près de ce point ; le terme \\((X_i-\\overline{\\textbf{X}})^2\\) réduit la variance du résidu.')])
P['2.6.1'] = dict(
    retenir=['Sans constante, \\(\\widehat b=\\sum X_iY_i/\\sum X_i^2\\) : la droite passe par l’origine.',
             'L’équation d’analyse de la variance et l’interprétation habituelle du \\(R^2\\) ne tiennent plus.',
             'On ne retire la constante que si la théorie l’impose ; la garder ne coûte qu’un degré de liberté.'],
    qcm=[('Dans un modèle sans constante, \\(\\widehat b\\) vaut :', ['\\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})/\\widetilde{\\textbf{Var}}(\\textbf{X})\\)', '\\(\\sum X_iY_i/\\sum X_i^2\\)', '\\(\\overline{\\textbf{Y}}/\\overline{\\textbf{X}}\\)', '\\(\\sum Y_i/\\sum X_i\\)'], 1,
          'La condition du premier ordre donne \\(\\sum X_i(Y_i-bX_i)=0\\).'),
         ('Dans un modèle sans constante, la somme des résidus est toujours nulle.', VF, 1,
          'L’orthogonalité au vecteur \\(\\textbf{1}\\) n’est plus imposée par les équations normales.')])
P['2.6.2'] = dict(
    retenir=['Si \\(X\\) est multiplié par \\(c\\), la pente est divisée par \\(c\\) ; la constante ne change pas.',
             'Si \\(Y\\) est multiplié par \\(c\\), la pente et la constante sont multipliées par \\(c\\).',
             'Le \\(R^2\\) et les statistiques de Student sont invariants aux changements d’unités.'],
    qcm=[('On passe de \\(X\\) en euros à \\(X\\) en milliers d’euros. La pente estimée :', ['est divisée par 1000', 'est multipliée par 1000', 'ne change pas', 'change de signe'], 1,
          'Une unité de la nouvelle variable vaut 1000 unités de l’ancienne : l’effet est 1000 fois plus grand.'),
         ('Un changement d’unité de \\(Y\\) modifie le \\(R^2\\).', VF, 1,
          'SCE et SCT sont multipliés par le même facteur ; leur rapport est inchangé.')])
P['2.6.3'] = dict(
    retenir=['Niveau-niveau : \\(\\Delta Y=b\\,\\Delta X\\) ; log-log : \\(b\\) est une élasticité ; log-niveau : \\(100b\\) % par unité de \\(X\\) ; niveau-log : \\(b/100\\) unités de \\(Y\\) pour 1 % de \\(X\\).',
             'Un modèle non linéaire en les variables peut se linéariser par transformation (logarithmes, logistique).',
             'Le modèle logistique \\(\\ln\\frac{\\tau_{\\max}-\\tau_t}{\\tau_t-\\tau_{\\min}}=a+bt\\) se traite par les MCO sur la variable transformée.'],
    qcm=[('Dans \\(\\ln Y=a+0{,}8\\ln X\\), une hausse de 10 % de \\(X\\) fait varier \\(Y\\) d’environ :', ['0,8 %', '8 %', '80 %', '0,08 unité'], 1,
          'Le coefficient est une élasticité : \\(0{,}8\\times 10\\,\\%=8\\,\\%\\).'),
         ('Dans \\(\\ln Y=a+0{,}03X\\), une unité de \\(X\\) en plus fait varier \\(Y\\) d’environ :', ['0,03 %', '3 %', '0,03 unité', '30 %'], 1,
          'Modèle log-niveau : \\(100\\times 0{,}03=3\\,\\%\\).'),
         ('Dans \\(Y=a+5\\ln X\\), une hausse de 1 % de \\(X\\) fait varier \\(Y\\) d’environ :', ['5 unités', '0,05 unité', '5 %', '500 unités'], 1,
          'Modèle niveau-log : \\(\\Delta Y\\approx b\\times 0{,}01=0{,}05\\).'),
         ('Le modèle logistique peut être estimé par les MCO après transformation de la variable expliquée.', VF, 0,
          'La transformation \\(\\ln\\frac{\\tau_{\\max}-\\tau_t}{\\tau_t-\\tau_{\\min}}\\) le rend linéaire en \\(a\\) et \\(b\\).')])

# =============================================================================
# Chapitre 3 — Régression linéaire multiple
# =============================================================================
P['3.1.1'] = dict(
    retenir=['Omettre une variable pertinente corrélée aux régresseurs retenus biaise l’estimation de leurs coefficients.',
             'Le biais a le signe du produit (effet de la variable omise) × (corrélation entre variable omise et régresseur).',
             'D’où la nécessité de plusieurs variables explicatives.'],
    qcm=[('Le salaire dépend des études et de l’expérience, corrélées négativement. On régresse le salaire sur les études seules. L’effet des études est :', ['surestimé', 'sous-estimé', 'sans biais', 'impossible à estimer'], 1,
          'L’expérience a un effet positif et est corrélée négativement aux études : le biais est négatif.'),
         ('Omettre une variable non corrélée aux autres régresseurs crée un biais sur leurs coefficients.', VF, 1,
          'Sans corrélation avec les régresseurs retenus, l’omission n’entraîne pas de biais (mais augmente la variance des erreurs).')])
P['3.1.2'] = dict(
    retenir=['Modèle multiple : \\(Y_i=b_0+b_1X_{1,i}+\\cdots+b_kX_{k,i}+u_i\\), soit \\(\\textbf{Y}=\\textbf{Xb}+\\textbf{u}\\).',
             '\\(\\textbf{X}\\) est de taille \\(n\\times(k+1)\\), sa première colonne est le vecteur \\(\\textbf{1}\\).',
             'Mêmes hypothèses que dans le modèle simple : \\(\\mathbb E[\\textbf{u}]=\\textbf{0}\\), \\(\\textbf{Var}(\\textbf{u})=\\sigma^2\\textbf{I}_n\\).'],
    qcm=[('Avec \\(k=3\\) variables explicatives, une constante et \\(n=50\\) observations, \\(\\textbf{X}\\) est de taille :', ['\\(50\\times 3\\)', '\\(50\\times 4\\)', '\\(4\\times 50\\)', '\\(3\\times 50\\)'], 1,
          'Une colonne de 1 plus une colonne par variable explicative.'),
         ('Les hypothèses d’absence de corrélation et d’homoscédasticité s’écrivent ensemble \\(\\textbf{Var}(\\textbf{u})=\\sigma^2\\textbf{I}_n\\).', VF, 0,
          'Diagonale constante (homoscédasticité) et termes hors diagonale nuls (absence de corrélation).')])
P['3.1.3'] = dict(
    retenir=['Absence de multicolinéarité : aucune colonne de \\(\\textbf{X}\\) n’est combinaison linéaire des autres, soit \\(\\text{rang}(\\textbf{X})=k+1\\).',
             'Elle garantit que \\(\\textbf{X}^T\\textbf{X}\\) est inversible.',
             'Elle exige au moins autant d’observations que de paramètres : \\(n\\geq k+1\\).'],
    qcm=[('On introduit à la fois le revenu en euros et le revenu en centimes. Quelle hypothèse est violée ?', ['L’homoscédasticité', 'L’absence de multicolinéarité', 'L’absence d’erreur en moyenne', 'Aucune'], 1,
          'Une colonne est exactement proportionnelle à une autre : \\(\\textbf{X}\\) n’est plus de plein rang.'),
         ('On introduit une indicatrice « homme » et une indicatrice « femme » avec une constante. Que se passe-t-il ?', ['Rien', 'Multicolinéarité parfaite : leur somme est la colonne de 1', 'Hétéroscédasticité', 'Les coefficients sont plus précis'], 1,
          'C’est le piège des variables indicatrices : il faut retirer une modalité (ou la constante).')])
P['3.2.1'] = dict(
    retenir=['\\(\\widehat{\\textbf{b}}=(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\textbf{Y}\\).',
             'Équations normales : \\(\\textbf{X}^T\\textbf{X}\\,\\widehat{\\textbf{b}}=\\textbf{X}^T\\textbf{Y}\\).',
             'Le premier coefficient de \\(\\textbf{X}^T\\textbf{X}\\) vaut \\(n\\) ; les autres sont des sommes de produits des colonnes.'],
    qcm=[('Que vaut \\(\\widehat{\\textbf{b}}\\) ?', ['\\(\\textbf{X}^T\\textbf{Y}(\\textbf{X}^T\\textbf{X})^{-1}\\)', '\\((\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\textbf{Y}\\)', '\\((\\textbf{X}\\textbf{X}^T)^{-1}\\textbf{X}\\textbf{Y}\\)', '\\(\\textbf{X}^{-1}\\textbf{Y}\\)'], 1,
          'Formule à connaître par cœur ; \\(\\textbf{X}\\) n’est pas carrée, donc pas inversible.'),
         ('Le coefficient en haut à gauche de \\(\\textbf{X}^T\\textbf{X}\\) vaut :', ['\\(\\sum X_{1,i}\\)', '\\(n\\)', '1', '\\(k+1\\)'], 1,
          'C’est le produit scalaire de la colonne de 1 avec elle-même.'),
         ('Le coefficient de \\(\\textbf{X}^T\\textbf{X}\\) en ligne 1, colonne 2 vaut :', ['\\(\\sum X_{1,i}\\)', '\\(\\sum X_{1,i}^2\\)', '\\(n\\)', '\\(\\overline{\\textbf{X}}_1\\)'], 0,
          'Produit scalaire de la colonne de 1 et de la colonne \\(X_1\\).')])
P['3.2.2'] = dict(
    retenir=['\\(\\widehat{\\textbf{b}}\\) est linéaire en \\(\\textbf{Y}\\).',
             'Résidus orthogonaux aux colonnes de \\(\\textbf{X}\\) : \\(\\textbf{X}^T\\widehat{\\textbf{u}}=\\textbf{0}\\).',
             'Avec constante, \\(\\text{SCT}=\\text{SCE}+\\text{SCR}\\) et \\(R^2=\\text{SCE}/\\text{SCT}\\).'],
    qcm=[('Que vaut \\(\\textbf{X}^T\\widehat{\\textbf{u}}\\) ?', ['\\(\\textbf{Y}\\)', '\\(\\textbf{0}\\)', '\\(\\widehat{\\textbf{b}}\\)', '\\(\\text{SCR}\\)'], 1,
          'C’est l’orthogonalité des résidus aux régresseurs, conséquence des équations normales.'),
         ('Connaissant \\(\\text{SCE}=60\\) et \\(\\text{SCR}=40\\), \\(R^2\\) vaut :', ['0,4', '0,6', '1,5', '0,67'], 1,
          '\\(\\text{SCT}=100\\) et \\(R^2=60/100\\).')])
P['3.2.3'] = dict(
    retenir=['\\(\\textbf{P}=\\textbf{X}(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\) projette sur l’espace des colonnes : \\(\\widehat{\\textbf{Y}}=\\textbf{PY}\\).',
             '\\(\\textbf{M}=\\textbf{I}-\\textbf{P}\\) donne les résidus : \\(\\widehat{\\textbf{u}}=\\textbf{MY}=\\textbf{Mu}\\).',
             r"""On remarque que \(\textbf{P}\) et \(\textbf{M}\) sont symétriques et idempotentes ; les termes diagonaux de \(\textbf{P}\) mesurent l’influence des points."""],
    qcm=[('Une matrice idempotente vérifie :', ['\\(\\textbf{A}^T=\\textbf{A}\\)', '\\(\\textbf{A}^2=\\textbf{A}\\)', '\\(\\textbf{A}^{-1}=\\textbf{A}\\)', '\\(\\textbf{A}=\\textbf{I}\\)'], 1,
          'Projeter deux fois revient à projeter une fois.'),
         ('Que vaut \\(\\textbf{MX}\\) ?', ['\\(\\textbf{X}\\)', '\\(\\textbf{0}\\)', '\\(\\textbf{P}\\)', '\\(\\textbf{I}\\)'], 1,
          'Les colonnes de \\(\\textbf{X}\\) sont dans l’espace de projection : leur composante orthogonale est nulle.')])
P['3.3.1'] = dict(
    retenir=['\\(\\widehat{\\textbf{b}}=\\textbf{b}+(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\textbf{u}\\).',
             'Avec \\(\\mathbb E[\\textbf{u}]=\\textbf{0}\\), on obtient \\(\\mathbb E[\\widehat{\\textbf{b}}]=\\textbf{b}\\) : les MCO sont sans biais.'],
    qcm=[('Quelle écriture est la clé de la preuve d’absence de biais ?', ['\\(\\widehat{\\textbf{b}}=\\textbf{b}+(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\textbf{u}\\)', '\\(\\widehat{\\textbf{u}}=\\textbf{MY}\\)', '\\(R^2=1-\\text{SCR}/\\text{SCT}\\)', '\\(\\textbf{P}^2=\\textbf{P}\\)'], 0,
          'On remplace \\(\\textbf{Y}\\) par \\(\\textbf{Xb}+\\textbf{u}\\) dans la formule de \\(\\widehat{\\textbf{b}}\\), puis on prend l’espérance.'),
         ('L’absence de biais des MCO requiert l’homoscédasticité.', VF, 1,
          'Seule \\(\\mathbb E[\\textbf{u}]=\\textbf{0}\\) intervient.')])
P['3.3.2'] = dict(
    retenir=[r"""On a \(\textbf{Var}(\widehat{\textbf{b}})=\sigma^2(\textbf{X}^T\textbf{X})^{-1}\) sous homoscédasticité et absence de corrélation.""",
             'La variance de \\(\\widehat b_j\\) est le \\(j\\)-ième terme diagonal ; les covariances sont hors diagonale.',
             'Elle sert à la variance de combinaisons, par exemple \\(\\textbf{Var}(\\widehat b_1+\\widehat b_2)=\\textbf{Var}(\\widehat b_1)+\\textbf{Var}(\\widehat b_2)+2\\textbf{Cov}(\\widehat b_1,\\widehat b_2)\\).'],
    qcm=[(r"""La quantité \(\textbf{Var}(\widehat{\textbf{b}})\) vaut :""", ['\\(\\sigma^2\\textbf{X}^T\\textbf{X}\\)', '\\(\\sigma^2(\\textbf{X}^T\\textbf{X})^{-1}\\)', '\\(\\sigma^2\\textbf{I}\\)', '\\((\\textbf{X}^T\\textbf{X})^{-1}/\\sigma^2\\)'], 1,
          'On applique \\(\\textbf{Var}(\\textbf{Au})=\\textbf{A}\\,\\textbf{Var}(\\textbf{u})\\,\\textbf{A}^T\\) avec \\(\\textbf{A}=(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\).'),
         ('Pour tester \\(b_1+b_2=0\\), il suffit de connaître les variances de \\(\\widehat b_1\\) et \\(\\widehat b_2\\).', VF, 1,
          'Il faut aussi leur covariance, lue hors diagonale de la matrice de variance-covariance.')])
P['3.3.3'] = dict(
    retenir=['Théorème de Gauss-Markov (modèle multiple) : \\(\\widehat{\\textbf{b}}\\) est BLUE.',
             'Pour tout autre estimateur linéaire sans biais \\(\\widetilde{\\textbf{b}}\\), \\(\\textbf{Var}(\\widetilde{\\textbf{b}})-\\textbf{Var}(\\widehat{\\textbf{b}})\\) est semi-définie positive.'],
    qcm=[('Comparer deux matrices de variance-covariance : « \\(\\textbf{V}_1\\leq\\textbf{V}_2\\) » signifie :', ['chaque coefficient de \\(\\textbf{V}_1\\) est plus petit', r"""\(\textbf{V}_2-\textbf{V}_1\) est semi-définie positive""", '\\(\\det\\textbf{V}_1\\leq\\det\\textbf{V}_2\\)', 'les traces sont égales'], 1,
          'C’est l’ordre de Loewner ; en particulier, chaque variance de \\(\\textbf{V}_1\\) est plus petite.')])
P['3.4.1'] = dict(
    retenir=[r"""On remarque que \(\widehat{\sigma^2}=\text{SCR}/(n-k-1)\) est sans biais.""",
             'On perd autant de degrés de liberté que de paramètres estimés (\\(k+1\\)).'],
    qcm=[(r"""On a \(n=40\), \(k=3\) régresseurs plus une constante, \(\text{SCR}=72\). La quantité \(\widehat{\sigma^2}\) vaut :""", ['1,8', '2', '1,95', '2,4'], 1,
          '\\(72/(40-3-1)=72/36=2\\).'),
         ('Le dénominateur de \\(\\widehat{\\sigma^2}\\) est \\(n-k\\).', VF, 1,
          'C’est \\(n-k-1\\) : il y a \\(k+1\\) paramètres, constante comprise.')])
P['3.4.2'] = dict(
    retenir=['\\(\\widehat{\\textbf{Var}}(\\widehat{\\textbf{b}})=\\widehat{\\sigma^2}(\\textbf{X}^T\\textbf{X})^{-1}\\).',
             'L’erreur-type de \\(\\widehat b_j\\) est la racine du \\(j\\)-ième terme diagonal.'],
    qcm=[('Le 3e terme diagonal de \\((\\textbf{X}^T\\textbf{X})^{-1}\\) vaut 0,01 et \\(\\widehat{\\sigma^2}=4\\). L’erreur-type de \\(\\widehat b_2\\) vaut :', ['0,04', '0,2', '0,02', '2'], 1,
          'Les indices commencent à \\(b_0\\) : le 3e terme concerne \\(b_2\\) ; \\(\\sqrt{4\\times 0{,}01}=0{,}2\\).')])
P['3.4.3'] = dict(
    retenir=['\\(\\mathbb E[\\widehat{\\textbf{u}}]=\\textbf{0}\\) et \\(\\textbf{Var}(\\widehat{\\textbf{u}})=\\sigma^2\\textbf{M}\\).',
             'Les résidus sont corrélés et hétéroscédastiques même quand les erreurs ne le sont pas.'],
    qcm=[(r"""La quantité \(\textbf{Var}(\widehat{\textbf{u}})\) vaut :""", ['\\(\\sigma^2\\textbf{I}\\)', '\\(\\sigma^2\\textbf{M}\\)', '\\(\\sigma^2\\textbf{P}\\)', '\\(\\textbf{0}\\)'], 1,
          r"""On remarque que \(\widehat{\textbf{u}}=\textbf{Mu}\) et \(\textbf{M}\) est symétrique idempotente.""")])
P['3.5.1'] = dict(
    retenir=['Si \\(\\textbf{Var}(\\textbf{u})=\\sigma^2\\boldsymbol\\Omega\\), les MCO restent sans biais mais ne sont plus BLUE.',
             'MCG : \\(\\widehat{\\textbf{b}}_{\\text{MCG}}=(\\textbf{X}^T\\boldsymbol\\Omega^{-1}\\textbf{X})^{-1}\\textbf{X}^T\\boldsymbol\\Omega^{-1}\\textbf{Y}\\), BLUE.',
             'Cela revient aux MCO sur le modèle transformé par une matrice \\(\\textbf{A}\\) telle que \\(\\textbf{A}\\boldsymbol\\Omega\\textbf{A}^T=\\textbf{I}\\) (sphéricisation).'],
    qcm=[('Quand \\(\\boldsymbol\\Omega\\neq\\textbf{I}\\), les MCO sont :', ['biaisés', 'sans biais mais pas de variance minimale', 'BLUE', 'non définis'], 1,
          'L’absence de biais ne dépend que de \\(\\mathbb E[\\textbf{u}]=\\textbf{0}\\).'),
         ('Les MCG reviennent à appliquer les MCO à un modèle transformé dont les erreurs sont homoscédastiques et non corrélées.', VF, 0,
          'On multiplie le modèle par \\(\\textbf{A}\\) avec \\(\\textbf{A}\\boldsymbol\\Omega\\textbf{A}^T=\\textbf{I}\\).'),
         ('Si \\(\\boldsymbol\\Omega=\\textbf{I}\\), les MCG coïncident avec :', ['les MCC', 'les MCO', 'la régression ridge', 'les variables instrumentales'], 1,
          'La formule se réduit à \\((\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\textbf{Y}\\).')])
P['3.5.2'] = dict(
    retenir=['Hétéroscédasticité seule : \\(\\boldsymbol\\Omega\\) est diagonale ; les MCG deviennent les moindres carrés pondérés.',
             'On divise chaque observation par l’écart-type (relatif) de sa perturbation.',
             'Si \\(\\boldsymbol\\Omega\\) est inconnue, on l’estime d’abord : moindres carrés quasi-généralisés.'],
    qcm=[('On suppose \\(\\textbf{Var}(u_i)=\\sigma^2X_i^2\\). Pour se ramener à l’homoscédasticité, on divise l’équation par :', ['\\(X_i^2\\)', '\\(X_i\\)', '\\(\\sqrt{X_i}\\)', '\\(\\sigma^2\\)'], 1,
          '\\(\\textbf{Var}(u_i/X_i)=\\sigma^2\\).'),
         ('Données agrégées : la moyenne de \\(m_j\\) perturbations de variance \\(\\sigma^2\\) a pour variance :', ['\\(\\sigma^2\\)', '\\(\\sigma^2/m_j\\)', '\\(m_j\\sigma^2\\)', '\\(\\sigma^2/m_j^2\\)'], 1,
          'D’où une pondération par \\(\\sqrt{m_j}\\) : les groupes nombreux sont plus précis.'),
         ('Les MCQG utilisent une estimation de \\(\\boldsymbol\\Omega\\) faute de la connaître.', VF, 0,
          'On estime d’abord la structure de la variance, puis on applique les MCG avec cette estimation.')])
P['3.5.3'] = dict(
    retenir=['AR(1) : \\(u_t=\\rho u_{t-1}+v_t\\), \\(|\\rho|<1\\), \\(v_t\\) bruit blanc.',
             'Alors \\(\\textbf{Cov}(u_t,u_{t-h})=\\rho^h\\sigma_u^2\\) : la corrélation décroît avec l’écart.',
             'L’autocorrélation ne biaise pas les MCO mais fausse leurs variances, donc les tests.'],
    qcm=[('Dans un AR(1) avec \\(\\rho=0{,}5\\), la corrélation entre \\(u_t\\) et \\(u_{t-2}\\) vaut :', ['0,5', '0,25', '1', '0'], 1,
          '\\(\\rho^2=0{,}25\\).'),
         ('Avec des erreurs autocorrélées, les erreurs-types usuelles des MCO sont fiables.', VF, 1,
          'La formule \\(\\sigma^2(\\textbf{X}^T\\textbf{X})^{-1}\\) suppose l’absence de corrélation ; les tests sont faussés.'),
         ('Un bruit blanc est :', ['une suite de variables centrées, de même variance et non corrélées', 'une suite constante', 'un processus AR(1) avec \\(\\rho=1\\)', 'une suite de variables normales corrélées'], 0,
          'C’est la définition du cours.')])
P['3.6.1'] = dict(
    retenir=['Quasi-multicolinéarité : des régresseurs fortement corrélés entre eux.',
             'Symptômes : erreurs-types élevées, coefficients instables et parfois de signe inattendu, \\(R^2\\) élevé mais peu de coefficients significatifs.',
             'Solutions : ajouter de l’information (contraintes, observations) ou accepter un biais (ridge).'],
    qcm=[('Quel est le symptôme typique de la quasi-multicolinéarité ?', ['Un \\(R^2\\) faible et des coefficients très significatifs', 'Un \\(R^2\\) élevé mais des coefficients peu significatifs', 'Des résidus non centrés', 'Un \\(DW\\) proche de 0'], 1,
          'Le modèle explique bien \\(Y\\) mais ne parvient pas à séparer l’effet de chaque régresseur.'),
         ('La quasi-multicolinéarité biaise les estimateurs des MCO.', VF, 1,
          'Ils restent sans biais ; c’est leur variance qui explose.')])
P['3.6.2'] = dict(
    retenir=['Les MCC minimisent la somme des carrés sous des contraintes \\(\\textbf{Rb}=\\textbf{r}\\).',
             'Si les contraintes sont vraies, les MCC sont sans biais et plus précis que les MCO.',
             'Si elles sont fausses, les MCC sont biaisés.'],
    qcm=[('On impose \\(b_1+b_2=1\\) (rendements constants). Si cette contrainte est vraie, l’estimateur contraint est :', ['biaisé', 'sans biais et plus précis', 'moins précis', 'identique aux MCO'], 1,
          'L’information ajoutée réduit la variance sans créer de biais.'),
         ('Une contrainte fausse imposée aux MCC rend l’estimateur biaisé.', VF, 0,
          'On force les coefficients vers des valeurs qui ne sont pas les vraies.')])
P['3.6.3'] = dict(
    retenir=['Ridge : \\(\\widehat{\\textbf{b}}_\\lambda=(\\textbf{X}^T\\textbf{X}+\\lambda\\textbf{I})^{-1}\\textbf{X}^T\\textbf{Y}\\), \\(\\lambda>0\\).',
             'Il est biaisé mais de variance plus faible : arbitrage biais-variance.',
             'On standardise les régresseurs au préalable, et \\(\\lambda\\) se choisit par validation.'],
    qcm=[('Quand \\(\\lambda\\) augmente, les coefficients ridge :', ['s’éloignent de 0', 'se rapprochent de 0', 'ne changent pas', 'changent de signe'], 1,
          'La pénalité rétrécit les coefficients vers 0.'),
         ('La régression ridge est sans biais.', VF, 1,
          'Elle accepte un biais en échange d’une variance plus faible.'),
         ('Avec \\(\\lambda=0\\), on retrouve :', ['les MCG', 'les MCO', 'les MCC', 'un estimateur nul'], 1,
          'La formule se réduit à celle des MCO.')])
P['3.7.1'] = dict(
    retenir=['Sans constante, l’hyperplan passe par l’origine ; les résidus ne sont plus de somme nulle.',
             'Le \\(R^2\\) usuel n’est plus interprétable ; on ne retire la constante que si la théorie l’impose.'],
    qcm=[('Retirer la constante quand elle est non nulle :', ['ne change rien', 'biaise les coefficients des autres régresseurs', 'augmente toujours le \\(R^2\\)', 'réduit l’hétéroscédasticité'], 1,
          'Le modèle est mal spécifié : l’erreur n’est plus centrée.')])
P['3.7.2'] = dict(
    retenir=['Effet marginal de \\(X_j\\) : \\(\\partial Y/\\partial X_j\\), les autres régresseurs fixés (« toutes choses égales par ailleurs »).',
             'Modèle quadratique \\(b_1X+b_2X^2\\) : effet \\(b_1+2b_2X\\), qui s’annule en \\(X^*=-b_1/(2b_2)\\).',
             'Élasticité évaluée aux moyennes : \\(\\widehat b_j\\,\\overline{\\textbf{X}}_j/\\overline{\\textbf{Y}}\\) dans un modèle en niveau.'],
    qcm=[('Dans \\(Y=10+4X-0{,}2X^2\\), l’effet marginal de \\(X\\) en \\(X=5\\) vaut :', ['4', '2', '3', '−1'], 1,
          '\\(4-2\\times 0{,}2\\times 5=2\\).'),
         ('Dans ce même modèle, l’effet marginal s’annule en :', ['\\(X=5\\)', '\\(X=10\\)', '\\(X=20\\)', '\\(X=2\\)'], 1,
          '\\(X^*=4/(2\\times 0{,}2)=10\\).'),
         ('Dans un modèle en niveau, \\(\\widehat b=2\\), \\(\\overline{\\textbf{X}}=50\\), \\(\\overline{\\textbf{Y}}=200\\). L’élasticité aux moyennes vaut :', ['2', '0,5', '0,25', '4'], 1,
          '\\(2\\times 50/200=0{,}5\\).')])
P['3.7.3'] = dict(
    retenir=['Ajouter un régresseur ne fait jamais baisser le \\(R^2\\) (inflation du \\(R^2\\)).',
             r"""Le coefficient \(\overline R^2=1-(1-R^2)\frac{n-1}{n-k-1}\) pénalise le nombre de régresseurs et peut baisser.""",
             'On compare des modèles de même variable expliquée avec \\(\\overline R^2\\), pas avec \\(R^2\\).'],
    qcm=[('On ajoute une variable sans aucun rapport avec \\(Y\\). Le \\(R^2\\) :', ['baisse', 'ne baisse pas', 'devient nul', 'devient négatif'], 1,
          'Le \\(R^2\\) ne peut que rester stable ou augmenter quand on ajoute un régresseur.'),
         ('Le \\(R^2\\) ajusté peut baisser quand on ajoute une variable.', VF, 0,
          'Il pénalise la perte d’un degré de liberté.'),
         (r"""On a \(n=21\), \(k=4\) et \(R^2=0{,}6\). Le coefficient \(\overline R^2\) vaut :""", ['0,6', '0,5', '0,55', '0,4'], 1,
          '\\(1-0{,}4\\times 20/16=0{,}5\\).')])
P['3.8.1'] = dict(
    retenir=['Une indicatrice décale la constante : son coefficient est l’écart moyen entre les deux groupes, toutes choses égales par ailleurs.',
             'Avec \\(m\\) modalités, on introduit \\(m-1\\) indicatrices (une modalité de référence).',
             'Le produit indicatrice × variable continue (interaction) fait varier la pente selon le groupe.'],
    qcm=[('Dans \\(\\text{salaire}=b_0+b_1\\,\\text{études}+b_2\\,\\text{urbain}\\), \\(b_2\\) mesure :', ['l’effet d’une année d’études en ville', 'l’écart de salaire moyen entre urbains et ruraux à études égales', 'le salaire moyen en ville', 'la part des urbains'], 1,
          'L’indicatrice décale la droite pour le groupe urbain.'),
         ('Une variable « région » à 4 modalités, avec constante, s’introduit avec combien d’indicatrices ?', ['4', '3', '1', '2'], 1,
          'Une modalité sert de référence, sinon multicolinéarité parfaite.'),
         ('Avec une interaction \\(b_3\\,\\text{études}\\times\\text{urbain}\\), l’effet d’une année d’études en ville vaut :', ['\\(b_1\\)', '\\(b_1+b_3\\)', '\\(b_3\\)', '\\(b_1b_3\\)'], 1,
          'La pente est \\(b_1\\) pour les ruraux et \\(b_1+b_3\\) pour les urbains.')])
P['3.8.2'] = dict(
    retenir=['Diff-in-diff : on compare l’évolution d’un groupe traité à celle d’un groupe témoin.',
             'L’effet du traitement est le coefficient de l’interaction traité × après.',
             'Hypothèse clé : en l’absence de traitement, les deux groupes auraient évolué parallèlement.'],
    qcm=[('Dans \\(Y=b_0+b_1T+b_2A+b_3TA+u\\) (T : traité, A : après), l’effet du traitement est :', ['\\(b_1\\)', '\\(b_2\\)', '\\(b_3\\)', '\\(b_1+b_2\\)'], 2,
          'C’est la différence des différences : (traités après − traités avant) − (témoins après − témoins avant).'),
         ('L’hypothèse des tendances parallèles est indispensable au diff-in-diff.', VF, 0,
          'Sans elle, l’écart d’évolution ne peut être attribué au traitement.')])
P['3.8.3'] = dict(
    retenir=['Modèle de probabilité linéaire : \\(Y\\in\\{0,1\\}\\) et \\(\\mathbb E[Y|X]=\\mathbb P(Y=1|X)=b_0+b_1X\\).',
             'Le coefficient est une variation de probabilité.',
             'Limites : probabilités estimées hors de [0, 1] et hétéroscédasticité inévitable ; d’où le modèle logit.'],
    qcm=[('Dans un modèle de probabilité linéaire, \\(\\widehat b_1=0{,}05\\) signifie :', ['la probabilité augmente de 5 points pour une unité de \\(X\\)', 'la probabilité vaut 5 %', 'le rapport de cotes vaut 0,05', 'rien d’interprétable'], 0,
          'Le coefficient est l’effet marginal sur la probabilité.'),
         ('Le modèle de probabilité linéaire garantit des probabilités estimées entre 0 et 1.', VF, 1,
          'C’est sa principale limite : rien n’empêche \\(\\widehat b_0+\\widehat b_1X\\) de sortir de [0, 1].'),
         ('Pourquoi le modèle de probabilité linéaire est-il hétéroscédastique ?', ['Parce que \\(\\textbf{Var}(Y|X)=p(1-p)\\) dépend de \\(X\\)', 'Parce que \\(n\\) est petit', 'Parce que \\(Y\\) est continue', 'Il ne l’est pas'], 0,
          'La variance d’une variable de Bernoulli dépend de sa probabilité, donc de \\(X\\).')])

# =============================================================================
# Chapitre 4 — Tests statistiques
# =============================================================================
P['4.1.1'] = dict(
    retenir=['Si \\(X\\sim\\mathcal N(\\mu,\\sigma^2)\\), alors \\((X-\\mu)/\\sigma\\sim\\mathcal N(0,1)\\).',
             'Une combinaison linéaire de variables normales indépendantes est normale (stabilité).',
             'Pour un vecteur gaussien, covariance nulle équivaut à indépendance.'],
    qcm=[(r"""Pour \(U\sim\mathcal N(0,1)\), la probabilité \(\mathbb P(U\leq 1{,}96)\) vaut environ :""", ['0,90', '0,95', '0,975', '0,99'], 2,
          '1,96 est le quantile d’ordre 0,975 : c’est la valeur critique du test bilatéral à 5 %.'),
         ('Pour un vecteur gaussien, deux composantes non corrélées sont indépendantes.', VF, 0,
          'C’est une propriété propre aux vecteurs gaussiens.'),
         ('Que dit le théorème central limite ?', ['La moyenne empirique standardisée tend en loi vers \\(\\mathcal N(0,1)\\)', 'Toute variable est normale', 'La variance tend vers 0', 'La moyenne converge vers 0'], 0,
          'Quelle que soit la loi (de variance finie), la moyenne standardisée est approximativement normale pour \\(n\\) grand.')])
P['4.1.2'] = dict(
    retenir=['Si les perturbations sont normales, \\(\\widehat{\\textbf{b}}\\sim\\mathcal N(\\textbf{b},\\sigma^2(\\textbf{X}^T\\textbf{X})^{-1})\\).',
             'Les résidus sont aussi normaux, et \\(\\widehat{\\textbf{b}}\\) est indépendant de \\(\\widehat{\\textbf{u}}\\).',
             'Gauss-Markov étendu = Gauss-Markov + normalité des perturbations.'],
    qcm=[('Sous normalité des perturbations, \\(\\widehat b_j\\) suit :', ['une loi de Student', 'une loi normale', 'une loi du \\(\\chi^2\\)', 'une loi de Fisher'], 1,
          'C’est une combinaison linéaire des \\(u_i\\), normales.'),
         ('Dans le cadre de Gauss-Markov étendu, \\(\\widehat{\\textbf{b}}\\) et les résidus sont indépendants.', VF, 0,
          'C’est ce qui permet de construire la statistique de Student.')])
P['4.1.3'] = dict(
    retenir=['Un test oppose \\((H_0)\\) à \\((H_1)\\) ; on rejette \\((H_0)\\) si la statistique tombe dans la région de rejet.',
             'Le risque de première espèce \\(\\alpha\\) est la probabilité de rejeter \\((H_0)\\) à tort.',
             'Ne pas rejeter \\((H_0)\\) ne prouve pas qu’elle est vraie. Pour la normalité des résidus, le cours utilise les tests de Shapiro-Wilk et de Kolmogorov-Smirnov.'],
    qcm=[('Le risque de première espèce est la probabilité :', ['de ne pas rejeter \\((H_0)\\) alors qu’elle est fausse', 'de rejeter \\((H_0)\\) alors qu’elle est vraie', 'que \\((H_0)\\) soit vraie', 'que \\((H_1)\\) soit vraie'], 1,
          'On le fixe à l’avance, souvent à 5 %.'),
         ('Ne pas rejeter \\((H_0)\\) prouve qu’elle est vraie.', VF, 1,
          'Cela signifie seulement que les données ne la contredisent pas assez.'),
         ('Une p-value de 0,03 conduit, au niveau 5 % :', ['à rejeter \\((H_0)\\)', 'à ne pas rejeter \\((H_0)\\)', 'à accepter \\((H_1)\\) au niveau 1 %', 'à recommencer le test'], 0,
          '0,03 est inférieure à 0,05.')])
P['4.2.1'] = dict(
    retenir=['La somme des carrés de \\(p\\) normales centrées réduites indépendantes suit un \\(\\chi^2(p)\\).',
             'Sous Gauss-Markov étendu, \\((n-k-1)\\widehat{\\sigma^2}/\\sigma^2\\sim\\chi^2(n-k-1)\\).'],
    qcm=[(r"""Si \(Z_1,\ldots,Z_5\) sont i.i.d. de loi \(\mathcal N(0,1)\), la somme \(\sum Z_i^2\) suit :""", ['\\(\\mathcal N(0,5)\\)', '\\(\\chi^2(5)\\)', '\\(t(5)\\)', '\\(\\mathcal F(1,5)\\)'], 1,
          'C’est la définition du \\(\\chi^2\\) à 5 degrés de liberté.'),
         ('L’espérance d’un \\(\\chi^2(p)\\) vaut :', ['1', '\\(p\\)', '\\(2p\\)', '\\(p^2\\)'], 1,
          'Chaque \\(Z_i^2\\) est d’espérance 1.')])
P['4.2.2'] = dict(
    retenir=[r"""On remarque que \(\widehat t=(\widehat b_j-b_j)/\widehat\sigma_{\widehat b_j}\) suit une loi de Student à \(n-k-1\) degrés de liberté.""",
             'Significativité : on teste \\(b_j=0\\) ; bilatéral à 5 %, on rejette si \\(|\\widehat t|>t_{0{,}975}(n-k-1)\\).',
             'Intervalle de confiance : \\(\\widehat b_j\\pm t_{\\alpha/2}\\,\\widehat\\sigma_{\\widehat b_j}\\) ; il contient \\(b_j^0\\) si et seulement si on ne rejette pas \\(b_j=b_j^0\\).'],
    qcm=[(r"""On a \(\widehat b_1=0{,}6\), erreur-type 0,2, 60 degrés de liberté. La statistique de significativité vaut :""", ['0,12', '3', '0,6', '1,96'], 1,
          r"""On a \(0{,}6/0{,}2=3\), supérieur à 2 environ : \(b_1\) est significatif à 5 %."""),
         ('Pour \\((H_1):b_1>0\\), la région de rejet est :', ['\\(|\\widehat t|>t_{0{,}975}\\)', '\\(\\widehat t>t_{0{,}95}\\)', '\\(\\widehat t<t_{0{,}05}\\)', '\\(\\widehat t>t_{0{,}975}\\)'], 1,
          'Test unilatéral à droite : tout le risque \\(\\alpha\\) est à droite.'),
         ('L’intervalle de confiance à 95 % de \\(b_1\\) est \\([0{,}1;0{,}9]\\). Au niveau 5 % (bilatéral) :', ['on rejette \\(b_1=0\\)', 'on ne rejette pas \\(b_1=0\\)', 'on rejette \\(b_1=0{,}5\\)', 'on ne peut pas conclure'], 0,
          '0 n’appartient pas à l’intervalle.'),
         ('Quand le nombre de degrés de liberté devient grand, la loi de Student se rapproche de :', ['la loi du \\(\\chi^2\\)', 'la loi normale centrée réduite', 'la loi de Fisher', 'la loi uniforme'], 1,
          'D’où la valeur critique 1,96 pour les grands échantillons.')])
P['4.2.3'] = dict(
    retenir=['Test de \\(q\\) contraintes : \\(F=\\frac{(\\text{SCR}_c-\\text{SCR})/q}{\\text{SCR}/(n-k-1)}\\sim\\mathcal F(q,n-k-1)\\) sous \\((H_0)\\).',
             'Significativité globale (\\(b_1=\\cdots=b_k=0\\)) : \\(F=\\frac{R^2/k}{(1-R^2)/(n-k-1)}\\).',
             'On rejette si \\(F\\) dépasse le quantile de Fisher ; le test de Chow en est une application.'],
    qcm=[('Pour une seule contrainte, le test de Fisher équivaut :', ['au test de Durbin-Watson', 'au test de Student bilatéral (\\(F=t^2\\))', 'au test de White', 'à rien'], 1,
          'Un \\(\\mathcal F(1,m)\\) est le carré d’un \\(t(m)\\).'),
         (r"""On a \(R^2=0{,}5\), \(k=2\), \(n=43\). La statistique de significativité globale vaut :""", ['20', '10', '0,5', '40'], 0,
          '\\(F=(0{,}5/2)/(0{,}5/40)=20\\).'),
         ('Dans le test de Fisher, \\(\\text{SCR}_c\\) est toujours :', ['inférieure à \\(\\text{SCR}\\)', 'supérieure ou égale à \\(\\text{SCR}\\)', 'égale à \\(\\text{SCR}\\)', 'nulle'], 1,
          'Imposer des contraintes ne peut pas améliorer l’ajustement.'),
         ('Le test de Chow teste :', ['l’autocorrélation', 'l’égalité des coefficients entre deux sous-échantillons', 'la normalité', 'l’hétéroscédasticité'], 1,
          'Modèle contraint : un seul jeu de coefficients ; non contraint : un jeu par sous-échantillon.')])
P['4.3.1'] = dict(
    retenir=['Durbin-Watson teste l’autocorrélation d’ordre 1 ; \\(DW\\approx 2(1-\\widehat\\rho)\\), compris entre 0 et 4.',
             r"""Statistique \(DW\) proche de 2 : pas d’autocorrélation ; proche de 0 : autocorrélation positive ; proche de 4 : négative.""",
             'Il existe une zone d’incertitude entre \\(d_L\\) et \\(d_U\\) ; le test n’est pas valable avec la variable expliquée retardée (on utilise alors le test de Durbin).'],
    qcm=[('\\(DW=0{,}6\\) suggère :', ['une autocorrélation positive', 'une autocorrélation négative', 'l’absence d’autocorrélation', 'de l’hétéroscédasticité'], 0,
          '\\(\\widehat\\rho\\approx 1-0{,}6/2=0{,}7\\).'),
         ('Le test de Durbin-Watson détecte une autocorrélation d’ordre 3.', VF, 1,
          'Il ne concerne que l’ordre 1 ; pour des ordres supérieurs, on utilise Box-Pierce, Ljung-Box ou Breusch-Godfrey.'),
         ('Si le modèle contient \\(Y_{t-1}\\) comme régresseur, on utilise :', ['Durbin-Watson', 'le test de Durbin', 'le test de White', 'le test de Chow'], 1,
          'La statistique de Durbin-Watson est alors biaisée vers 2.')])
P['4.3.2'] = dict(
    retenir=['Box-Pierce et Ljung-Box testent la nullité jointe des autocorrélations jusqu’à l’ordre \\(p\\) ; ils suivent un \\(\\chi^2(p)\\) sous \\((H_0)\\).',
             'Ljung-Box corrige Box-Pierce pour les petits échantillons.',
             'Breusch-Godfrey régresse les résidus sur les régresseurs et leurs retards.'],
    qcm=[('Sous \\((H_0)\\), la statistique de Ljung-Box à l’ordre \\(p\\) suit :', ['\\(\\mathcal N(0,1)\\)', '\\(\\chi^2(p)\\)', '\\(t(p)\\)', '\\(\\mathcal F(p,n)\\)'], 1,
          'C’est une somme pondérée de \\(p\\) carrés d’autocorrélations approximativement normales.'),
         ('Ljung-Box améliore Box-Pierce pour les petits échantillons.', VF, 0,
          'Sa pondération corrige le comportement de Box-Pierce quand \\(n\\) est petit.')])
P['4.3.3'] = dict(
    retenir=['On régresse \\(\\widehat u_t\\) sur les régresseurs et \\(\\widehat u_{t-1},\\ldots,\\widehat u_{t-p}\\), puis on teste par Fisher la nullité jointe des coefficients des résidus retardés.'],
    qcm=[('Pour détecter une autocorrélation d’ordre 2 avec un test de Fisher, on teste la nullité :', ['de la constante', 'des coefficients de \\(\\widehat u_{t-1}\\) et \\(\\widehat u_{t-2}\\)', 'de tous les coefficients', 'du \\(R^2\\)'], 1,
          'Il y a deux contraintes, donc \\(q=2\\).')])
P['4.4.1'] = dict(
    retenir=['Goldfeld-Quandt : on ordonne les observations selon la variable suspecte, on retire les observations centrales, on estime sur les deux sous-échantillons.',
             'On compare les variances résiduelles par un test de Fisher.'],
    qcm=[('Le test de Goldfeld-Quandt compare :', ['deux moyennes', 'les variances résiduelles de deux sous-échantillons', 'deux \\(R^2\\)', 'deux autocorrélations'], 1,
          'Leur rapport suit une loi de Fisher sous homoscédasticité.'),
         ('Pour Goldfeld-Quandt, on ordonne d’abord les observations selon la variable soupçonnée d’influencer la variance.', VF, 0,
          'C’est la condition pour que les deux sous-échantillons aient des variances différentes en cas d’hétéroscédasticité.')])
P['4.4.2'] = dict(
    retenir=['Breusch-Pagan : on régresse \\(\\widehat u_i^2\\) sur des variables susceptibles d’expliquer la variance.',
             'Statistique \\(nR^2\\) de cette régression auxiliaire, \\(\\chi^2\\) sous \\((H_0)\\) ; ou test de Fisher de significativité globale.'],
    qcm=[('Dans le test de Breusch-Pagan, la variable expliquée de la régression auxiliaire est :', ['\\(Y_i\\)', '\\(\\widehat u_i\\)', '\\(\\widehat u_i^2\\)', '\\(\\widehat Y_i\\)'], 2,
          'On cherche à expliquer la variance, donc les carrés des résidus.')])
P['4.4.3'] = dict(
    retenir=['White : régression de \\(\\widehat u_i^2\\) sur les régresseurs, leurs carrés et leurs produits croisés.',
             'Il ne suppose pas de forme particulière d’hétéroscédasticité ; \\(nR^2\\sim\\chi^2\\) sous \\((H_0)\\).'],
    qcm=[('Avec deux régresseurs \\(X_1,X_2\\), la régression auxiliaire de White contient :', ['\\(X_1,X_2\\)', '\\(X_1,X_2,X_1^2,X_2^2,X_1X_2\\)', '\\(X_1^2,X_2^2\\)', '\\(Y\\)'], 1,
          'Les régresseurs, leurs carrés et leurs produits croisés (et une constante).'),
         ('Le test de White exige de connaître la variable responsable de l’hétéroscédasticité.', VF, 1,
          'C’est son avantage sur Goldfeld-Quandt ou Breusch-Pagan.')])
P['4.5.1'] = dict(
    retenir=['De fortes corrélations deux à deux signalent un risque de quasi-multicolinéarité.',
             'Une colinéarité peut impliquer trois variables ou plus sans corrélation deux à deux élevée.'],
    qcm=[('Des corrélations deux à deux toutes faibles garantissent l’absence de multicolinéarité.', VF, 1,
          'Une variable peut être proche d’une combinaison de plusieurs autres.')])
P['4.5.2'] = dict(
    retenir=['Farrar-Glauber étudie le déterminant de la matrice des corrélations des régresseurs : 1 si orthogonaux, 0 si colinéaires.',
             'La statistique (fonction de \\(\\ln\\det\\)) suit un \\(\\chi^2\\) sous l’hypothèse d’orthogonalité.'],
    qcm=[('Le déterminant de la matrice des corrélations vaut 1 quand les régresseurs sont :', ['parfaitement colinéaires', 'orthogonaux', 'tous égaux', 'normaux'], 1,
          'La matrice des corrélations est alors l’identité.'),
         ('Un déterminant proche de 0 signale une forte multicolinéarité.', VF, 0,
          'La matrice est alors presque non inversible.')])
P['4.5.3'] = dict(
    retenir=['Indice de conditionnement : racine du rapport de la plus grande à la plus petite valeur propre de \\(\\textbf{X}^T\\textbf{X}\\) (régresseurs normalisés).',
             'Une très petite valeur propre donne un indice élevé : en dessous de 10, pas de problème ; entre 30 et 100, quasi-multicolinéarité forte ; au-delà de 100, très forte (seuils de Belsley, Kuh et Welsch).'],
    qcm=[('Un indice de conditionnement très élevé signale :', ['l’hétéroscédasticité', 'une quasi-multicolinéarité', 'l’autocorrélation', 'un bon modèle'], 1,
          'Une valeur propre presque nulle traduit une quasi-dépendance entre colonnes.')])

# =============================================================================
# Annexe B — Data mining
# =============================================================================
P['B.1.1'] = dict(
    retenir=['Comprendre le développement du langage humain est la clé d’une interaction Homme – machine crédible.',
             'Le langage s’appuie sur des concepts et une expérience que la machine n’a pas.'],
    qcm=[('Selon le cours, quelle est la clé d’une expression de la machine semblable à celle de l’humain ?', ['La puissance de calcul', 'La compréhension du développement du langage', 'La quantité de mémoire', 'Le nombre de capteurs'], 1,
          'Comprendre comment se développe le langage ouvre la porte à la capacité d’expression d’une machine.')])
P['B.1.2'] = dict(
    retenir=['IA faible : simuler un comportement intelligent ; IA forte : une intelligence véritable, consciente.',
             'Les émotions jouent un rôle fondamental dans l’apprentissage humain ; l’informatique affective cherche à les reconnaître.',
             'Le test de Turing (1950) évalue si l’on peut distinguer une machine d’un humain dans une conversation.'],
    qcm=[('Le test de Turing évalue :', ['la vitesse de calcul', 'si un humain peut distinguer la machine d’un humain en conversation', 'la capacité de la machine à reconnaître des images', 'la consommation d’énergie'], 1,
          'Proposé par Turing en 1950.'),
         ('L’informatique affective cherche à reconnaître les émotions.', VF, 0,
          'C’est le domaine de l’affective computing.')])
P['B.2.1'] = dict(
    retenir=['Apprentissage supervisé : on apprend un prédicteur \\(f\\) à partir d’exemples \\((X_i,Y_i)\\) étiquetés.',
             'On choisit \\(f\\) minimisant le risque, espérance d’une fonction de perte.',
             'On évalue le modèle sur des données qui n’ont pas servi à l’apprentissage, pour détecter le surapprentissage.'],
    qcm=[('Pourquoi évaluer un modèle sur un échantillon de test distinct ?', ['Pour accélérer les calculs', 'Pour mesurer sa capacité à généraliser et détecter le surapprentissage', 'Parce que c’est obligatoire en R', 'Pour augmenter le \\(R^2\\)'], 1,
          'Un modèle peut coller parfaitement aux données d’apprentissage et mal prédire de nouvelles données.'),
         ('En apprentissage supervisé, les données d’apprentissage comportent la réponse à prédire.', VF, 0,
          'C’est ce qui distingue le supervisé du non supervisé (ACP, CAH).')])
P['B.2.2'] = dict(
    retenir=['Un arbre de décision découpe les données par des règles simples ; il se lit facilement mais il est instable.',
             'La forêt aléatoire agrège de nombreux arbres construits sur des échantillons et des sous-ensembles de variables tirés au hasard.',
             'L’agrégation réduit la variance et améliore la robustesse.'],
    qcm=[('Quel est le principal défaut d’un arbre de décision seul ?', ['Il est illisible', 'Il est instable : de petites variations des données le modifient fortement', 'Il ne gère que deux variables', 'Il est toujours biaisé'], 1,
          'C’est cette faiblesse qui justifie les forêts aléatoires.'),
         ('Une forêt aléatoire agrège des arbres construits sur des échantillons tirés au hasard.', VF, 0,
          'Chaque arbre voit un échantillon bootstrap et, à chaque nœud, un sous-ensemble de variables.')])
P['B.2.3'] = dict(
    retenir=['Un SVM cherche l’hyperplan séparateur de marge maximale.',
             'Seuls les points sur la marge (vecteurs de support) déterminent la frontière.',
             'Les noyaux permettent de séparer des données non linéairement séparables.'],
    qcm=[('Les vecteurs de support sont :', ['tous les points', 'les points les plus proches de la frontière', 'les points mal classés uniquement', 'les centres des classes'], 1,
          'Ce sont eux qui fixent la marge.'),
         ('Grâce aux noyaux, un SVM peut séparer des classes non linéairement séparables.', VF, 0,
          'Le noyau plonge implicitement les données dans un espace où elles deviennent séparables.')])
P['B.2.4'] = dict(
    retenir=['Un réseau de neurones enchaîne des couches de neurones ; chaque neurone applique une fonction d’activation à une combinaison linéaire de ses entrées.',
             'Les poids s’ajustent pour minimiser une erreur de prédiction.',
             'Puissant mais peu interprétable, et sujet au surapprentissage.'],
    qcm=[('Chaque neurone caché peut être vu comme :', ['une variable aléatoire', 'un petit modèle de régression suivi d’une fonction d’activation', 'un arbre de décision', 'un test statistique'], 1,
          'Il calcule une combinaison linéaire de ses entrées puis applique une fonction d’activation.')])
P['B.3.1'] = dict(
    retenir=['L’ANOVA à un facteur teste l’égalité des moyennes d’une variable quantitative entre les groupes d’un facteur.',
             'Décomposition : variance totale = variance inter-groupes + variance intra-groupes ; \\(F=\\frac{\\text{SCE}_{\\text{inter}}/(k-1)}{\\text{SCR}_{\\text{intra}}/(n-k)}\\).',
             'Préalables : normalité (Shapiro-Wilk) et égalité des variances (Levene) ; après un rejet, comparaisons deux à deux (Tukey).'],
    qcm=[('L’ANOVA à un facteur teste :', ['l’égalité des variances', 'l’égalité des moyennes entre groupes', 'l’indépendance de deux variables qualitatives', 'la normalité'], 1,
          r"""Hypothèse nulle \((H_0)\) : toutes les moyennes de groupe sont égales."""),
         ('À quoi sert le test de Levene ?', ['Tester l’égalité des variances entre groupes', 'Tester la normalité', 'Comparer les moyennes deux à deux', 'Tester l’interaction'], 0,
          'L’homoscédasticité entre groupes est une hypothèse de l’ANOVA.'),
         ('Avec 4 groupes et 40 observations, la statistique \\(F\\) a pour degrés de liberté :', ['(4, 40)', '(3, 36)', '(3, 39)', '(4, 36)'], 1,
          '\\(k-1=3\\) et \\(n-k=36\\).')])
P['B.3.2'] = dict(
    retenir=['L’ANOVA à deux facteurs distingue les effets principaux de chaque facteur et leur effet d’interaction.',
             'Une interaction significative signifie que l’effet d’un facteur dépend du niveau de l’autre.'],
    qcm=[('Un effet d’interaction significatif entre sexe et région signifie :', ['que le sexe n’a pas d’effet', 'que l’effet du sexe dépend de la région', 'que les deux facteurs sont corrélés', 'que l’ANOVA n’est pas valide'], 1,
          'Graphiquement, les profils de moyennes ne sont pas parallèles.')])
P['B.3.3'] = dict(
    retenir=['L’ANOVA est un cas particulier de régression linéaire sur variables indicatrices.',
             'Elle repère des interactions entre une variable quantitative et des variables qualitatives, utiles pour choisir des variables (features).'],
    qcm=[('L’ANOVA peut se réécrire comme une régression linéaire sur des indicatrices.', VF, 0,
          'Le test \\(F\\) de l’ANOVA est le test de significativité globale de cette régression.')])
P['B.4.1'] = dict(
    retenir=['Centrer : retirer la moyenne de chaque variable ; réduire : diviser par son écart-type.',
             'On réduit quand les variables sont dans des unités différentes : c’est l’ACP normée.',
             'Le barycentre du nuage centré est l’origine.'],
    qcm=[('Quand faut-il réduire les variables avant une ACP ?', ['Jamais', 'Quand elles sont exprimées dans des unités différentes', 'Toujours, même si elles ont la même unité', 'Seulement si \\(n<k\\)'], 1,
          'Sinon, les variables de grande variance domineraient l’analyse.'),
         ('Une variable centrée réduite a pour moyenne 0 et pour écart-type 1.', VF, 0,
          'C’est la définition.')])
P['B.4.2'] = dict(
    retenir=['Les axes principaux sont les vecteurs propres de la matrice de variance (ou de corrélation), rangés par valeurs propres décroissantes.',
             'La valeur propre \\(\\lambda_j\\) est l’inertie projetée sur l’axe \\(j\\) ; \\(\\lambda_j/\\sum\\lambda\\) est la part d’inertie expliquée.',
             'On projette les individus sur les premiers axes pour visualiser le nuage.'],
    qcm=[('La part d’inertie expliquée par le premier axe vaut :', ['\\(\\lambda_1\\)', '\\(\\lambda_1/\\sum_j\\lambda_j\\)', '\\(1/\\lambda_1\\)', '\\(\\lambda_1/\\lambda_2\\)'], 1,
          'Rapport de la première valeur propre à l’inertie totale.'),
         ('Dans une ACP normée sur 5 variables, l’inertie totale vaut :', ['1', '5', '25', 'cela dépend des données'], 1,
          'C’est la trace de la matrice des corrélations, soit le nombre de variables.'),
         ('Les axes principaux sont deux à deux orthogonaux.', VF, 0,
          'Ce sont des vecteurs propres d’une matrice symétrique.')])
P['B.4.3'] = dict(
    retenir=['Pour le nuage des variables, la coordonnée d’une variable sur un axe est sa corrélation avec la composante principale (ACP normée).',
             'Les variables se lisent dans le cercle des corrélations : proches du cercle, elles sont bien représentées.'],
    qcm=[('Dans une ACP normée, une variable proche du cercle des corrélations est :', ['mal représentée', 'bien représentée dans le plan', 'non corrélée aux axes', 'à supprimer'], 1,
          'Sa projection conserve presque toute sa longueur (égale à 1).')])
P['B.4.4'] = dict(
    retenir=['Sous R, FactoMineR et factoextra réalisent et représentent l’ACP.',
             'L’éboulis des valeurs propres (scree plot) aide à choisir le nombre d’axes : on s’arrête au coude.',
             'On interprète un axe grâce aux variables et aux individus qui y contribuent le plus.'],
    qcm=[('Le « scree plot » sert à :', ['choisir le nombre d’axes à retenir', 'tester la normalité', 'calculer les distances', 'centrer les données'], 0,
          'On retient les axes avant la cassure (le coude) de l’éboulis.')])
P['B.5.1'] = dict(
    retenir=['L’AFC étudie le tableau de contingence de deux variables qualitatives.',
             'Sous indépendance, l’effectif attendu est \\(n_{i,\\bullet}n_{\\bullet,j}/n\\).',
             'La statistique du \\(\\chi^2\\), somme sur toutes les cases de \\((n_{i,j}-n^\\star_{i,j})^2/n^\\star_{i,j}\\), suit un \\(\\chi^2((p-1)(q-1))\\) sous indépendance.'],
    qcm=[('Un tableau 3 × 4 donne un \\(\\chi^2\\) d’indépendance à combien de degrés de liberté ?', ['12', '6', '7', '5'], 1,
          '\\((3-1)(4-1)=6\\).'),
         ('Ligne de total 40, colonne de total 30, effectif total 200 : l’effectif attendu sous indépendance vaut :', ['6', '12', '70', '1200'], 0,
          '\\(40\\times 30/200=6\\).'),
         ('Rejeter l’indépendance dit quelles modalités s’attirent.', VF, 1,
          'Le test dit seulement qu’il y a une liaison ; c’est l’AFC qui la décrit.')])
P['B.5.2'] = dict(
    retenir=['On compare les profils-lignes (lignes divisées par leur total) au profil moyen.',
             'La distance du \\(\\chi^2\\) pondère chaque écart par l’inverse du poids de la colonne.',
             'L’inertie du nuage des profils est \\(\\chi^2/n\\) : elle mesure l’écart à l’indépendance.'],
    qcm=[('Pourquoi ne pas utiliser la distance euclidienne usuelle entre profils ?', ['Elle est trop longue à calculer', 'Elle donnerait le même poids à un écart sur une modalité rare et sur une modalité fréquente', 'Elle n’est pas une distance', 'Elle est toujours nulle'], 1,
          'La distance du \\(\\chi^2\\) divise chaque écart par le poids de la colonne.'),
         ('Le principe d’équivalence distributionnelle dit que fusionner deux colonnes de profils identiques ne change pas les distances.', VF, 0,
          'C’est une propriété clé de la distance du \\(\\chi^2\\).')])
P['B.5.3'] = dict(
    retenir=['Les axes s’obtiennent par diagonalisation ; la valeur propre triviale égale à 1 est écartée.',
             'Les valeurs propres non triviales sont comprises entre 0 et 1.',
             'Relations de transition : une modalité-ligne est (à un facteur près) au barycentre des modalités-colonnes, pondérées par son profil.'],
    qcm=[('Dans une AFC, les valeurs propres non triviales sont :', ['supérieures à 1', 'comprises entre 0 et 1', 'négatives', 'égales au nombre de modalités'], 1,
          'La valeur propre triviale vaut 1 et majore les autres.'),
         ('Grâce aux relations de transition, on peut lire la position d’une modalité-ligne par rapport aux modalités-colonnes.', VF, 0,
          'Ce sont des formules quasi-barycentriques.')])
P['B.5.4'] = dict(
    retenir=['Contribution : part d’une modalité dans l’inertie d’un axe ; elle sert à interpréter l’axe.',
             'Cosinus carré : qualité de représentation d’une modalité sur un axe ; il sert à savoir si on peut la lire.',
             'Une modalité supplémentaire se projette sans participer à la construction des axes.'],
    qcm=[('Pour interpréter un axe, on s’appuie sur :', ['les cosinus carrés', 'les contributions', 'les effectifs bruts', 'les valeurs propres seules'], 1,
          'Ce sont les modalités qui contribuent le plus qui donnent son sens à l’axe.'),
         ('Une modalité de forte contribution est forcément bien représentée.', VF, 1,
          'Contribution et qualité de représentation sont deux notions différentes.')])
P['B.6.1'] = dict(
    retenir=['Tableau disjonctif complet : une colonne par modalité, avec un 1 pour la modalité possédée.',
             'Chaque ligne contient autant de 1 que de variables.',
             'Le tableau de Burt croise toutes les variables deux à deux.'],
    qcm=[('Pour 4 variables qualitatives, chaque ligne du tableau disjonctif complet contient :', ['un seul 1', '4 fois le chiffre 1', 'autant de 1 que de modalités', 'des effectifs'], 1,
          'Chaque individu possède exactement une modalité de chaque variable.')])
P['B.6.2'] = dict(
    retenir=['L’ACM est l’AFC du tableau disjonctif complet.',
             'Une modalité rare a une inertie élevée ; l’inertie totale vaut \\(K/Q-1\\) (\\(K\\) modalités, \\(Q\\) variables).'],
    qcm=[('Avec \\(Q=4\\) variables et \\(K=12\\) modalités au total, l’inertie totale de l’ACM vaut :', ['3', '2', '12', '8'], 1,
          '\\(K/Q-1=12/4-1=2\\).')])
P['B.6.3'] = dict(
    retenir=['Les valeurs propres de l’ACM sous-estiment la part d’inertie réellement expliquée.',
             'Les valeurs propres du tableau de Burt sont les carrés de celles du tableau disjonctif complet.',
             'Benzécri propose de corriger les valeurs propres supérieures à \\(1/Q\\).'],
    qcm=[('Les valeurs propres du tableau de Burt sont :', ['égales à celles du TDC', 'les carrés de celles du TDC', 'les racines de celles du TDC', 'sans lien'], 1,
          'C’est la proposition du cours.')])
P['B.6.4'] = dict(
    retenir=['En ACM, une valeur propre est le rapport de corrélation moyen entre l’axe et les variables.',
             'On interprète les axes par les modalités qui y contribuent le plus.'],
    qcm=[('En ACM, une valeur propre s’interprète comme :', ['une variance', 'le rapport de corrélation moyen entre l’axe et les variables', 'un effectif', 'une distance'], 1,
          'C’est une proposition démontrée dans le cours : la valeur propre est la moyenne des rapports de corrélation des variables avec l’axe.')])
P['B.7.1'] = dict(
    retenir=['La CAH part de classes réduites à un individu et fusionne à chaque étape les deux classes les plus proches.',
             'On obtient une hiérarchie de partitions, représentée par un dendrogramme.'],
    qcm=[('À chaque étape, la CAH :', ['sépare une classe en deux', 'fusionne les deux classes les plus proches', 'tire une classe au hasard', 'calcule une ACP'], 1,
          'C’est un algorithme ascendant (agglomératif).'),
         ('La CAH est une méthode d’apprentissage supervisé.', VF, 1,
          'Il n’y a pas de variable à prédire : c’est de la classification non supervisée.')])
P['B.7.2'] = dict(
    retenir=['Inertie totale = inertie inter-classes + inertie intra-classes (Huygens).',
             'La distance de Ward \\(\\frac{p_ip_j}{p_i+p_j}\\lVert g_i-g_j\\rVert^2\\) mesure la perte d’inertie inter-classes due à une fusion.',
             'On fusionne les classes dont la distance de Ward est minimale.'],
    qcm=[('Quand on fusionne deux classes, l’inertie inter-classes :', ['augmente', 'diminue', 'reste constante', 'devient nulle'], 1,
          'Elle diminue exactement de la distance de Ward entre les deux classes.'),
         ('Deux classes de poids 0,1 et 0,3, de centres distants de 2. Leur distance de Ward vaut :', ['0,3', '0,075', '0,4', '0,15'], 0,
          '\\(\\frac{0{,}1\\times 0{,}3}{0{,}4}\\times 4=0{,}3\\).')])
P['B.7.3'] = dict(
    retenir=['On coupe le dendrogramme là où la hauteur des fusions augmente fortement.',
             'Le nombre de classes retenu doit aussi être interprétable.'],
    qcm=[('Où coupe-t-on le dendrogramme ?', ['Au hasard', 'Juste avant un saut important de la hauteur des fusions', 'Toujours en deux classes', 'Au niveau le plus bas'], 1,
          'Un grand saut signifie qu’on fusionnerait des classes très différentes.')])
P['B.7.4'] = dict(
    retenir=['L’algorithme des \\(k\\)-means alterne l’affectation de chaque individu à la classe du centre le plus proche et le remplacement de chaque centre par le barycentre de sa classe.',
             'L’inertie intra-classe diminue à chaque itération, mais l’algorithme converge vers un minimum local, qui dépend des centres de départ : on multiplie les initialisations.',
             'La classification mixte consolide la partition d’une CAH par des \\(k\\)-means.'],
    qcm=[('Dans l’algorithme des \\(k\\)-means, le nombre de classes :', ['est déterminé par l’algorithme', 'doit être fixé à l’avance', 'est toujours égal à 2', 'dépend de l’ordre des individus'], 1,
          'Contrairement à la CAH, les \\(k\\)-means travaillent à nombre de classes fixé.'),
         ('L’algorithme des \\(k\\)-means aboutit toujours à la partition d’inertie intra-classe minimale.', VF, 1,
          'Il converge vers un minimum local, qui dépend des centres de départ ; on relance donc l’algorithme à partir de plusieurs initialisations.')])

# =============================================================================
# Annexe B — Trading algorithmique
# =============================================================================
P['B.9.1'] = dict(
    retenir=['L’analyse fondamentale étudie le contexte économique ; l’analyse technique ne regarde que les prix et les volumes passés.',
             'Le MACD est l’écart entre deux moyennes mobiles exponentielles ; on le compare à sa ligne de signal.',
             'Le RSI, borné entre 0 et 100, signale surachat au-delà de 70 et survente en deçà de 30 ; les divergences avec le prix sont des signaux.'],
    qcm=[('L’analyse technique utilise :', ['les données macroéconomiques', 'les prix et les volumes passés uniquement', 'les bilans des entreprises', 'les annonces de banques centrales'], 1,
          'C’est ce qui la distingue de l’analyse fondamentale.'),
         ('Un RSI de 80 signale traditionnellement :', ['une survente', 'un surachat', 'une tendance neutre', 'une erreur de calcul'], 1,
          'Au-delà de 70, l’actif est considéré comme suracheté.'),
         ('Le MACD est construit à partir de moyennes mobiles exponentielles.', VF, 0,
          'Écart entre une moyenne mobile exponentielle courte et une longue.')])
P['B.9.2'] = dict(
    retenir=['En trading algorithmique, on privilégie des signaux simples à encoder, quitte à en combiner plusieurs.',
             'Trop de conditions simultanées donnent une stratégie qui ne prend presque jamais position.',
             'On sépare les données de construction et de test pour éviter le surapprentissage.'],
    qcm=[('Exiger que tous les indicateurs donnent le même signal pour acheter conduit souvent à :', ['une stratégie très active', 'une stratégie qui ne prend presque jamais position', 'des pertes certaines', 'un surachat'], 1,
          'Les conditions sont rarement réunies en même temps.'),
         ('Un backtest réalisé sur les données qui ont servi à régler la stratégie surestime sa performance.', VF, 0,
          'C’est du surapprentissage : il faut une période de test distincte.')])
P['B.9.3'] = dict(
    retenir=['L’évaluation d’un backtest dépend du profil de risque de l’investisseur.',
             'La VaR est la perte maximale qui ne devrait pas être dépassée avec une probabilité donnée ; l’expected shortfall est la perte moyenne au-delà de la VaR.',
             'Le drawdown maximal mesure la plus forte baisse entre un sommet et un creux.'],
    qcm=[('La VaR à 95 % est :', ['la perte moyenne', 'la perte qui ne devrait pas être dépassée dans 95 % des cas', 'le gain maximal', 'la volatilité'], 1,
          'C’est un quantile de la distribution des pertes.'),
         ('L’expected shortfall est toujours au moins égale à la VaR au même niveau.', VF, 0,
          'C’est la moyenne des pertes au-delà de la VaR.')])

# =============================================================================
# Économétrie appliquée, chapitre 1 — Apprendre à coder en R et en Python
# =============================================================================
P['A.5.1'] = dict(
    retenir=['R et Python manipulent des nombres, des chaînes de caractères (entre guillemets), des booléens et des tables de données ; le type d’un objet s’obtient par class(X) en R, type(X) en Python.',
             'Les deux langages sont sensibles à la casse : nom et NOM désignent deux variables différentes.',
             'Une table de données (data frame en R, DataFrame pandas en Python) a des colonnes (variables) et des lignes (individus) ; on l’importe d’un fichier CSV avec read.csv ou pandas.read_csv.',
             'Grouper puis résumer des données se fait avec group_by et summarize (dplyr) en R, groupby et agg (pandas) en Python.',
             'Les statistiques descriptives s’obtiennent avec mean, median, sd, quantile et summary en R, et avec les méthodes mean, median, std, quantile et describe de pandas.'],
    qcm=[('Que renvoie l’instruction 2 < 3 ?', ['Le nombre 1', 'Un booléen qui vaut vrai', 'Une chaîne de caractères', 'Une erreur'], 1,
          'Une comparaison produit un booléen : TRUE en R, True en Python.'),
         ('Si la variable bonjour n’a pas été définie, écrire bonjour sans guillemets :', ['affiche le mot bonjour', 'provoque une erreur', 'crée une chaîne vide', 'renvoie FALSE'], 1,
          'Sans guillemets, le programme cherche une variable nommée bonjour ; elle n’existe pas, d’où une erreur.'),
         ('Les variables nom et NOM désignent le même objet.', VF, 1,
          'R et Python sont sensibles à la casse : ce sont deux variables distinctes.'),
         ('Quelle est l’instruction Python équivalente à summary(db) pour une table pandas db ?', ['db.info()', 'db.describe()', 'db.head()', 'db.sum()'], 1,
          'describe() renvoie effectif, moyenne, écart-type, minimum, quartiles et maximum de chaque colonne numérique.'),
         ('Pour calculer le volume total échangé selon que la variable Hausse vaut 0 ou 1, on :', ['trie la table selon Hausse', 'groupe la table selon Hausse puis somme les volumes', 'supprime les lignes où Hausse vaut 0', 'calcule la corrélation entre Hausse et Volume'], 1,
          'C’est un regroupement suivi d’une agrégation : group_by puis summarize en R, groupby puis sum en Python.')])
P['A.5.2'] = dict(
    retenir=['Une régression linéaire s’écrit avec une formule Y ~ X1 + X2 : lm en R, ols de statsmodels en Python ; le résumé donne les estimations, les erreurs-types, les tests de Student, le R² et le test de Fisher.',
             'Un modèle non linéaire en ses paramètres peut parfois être linéarisé (modèle logistique) avant d’être estimé par les moindres carrés ordinaires.',
             'Avant d’interpréter un modèle, on vérifie ses hypothèses : normalité (Shapiro-Wilk), homoscédasticité (White), absence d’autocorrélation (Breusch-Godfrey), absence de multicolinéarité.',
             'Une série temporelle s’étudie à l’aide de ses autocorrélations (ACF) et autocorrélations partielles (PACF) ; le choix d’un modèle ARMA peut se faire selon le critère d’information d’Akaike.'],
    qcm=[('Dans la formule conso ~ revenu, la variable expliquée est :', ['revenu', 'conso', 'les deux', 'aucune'], 1,
          'La variable à gauche du tilde est la variable expliquée.'),
         ('La p-value du test de White vaut 0,35. Au seuil de 5 %, on :', ['rejette l’homoscédasticité', 'ne rejette pas l’homoscédasticité', 'rejette la normalité', 'conclut à l’autocorrélation'], 1,
          'La p-value dépasse 0,05 : on ne rejette pas l’hypothèse nulle d’homoscédasticité.'),
         ('Le test de Breusch-Godfrey détecte :', ['l’hétéroscédasticité', 'l’autocorrélation des erreurs à un ordre donné', 'la non-normalité', 'la multicolinéarité'], 1,
          'Il teste l’absence d’autocorrélation des erreurs jusqu’à l’ordre choisi.'),
         ('Du fait des arrondis de l’ordinateur, SCR + SCE et SCT peuvent différer d’environ 10⁻¹⁴ sans qu’il y ait d’erreur.', VF, 0,
          'Un écart de l’ordre de la précision machine est normal ; un écart plus grand signale une erreur dans le code.')])
P['A.5.3'] = dict(
    retenir=['Une étude économétrique part d’une question de recherche et de la littérature, puis collecte les données et construit au besoin des variables proxy.',
             'On décrit les données (statistiques descriptives, graphiques) et on vérifie l’absence de multicolinéarité avant d’estimer le modèle.',
             'On n’interprète les coefficients qu’après avoir vérifié les hypothèses de Gauss-Markov ; on teste ensuite la significativité globale puis individuelle.',
             'Pour comparer des modèles qui n’ont pas le même nombre de variables explicatives, on retient celui dont le R² ajusté est le plus élevé.'],
    qcm=[('Pour comparer deux modèles ayant des nombres de régresseurs différents, on utilise :', ['le R²', 'le R² ajusté', 'la somme des résidus', 'le nombre d’observations'], 1,
          'Le R² augmente mécaniquement avec le nombre de régresseurs ; le R² ajusté corrige cet effet.'),
         ('Un coefficient non significatif oblige toujours à abandonner le modèle.', VF, 1,
          'On peut retirer la variable et réestimer, ou la garder pour des raisons théoriques ; un modèle peut rester utile pour la prévision.'),
         ('Dans quel ordre procède-t-on ?', ['Interpréter, puis vérifier les hypothèses', 'Vérifier les hypothèses, puis interpréter', 'Prévoir, puis estimer', 'Tester la significativité avant d’estimer'], 1,
          'Les tests et les interprétations ne sont valables que si les hypothèses du modèle sont légitimes.')])

# Compléments (complements.py) : points et questions supplémentaires
from complements import R as _R, Q as _Q
for _k, _v in _R.items():
    P.setdefault(_k, dict(retenir=[], qcm=[])).setdefault('retenir', []).extend(_v)
for _k, _v in _Q.items():
    P.setdefault(_k, dict(retenir=[], qcm=[])).setdefault('qcm', []).extend(_v)

# =============================================================================
# QCM de révision des annales de data mining (ancien B.8.8) : chaque assertion devient une question
# vrai / faux de la page qui traite la notion. Puis les questions de révision du trading (ancienne liste
# « Avez-vous bien retenu l'essentiel ? » de la page 2.3 d'économétrie appliquée).
# =============================================================================
_QCM_PLUS = {
    'B.1': [
        ('Aujourd’hui, les superordinateurs réalisent plus d’un million de fois plus d’opérations par seconde que le cerveau humain.', VF, 1,
         'Le rapport est plutôt de l’ordre de 10 000, comme en témoigne le superordinateur japonais Fugaku (2020) ; et cette puissance ne suffit pas à faire une intelligence artificielle forte.')],
    'B.1.1': [
        ('Les maximes de la conversation (Saygin et Cicekli, 2002) sont la pertinence, la perspicacité, l’honnêteté intellectuelle et l’écoute de l’autre.', VF, 1,
         'L’écoute de l’autre n’en fait pas partie : il s’agit de produire des réponses pertinentes, perspicaces, suffisamment mais pas excessivement informatives, et honnêtes.'),
        ('La théorie de la cognition incarnée montre l’importance de l’expérience sensori-motrice dans le développement cognitif de l’enfant.', VF, 0,
         'L’émotion et l’expérience sensori-motrice sont à la source du développement cognitif humain : c’est ce qui rend l’intelligence humaine si difficile à reproduire.')],
    'B.1.2': [
        ('L’informatique affective (Picard, 1997) désigne une nouvelle frontière de l’intelligence artificielle : retranscrire les émotions.', VF, 0,
         'L’incapacité à comprendre et retranscrire les émotions humaines reste l’obstacle principal ; c’est l’objet de l’informatique affective.'),
        ('La théorie de l’intelligence artificielle forte supposerait notamment de créer une intelligence artificielle sensible.', VF, 0,
         'Une IA forte devrait être indistinguable d’un humain, ce qui suppose de reproduire aussi les émotions et la conscience.'),
        ('Les assistants vocaux (Siri, Alexa, Google Home) sont des exemples d’intelligences artificielles fortes.', VF, 1,
         'Ce sont des intelligences artificielles faibles : ils se heurtent toujours au plafond de verre des émotions.')],
    'B.2.1': [
        ('L’accuracy d’un modèle de classification se calcule en divisant la somme des éléments diagonaux de la matrice de confusion par la somme de tous ses éléments.', VF, 0,
         'La diagonale contient les observations correctement prédites : l’accuracy est la proportion d’observations bien classées.')],
    'B.2.2': [
        ('Les arbres de décision sont faciles à interpréter et stables quand on modifie légèrement l’échantillon.', VF, 1,
         'Ils sont faciles à lire, mais une petite modification des données peut changer toute la classification : d’où les forêts aléatoires.'),
        ('Le nombre optimal d’arbres d’une forêt aléatoire est le plus petit nombre d’arbres à partir duquel l’erreur out-of-bag passe sous un seuil fixé à l’avance.', VF, 1,
         'C’est le plus petit nombre d’arbres à partir duquel l’erreur OOB se stabilise, sans seuil fixé à l’avance.')],
    'B.2.3': [
        ('Pour une classification en deux classes par SVM, on code au préalable la variable à classer par les valeurs −1 et 1.', VF, 0,
         'La prédiction vaut 1 ou −1 selon le côté de l’hyperplan où se trouve le point : la variable doit donc être codée dans \\(\\{-1,1\\}\\) et non dans \\(\\{0,1\\}\\).'),
        ('Grâce au kernel trick, on peut toujours rendre des données linéairement séparables.', VF, 1,
         'Plonger les données dans un espace de dimension supérieure aide souvent, mais ne garantit pas la séparabilité linéaire.')],
    'B.2.4': [
        ('Chaque neurone d’un réseau peut être vu comme un modèle de régression linéaire sur les sorties des neurones de la couche précédente, activé si la valeur calculée dépasse un seuil.', VF, 0,
         'C’est la description du cours : une combinaison linéaire des entrées, suivie d’une fonction d’activation.')],
    'B.4.2': [
        ('Une ACP cherche à maximiser l’inertie projetée du nuage des individus et celle du nuage des variables, en les projetant dans des espaces de dimension réduite.', VF, 0,
         'On projette chacun des deux nuages sur des axes qui conservent le plus d’inertie possible.'),
        ('En ACP normée, un vecteur propre est la corrélation entre deux composantes principales, et la valeur propre associée un axe de projection.', VF, 1,
         'C’est l’inverse : les vecteurs propres donnent les directions des axes, les valeurs propres l’inertie qu’ils expliquent.'),
        ('En ACP normée, la valeur propre associée à une composante principale est à la fois sa variance empirique et l’inertie du nuage portée par l’axe.', VF, 0,
         'Les deux coïncident : c’est ce qui permet de lire les valeurs propres comme des parts d’inertie.')],
    'B.4.3': [
        ('Le cercle des corrélations permet de visualiser les corrélations entre les variables de départ et les composantes principales, ainsi que les corrélations entre variables de départ.', VF, 0,
         'Une variable proche du bord est bien représentée ; deux variables bien représentées et proches l’une de l’autre sont corrélées positivement.')],
    'B.7.2': [
        ('À chaque étape, la stratégie d’agrégation de Ward cherche à la fois à maximiser et à minimiser l’inertie intra-classe.', VF, 1,
         'L’assertion se contredit : Ward fusionne les deux classes dont la réunion fait le moins augmenter l’inertie intra-classe, donc le moins baisser l’inertie inter-classe.')],
    'B.7.3': [
        ('En CAH, le choix de la stratégie d’agrégation (distance de Ward, du minimum ou du maximum) a un impact sur la classification finale.', VF, 0,
         'Le lien minimum tend à produire des classes allongées, le lien maximum des classes compactes ; Ward regroupe d’abord les petites classes.')],
    'B.9.3': [
        ('On vend à découvert 1 BTC à 40 000 euros ; le cours remonte à 50 000 euros au moment de racheter. Quel est le résultat de l’opération ?', ['Un gain de 10 000 euros', 'Une perte de 10 000 euros', 'Une perte de 50 000 euros', 'Aucun gain ni perte'], 1,
         'Il faut 50 000 euros pour rembourser le bitcoin emprunté, vendu 40 000 euros : la perte est de 10 000 euros. La vente à découvert ne gagne que si le cours baisse.'),
        ('Avec un levier de 10, la position est liquidée dès que le cours baisse d’environ :', ['1 %', '10 %', '50 %', '90 %'], 1,
         'Avec un levier \\(n\\), une baisse de \\(100/n\\) % suffit à perdre tout le capital engagé ; les frais de courtage rendent même le seuil un peu plus proche.'),
        ('Un ordre au marché :', ['s’exécute immédiatement, sans contrôle du prix d’exécution', 's’exécute seulement à un prix fixé ou meilleur', 'est toujours gratuit', 'n’est possible que sur les actions'], 0,
         'Il est prioritaire et rapide ; l’ordre limite, lui, contrôle le prix, au risque de ne pas être exécuté. On privilégie l’ordre limite pour de gros volumes ou un spread élevé.'),
        ('Une moyenne mobile exponentielle d’ordre \\(T\\) donne aux observations récentes :', ['plus de poids qu’aux anciennes', 'le même poids qu’aux anciennes', 'moins de poids qu’aux anciennes', 'un poids nul'], 0,
         'C’est ce qui la distingue de la moyenne mobile arithmétique, qui pondère également les \\(T\\) dernières observations.'),
        ('Une divergence baissière du RSI apparaît quand :', ['le cours fait un nouveau plus haut alors que le RSI n’en fait pas', 'le RSI passe sous 50', 'le cours et le RSI montent ensemble', 'le RSI dépasse 30'], 0,
         'Elle doit apparaître, au moins en partie, en zone de sur-achat ; elle annonce un possible retournement à la baisse.'),
        ('Un compte passe de 7000 à 9000 euros, retombe à 6000 euros, puis finit à 7500 euros. Le drawdown et le run-up valent :', ['3000 et 2000 euros', '1500 et 500 euros', '2000 et 3000 euros', '3000 et 1500 euros'], 0,
         'Drawdown : \\(9000-6000=3000\\) euros ; run-up : \\(9000-7000=2000\\) euros.'),
        ('Au-delà de quel drawdown un trader professionnel risque-t-il d’être mis à l’écart ?', ['5 %', '30 % (parfois 20 %)', '60 %', '90 %'], 1,
         'Le cours indique que les traders professionnels sont écartés si leur drawdown dépasse 30 %, voire 20 %, du portefeuille confié.')],
}
for _k, _v in _QCM_PLUS.items():
    P.setdefault(_k, dict(retenir=[], qcm=[])).setdefault('qcm', []).extend(_v)

# ---------------------------------------------------------------------------
# Intelligence artificielle : les QCM du LaTeX (une ou plusieurs bonnes réponses), en bas de la
# dernière page de chaque section ; la bonne réponse est une liste d'indices.
# ---------------------------------------------------------------------------
import re as _re
import ia_source as _IA


def _plat(s):
    s = _re.sub(r'\\og\s*(\{\})?\s*', '«\u00a0', s)
    s = _re.sub(r'\s*\\fg\s*(\{\})?', '\u00a0»', s)
    for _ in range(3):
        s = _re.sub(r'\\(?:emph|textit|texttt|textbf|text)\{([^{}]*)\}', r'\1', s)
    s = s.replace('\\_', '_').replace('\\oe ', 'œ').replace('\\oe{}', 'œ').replace('\\%', '%').replace('\\ldots', '…')
    s = _re.sub(r'\$([^$]*)\$', r'\\(\1\\)', s)
    s = s.replace('---', '—').replace('--', '–').replace('~', '\u00a0')
    s = _re.sub(r'(?<!\\)[{}]', '', s)
    s = _re.sub(r'\s*\\par\\smallskip\s*', ' ', s)
    return _re.sub(r'\s+', ' ', s).strip()


import ia_qcm as _IQ  # répartition des questions entre les pages de chaque section
for _num, _blocs in _IA.qcm().items():
    _rang = 0
    for _titre, _items in _blocs:
        for _q, _opts, _justes, _e in _items:
            _dest = _IQ.PAGE.get((_num, _rang), _num)
            _rang += 1
            P.setdefault(_dest, dict(retenir=[], qcm=[])).setdefault('qcm', []).append(
                (_plat(_q), [_plat(o) for o in _opts], list(_justes), _plat(_e)))

# Chapitre 6 (séries temporelles) : ts/ts_qcm.py
from ts.ts_qcm import FR as _TS_P  # noqa: E402
P.update(_TS_P)

# Intelligence artificielle, chapitre 5 (déployer un site via GitHub et Render) : ia5/ia5_qcm.py
from ia5.ia5_qcm import FR as _IA5_P  # noqa: E402
P.update(_IA5_P)

# Intelligence artificielle, chapitres 1 à 4 : questions ajoutées pour le site (ia5/ia_qcm_plus.py)
from ia5.ia_qcm_plus import FR as _IA_QP  # noqa: E402
for _num, _qs in _IA_QP.items():
    P.setdefault(_num, dict(retenir=[], qcm=[])).setdefault('qcm', []).extend(_qs)

# Intelligence artificielle : points « À retenir » des pages sans encadré « Ce qu'il faut retenir » (ia5/ia_retenir.py)
from ia5.ia_retenir import FR as _IA_RET  # noqa: E402
for _num, _pts in _IA_RET.items():
    P.setdefault(_num, dict(retenir=[], qcm=[]))['retenir'] = list(_pts)

# Data mining : pages rédigées pour le site (dm/dm_donnees.py)
from dm.dm_donnees import P as _DM_P  # noqa: E402
P.update(_DM_P)

# Économétrie appliquée, chapitre 3 (données de panel et évaluation des politiques) : ea/ea_donnees.py
from ea.ea_donnees import P as _EA_P  # noqa: E402
P.update(_EA_P)

# Économétrie, chapitre 7 (compléments) : cp/cp_donnees.py
from cp.cp_donnees import P as _CP_P  # noqa: E402
P.update(_CP_P)

# Pages ajoutées dans des chapitres existants (plus/plus_donnees.py : 5.2.4)
from plus.plus_donnees import P as _PL_P  # noqa: E402
P.update(_PL_P)

# Pages fusionnées (pages_site.FUSIONS) : les données de la page absorbée rejoignent la page conservée
from pages_site import fusionner as _fusionner  # noqa: E402
_fusionner(P)
