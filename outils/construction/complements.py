"""Compléments : points à retenir et questions de compréhension supplémentaires.

R[page] : points ajoutés à « À retenir » ; Q[page] : questions ajoutées.
Même format que comprehension.py. Formules entre \\( \\).
"""
VF = ['Vrai', 'Faux']
R = {}
Q = {}

# =============================================================================
# Chapitre 1
# =============================================================================
R['1.1.4'] = ['Le chapitre 1 sert de référence : on y revient chaque fois qu’une démonstration utilise un outil qu’on a oublié.']
Q['1.1.1'] = [('L’économétrie est née de la volonté de :', ['remplacer la statistique par l’économie', 'confronter les théories économiques aux données chiffrées', 'automatiser la comptabilité nationale', 'prévoir les cours de bourse uniquement'], 1,
               'Elle unit théorie économique, mathématiques et statistique pour éprouver les théories sur les données.')]
Q['1.1.4'] = [('Quel outil mathématique est indispensable pour écrire le modèle linéaire multiple ?', ['les nombres complexes', 'le calcul matriciel', 'les équations différentielles', 'la topologie'], 1,
               'Le modèle multiple s’écrit \\(\\textbf{Y}=\\textbf{Xb}+\\textbf{u}\\) : tout repose sur le calcul matriciel.'),
              ('Pour minimiser une somme de carrés par rapport à deux paramètres, on utilise :', ['des dérivées partielles', 'des intégrales doubles', 'des suites récurrentes', 'des nombres premiers'], 0,
               'On annule les dérivées partielles (conditions du premier ordre), puis on vérifie la convexité.')]
Q['1.2.3'] = [('Une matrice de projection orthogonale \\(\\textbf{P}\\) vérifie :', ['\\(\\textbf{P}^2=\\textbf{P}\\) et \\(\\textbf{P}^T=\\textbf{P}\\)', '\\(\\textbf{P}^2=\\textbf{I}\\)', r"""\(\textbf{P}^T=\textbf{P}^{-1}\) seulement""", '\\(\\det\\textbf{P}=1\\)'], 0,
               'Elle est idempotente (projeter deux fois revient à projeter une fois) et symétrique.'),
              ('Deux vecteurs orthogonaux ont un produit scalaire :', ['égal à 1', 'nul', 'négatif', 'égal au produit de leurs normes'], 1,
               'C’est la définition de l’orthogonalité.')]
Q['1.3.1'] = [('La dérivée de \\(x\\mapsto\\ln(x)\\) en \\(x>0\\) vaut :', ['\\(\\ln(x)\\)', '\\(1/x\\)', '\\(\\mathrm{e}^x\\)', '\\(x\\)'], 1,
               'Résultat de base, utilisé pour interpréter les modèles en logarithmes.'),
              ('Pour \\(x\\) proche de 0, \\(\\ln(1+x)\\) est proche de :', ['\\(1\\)', '\\(x\\)', '\\(x^2\\)', '\\(\\mathrm{e}^x\\)'], 1,
               'Développement limité à l’ordre 1 : c’est pourquoi une variation de log s’interprète comme un pourcentage.')]
Q['1.3.2'] = [('Si \\(f(x,y)=x^2y\\), la dérivée partielle par rapport à \\(x\\) vaut :', ['\\(2xy\\)', '\\(x^2\\)', '\\(2x\\)', '\\(x^2y\\)'], 0,
               'On dérive par rapport à \\(x\\) en traitant \\(y\\) comme une constante.')]
Q['1.3.4'] = [('Une fonction strictement convexe de plusieurs variables admet au plus :', ['un minimum global', 'deux minima', 'un maximum global', 'une infinité de minima'], 0,
               'La stricte convexité garantit l’unicité du minimum, s’il existe : c’est ce qui rend la solution des MCO unique.')]
Q['1.4.1'] = [('Deux variables aléatoires indépendantes ont une covariance :', ['toujours nulle', 'toujours positive', 'égale à 1', 'quelconque'], 0,
               'L’indépendance implique la covariance nulle ; la réciproque est fausse en général.'),
              ('Une covariance nulle entre deux variables implique leur indépendance.', VF, 1,
               'Faux en général : la covariance ne mesure que la dépendance linéaire. C’est vrai pour un vecteur gaussien.')]
Q['1.4.2'] = [(r"""La quantité \(\mathbf{Var}(aX+b)\) vaut :""", ['\\(a\\mathbf{Var}(X)+b\\)', '\\(a^2\\mathbf{Var}(X)\\)', '\\(a^2\\mathbf{Var}(X)+b\\)', '\\(\\mathbf{Var}(X)\\)'], 1,
               'Une constante ajoutée ne change pas la dispersion ; le facteur sort au carré.')]
Q['1.4.3'] = [('La loi des grands nombres dit que la moyenne empirique de variables i.i.d. :', ['suit exactement une loi normale', 'converge vers l’espérance commune', 'est toujours sans biais', 'diverge'], 1,
               'C’est la convergence (en probabilité) de la moyenne empirique vers l’espérance.'),
              ('Le théorème central limite concerne :', ['la loi de la moyenne empirique centrée et normalisée', 'la variance des résidus', 'les valeurs propres', 'la convexité'], 0,
               'Correctement centrée et normalisée, la moyenne empirique converge en loi vers une loi normale centrée réduite.')]

# =============================================================================
# Chapitre 2
# =============================================================================
Q['2.1.1'] = [('Avant d’estimer un modèle linéaire simple, on commence par :', ['calculer le \\(R^2\\)', 'tracer le nuage de points', 'faire un test de Fisher', 'calculer la statistique de Durbin-Watson'], 1,
               'Le nuage indique si une relation linéaire est plausible, ou s’il faut transformer les variables.'),
              ('Si le nuage suggère une relation exponentielle, on peut :', ['abandonner l’analyse', 'passer au logarithme de \\(Y\\) pour linéariser', 'ajouter des points', 'supprimer les points éloignés'], 1,
               'Une transformation des variables rend souvent la relation linéaire.')]
Q['2.1.2'] = [('Dans \\(Y_i=a+bX_i+u_i\\), la perturbation \\(u_i\\) représente :', ['une erreur de calcul', 'tout ce qui influence \\(Y_i\\) en dehors de \\(X_i\\)', 'le résidu des MCO', 'la pente'], 1,
               'Elle agrège les facteurs non observés et l’aléa ; elle n’est pas observable, contrairement au résidu.')]
Q['2.1.3'] = [('L’hypothèse d’homoscédasticité porte sur :', ['l’espérance des perturbations', 'la variance des perturbations, supposée constante', 'la corrélation entre \\(X\\) et \\(Y\\)', 'la taille de l’échantillon'], 1,
               'Toutes les perturbations ont la même variance \\(\\sigma^2\\).')]
Q['2.2.1'] = [('La covariance empirique de \\(X\\) avec elle-même est :', ['nulle', 'sa variance empirique', 'son écart-type', 'égale à 1'], 1,
               '\\(\\widetilde{\\mathbf{Cov}}(X,X)=\\widetilde{\\mathbf{Var}}(X)\\).'),
              ('Le coefficient de corrélation linéaire empirique est toujours compris entre :', ['0 et 1', '−1 et 1', '0 et \\(+\\infty\\)', '−\\(\\infty\\) et \\(+\\infty\\)'], 1,
               'Conséquence de l’inégalité de Cauchy-Schwarz.')]
Q['2.2.3'] = [('La somme des résidus des MCO d’un modèle avec constante vaut :', ['1', '0', '\\(n\\)', 'la SCR'], 1,
               'C’est la première équation normale ; elle n’est plus garantie sans constante.')]
Q['2.3.1'] = [('Géométriquement, le vecteur des valeurs ajustées \\(\\widehat{\\textbf{Y}}\\) est :', ['la projection orthogonale de \\(\\textbf{Y}\\) sur le plan engendré par \\(\\mathbf{1}\\) et \\(\\textbf{X}\\)', 'le vecteur des résidus', 'un vecteur orthogonal à \\(\\textbf{X}\\)', 'le vecteur \\(\\textbf{Y}\\) lui-même'], 0,
               'Les MCO cherchent le point du plan le plus proche de \\(\\textbf{Y}\\) : c’est sa projection orthogonale.'),
              ('Le vecteur des résidus est orthogonal au vecteur \\(\\textbf{X}\\) des observations du régresseur.', VF, 0,
               'C’est la seconde équation normale : \\(\\sum_i X_i\\widehat{u}_i=0\\).')]
Q['2.3.2'] = [('Si \\(\\text{SCT}=200\\) et \\(\\text{SCR}=50\\), le \\(R^2\\) vaut :', ['0,25', '0,75', '4', '150'], 1,
               '\\(R^2=1-\\text{SCR}/\\text{SCT}=1-50/200=0{,}75\\).')]
Q['2.3.3'] = [('Si \\(r=-0{,}9\\) entre \\(X\\) et \\(Y\\), le \\(R^2\\) du modèle linéaire simple vaut :', ['−0,81', '0,81', '0,9', '−0,9'], 1,
               'Dans le modèle simple avec constante, \\(R^2=r^2\\).')]
Q['2.4.1'] = [('Sous les hypothèses de Gauss-Markov, \\(\\mathbb{E}[\\widehat{b}]\\) vaut :', ['0', '\\(b\\)', '\\(\\widehat{b}\\)', '\\(\\sigma^2\\)'], 1,
               'Les estimateurs des MCO sont sans biais.'),
              ('L’absence de biais signifie que l’estimation obtenue sur un échantillon donné est exacte.', VF, 1,
               'Elle signifie que l’estimateur est juste en moyenne sur l’ensemble des échantillons possibles.')]
Q['2.4.2'] = [('La variance de \\(\\widehat{b}\\) dans le modèle simple vaut :', ['\\(\\sigma^2/(n\\widetilde{\\mathbf{Var}}(X))\\)', '\\(\\sigma^2\\widetilde{\\mathbf{Var}}(X)\\)', '\\(\\sigma^2/n\\)', '\\(n\\sigma^2\\)'], 0,
               'Elle diminue quand \\(n\\) augmente et quand les \\(X_i\\) sont dispersés.')]
Q['2.4.3'] = [('BLUE signifie :', ['meilleur estimateur linéaire sans biais', 'estimateur sans variance', 'estimateur biaisé mais convergent', 'estimateur bayésien'], 0,
               'Best Linear Unbiased Estimator : variance minimale parmi les estimateurs linéaires sans biais.')]
Q['2.5.1'] = [('Pourquoi divise-t-on la SCR par \\(n-2\\) et non par \\(n\\) dans le modèle simple ?', ['par convention', 'pour obtenir un estimateur sans biais de \\(\\sigma^2\\), deux paramètres ayant été estimés', 'pour que le \\(R^2\\) soit positif', 'parce que \\(n\\geq 2\\)'], 1,
               'Estimer \\(a\\) et \\(b\\) fait perdre deux degrés de liberté.'),
              ('\\(\\widehat{\\sigma}^2\\) mesure :', ['la dispersion des \\(X_i\\)', 'la dispersion des perturbations autour de la droite', 'la variance de \\(Y\\)', 'la pente'], 1,
               'C’est un estimateur de la variance commune des perturbations.')]
Q['2.5.2'] = [('Si l’on quadruple la taille de l’échantillon, toutes choses égales par ailleurs, l’erreur-type de \\(\\widehat{b}\\) est :', ['multipliée par 4', 'divisée par 2', 'divisée par 4', 'inchangée'], 1,
               'La variance est en \\(1/n\\), l’erreur-type en \\(1/\\sqrt{n}\\).')]
Q['2.5.3'] = [('Les résidus des MCO sont, en général :', ['indépendants et de même variance', 'corrélés entre eux et de variances différentes', 'tous nuls', 'égaux aux perturbations'], 1,
               'Même sous homoscédasticité des perturbations, la variance d’un résidu dépend de l’effet de levier du point.'),
              ('Un point très éloigné de \\(\\overline{\\textbf{X}}\\) a un résidu de variance :', ['plus grande', 'plus petite', 'identique', 'nulle'], 1,
               'La droite passe près des points à fort levier : leur résidu varie moins.')]
Q['2.6.1'] = [('Dans un modèle sans constante, le \\(R^2\\) usuel :', ['peut sortir de \\([0,1]\\)', 'vaut toujours 1', 'est toujours plus grand', 'vaut \\(r^2\\)'], 0,
               'L’équation d’analyse de la variance n’est plus vérifiée sans constante.'),
              ('Supprimer la constante est justifié quand :', ['le \\(R^2\\) augmente', 'la théorie impose que \\(Y\\) soit nul quand \\(X\\) est nul', 'la constante est négative', 'n est petit'], 1,
               'C’est un choix théorique, pas un ajustement statistique.')]
Q['2.6.2'] = [('Si l’on exprime \\(Y\\) en milliers d’euros au lieu d’euros, le \\(R^2\\) :', ['est divisé par 1 000', 'est inchangé', 'est multiplié par 1 000', 'devient négatif'], 1,
               'Le \\(R^2\\) ne dépend pas des unités.')]
Q['2.6.3'] = [('Dans \\(\\ln(Y)=a+b\\ln(X)+u\\), \\(b=0{,}5\\) signifie qu’une hausse de 1 % de \\(X\\) :', ['augmente \\(Y\\) de 0,5 unité', 'augmente \\(Y\\) d’environ 0,5 %', 'augmente \\(Y\\) de 50 %', 'n’a pas d’effet'], 1,
               'Modèle log-log : \\(b\\) est une élasticité.'),
              ('Dans \\(Y=a+b\\ln(X)+u\\), une hausse de 1 % de \\(X\\) fait varier \\(Y\\) d’environ :', ['\\(b\\)', '\\(b/100\\)', '\\(100b\\)', '\\(b\\) %'], 1,
               'Modèle niveau-log : \\(\\Delta Y\\approx b\\,\\Delta\\ln X = b\\times 0{,}01\\).')]

# =============================================================================
# Chapitre 3
# =============================================================================
Q['3.1.1'] = [('Le biais d’omission apparaît si la variable omise :', ['est corrélée au régresseur conservé et influence \\(Y\\)', 'est indépendante de tout', 'n’influence pas \\(Y\\)', 'est une constante'], 0,
               'Les deux conditions sont nécessaires.'),
              ('Si la variable omise influence positivement \\(Y\\) et est positivement corrélée à \\(X\\), le coefficient de \\(X\\) est :', ['sous-estimé', 'surestimé', 'sans biais', 'nul'], 1,
               'Une partie de l’effet de la variable omise est attribuée à \\(X\\).')]
Q['3.1.2'] = [('Dans un modèle à \\(k\\) régresseurs avec constante, combien de coefficients estime-t-on ?', ['\\(k\\)', '\\(k+1\\)', '\\(n\\)', '\\(n-k\\)'], 1,
               'Les \\(k\\) pentes et la constante.')]
Q['3.1.3'] = [('La multicolinéarité stricte rend :', ['\\(\\textbf{X}^T\\textbf{X}\\) non inversible', 'les résidus nuls', 'le \\(R^2\\) égal à 0', 'les perturbations hétéroscédastiques'], 0,
               'Une colonne est combinaison linéaire des autres : \\(\\textbf{X}\\) n’est plus de plein rang.'),
              ('Introduire une indicatrice pour chacune des deux modalités d’une variable binaire en plus de la constante provoque :', ['de l’hétéroscédasticité', 'une multicolinéarité stricte', 'un biais d’omission', 'rien de particulier'], 1,
               'Les deux indicatrices somment à la colonne de 1 : c’est le piège des variables muettes.')]
Q['3.2.1'] = [('L’estimateur des MCO du modèle multiple s’écrit :', ['\\(\\textbf{X}^T\\textbf{Y}\\)', '\\((\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\textbf{Y}\\)', '\\(\\textbf{X}^{-1}\\textbf{Y}\\)', '\\((\\textbf{X}\\textbf{X}^T)^{-1}\\textbf{Y}\\)'], 1,
               'On résout les équations normales \\(\\textbf{X}^T\\textbf{X}\\widehat{\\textbf{b}}=\\textbf{X}^T\\textbf{Y}\\).')]
Q['3.2.2'] = [('Dans le modèle multiple avec constante, le point moyen vérifie l’équation estimée.', VF, 0,
               'La première équation normale garantit que \\(\\overline{\\textbf{Y}}=\\widehat{b}_0+\\widehat{b}_1\\overline{\\textbf{X}}_1+\\dots+\\widehat{b}_k\\overline{\\textbf{X}}_k\\).'),
              (r"""La quantité \(\textbf{X}^T\widehat{\textbf{u}}\) vaut :""", ['\\(\\textbf{0}\\)', '\\(\\textbf{Y}\\)', '\\(\\widehat{\\textbf{b}}\\)', '\\(\\textbf{I}\\)'], 0,
               'Les résidus sont orthogonaux à toutes les colonnes de \\(\\textbf{X}\\).')]
Q['3.2.3'] = [('La matrice \\(\\textbf{P}_X=\\textbf{X}(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\) transforme \\(\\textbf{Y}\\) en :', ['\\(\\widehat{\\textbf{u}}\\)', '\\(\\widehat{\\textbf{Y}}\\)', '\\(\\widehat{\\textbf{b}}\\)', '\\(\\textbf{X}\\)'], 1,
               'C’est la matrice de projection sur l’espace engendré par les colonnes de \\(\\textbf{X}\\).'),
              ('La trace de \\(\\textbf{P}_X\\) vaut :', ['\\(n\\)', 'le nombre de colonnes de \\(\\textbf{X}\\)', '0', '1'], 1,
               'Pour une matrice de projection, la trace est égale au rang ; on s’en sert pour montrer que \\(\\mathbb{E}[\\text{SCR}]=(n-K)\\sigma^2\\).')]
Q['3.3.1'] = [('L’absence de biais de \\(\\widehat{\\textbf{b}}\\) repose sur :', ['l’homoscédasticité', 'le fait que les perturbations sont d’espérance nulle et \\(\\textbf{X}\\) non stochastique', 'la normalité', 'un grand échantillon'], 1,
               '\\(\\widehat{\\textbf{b}}=\\textbf{b}+(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\textbf{u}\\), d’espérance \\(\\textbf{b}\\).')]
R['3.3.1'] = ['L’homoscédasticité et l’absence d’autocorrélation ne servent pas à l’absence de biais : elles n’interviennent que pour la variance.']
Q['3.3.2'] = [('La matrice de variance-covariance de \\(\\widehat{\\textbf{b}}\\) sous Gauss-Markov est :', ['\\(\\sigma^2\\textbf{I}\\)', '\\(\\sigma^2(\\textbf{X}^T\\textbf{X})^{-1}\\)', '\\(\\sigma^2\\textbf{X}^T\\textbf{X}\\)', '\\((\\textbf{X}^T\\textbf{X})^{-1}\\)'], 1,
               'Ses termes diagonaux sont les variances des coefficients, les autres leurs covariances.'),
              ('Les estimateurs \\(\\widehat{b}_1\\) et \\(\\widehat{b}_2\\) de deux pentes sont toujours indépendants.', VF, 1,
               'Leur covariance est un terme hors diagonale de \\(\\sigma^2(\\textbf{X}^T\\textbf{X})^{-1}\\), non nul en général.')]
R['3.3.3'] = ['La démonstration consiste à écrire tout estimateur linéaire sans biais comme l’estimateur des MCO plus un terme, puis à montrer que ce terme ne peut qu’ajouter de la variance.']
Q['3.3.3'] = [('Le théorème de Gauss-Markov compare les MCO à :', ['tous les estimateurs possibles', 'les estimateurs linéaires sans biais', 'les estimateurs biaisés', 'le maximum de vraisemblance uniquement'], 1,
               'Un estimateur biaisé (comme la régression ridge) peut avoir une variance plus faible.'),
              ('Selon Gauss-Markov, la régression ridge ne peut pas avoir une erreur quadratique plus faible que les MCO.', VF, 1,
               'Le théorème ne vaut que pour les estimateurs sans biais ; la ridge est biaisée et peut faire mieux en erreur quadratique.')]
R['3.4.1'] = ['On divise par \\(n-K\\), où \\(K\\) est le nombre de coefficients estimés (\\(k+1\\) avec une constante) : c’est le nombre de degrés de liberté.']
Q['3.4.1'] = [('Avec \\(n=50\\) observations, 3 régresseurs et une constante, \\(\\widehat{\\sigma}^2\\) vaut :', ['\\(\\text{SCR}/50\\)', '\\(\\text{SCR}/47\\)', '\\(\\text{SCR}/46\\)', '\\(\\text{SCR}/3\\)'], 2,
               'On estime 4 coefficients : \\(n-K=50-4=46\\).')]
R['3.4.2'] = ['Une erreur-type grande au regard du coefficient signale un effet mal mesuré : c’est le rapport des deux qui sert au test de Student.']
Q['3.4.2'] = [('L’erreur-type de \\(\\widehat{b}_j\\) est :', ['la racine du \\(j\\)-ème terme diagonal de \\(\\widehat{\\sigma}^2(\\textbf{X}^T\\textbf{X})^{-1}\\)', 'la SCR', '\\(\\widehat{b}_j/\\sqrt{n}\\)', 'le \\(R^2\\)'], 0,
               'On remplace \\(\\sigma^2\\) par son estimateur sans biais.'),
              ('La multicolinéarité a tendance à :', ['réduire les erreurs-types', 'gonfler les erreurs-types', 'annuler le \\(R^2\\)', 'biaiser les coefficients'], 1,
               'Les régresseurs corrélés rendent \\((\\textbf{X}^T\\textbf{X})^{-1}\\) grande : les coefficients sont mal séparés.')]
R['3.4.3'] = ['La matrice de variance-covariance des résidus est \\(\\sigma^2(\\textbf{I}-\\textbf{P}_X)\\) : les résidus sont corrélés et de variances inégales, même si les perturbations ne le sont pas.']
Q['3.4.3'] = [('La variance du résidu \\(\\widehat{u}_i\\) vaut :', ['\\(\\sigma^2\\)', '\\(\\sigma^2(1-h_{ii})\\), où \\(h_{ii}\\) est le terme diagonal de \\(\\textbf{P}_X\\)', '\\(\\sigma^2h_{ii}\\)', '0'], 1,
               'Plus le levier \\(h_{ii}\\) est grand, plus le résidu est petit en moyenne.')]
Q['3.5.1'] = [('Les MCG s’appliquent quand la matrice de variance-covariance des perturbations est :', ['\\(\\sigma^2\\textbf{I}\\)', '\\(\\sigma^2\\boldsymbol{\\Omega}\\) avec \\(\\boldsymbol{\\Omega}\\neq\\textbf{I}\\) connue', 'nulle', 'inconnue et quelconque'], 1,
               'Si \\(\\boldsymbol{\\Omega}\\) doit être estimée, on parle de MCQG.')]
Q['3.5.2'] = [('Sous hétéroscédasticité, les estimateurs des MCO sont :', ['biaisés', 'sans biais mais plus de variance minimale', 'nuls', 'toujours les meilleurs'], 1,
               'L’absence de biais ne dépend pas de la variance des perturbations ; l’optimalité, si.')]
Q['3.5.3'] = [('Dans un processus AR(1) \\(u_t=\\rho u_{t-1}+v_t\\), la condition de stationnarité est :', ['\\(\\rho>1\\)', '\\(|\\rho|<1\\)', '\\(\\rho=0\\)', '\\(\\rho<0\\)'], 1,
               'Au-delà, la variance explose.')]
Q['3.6.1'] = [('Un symptôme classique de quasi-multicolinéarité est :', ['un \\(R^2\\) élevé avec des coefficients individuellement non significatifs', 'un \\(R^2\\) nul', 'des résidus tous positifs', 'une statistique de Durbin-Watson égale à 2'], 0,
               'Les régresseurs expliquent bien \\(Y\\) ensemble, mais leurs effets propres sont mal séparés.'),
              ('Augmenter la taille de l’échantillon est une façon d’atténuer la quasi-multicolinéarité.', VF, 0,
               'Davantage d’observations réduit les variances des estimateurs.')]
Q['3.6.2'] = [('Si une contrainte linéaire imposée est vraie, l’estimateur des MCC est :', ['biaisé', 'sans biais et de variance plus faible', 'identique aux MCO', 'non défini'], 1,
               'On ajoute une information juste : on gagne en précision sans biais.')]
Q['3.6.3'] = [('Quand le paramètre de pénalisation de la ridge tend vers 0, on retrouve :', ['les MCO', 'des coefficients nuls', 'les MCG', 'la moyenne de \\(Y\\)'], 0,
               'Sans pénalité, la ridge coïncide avec les MCO.')]
R['3.7.1'] = ['Sans constante, la droite passe par l’origine et non plus par le point moyen ; la somme des résidus n’est plus nulle.']
Q['3.7.1'] = [('Sans constante, la somme des résidus des MCO est toujours nulle.', VF, 1,
               'La première équation normale vient de la constante ; sans elle, rien ne l’impose.'),
              ('Dans un modèle sans constante, quelle mesure de qualité faut-il utiliser avec prudence ?', ['la SCR', 'le \\(R^2\\) usuel', 'l’erreur-type', 'le nombre d’observations'], 1,
               'Le \\(R^2\\) usuel n’a plus son interprétation habituelle et peut même être négatif.')]
Q['3.7.2'] = [('Dans \\(Y=b_0+b_1X+b_2X^2+u\\) avec \\(b_1>0\\) et \\(b_2<0\\), l’effet marginal de \\(X\\) s’annule en :', ['\\(X=-b_1/(2b_2)\\)', '\\(X=b_1/b_2\\)', '\\(X=0\\)', 'jamais'], 0,
               'On annule la dérivée \\(b_1+2b_2X\\) : c’est le seuil au-delà duquel l’effet devient négatif.')]
Q['3.7.3'] = [('Contrairement au \\(R^2\\), le \\(R^2\\) ajusté peut diminuer quand on ajoute une variable.', VF, 0,
               'Il pénalise la perte de degrés de liberté.')]
Q['3.8.1'] = [('Dans \\(\\text{Salaire}=b_0+b_1\\text{Femme}+\\dots\\), \\(b_1\\) mesure :', ['le salaire moyen des femmes', 'l’écart de salaire entre femmes et hommes, les autres variables étant fixées', 'la proportion de femmes', 'l’effet de l’ancienneté'], 1,
               'Le coefficient d’une indicatrice est un écart par rapport à la modalité de référence.'),
              ('Le coefficient d’une variable d’interaction \\(D\\times X\\) mesure :', ['l’effet moyen de \\(D\\)', 'la différence d’effet de \\(X\\) entre les deux groupes définis par \\(D\\)', 'l’effet de \\(X\\) seul', 'rien d’interprétable'], 1,
               'L’effet marginal de \\(X\\) vaut \\(b_X\\) dans le groupe de référence et \\(b_X+b_{DX}\\) dans l’autre.')]
Q['3.8.2'] = [('L’hypothèse clé du modèle de doubles différences est :', ['l’absence de groupe témoin', 'des tendances parallèles en l’absence de traitement', 'l’homoscédasticité', 'une seule période'], 1,
               'Sans traitement, les deux groupes auraient évolué de la même façon.'),
              ('Dans le modèle diff-in-diff, l’effet du traitement est le coefficient :', ['de l’indicatrice de groupe', 'de l’indicatrice de période', 'de l’interaction groupe × période', 'de la constante'], 2,
               'C’est l’écart d’évolution entre groupe traité et groupe témoin.')]
Q['3.8.3'] = [('Les perturbations d’un modèle de probabilité linéaire sont nécessairement :', ['homoscédastiques', 'hétéroscédastiques', 'normales', 'nulles'], 1,
               'La variance d’une variable de Bernoulli de paramètre \\(p\\) est \\(p(1-p)\\), qui dépend des régresseurs.')]

# =============================================================================
# Chapitre 4
# =============================================================================
Q['4.1.1'] = [('Si \\(X\\sim\\mathcal{N}(\\mu,\\sigma^2)\\), \\((X-\\mu)/\\sigma\\) suit :', ['\\(\\mathcal{N}(0,1)\\)', '\\(\\mathcal{N}(\\mu,1)\\)', 'une loi de Student', 'une loi du \\(\\chi^2\\)'], 0,
               'Centrer et réduire une variable gaussienne donne la loi normale centrée réduite.')]
Q['4.1.2'] = [('Sous normalité des perturbations, \\((n-K)\\widehat{\\sigma}^2/\\sigma^2\\) suit :', ['\\(\\mathcal{N}(0,1)\\)', 'une loi du \\(\\chi^2\\) à \\(n-K\\) degrés de liberté', 'une loi de Student', 'une loi de Fisher'], 1,
               'C’est ce qui permet de remplacer \\(\\sigma\\) par \\(\\widehat{\\sigma}\\) dans les tests.'),
              ('Sous normalité des perturbations, \\(\\widehat{\\textbf{b}}\\) suit une loi normale.', VF, 0,
               'C’est une transformation linéaire du vecteur gaussien \\(\\textbf{u}\\).')]
Q['4.1.3'] = [('Une p-value de 0,30 au test de Shapiro-Wilk conduit, au niveau 5 %, à :', ['rejeter la normalité', 'ne pas rejeter la normalité', 'conclure que les erreurs sont normales avec certitude', 'refaire le test'], 1,
               'On ne rejette pas l’hypothèse nulle ; cela ne prouve pas qu’elle soit vraie.')]
Q['4.2.1'] = [('Une loi du \\(\\chi^2\\) à \\(\\nu\\) degrés de liberté est la loi de :', ['la somme de \\(\\nu\\) carrés de variables normales centrées réduites indépendantes', 'la moyenne de \\(\\nu\\) normales', 'un rapport de deux normales', 'la somme de \\(\\nu\\) lois de Student'], 0,
               'C’est sa définition.'),
              ('L’espérance d’une loi du \\(\\chi^2\\) à \\(\\nu\\) degrés de liberté vaut :', ['\\(1\\)', '\\(\\nu\\)', '\\(2\\nu\\)', '\\(\\sqrt{\\nu}\\)'], 1,
               'Chaque carré de normale centrée réduite a pour espérance 1.')]
R['4.2.1'] = ['La loi du \\(\\chi^2\\) est à valeurs positives et asymétrique ; elle sert à construire les lois de Student et de Fisher.']
Q['4.2.2'] = [('Quand le nombre de degrés de liberté devient grand, la loi de Student se rapproche de :', ['la loi du \\(\\chi^2\\)', 'la loi normale centrée réduite', 'la loi de Fisher', 'la loi uniforme'], 1,
               'Avec beaucoup d’observations, la valeur critique bilatérale à 5 % tend vers 1,96.')]
Q['4.2.3'] = [('Le test de significativité globale teste :', ['la nullité de la constante', 'la nullité simultanée de toutes les pentes', 'la normalité', 'l’homoscédasticité'], 1,
               'Il compare le modèle complet au modèle réduit à la constante.')]
Q['4.3.1'] = [('Une statistique de Durbin-Watson proche de 0 indique :', ['une autocorrélation positive des erreurs', 'une autocorrélation négative', 'l’absence d’autocorrélation', 'de l’hétéroscédasticité'], 0,
               '\\(DW\\approx 2(1-\\widehat{\\rho})\\) : \\(DW\\) proche de 0 correspond à \\(\\widehat{\\rho}\\) proche de 1.')]
Q['4.3.2'] = [('Le test de Ljung-Box porte sur :', ['une seule autocorrélation', 'plusieurs autocorrélations des résidus à la fois', 'la variance des résidus', 'la normalité'], 1,
               'Il cumule les carrés des autocorrélations empiriques jusqu’à un retard donné.'),
              ('Le test de Breusch-Godfrey reste valable quand le modèle contient la variable expliquée retardée.', VF, 0,
               'C’est son avantage sur le test de Durbin-Watson.')]
R['4.3.3'] = ['On régresse les résidus sur les régresseurs et sur les résidus retardés, puis on teste par un test de Fisher la nullité jointe des coefficients des résidus retardés.',
              'Cette démarche est celle du test de Breusch-Godfrey, présentée sous la forme d’un test de contraintes linéaires.']
Q['4.3.3'] = [('Dans cette approche, l’hypothèse nulle est :', ['les coefficients des résidus retardés sont tous nuls', 'les résidus sont normaux', 'le \\(R^2\\) vaut 1', 'la constante est nulle'], 0,
               'Sous (H₀), le passé des résidus n’aide pas à prévoir les résidus actuels : pas d’autocorrélation.')]
R['4.4.1'] = ['Le test de Goldfeld-Quandt suppose qu’on sait quelle variable pilote la variance : on trie les observations selon elle avant de comparer les deux sous-échantillons.']
Q['4.4.1'] = [('Le test de Goldfeld-Quandt compare :', ['les SCR de deux sous-échantillons triés selon la variable soupçonnée', 'deux \\(R^2\\)', 'les moyennes de deux groupes', 'deux constantes'], 0,
               'Le rapport des SCR (divisées par leurs degrés de liberté) suit une loi de Fisher sous homoscédasticité.')]
R['4.4.2'] = ['On régresse les carrés des résidus sur les régresseurs : s’ils expliquent significativement ces carrés, la variance n’est pas constante.']
Q['4.4.2'] = [('Dans le test de Breusch-Pagan, on régresse :', ['\\(Y\\) sur les résidus', 'les carrés des résidus sur les régresseurs', 'les résidus sur leur passé', '\\(X\\) sur \\(Y\\)'], 1,
               'L’hypothèse nulle est la nullité des pentes de cette régression auxiliaire.'),
              ('La statistique \\(nR^2\\) de la régression auxiliaire suit, sous (H₀), asymptotiquement :', ['une loi normale', 'une loi du \\(\\chi^2\\)', 'une loi de Student', 'une loi uniforme'], 1,
               'Le nombre de degrés de liberté est le nombre de régresseurs de la régression auxiliaire.')]
R['4.4.3'] = ['Le test de White ajoute aux régresseurs leurs carrés et leurs produits croisés : il détecte des formes d’hétéroscédasticité très générales, au prix de nombreux degrés de liberté.']
Q['4.4.3'] = [('Avec deux régresseurs \\(X_1\\) et \\(X_2\\), la régression auxiliaire de White contient :', ['\\(X_1\\) et \\(X_2\\) seulement', '\\(X_1\\), \\(X_2\\), \\(X_1^2\\), \\(X_2^2\\) et \\(X_1X_2\\)', 'les résidus retardés', 'aucune variable'], 1,
               'Les niveaux, les carrés et le produit croisé.')]
R['4.5.1'] = ['Des corrélations faibles deux à deux ne suffisent pas à exclure la multicolinéarité : une variable peut être combinaison de plusieurs autres.']
Q['4.5.1'] = [('Des corrélations deux à deux toutes inférieures à 0,5 garantissent l’absence de multicolinéarité.', VF, 1,
               'Une variable peut être presque combinaison linéaire de plusieurs autres sans être fortement corrélée à chacune.'),
              ('Une corrélation de 0,98 entre deux régresseurs laisse craindre :', ['de l’hétéroscédasticité', 'une quasi-multicolinéarité', 'de l’autocorrélation', 'un biais d’omission'], 1,
               'Les deux variables portent presque la même information.')]
R['4.5.2'] = ['L’hypothèse nulle du test de Farrar-Glauber est l’orthogonalité des régresseurs ; la statistique repose sur le déterminant de la matrice des corrélations.']
Q['4.5.2'] = [('Un déterminant de la matrice des corrélations proche de 0 indique :', ['des régresseurs presque orthogonaux', 'une forte multicolinéarité', 'des résidus nuls', 'un modèle parfait'], 1,
               'Il vaut 1 pour des régresseurs orthogonaux et tend vers 0 quand ils deviennent liés.')]
R['4.5.3'] = ['L’indice de conditionnement est la racine du rapport entre la plus grande et la plus petite valeur propre de la matrice \\(\\textbf{X}^T\\textbf{X}\\) normalisée.']
Q['4.5.3'] = [('Une très petite valeur propre de \\(\\textbf{X}^T\\textbf{X}\\) normalisée signale :', ['une quasi-colinéarité entre les régresseurs', 'un \\(R^2\\) élevé', 'de l’autocorrélation', 'des erreurs normales'], 0,
               'Elle correspond à une combinaison linéaire des colonnes presque nulle.'),
              ('L’indice de conditionnement est d’autant plus grand que la multicolinéarité est forte.', VF, 0,
               'Le rapport entre valeurs propres extrêmes explose quand la plus petite tend vers 0.')]

# =============================================================================
# Chapitre 5 (hors programme)
# =============================================================================
R['5.1.1'] = ['Une erreur de mesure sur la variable explicative rend le régresseur observé corrélé à la perturbation du modèle estimé.',
              'Dans le modèle simple, le coefficient estimé par les MCO est alors biaisé vers 0 : c’est le biais d’atténuation.',
              'Une erreur de mesure sur la seule variable expliquée ne biaise pas les MCO : elle augmente seulement la variance des perturbations.']
Q['5.1.1'] = [('Une erreur de mesure sur la variable explicative conduit, dans le modèle simple, à :', ['surestimer la pente en valeur absolue', 'sous-estimer la pente en valeur absolue', 'une estimation sans biais', 'un \\(R^2\\) égal à 1'], 1,
               'C’est le biais d’atténuation.'),
              ('Une erreur de mesure purement aléatoire sur \\(Y\\) seulement biaise les MCO.', VF, 1,
               'Elle s’ajoute à la perturbation : les estimateurs restent sans biais, mais moins précis.')]
R['5.1.2'] = ['La loi d’un vecteur aléatoire est décrite par sa loi jointe ; les lois marginales s’en déduisent, mais l’inverse est faux en général.',
              'Deux variables sont indépendantes si, et seulement si, leur loi jointe est le produit de leurs lois marginales.']
Q['5.1.2'] = [('Connaître les lois marginales de \\(X\\) et de \\(Y\\) suffit à connaître leur loi jointe.', VF, 1,
               'Il faut en plus connaître leur dépendance ; c’est suffisant seulement si elles sont indépendantes.')]
R['5.1.3'] = [r"""Ici, \(\mathbb{E}[X\mid Y]\) est une variable aléatoire, fonction de \(Y\), et non un nombre.""",
              'Théorème de l’espérance totale : \\(\\mathbb{E}\\big[\\mathbb{E}[X\\mid Y]\\big]=\\mathbb{E}[X]\\).',
              'L’espérance conditionnelle est la meilleure prévision de \\(X\\) par une fonction de \\(Y\\), au sens de l’erreur quadratique.']
Q['5.1.3'] = [(r"""La quantité \(\mathbb{E}\big[\mathbb{E}[X\mid Y]\big]\) vaut :""", ['\\(\\mathbb{E}[Y]\\)', '\\(\\mathbb{E}[X]\\)', '\\(X\\)', '0'], 1,
               'C’est le théorème de l’espérance totale.'),
              (r"""La quantité \(\mathbb{E}[X\mid Y]\) est :""", ['un nombre réel', 'une variable aléatoire fonction de \\(Y\\)', 'une variable aléatoire fonction de \\(X\\) seule', 'une probabilité'], 1,
               'Elle vaut \\(g(Y)\\), où \\(g(y)=\\mathbb{E}[X\\mid Y=y]\\).')]
R['5.1.4'] = ['Un régresseur est exogène s’il n’est pas corrélé aux perturbations ; sinon il est endogène et les MCO sont biaisés et non convergents.',
              'L’endogénéité a trois sources classiques : erreurs de mesure, variables omises et simultanéité.']
Q['5.1.4'] = [('Laquelle de ces situations ne crée pas d’endogénéité ?', ['une erreur de mesure sur un régresseur', 'une variable omise corrélée à un régresseur', 'une causalité simultanée entre \\(X\\) et \\(Y\\)', 'des perturbations hétéroscédastiques'], 3,
               'L’hétéroscédasticité dégrade l’efficacité, mais ne rend pas les régresseurs corrélés aux perturbations.')]
R['5.2.1'] = ['Un estimateur est convergent (consistant) s’il se rapproche de la vraie valeur quand la taille de l’échantillon augmente.',
              'Sous exogénéité, les MCO sont convergents ; sous endogénéité, ils convergent vers une valeur fausse.',
              'Absence de biais et convergence sont deux propriétés distinctes : aucune n’implique l’autre.']
Q['5.2.1'] = [('Un estimateur sans biais est nécessairement convergent.', VF, 1,
               'L’exemple du cours : \\(X_1\\) seul est un estimateur sans biais de l’espérance, mais il ne converge pas.'),
              ('Si un régresseur est endogène, quand \\(n\\) augmente, l’estimateur des MCO :', ['converge vers la vraie valeur', 'converge vers une valeur différente de la vraie', 'devient sans biais', 'n’existe plus'], 1,
               'L’erreur ne disparaît pas avec la taille de l’échantillon.')]
R['5.2.2'] = ['Un instrument doit être corrélé au régresseur endogène (pertinence) et non corrélé aux perturbations (exogénéité).',
              'L’estimateur des doubles moindres carrés régresse d’abord le régresseur endogène sur les instruments, puis \\(Y\\) sur la valeur ajustée obtenue.',
              'Un instrument faiblement corrélé au régresseur donne des estimations très imprécises.']
Q['5.2.2'] = [('Les deux conditions que doit remplir un instrument sont :', ['être corrélé au régresseur endogène et non corrélé aux perturbations', 'être corrélé aux perturbations', 'être indépendant du régresseur', 'être une variable dichotomique'], 0,
               'Pertinence et exogénéité.'),
              ('Dans les doubles moindres carrés, la première étape consiste à :', ['régresser \\(Y\\) sur les instruments', 'régresser le régresseur endogène sur les instruments', 'calculer le \\(R^2\\)', 'tester la normalité'], 1,
               'On en tire la partie du régresseur expliquée par les instruments, purgée de l’endogénéité.')]
R['5.2.3'] = ['Dans un système d’équations simultanées, une variable expliquée d’une équation apparaît comme régresseur dans une autre : elle est endogène.',
              'Dans le modèle keynésien, estimer la fonction de consommation par les MCO biaise la propension marginale à consommer, car le revenu dépend de la consommation.']
Q['5.2.3'] = [('Dans \\(C_t=c_0+c_1Y_t+u_t\\) et \\(Y_t=C_t+I_t\\), le revenu \\(Y_t\\) est :', ['exogène', 'endogène, car il dépend de \\(u_t\\)', 'constant', 'un instrument'], 1,
               'Un choc sur la consommation modifie le revenu : \\(Y_t\\) est corrélé à \\(u_t\\).'),
              ('Dans ce modèle, l’investissement \\(I_t\\), supposé exogène, peut servir d’instrument pour \\(Y_t\\).', VF, 0,
               'Il est corrélé au revenu et, par hypothèse, non corrélé à la perturbation de la consommation.')]
R['5.3.1'] = ['L’estimateur du maximum de vraisemblance choisit la valeur du paramètre qui rend l’échantillon observé le plus probable.',
              'Dans le modèle linéaire à erreurs gaussiennes, il coïncide avec les MCO pour les coefficients, mais estime \\(\\sigma^2\\) par \\(\\text{SCR}/n\\), qui est biaisé.',
              'Sous des conditions générales, il est convergent et asymptotiquement normal.']
Q['5.3.1'] = [('Dans le modèle linéaire gaussien, l’estimateur du maximum de vraisemblance de \\(\\textbf{b}\\) est :', ['différent des MCO', 'égal à l’estimateur des MCO', 'toujours nul', 'biaisé'], 1,
               'Maximiser la vraisemblance revient à minimiser la somme des carrés des résidus.'),
              ('L’estimateur du maximum de vraisemblance de \\(\\sigma^2\\) dans ce modèle est sans biais.', VF, 1,
               'Il divise la SCR par \\(n\\) au lieu de \\(n-K\\) : il est biaisé, mais convergent.')]
R['5.3.2'] = ['Sans normalité des erreurs, les statistiques de Student et de Fisher ne suivent plus exactement leurs lois, mais restent valables asymptotiquement.',
              'Le test de Wald compare l’écart des estimations aux contraintes en tenant compte de leur variance ; il suit asymptotiquement une loi du \\(\\chi^2\\).']
Q['5.3.2'] = [('Sans hypothèse de normalité des erreurs, le test de Student :', ['n’a plus aucune valeur', 'reste valable pour de grands échantillons', 'devient exact', 'ne s’applique qu’au \\(R^2\\)'], 1,
               'Par le théorème central limite, la statistique suit asymptotiquement une loi normale.'),
              ('Pour \\(q\\) contraintes, la statistique de Wald suit asymptotiquement :', ['une loi du \\(\\chi^2\\) à \\(q\\) degrés de liberté', 'une loi normale', 'une loi de Student à \\(n\\) degrés de liberté', 'une loi uniforme'], 0,
               'Elle vaut asymptotiquement \\(q\\) fois la statistique de Fisher.')]

# =============================================================================
# Conclusions de chapitre
# =============================================================================
Q['2.7'] = [('Pourquoi passe-t-on du modèle simple au modèle multiple ?', ['pour augmenter mécaniquement le \\(R^2\\)', 'pour éviter le biais d’omission et isoler l’effet propre de chaque variable', 'parce que le modèle simple est faux', 'pour supprimer les perturbations'], 1,
             'Tenir compte des autres déterminants de \\(Y\\) permet d’estimer des effets « toutes choses égales par ailleurs ».')]
Q['3.10'] = [('Face à des erreurs autocorrélées, la méthode adaptée est :', ['la ridge', 'les MCG ou MCQG', 'supprimer la constante', 'ajouter des indicatrices'], 1,
             'Les MCG transforment le modèle pour retrouver des perturbations sphériques.')]
Q['4.6'] = [('Une p-value de 0,03 conduit à rejeter (H₀) :', ['aux niveaux 5 % et 10 %, mais pas à 1 %', 'à tous les niveaux', 'à aucun niveau', 'au niveau 1 % seulement'], 0,
             'On rejette dès que le niveau du test dépasse la p-value.')]

# =============================================================================
# Data mining
# =============================================================================
R['B.1.1'] = ['Le langage humain est ancré dans l’expérience du corps et du monde : c’est ce qui rend si difficile de doter une machine d’une véritable compréhension.']
Q['B.1.1'] = [('Le test de Turing évalue :', ['la vitesse de calcul d’une machine', 'la capacité d’une machine à se faire passer pour un humain dans une conversation', 'la mémoire d’une machine', 'la conscience d’une machine'], 1,
               'Il porte sur le comportement conversationnel, pas sur la compréhension réelle.')]
Q['B.1.2'] = [('Un modèle de langage qui rédige des textes convaincants est un exemple d’IA forte.', VF, 1,
               'Il excelle sur une tâche sans conscience ni compréhension générale : c’est une IA faible.')]
Q['B.2.1'] = [('En apprentissage supervisé, les données d’entraînement contiennent :', ['uniquement les variables explicatives', 'les variables explicatives et la réponse connue', 'uniquement la réponse', 'aucune donnée'], 1,
               'Le modèle apprend la relation entre les caractéristiques et la réponse observée.'),
              ('Évaluer un modèle sur les données qui ont servi à l’entraîner surestime sa performance.', VF, 0,
               'C’est pourquoi on réserve un échantillon de test.')]
Q['B.2.2'] = [('Une forêt aléatoire agrège :', ['un seul arbre très profond', 'de nombreux arbres construits sur des échantillons et des variables tirés au hasard', 'des réseaux de neurones', 'des régressions linéaires'], 1,
               'L’agrégation réduit la variance d’un arbre isolé, très instable.'),
              ('L’importance des variables (décroissance moyenne de Gini) indique :', ['le signe de l’effet', 'la contribution de chaque variable à la qualité des découpages', 'la significativité au sens de Student', 'la corrélation avec \\(Y\\)'], 1,
               'Elle mesure combien chaque variable aide à rendre les nœuds plus purs.')]
Q['B.2.3'] = [('Une SVM linéaire cherche l’hyperplan :', ['qui passe par le plus de points', 'qui sépare les classes avec la plus grande marge', 'qui minimise la SCR', 'parallèle aux axes'], 1,
               'La marge est la distance de l’hyperplan aux points les plus proches, les vecteurs de support.'),
              ('Quand les données ne sont pas linéairement séparables, une SVM peut utiliser :', ['un noyau qui plonge les données dans un espace de plus grande dimension', 'un test de Fisher', 'une ACP obligatoire', 'aucune solution'], 0,
               'C’est l’astuce du noyau.')]
Q['B.2.4'] = [('Un neurone artificiel calcule :', ['une moyenne simple', 'une combinaison linéaire de ses entrées, transformée par une fonction d’activation', 'une valeur propre', 'un test statistique'], 1,
               'Sans fonction d’activation non linéaire, un réseau ne serait qu’un modèle linéaire.'),
              ('Les poids d’un réseau de neurones sont choisis pour :', ['minimiser une fonction de perte sur les données d’entraînement', 'maximiser le nombre de neurones', 'rendre les sorties aléatoires', 'égaler 1'], 0,
               'L’apprentissage est un problème d’optimisation, comme les MCO.')]
Q['B.3.1'] = [('Avec \\(k\\) groupes et \\(n\\) observations, la statistique de l’ANOVA à un facteur suit sous (H₀) une loi de Fisher à :', ['\\((k-1,n-k)\\) degrés de liberté', '\\((n,k)\\) degrés de liberté', '\\((k,n)\\) degrés de liberté', '\\((n-1,k-1)\\) degrés de liberté'], 0,
               'Variance inter-groupes sur \\(k-1\\) degrés de liberté, variance intra-groupes sur \\(n-k\\).')]
R['B.3.2'] = ['On teste d’abord l’interaction : si elle est significative, les effets principaux ne s’interprètent plus isolément.']
Q['B.3.2'] = [('Un effet d’interaction significatif entre deux facteurs signifie que :', ['les deux facteurs n’ont aucun effet', 'l’effet d’un facteur dépend du niveau de l’autre', 'les variances sont égales', 'les données sont normales'], 1,
               'Graphiquement, les courbes des moyennes ne sont pas parallèles.'),
              ('Dans l’ANOVA à deux facteurs, la somme des carrés totale se décompose en :', ['effet A + effet B + interaction + résiduelle', 'effet A + résiduelle', 'inter + intra seulement', 'effet B + interaction'], 0,
               'Pour un plan équilibré, la décomposition est exacte.')]
R['B.3.3'] = ['L’ANOVA est un modèle linéaire avec des variables explicatives qualitatives : ses hypothèses (normalité, homoscédasticité, indépendance) sont celles du cours d’économétrie.']
Q['B.3.3'] = [('Le test de Levene sert à vérifier :', ['la normalité', 'l’égalité des variances entre groupes', 'l’indépendance', 'l’égalité des moyennes'], 1,
               'L’homoscédasticité est une hypothèse de l’ANOVA.'),
              ('Après un rejet de l’égalité des moyennes, le test de Tukey permet de :', ['savoir quelles paires de groupes diffèrent', 'tester la normalité', 'calculer le \\(R^2\\)', 'choisir le nombre de groupes'], 0,
               'C’est un test de comparaisons multiples (post hoc).')]
Q['B.4.1'] = [('On réduit les variables avant une ACP quand :', ['elles ont toutes la même unité et la même dispersion', 'elles sont exprimées dans des unités différentes', 'on veut des valeurs propres négatives', 'il y a moins de 3 variables'], 1,
               'Sans réduction, les variables les plus dispersées domineraient les axes.')]
Q['B.4.2'] = [('Dans une ACP normée sur \\(p\\) variables, la somme des valeurs propres vaut :', ['1', '\\(p\\)', '\\(n\\)', '100'], 1,
               'L’inertie totale est la trace de la matrice des corrélations, égale à \\(p\\).')]
R['B.4.3'] = ['Sur le cercle des corrélations, une variable proche du cercle est bien représentée ; deux variables bien représentées et proches sont positivement corrélées.']
Q['B.4.3'] = [('Deux variables bien représentées et diamétralement opposées sur le cercle des corrélations sont :', ['indépendantes', 'fortement corrélées négativement', 'fortement corrélées positivement', 'mal mesurées'], 1,
               'L’angle entre les flèches reflète leur corrélation.'),
              ('Une variable proche du centre du cercle des corrélations est :', ['très bien représentée', 'mal représentée sur ce plan', 'la plus importante', 'constante'], 1,
               'Sa projection est courte : l’essentiel de son information est sur d’autres axes.')]
Q['B.4.4'] = [('La règle de Kaiser, en ACP normée, conserve les axes dont la valeur propre est :', ['supérieure à 1', 'inférieure à 1', 'nulle', 'négative'], 0,
               'Un axe retenu doit résumer plus d’information qu’une variable initiale.'),
              ('La contribution d’un individu à un axe mesure :', ['sa part dans l’inertie de l’axe', 'sa distance à l’origine', 'sa corrélation avec \\(Y\\)', 'sa masse'], 0,
               'Les individus à forte contribution sont ceux qui « font » l’axe.')]
Q['B.5.1'] = [('Sous l’hypothèse d’indépendance, l’effectif théorique de la case \\((i,j)\\) vaut :', ['\\(n_{i\\bullet}n_{\\bullet j}/n\\)', '\\(n_{ij}/n\\)', '\\(n/(pq)\\)', '\\(n_{i\\bullet}+n_{\\bullet j}\\)'], 0,
               'Produit des marges divisé par l’effectif total.')]
Q['B.5.2'] = [('Le profil-ligne d’une modalité est :', ['la ligne du tableau divisée par son total', 'la ligne divisée par l’effectif total', 'la colonne divisée par son total', 'la ligne elle-même'], 0,
               'Il décrit la répartition de la modalité-ligne entre les colonnes.')]
Q['B.5.3'] = [('Dans une AFC d’un tableau \\(p\\times q\\), le nombre d’axes non triviaux est au plus :', ['\\(p+q\\)', '\\(\\min(p,q)-1\\)', '\\(pq\\)', '\\(\\max(p,q)\\)'], 1,
               'Une valeur propre triviale égale à 1 est écartée.')]
Q['B.5.4'] = [('Une modalité placée en élément supplémentaire :', ['contribue à la construction des axes', 'est projetée après coup sans influencer les axes', 'est supprimée', 'reçoit la plus forte contribution'], 1,
               'On la situe dans l’espace construit par les modalités actives.')]
R['B.6.2'] = ['Une valeur propre d’ACM est la moyenne, sur les variables, de leurs rapports de corrélation à l’axe.']
Q['B.6.2'] = [('Le tableau disjonctif complet comporte, pour chaque individu :', ['une seule colonne', 'un 1 dans la colonne de sa modalité pour chaque variable, et des 0 ailleurs', 'les effectifs croisés', 'des valeurs continues'], 1,
               'Chaque ligne contient exactement \\(s\\) uns, un par variable.')]
Q['B.6.3'] = [('Les pourcentages d’inertie bruts d’une ACM sont :', ['optimistes', 'structurellement pessimistes', 'exacts', 'toujours égaux à 100 %'], 1,
               'Le codage disjonctif introduit une inertie parasite ; d’où les corrections de Benzécri et de Greenacre.')]
R['B.6.4'] = ['Une forme en U sur le premier plan factoriel (effet Guttman) indique souvent une structure à une seule dimension, le deuxième axe n’étant que la courbure du premier.']
Q['B.6.4'] = [('Le rapport de corrélation d’une variable avec un axe d’ACM mesure :', ['la part de la variance de l’axe expliquée par cette variable', 'la moyenne de la variable', 'le nombre de modalités', 'la contribution d’un individu'], 0,
               'Il vaut entre 0 et 1 ; c’est lui que montre le graphe des variables.')]
R['B.7.1'] = ['La CAH part d’autant de classes que d’individus et fusionne, à chaque étape, les deux classes les plus proches.']
Q['B.7.1'] = [('Au départ d’une CAH, on a :', ['une seule classe', 'autant de classes que d’individus', 'deux classes', 'un nombre de classes choisi à l’avance'], 1,
               'Chaque individu forme une classe ; on fusionne ensuite pas à pas.')]
Q['B.7.2'] = [('La méthode de Ward fusionne les deux classes dont la réunion :', ['augmente le moins l’inertie intra-classes', 'augmente le plus l’inertie inter-classes', 'contient le plus d’individus', 'est la plus éloignée'], 0,
               'Elle minimise à chaque étape la perte d’inertie inter-classes.'),
              ('Inertie totale = inertie inter-classes + inertie intra-classes.', VF, 0,
               'C’est le théorème de Huygens, analogue de l’équation d’analyse de la variance.')]
R['B.7.3'] = ['On coupe le dendrogramme là où la hauteur des fusions fait un saut : au-delà, on regrouperait des classes très différentes.']
Q['B.7.3'] = [('Sur un dendrogramme, la hauteur d’une fusion représente :', ['le nombre d’individus fusionnés', 'la distance (ou la perte d’inertie) entre les deux classes fusionnées', 'l’ordre alphabétique', 'une probabilité'], 1,
               'Un grand saut de hauteur indique qu’on fusionnerait des classes dissemblables.'),
              ('Le nombre de classes retenu doit aussi être interprétable et utile pour l’usage prévu.', VF, 0,
               'Le critère statistique se combine au jugement métier.')]
R['B.7.4'] = ['Après chaque mise à jour, le centre d’une classe est son barycentre : c’est le point qui minimise la somme des carrés des distances aux individus de la classe.']
Q['B.7.4'] = [('Après l’étape de mise à jour des \\(k\\)-means, le centre d’une classe est :', ['l’individu le plus central de la classe', 'le barycentre de la classe', 'le premier individu de la classe', 'le centre de départ'], 1,
               'Le barycentre minimise la somme des carrés des distances aux individus de la classe.'),
              ('La commande HCPC consolide par défaut la partition de la CAH par des \\(k\\)-means.', VF, 0,
               'C’est l’option consol = TRUE : on part des barycentres des classes de la CAH, et l’inertie intra-classe ne peut que diminuer.')]

# =============================================================================
# Économétrie appliquée
# =============================================================================
Q['B.9.1'] = [('Les bandes de Bollinger sont construites à partir :', ['d’une moyenne mobile et d’un multiple de l’écart-type mobile', 'du RSI', 'des volumes uniquement', 'du MACD'], 0,
               'Bande centrale : moyenne mobile ; bandes extérieures : plus ou moins \\(k\\) écarts-types.')]
Q['B.9.2'] = [('Un ordre à cours limité :', ['s’exécute immédiatement au meilleur prix disponible', 'ne s’exécute qu’à un prix fixé ou meilleur', 'est toujours gratuit', 'est interdit sur les cryptomonnaies'], 1,
               'L’ordre au marché, lui, s’exécute immédiatement au prix disponible.')]
Q['B.9.3'] = [('Le drawdown maximal d’une stratégie mesure :', ['son gain maximal', 'la plus forte baisse de sa valeur entre un sommet et le creux suivant', 'sa volatilité annuelle', 'le nombre de transactions'], 1,
               'C’est la perte maximale subie par un investisseur entré au pire moment.')]

# =============================================================================
# Compléments de cours (complements_cours.tex) — clés provisoires, remises à leur place en fin de fichier
# =============================================================================
R['D.1.1'] = ['Le modèle de probabilité linéaire peut prédire des probabilités hors de \\([0,1]\\) et a des perturbations hétéroscédastiques.',
              'Un modèle à indice pose \\(\\mathbb{P}(Y_i=1)=F(\\textbf{x}_i^T\\textbf{b})\\), où \\(F\\) est une fonction de répartition : logistique pour le logit, normale pour le probit.',
              'On peut le lire comme une variable latente \\(Y_i^*=\\textbf{x}_i^T\\textbf{b}+u_i\\) dont on n’observe que le signe.']
Q['D.1.1'] = [('Quel défaut du modèle de probabilité linéaire les modèles logit et probit corrigent-ils ?', ['des coefficients biaisés par construction', 'des probabilités prédites qui peuvent sortir de \\([0,1]\\)', 'l’absence de constante', 'la multicolinéarité'], 1,
               'La fonction de répartition \\(F\\) ramène toujours l’indice dans \\([0,1]\\).'),
              ('Dans le modèle à variable latente, on observe :', ['\\(Y_i^*\\)', 'seulement le signe de \\(Y_i^*\\), c’est-à-dire \\(Y_i\\)', 'l’erreur \\(u_i\\)', 'la probabilité \\(p_i\\)'], 1,
               'C’est pourquoi l’échelle de \\(u_i\\) doit être fixée par convention.')]
R['D.1.2'] = ['Logit : \\(\\ln\\big(p_i/(1-p_i)\\big)=\\textbf{x}_i^T\\textbf{b}\\) ; le logarithme de la cote est linéaire.',
              'Une hausse d’une unité de \\(X_j\\) multiplie la cote par \\(\\mathrm{e}^{b_j}\\), le rapport des cotes (odds ratio).',
              'La fonction logistique vérifie \\(\\Lambda^{\\prime}=\\Lambda(1-\\Lambda)\\).']
Q['D.1.2'] = [('Dans un logit, \\(b_j=0{,}7\\). Une hausse d’une unité de \\(X_j\\) multiplie la cote par environ :', ['0,7', '1,7', '2,0', '7'], 2,
               r"""On a \(\mathrm{e}^{0{,}7}\approx 2{,}01\) : la cote double."""),
              ('Un coefficient négatif dans un logit signifie que la probabilité de l’événement diminue quand la variable augmente.', VF, 0,
               'L’effet marginal \\(p(1-p)b_j\\) a le signe de \\(b_j\\).'),
              ('Une cote de 3 correspond à une probabilité de :', ['0,25', '0,33', '0,75', '3'], 2,
               '\\(p/(1-p)=3\\) donne \\(p=3/4\\).')]
R['D.1.3'] = ['Probit : \\(\\mathbb{P}(Y_i=1)=\\Phi(\\textbf{x}_i^T\\textbf{b})\\), avec \\(\\Phi\\) la fonction de répartition de la loi normale centrée réduite.',
              'Logit et probit prédisent des probabilités très proches ; les coefficients du logit sont environ 1,6 à 1,8 fois plus grands.',
              'Les coefficients d’un probit s’interprètent par leur signe et par les effets marginaux, pas par des rapports de cotes.']
Q['D.1.3'] = [('Pourquoi les coefficients d’un logit sont-ils plus grands que ceux d’un probit sur les mêmes données ?', ['parce que le logit est biaisé', 'parce que la loi logistique a un écart-type d’environ 1,81, contre 1 pour la loi normale', 'parce que le probit n’a pas de constante', 'par hasard'], 1,
               'L’échelle de l’erreur latente est fixée différemment dans les deux modèles.')]
R['D.1.4'] = ['Effet marginal : \\(\\partial\\mathbb{P}(Y_i=1)/\\partial X_j=f(\\textbf{x}_i^T\\textbf{b})\\,b_j\\) ; il a le signe de \\(b_j\\) mais varie d’un individu à l’autre.',
              'Pour un logit, il vaut \\(p_i(1-p_i)b_j\\) et ne dépasse pas \\(b_j/4\\).',
              'On le résume par l’effet marginal moyen ou par l’effet au point moyen.']
Q['D.1.4'] = [('Dans un logit, pour quel individu l’effet marginal de \\(X_j\\) est-il le plus fort ?', ['celui dont la probabilité prédite vaut \\(1/2\\)', 'celui dont la probabilité vaut 0,99', 'celui dont la probabilité vaut 0,01', 'il est le même pour tous'], 0,
               '\\(p(1-p)\\) est maximal en \\(p=1/2\\).'),
              ('Avec \\(b_j=0{,}8\\) dans un logit, l’effet marginal maximal de \\(X_j\\) sur la probabilité vaut :', ['0,8', '0,4', '0,2', '0,08'], 2,
               r"""On a \(b_j/4=0{,}2\), soit 20 points de probabilité par unité de \(X_j\) au maximum.""")]
R['D.1.5'] = ['Logit et probit s’estiment par maximum de vraisemblance ; pour le logit, les équations s’écrivent \\(\\sum_i(Y_i-\\widehat{p}_i)\\textbf{x}_i=\\textbf{0}\\).',
              'Avec une constante, la moyenne des probabilités prédites est égale à la fréquence observée.',
              'Le pseudo-\\(R^2\\) de McFadden et le test du rapport de vraisemblance, de loi asymptotique \\(\\chi^2(q)\\), remplacent le \\(R^2\\) et le test de Fisher.']
Q['D.1.5'] = [('La statistique \\(LR=2(\\ln L_{\\text{nc}}-\\ln L_{\\text{c}})\\) pour 3 contraintes suit asymptotiquement :', ['une loi de Fisher \\((3,n)\\)', 'une loi du \\(\\chi^2\\) à 3 degrés de liberté', 'une loi normale', 'une loi de Student à 3 degrés de liberté'], 1,
               'C’est l’analogue du test de Fisher pour les modèles estimés par maximum de vraisemblance.'),
              ('Un pseudo-\\(R^2\\) de McFadden de 0,25 traduit un mauvais modèle.', VF, 1,
               'Les pseudo-\\(R^2\\) sont structurellement faibles : 0,2 à 0,4 indique déjà un bon ajustement.'),
              ('Si une variable sépare parfaitement les 0 et les 1, l’estimateur du maximum de vraisemblance du logit :', ['est exact', 'n’existe pas : les coefficients divergent', 'vaut 0', 'est celui des MCO'], 1,
               'La vraisemblance augmente sans fin quand le coefficient grandit.')]
R['D.2.1'] = ['Courbe logistique : \\(y(t)=a/\\big(1+\\mathrm{e}^{-(b+ct)}\\big)\\), croissante de 0 vers le niveau de saturation \\(a\\).',
              'Le point d’inflexion est atteint en \\(t^*=-b/c\\), quand la moitié de la saturation est atteinte ; la croissance y vaut \\(ac/4\\).']
Q['D.2.1'] = [('Dans une courbe logistique de saturation \\(a=80\\), la croissance est la plus rapide lorsque \\(y\\) vaut :', ['20', '40', '60', '80'], 1,
               'Au point d’inflexion, \\(y=a/2\\).'),
              ('Avec \\(b=-6\\) et \\(c=0{,}5\\), le point d’inflexion est atteint à la date :', ['3', '6', '12', '−12'], 2,
               '\\(t^*=-b/c=6/0{,}5=12\\).')]
R['D.2.2'] = ['Si \\(a\\) est connu, \\(\\ln\\big(y_t/(a-y_t)\\big)=b+ct\\) : on estime \\(b\\) et \\(c\\) par les MCO.',
              'Le modèle logistique décrit une proportion agrégée dans le temps ; le logit, un choix individuel binaire.']
Q['D.2.2'] = [('Pour linéariser une courbe logistique de saturation \\(a\\) connue, on régresse sur le temps :', ['\\(\\ln(y_t)\\)', '\\(\\ln\\big(y_t/(a-y_t)\\big)\\)', '\\(y_t/a\\)', '\\(\\mathrm{e}^{y_t}\\)'], 1,
               'Le logarithme de la cote est affine en \\(t\\).')]
R['D.3.1'] = ['Le test de Chow teste l’égalité de tous les coefficients entre deux sous-échantillons (deux périodes, deux groupes).',
              'Il suppose la même variance des perturbations dans les deux sous-échantillons et une date de rupture choisie a priori.']
Q['D.3.1'] = [('L’hypothèse nulle du test de Chow est :', ['les deux sous-échantillons ont la même taille', 'les coefficients sont les mêmes dans les deux sous-échantillons', 'les perturbations sont normales', 'il y a une rupture'], 1,
               r"""On teste \((H_0):\textbf{b}_1=\textbf{b}_2\), c’est-à-dire la stabilité.""")]
R['D.3.2'] = ['La statistique \\(F=[(\\text{SCR}_{\\text{c}}-\\text{SCR}_1-\\text{SCR}_2)/K]\\,/\\,[(\\text{SCR}_1+\\text{SCR}_2)/(n-2K)]\\) suit une loi \\(\\mathcal{F}(K,n-2K)\\) sous l’hypothèse de stabilité.',
              'C’est un test de Fisher : le modèle contraint est la régression sur tout l’échantillon, le modèle non contraint les deux régressions séparées.']
Q['D.3.2'] = [('Avec \\(n=60\\) et \\(K=3\\), la statistique de Chow suit sous \\((H_0)\\) une loi de Fisher à :', ['\\((3,57)\\) degrés de liberté', '\\((3,54)\\) degrés de liberté', '\\((6,54)\\) degrés de liberté', '\\((2,57)\\) degrés de liberté'], 1,
               r"""On a \(K=3\) contraintes et \(n-2K=54\) degrés de liberté au dénominateur."""),
              (r"""On a \(\text{SCR}_{\text{c}}=120\), \(\text{SCR}_1=40\), \(\text{SCR}_2=50\), \(n=60\), \(K=3\). La statistique de Chow vaut :""", ['3', '6', '10', '30'], 1,
               '\\(\\dfrac{(120-90)/3}{90/54}=\\dfrac{10}{5/3}=6\\).')]
R['D.3.3'] = ['Le test de Chow équivaut au test de Fisher de nullité des coefficients de l’indicatrice de groupe et de ses interactions avec chaque régresseur.',
              'Cette écriture permet de voir quels coefficients changent et de tester la stabilité d’une partie seulement d’entre eux.']
Q['D.3.3'] = [('Dans la formulation avec indicatrice \\(D\\), la pente de \\(X_1\\) dans le second sous-échantillon vaut :', ['\\(b_1\\)', '\\(\\delta_1\\)', '\\(b_1+\\delta_1\\)', '\\(b_1\\delta_1\\)'], 2,
               'Le coefficient de \\(DX_1\\) est l’écart de pente entre les deux sous-échantillons.')]
R['D.4.1'] = ['Sous hétéroscédasticité, les MCO restent sans biais mais leur variance vaut \\(\\sigma_{\\textbf{u}}^2(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{X}^T\\bm{\\Omega}_{\\textbf{u}}\\textbf{X}(\\textbf{X}^T\\textbf{X})^{-1}\\), où \\(\\sigma_{\\textbf{u}}^2\\bm{\\Omega}_{\\textbf{u}}=\\text{\\textbf{Var}}(\\textbf{u})\\).',
              'L’estimateur de White remplace \\(\\sigma_i^2\\) par \\(\\widehat{u}_i^2\\) : il donne les erreurs-types robustes à l’hétéroscédasticité.',
              'On garde les coefficients des MCO et on corrige seulement les erreurs-types, donc les tests.']
Q['D.4.1'] = [('Utiliser des erreurs-types robustes modifie :', ['les coefficients estimés', 'les erreurs-types et donc les tests, mais pas les coefficients', 'le \\(R^2\\)', 'les résidus'], 1,
               'Les coefficients restent ceux des MCO.'),
              ('Sous homoscédasticité, la formule en sandwich se réduit à :', ['\\(\\sigma^2\\textbf{I}\\)', '\\(\\sigma^2(\\textbf{X}^T\\textbf{X})^{-1}\\)', '\\((\\textbf{X}^T\\textbf{X})^{-1}\\)', '0'], 1,
               'Avec \\(\\bm{\\Omega}_{\\textbf{u}}=\\textbf{I}_n\\), les facteurs se simplifient.')]
R['D.4.2'] = ['Les erreurs-types de Newey-West (HAC) sont robustes à l’hétéroscédasticité et à l’autocorrélation.',
              'Elles pondèrent les produits croisés des résidus décalés par des poids décroissants avec le retard.']
Q['D.4.2'] = [('Les erreurs-types HAC de Newey-West sont surtout utiles :', ['en coupe transversale sans hétéroscédasticité', 'en séries temporelles aux erreurs autocorrélées', 'pour les modèles logit', 'pour l’ACP'], 1,
               'Elles corrigent les tests en présence d’autocorrélation et d’hétéroscédasticité.')]
R['D.5.1'] = ['La prévision vaut \\(\\widehat{Y}_0=\\textbf{x}_0^T\\widehat{\\textbf{b}}\\) ; l’erreur de prévision a pour variance \\(\\sigma^2\\big(1+\\textbf{x}_0^T(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{x}_0\\big)\\).',
              'Elle combine l’aléa de la nouvelle observation, irréductible, et l’erreur d’estimation des coefficients.',
              'La prévision est d’autant moins précise que \\(\\textbf{x}_0\\) s’éloigne des données observées.']
Q['D.5.1'] = [('Quand la taille de l’échantillon tend vers l’infini, la variance de l’erreur de prévision tend vers :', ['0', '\\(\\sigma^2\\)', '\\(2\\sigma^2\\)', 'l’infini'], 1,
               'L’erreur d’estimation disparaît, mais pas l’aléa \\(u_0\\) de la nouvelle observation.')]
R['D.5.2'] = ['Intervalle de prévision : \\(\\widehat{Y}_0\\pm t_{\\alpha/2}(n-K)\\,\\widehat{\\sigma}\\,v_0^{1/2}\\), où \\(v_0=1+\\textbf{x}_0^T(\\textbf{X}^T\\textbf{X})^{-1}\\textbf{x}_0\\).',
              'L’intervalle de confiance de la valeur moyenne, sans le « 1 + », est toujours plus étroit.']
Q['D.5.2'] = [('Pour prévoir les ventes d’un magasin donné le mois prochain, on utilise :', ['l’intervalle de confiance de la valeur moyenne', 'l’intervalle de prévision', 'l’intervalle de confiance de la pente', 'le \\(R^2\\)'], 1,
               'On prévoit une observation individuelle, qui comporte son propre aléa.'),
              ('L’intervalle de prévision est plus large que l’intervalle de confiance de la valeur moyenne.', VF, 0,
               'Il ajoute la variance \\(\\sigma^2\\) de la nouvelle perturbation.')]
R['D.6.1'] = ['Modèles emboîtés : test de Fisher ou du rapport de vraisemblance ; modèles non emboîtés : \\(R^2\\) ajusté ou critères d’information.',
              'On ne compare que des modèles qui expliquent la même variable sur les mêmes observations.']
Q['D.6.1'] = [('Un modèle en niveau et un modèle où un régresseur est remplacé par son logarithme sont :', ['emboîtés', 'non emboîtés', 'identiques', 'incomparables'], 1,
               'Aucun des deux n’est un cas particulier de l’autre : le test de Fisher ne s’applique pas.')]
R['D.6.2'] = [r"""On a \(\text{AIC}=n\ln(\text{SCR}/n)+2K\) et \(\text{BIC}=n\ln(\text{SCR}/n)+K\ln n\) : on retient le modèle au critère le plus faible.""",
              'Le BIC pénalise davantage les coefficients dès que \\(n\\geq 8\\) et choisit des modèles plus parcimonieux.']
Q['D.6.2'] = [('Entre deux modèles, on retient celui dont l’AIC est :', ['le plus élevé', 'le plus faible', 'le plus proche de 0', 'positif'], 1,
               'Un critère faible traduit un bon compromis entre ajustement et parcimonie.'),
              ('Avec \\(n=100\\), ajouter un coefficient augmente la pénalité du BIC de :', ['2', '\\(\\ln 100\\approx 4{,}6\\)', '100', '1'], 1,
               'La pénalité du BIC vaut \\(\\ln n\\) par coefficient, contre 2 pour l’AIC.')]

# =============================================================================
# Chapitre 1 : notions complémentaires (complements_cours.tex, identifiants 1.3.1a…)
# =============================================================================
R['1.3.1a'] = ['Suite arithmétique : \\(u_n=u_0+nr\\) ; suite géométrique : \\(u_n=u_0q^n\\), qui tend vers 0 si \\(|q|<1\\).',
               'Suite arithmético-géométrique \\(u_{n+1}=au_n+b\\) : \\(u_n=a^n(u_0-\\ell)+\\ell\\) avec \\(\\ell=b/(1-a)\\) ; elle converge vers \\(\\ell\\) si \\(|a|<1\\).',
               'La série géométrique converge si et seulement si \\(|q|<1\\), vers \\(1/(1-q)\\) ; la série de Riemann de terme général \\(1/n^\\alpha\\) converge si et seulement si \\(\\alpha>1\\).']
Q['1.3.1a'] = [('Un stock vérifie \\(K_{n+1}=0{,}9K_n+20\\) pour tout entier \\(n\\). Vers quelle valeur converge-t-il ?', ['20', '180', '200', '222'], 2,
                'Le point fixe vaut \\(20/(1-0{,}9)=200\\), et la suite y converge car \\(|0{,}9|<1\\).'),
               ('Si le terme général d’une série tend vers 0, la série converge.', VF, 1,
                'La série harmonique, de terme général \\(1/n\\), diverge alors que \\(1/n\\) tend vers 0.')]
R['1.3.1b'] = ['Le nombre dérivé est la pente de la tangente et, en économie, une grandeur marginale ; \\((uv)^{\\prime}=u^{\\prime}v+uv^{\\prime}\\) et \\((g\\circ u)^{\\prime}=u^{\\prime}\\times(g^{\\prime}\\circ u)\\).',
               'Si \\(f^{\\prime}\\geq 0\\) sur un intervalle, \\(f\\) y est croissante ; si \\(f^{\\prime\\prime}\\geq 0\\), \\(f\\) y est convexe.',
               'Si \\(f\\) est convexe et \\(f^{\\prime}(a)=0\\), \\(f\\) admet un minimum global en \\(a\\) ; si \\(f\\) est concave, un maximum global.']
Q['1.3.1b'] = [('La fonction \\(x\\mapsto x^3\\) vérifie \\(f^{\\prime}(0)=0\\). En 0, elle admet :', ['un minimum local', 'un maximum local', 'ni minimum ni maximum', 'un minimum global'], 2,
                'Elle est strictement croissante : la condition \\(f^{\\prime}(a)=0\\) est nécessaire, pas suffisante.'),
               ('Une fonction de production concave traduit des rendements marginaux :', ['croissants', 'constants', 'décroissants', 'négatifs'], 2,
                'On a \\(f^{\\prime\\prime}\\leq 0\\) : la productivité marginale \\(f^{\\prime}\\) diminue.')]
R['1.3.1c'] = ['Développement limité à l’ordre 1 : \\(f(a+h)=f(a)+f^{\\prime}(a)h+o(h)\\) ; en particulier \\(\\ln(1+x)\\approx x\\) pour \\(x\\) petit.',
               'Les solutions de \\(y^{\\prime}=ay\\) sont les fonctions \\(t\\mapsto C\\mathrm{e}^{at}\\), où \\(C\\) est un réel.',
               'Intégrale : \\(\\int_a^b f(x)\\,\\mathrm{d}x=F(b)-F(a)\\) pour toute primitive \\(F\\) de \\(f\\) ; \\(\\int_1^{+\\infty}\\mathrm{d}x/x^\\alpha\\) converge si et seulement si \\(\\alpha>1\\).']
Q['1.3.1c'] = [('Un prix passe de 100 à 103. La variation de son logarithme vaut environ :', ['0,03', '0,3', '3', '1,03'], 0,
                r"""On a \(\ln(1{,}03)\approx 0{,}03\) : une variation de logarithme se lit comme un taux de croissance."""),
               ('Une primitive de \\(x\\mapsto 2x\\,\\mathrm{e}^{x^2}\\) est :', ['\\(x\\mapsto\\mathrm{e}^{x^2}\\)', '\\(x\\mapsto x^2\\mathrm{e}^{x^2}\\)', '\\(x\\mapsto 2\\mathrm{e}^{x^2}\\)', '\\(x\\mapsto\\mathrm{e}^{2x}\\)'], 0,
                'La fonction est de la forme \\(u^{\\prime}\\mathrm{e}^{u}\\), avec \\(u(x)=x^2\\).')]
R['1.3.2a'] = ['Différentielle totale : \\(\\mathrm{d}f=\\sum_i\\frac{\\partial f}{\\partial x_i}\\,\\mathrm{d}x_i\\) ; une dérivée partielle mesure un effet toutes choses égales par ailleurs.',
               'Si \\(F(x,y)=0\\) définit \\(y\\) comme fonction de \\(x\\), alors \\(\\frac{\\mathrm{d}y}{\\mathrm{d}x}=-\\frac{\\partial F/\\partial x}{\\partial F/\\partial y}\\).',
               'Une fonction homogène de degré \\(k\\) vérifie \\(\\sum_i x_i\\,\\frac{\\partial f}{\\partial x_i}=kf\\) (théorème d’Euler) ; le degré 1 correspond à des rendements d’échelle constants.']
Q['1.3.2a'] = [('La fonction de production \\(F(K,L)=K^{0{,}3}L^{0{,}6}\\) a des rendements d’échelle :', ['croissants', 'constants', 'décroissants', 'indéterminés'], 2,
                'Elle est homogène de degré \\(0{,}9<1\\).'),
               ('Le long de la courbe d’indifférence \\(xy=10\\), la pente \\(\\mathrm{d}y/\\mathrm{d}x\\) au point \\((2,5)\\) vaut :', ['\\(-2{,}5\\)', '\\(-0{,}4\\)', '\\(2{,}5\\)', '\\(-5\\)'], 0,
                'Avec \\(U(x,y)=xy\\), la pente vaut \\(-\\frac{\\partial U/\\partial x}{\\partial U/\\partial y}=-\\frac{y}{x}=-\\frac{5}{2}\\).')]
R['1.4.0a'] = ['Position : moyenne, médiane (robuste aux valeurs extrêmes), quantiles et mode.',
               'Dispersion : variance \\(\\overline{\\textbf{x}^2}-\\overline{\\textbf{x}}^{\\,2}\\), écart-type, écart interquartile \\(Q_3-Q_1\\) et coefficient de variation.',
               'Histogramme et boîte à moustaches pour une variable quantitative ; diagramme en barres pour une variable qualitative.']
Q['1.4.0a'] = [('On multiplie par dix le revenu le plus élevé d’un échantillon. Quel indicateur ne change pas ?', ['la moyenne', 'la médiane', 'la variance', 'l’étendue'], 1,
                'La médiane ne dépend que des observations centrales de l’échantillon ordonné.'),
               ('Le niveau de diplôme est une variable :', ['quantitative continue', 'quantitative discrète', 'qualitative nominale', 'qualitative ordinale'], 3,
                'Ses modalités sont des catégories ordonnées.')]
R['1.4.2a'] = ['Bernoulli \\(\\mathcal B(p)\\) : espérance \\(p\\), variance \\(p(1-p)\\) ; binomiale \\(\\mathcal B(n,p)\\) : \\(np\\) et \\(np(1-p)\\) ; Poisson \\(\\mathcal P(\\lambda)\\) : \\(\\lambda\\) et \\(\\lambda\\).',
               'Exponentielle \\(\\mathcal E(\\lambda)\\) : espérance \\(1/\\lambda\\) ; si \\(X\\) suit la loi \\(\\mathcal N(\\mu,\\sigma^2)\\), alors \\((X-\\mu)/\\sigma\\) suit la loi \\(\\mathcal N(0,1)\\).',
               'Khi-deux : somme de \\(k\\) carrés de variables \\(\\mathcal N(0,1)\\) indépendantes ; Student : \\(Z/\\sqrt{V/k}\\) ; Fisher : rapport de deux khi-deux divisés par leurs degrés de liberté.']
Q['1.4.2a'] = [('Si \\(X\\) suit la loi \\(\\mathcal N(2,9)\\), la variable \\((X-2)/3\\) suit la loi :', ['\\(\\mathcal N(0,1)\\)', '\\(\\mathcal N(0,3)\\)', '\\(\\mathcal N(2,1)\\)', '\\(\\mathcal T(9)\\)'], 0,
                'On centre et on réduit, avec \\(\\sigma=\\sqrt{9}=3\\).'),
               ('Le carré d’une variable de loi \\(\\mathcal T(k)\\) suit la loi :', ['\\(\\chi^2(k)\\)', '\\(\\mathcal F(1,k)\\)', '\\(\\mathcal F(k,1)\\)', '\\(\\mathcal N(0,1)\\)'], 1,
                'C’est pourquoi un test de Student bilatéral équivaut à un test de Fisher à une contrainte.')]
R['1.4.4'] = ['Un estimateur est sans biais si son espérance est égale au paramètre ; son erreur quadratique moyenne est la somme de sa variance et du carré de son biais.',
              'Le maximum de vraisemblance retient la valeur du paramètre qui rend les données observées les plus vraisemblables.',
              'On rejette \\((H_0)\\) au niveau \\(\\alpha\\) si et seulement si la p-valeur est inférieure à \\(\\alpha\\) ; ne pas rejeter \\((H_0)\\) ne prouve pas qu’elle est vraie.']
Q['1.4.4'] = [('Un test a une p-valeur de 0,03. Au niveau de 5 % :', ['on rejette \\((H_0)\\)', 'on ne rejette pas \\((H_0)\\)', r"""\((H_1)\) est vraie avec certitude""", 'on ne peut pas conclure'], 0,
               'Comme \\(0{,}03<0{,}05\\), la statistique observée est trop extrême pour être compatible avec \\((H_0)\\) à ce niveau.'),
              ('Pour diviser par deux la largeur d’un intervalle de confiance sur une moyenne, il faut multiplier la taille de l’échantillon par :', ['2', '4', '\\(\\sqrt{2}\\)', '8'], 1,
               'La largeur de l’intervalle décroît comme \\(1/\\sqrt{n}\\).')]
Q.setdefault('1.3.1', []).append(('Quelle est la limite de \\(x^{10}\\mathrm{e}^{-x}\\) lorsque \\(x\\) tend vers \\(+\\infty\\) ?', ['0', '1', '\\(+\\infty\\)', 'elle n’existe pas'], 0,
                                  'Par croissances comparées, l’exponentielle l’emporte sur toute puissance.'))
Q.setdefault('1.4.2', []).append(('Si \\(\\mathbb{E}[u|X]=0\\), alors :', [r"""\(u\) et \(X\) sont indépendantes""", '\\(\\mathbb{E}[u]=0\\) et \\(\\mathbf{Cov}(X,u)=0\\)', '\\(\\mathbf{Var}(u)=0\\)', r"""\(X\) est constante"""], 1,
                                  'Cela découle de la loi des espérances itérées ; la réciproque est fausse.'))
Q.setdefault('1.4.3', []).append(('D’après le théorème central limite, pour \\(n\\) grand, la moyenne empirique de \\(n\\) variables indépendantes de même loi, d’espérance \\(\\mu\\) et de variance \\(\\sigma^2\\), suit approximativement la loi :', ['\\(\\mathcal N(\\mu,\\sigma^2)\\)', '\\(\\mathcal N(\\mu,\\sigma^2/n)\\)', '\\(\\mathcal N(0,1)\\)', 'la loi commune des \\(X_i\\)'], 1,
                                  'Sa variance vaut \\(\\sigma^2/n\\), quelle que soit la loi des \\(X_i\\).'))

# Les compléments de cours sont insérés dans les chapitres (complements_cours.tex) :
# on regroupe ici leurs points et questions sous les numéros définitifs.
_PLACE = {'D.1.1': '3.8.4', 'D.1.2': '3.9.1', 'D.1.3': '3.9.2', 'D.1.4': '3.9.3', 'D.1.5': '3.9.4', 'D.2.1': '2.6.4', 'D.2.2': '2.6.4', 'D.3.1': '4.2.4', 'D.3.2': '4.2.4', 'D.3.3': '4.2.4', 'D.5.1': '4.2.5', 'D.5.2': '4.2.5', 'D.4.1': '4.4.4', 'D.4.2': '4.4.4', 'D.6.1': '3.7.4', 'D.6.2': '3.7.4'}
for _old, _new in _PLACE.items():
    for _D in (R, Q):
        if _old in _D:
            _D.setdefault(_new, []).extend(_D.pop(_old))

# Data mining : pages rédigées pour le site (dm/dm_donnees.py)
from dm.dm_donnees import R as _DM_R, Q as _DM_Q  # noqa: E402
R.update(_DM_R)
Q.update(_DM_Q)

# Fiches de révision rédigées pour le site (fiches/fiches_qcm.py) : questions ajoutées à celles de la page
from fiches.fiches_qcm import Q as _FI_Q  # noqa: E402
for _k, _v in _FI_Q.items():
    Q.setdefault(_k, []).extend(_v)

# Ajouts rédigés pour le site dans des pages existantes (plus/plus_donnees.py)
from plus.plus_donnees import Q as _PL_Q, R as _PL_R  # noqa: E402
for _k, _v in _PL_Q.items():
    Q.setdefault(_k, []).extend(_v)
for _k, _v in _PL_R.items():
    R.setdefault(_k, []).extend(_v)

# Pages fusionnées (pages_site.FUSIONS) : les données de la page absorbée rejoignent la page conservée
from pages_site import fusionner as _fusionner  # noqa: E402
_fusionner(R)
_fusionner(Q)
