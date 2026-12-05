"""Cours d'économétrie : parties numérotées (\\subsubsection) dans les pages longues.

Même principe que dm_parties.py : chaque partie est placée avant le paragraphe repéré par le début de son
texte normalisé (TITRES : page -> [(début du paragraphe, titre français, titre anglais)]). Une partie n'est
jamais ouverte à l'intérieur d'un encadré, d'un énoncé ou d'une démonstration : la construction s'arrête
si c'est le cas. Les traductions des titres sont écrites dans i18n/en/eco-parties.txt par
« python3 eco_parties.py ».
"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, 'i18n'))
import decoupe as D  # noqa: E402
from ia_parties import normaliser  # noqa: E402
from dm_parties import ouverts  # noqa: E402

TITRES = {
    '1.1.2': [("L'objectif de l'économétrie est de tester", 'Tester des modèles théoriques', 'Testing theoretical models'),
              ("La variable que l'on cherche à expliquer", 'Variable dépendante et variables explicatives', 'Dependent variable and explanatory variables'),
              ("L'économètre raisonne en deux temps", 'Ajustement et inférence', 'Fitting and inference')],
    '2.1.1': [("-6pt On suppose qu'on est en présence d'un jeu de données", "Un exemple : salaire et années d'études", 'An example: wage and years of schooling'),
              ('-6pt Ici, le jeu de données tend à suggérer', 'Choisir la forme du modèle', 'Choosing the form of the model')],
    '2.1.3': [('-18pt defi[Modèle linéaire simple]', 'Le modèle linéaire simple', 'The simple linear model'),
              ("-9pt axiome[Absence d'erreur en moyenne]", "L'absence d'erreur en moyenne", 'No error on average'),
              ('axiome[Absence de corrélation entre les erreurs]', "L'absence de corrélation entre les erreurs", 'No correlation between the errors'),
              ('axiome[Homoscédasticité]', "L'homoscédasticité", 'Homoskedasticity')],
    '2.2.1': [('Le premier indicateur statistique qui nous intéresse', 'La moyenne empirique', 'The sample mean'),
              ('Le deuxième indicateur statistique usuel', 'La variance empirique', 'The sample variance'),
              ("Enfin, lorsqu'on est en présence d'une autre variable", 'La covariance empirique', 'The sample covariance')],
    '2.2.3': [('-18pt prop[Linéarité des estimateurs', 'Linéarité des estimateurs', 'Linearity of the estimators'),
              ('prop[Droite de régression et point moyen]', 'La droite de régression passe par le point moyen', 'The regression line passes through the mean point'),
              ("On rappelle que, dans la droite de régression", 'Typologie des points', 'Typology of the points')],
    '2.3.2': [('-15pt prop[Orthogonalité des résidus]', 'Orthogonalité des résidus', 'Orthogonality of the residuals'),
              ('Il est possible de déterminer un résultat similaire', "L'équation d'analyse de la variance", 'The analysis of variance equation'),
              ('-9pt defi[Coefficient de détermination', 'Le coefficient de détermination', 'The coefficient of determination')],
    '2.3.3': [('-15pt prop[Lien entre', 'Coefficient de détermination et corrélation linéaire', 'Coefficient of determination and linear correlation'),
              ("Ce résultat permet d'obtenir une représentation géométrique", 'Une interprétation géométrique', 'A geometric interpretation')],
    '2.6.1': [('Comment interpréter la constante', 'Interpréter la constante', 'Interpreting the constant'),
              ('Est-il alors légitime de régresser un modèle sans constante', "L'estimateur du modèle sans constante", 'The estimator of the model without a constant'),
              ('Cependant, on se gardera de faire une analogie', "Analyse de la variance d'un modèle sans constante", 'Analysis of variance of a model without a constant'),
              ('prop[Moments des estimateurs des MCO, modèle sans constante]', "Espérance et variance de l'estimateur", 'Expectation and variance of the estimator')],
    '3.1.1': [('Notons $a$ et $b$ les estimateurs', 'Le biais de la pente', 'The bias of the slope'),
              ("Qu'en est-il de $a$", 'Le biais de la constante', 'The bias of the constant')],
    '3.1.2': [('-18pt defi[Modèle linéaire multiple]', 'Le modèle linéaire multiple', 'The multiple linear model'),
              ("axiome[Absence d'erreur en moyenne]", "L'absence d'erreur en moyenne", 'No error on average'),
              ('axiome[Absence de corrélation entre les erreurs]', 'Absence de corrélation et homoscédasticité', 'No correlation and homoskedasticity')],
    '3.2.2': [('-18pt prop[Linéarité des estimateurs', 'Linéarité des estimateurs', 'Linearity of the estimators'),
              ('-15pt prop[Orthogonalité des résidus]', 'Orthogonalité des résidus', 'Orthogonality of the residuals'),
              ('Il est possible de déterminer un résultat similaire', "L'équation d'analyse de la variance", 'The analysis of variance equation'),
              ('-12pt defi[Coefficient de détermination', 'Le coefficient de détermination', 'The coefficient of determination')],
    '3.3.2': [("lemme[Linéarité de l'espérance pour les vecteurs", "Espérance d'un vecteur et d'une matrice aléatoires", 'Expectation of a random vector and of a random matrix'),
              ('prop[Variance des estimateurs', 'Calcul de la matrice de variance', 'Computing the variance matrix')],
    '3.5.1': [('On constate alors que de nombreux résultats restent valides', 'Relâcher les hypothèses de Gauss-Markov', 'Relaxing the Gauss-Markov assumptions'),
              ('-15pt lemme[Sphéricisation]', 'Le lemme de sphéricisation', 'The sphericisation lemma'),
              ('Dès lors, lorsque la matrice symétrique', "L'estimateur des moindres carrés généralisés", 'The generalised least squares estimator')],
    '3.5.2': [('Comme $_u$ est une matrice diagonale', 'Les moindres carrés pondérés', 'Weighted least squares'),
              ("Cependant, en règle générale, même si on sait qu'un modèle", 'Les moindres carrés quasi-généralisés', 'Feasible generalised least squares'),
              ("On suppose souvent qu'il existe un vecteur", "Estimer la forme de l'hétéroscédasticité", 'Estimating the form of heteroskedasticity')],
    '3.5.3': [("Il est possible d'appliquer la méthode des moindres carrés ordinaires à des séries temporelles", 'Séries temporelles et stationnarité', 'Time series and stationarity'),
              ('Toutefois, au delà de la stationnarisation', 'Les processus autorégressifs', 'Autoregressive processes'),
              ("Les processus autorégressifs, en particulier ceux d'ordre 1, sont souvent", "Des erreurs autorégressives d'ordre 1", 'First-order autoregressive errors'),
              ('Cependant, comme lorsque nous avions étudié', "Estimer le coefficient d'autocorrélation", 'Estimating the autocorrelation coefficient')],
    '3.6.2': [("Que se passe-t-il alors lorsqu'on veut estimer", "L'estimateur des moindres carrés contraints", 'The restricted least squares estimator'),
              ('On pose -2pt$C', "Espérance et variance de l'estimateur", 'Expectation and variance of the estimator'),
              ("-12pt prop[Estimateur sans biais de la variance de l'aléa]", "Estimer la variance de l'aléa", 'Estimating the variance of the error term')],
    '3.6.3': [('La vraie question est de savoir comment choisir', 'Choisir le paramètre de pénalité', 'Choosing the penalty parameter'),
              ('Formulons pour conclure quelques résultats statistiques', "Biais et variance de l'estimateur \\emph{ridge}", 'Bias and variance of the \\emph{ridge} estimator'),
              ("L'estimateur ridge est aussi la solution", 'La régression \\emph{lasso}', '\\emph{Lasso} regression')],
    '3.7.3': [('prop[Inflation du coefficient de détermination]', 'Le $R^2$ augmente avec le nombre de variables', 'The $R^2$ increases with the number of variables'),
              ('Puisque le $R^2$ augmente mécaniquement', 'Le $R^2$ ajusté', 'The adjusted $R^2$')],
    '3.8.1': [('Les dummy variables permettent', 'Les variables dichotomiques', 'Dummy variables'),
              ('Toutefois, il apparaît un problème', "Les variables d'interaction", 'Interaction variables')],
    '3.8.2': [('Pour déterminer le véritable effet du traitement', "L'estimateur des doubles différences", 'The difference-in-differences estimator'),
              ('Plusieurs problèmes apparaissent alors en pratique', 'Les limites de la méthode', 'The limits of the method')],
    '3.8.3': [('Mais un problème se pose', 'Les limites du modèle de probabilité linéaire', 'The limits of the linear probability model'),
              ('Autrement dit, on cherche à déterminer la valeur', 'Choisir un seuil de classement', 'Choosing a classification threshold')],
    '4.1.1': [('defi[Loi normale]', 'La loi normale', 'The normal distribution'),
              ('theo[de la limite centrée]', 'Le théorème central limite', 'The central limit theorem'),
              ("C'est à l'aune de cette relation", "Intervalle de confiance d'une moyenne", 'Confidence interval for a mean'),
              ('defi[Vecteur gaussien]', 'Les vecteurs gaussiens', 'Gaussian vectors')],
    '4.1.3': [('Il faut maintenant répondre à la question pratique', "Principe d'un test statistique", 'Principle of a statistical test'),
              ('prop[Tests de normalité]', 'Tests de Shapiro-Wilk et de Kolmogorov-Smirnov', 'Shapiro-Wilk and Kolmogorov-Smirnov tests'),
              ('Le test de JarqueBera1980', 'Test de Jarque-Bera', 'Jarque-Bera test')],
    '4.2.2': [('defi[Loi de Student]', 'La loi de Student', 'The Student distribution'),
              ('La loi de Student est fondamentale', 'Le test de significativité individuelle', 'The individual significance test'),
              ('Le test de Student peut également être utilisé', 'Tester une combinaison linéaire de coefficients', 'Testing a linear combination of coefficients')],
    '4.2.3': [('defi[Loi de Fisher]', 'La loi de Fisher', 'The Fisher distribution'),
              ('La loi de Fisher intervient pour tester', 'Tester un ensemble de contraintes linéaires', 'Testing a set of linear restrictions'),
              ('Dans le cadre du modèle avec constante, un cas particulier', 'La significativité globale', 'Overall significance'),
              ('Une application courante du test de Fisher', 'Le test RESET', 'The RESET test')],
    '4.3.1': [('Le test de DurbinWatson1950', 'La statistique de Durbin-Watson', 'The Durbin-Watson statistic'),
              ('La loi de probabilité exacte de la statistique DW', 'La règle de décision', 'The decision rule'),
              ('Le problème de ce test est que', 'Le test de Durbin', "Durbin's test")],
    '4.3.2': [('Le problème du test de DurbinWatson1950', 'Le test de Box-Pierce', 'The Box-Pierce test'),
              ("Un tel test n'est donc pas adapté", 'Le test de Ljung-Box', 'The Ljung-Box test'),
              ('Toutefois, le test de LjungBox1978', 'Le test de Breusch-Godfrey', 'The Breusch-Godfrey test')],
    '4.4.1': [("L'idée de GoldfeldQuandt1965", 'La procédure du test', 'The test procedure'),
              ("Le problème d'un tel test", 'Les limites du test', 'The limits of the test')],
    '4.5.3': [('Contrairement à la procédure de FarrarGlauber1967', "L'indice de conditionnement", 'The condition index'),
              ("L'avantage est que la méthodologie", 'Repérer les variables en cause', 'Identifying the variables involved')],
    '5.1.3': [('Soit $(, A,)$ un espace probabilisé. Soit $X$ et $Y$', "L'espérance conditionnelle", 'Conditional expectation'),
              ("prop[Espérance conditionnelle d'une fonction mesurable]", "Propriétés de l'espérance conditionnelle", 'Properties of conditional expectation'),
              ('prop[Formule de Kœnig-Huygens conditionnelle]', 'Variance conditionnelle et variance totale', 'Conditional variance and total variance'),
              ('Les résultats liés aux espérances conditionnelles', "Une application à l'assurance", 'An application to insurance')],
    '5.1.4': [('defi[Modèle de régression linéaire -- Hypothèses', 'Les hypothèses de Gauss-Markov généralisées', 'The generalised Gauss-Markov assumptions'),
              ('Sous les hypothèses de Gauss-Markov généralisées', 'Les résultats du chapitre 3 sous exogénéité', 'The results of chapter 3 under exogeneity')],
    '5.2.1': [('defi[Estimateur consistant]', 'Estimateurs convergents', 'Consistent estimators'),
              ('prop[Consistance des estimateurs des MCO]', 'Convergence des estimateurs des MCO', 'Consistency of the OLS estimators')],
    '5.2.2': [('Soit $k$ un entier naturel non nul. On considère $k+1$', "Le problème de l'endogénéité", 'The endogeneity problem'),
              ('Ces variables, pour constituer de bons instruments', 'Les conditions sur les instruments', 'The conditions on the instruments'),
              ('prop[Estimateur des variables instrumentales]', "L'estimateur des variables instrumentales", 'The instrumental variables estimator'),
              ('En pratique, la méthode des variables instrumentales est difficile', 'Les doubles moindres carrés', 'Two-stage least squares')],
    '5.2.3': [('Le modèle $(S)$ écrit ainsi constitue la forme structurelle', 'Forme structurelle et forme réduite', 'Structural form and reduced form'),
              ("Une autre méthode possible est l'identification", "L'identification des coefficients", 'Identifying the coefficients')],
}


def restructurer(num, corps):
    """Corps de la page avec ses parties numérotées."""
    titres = list(TITRES.get(num, []))
    out = []
    for genre, u in D.unites(corps):
        if genre == 'texte':
            n = normaliser(u)
            for t in titres:
                if n.startswith(normaliser(t[0])):
                    pile = ouverts(''.join(out))
                    assert not pile, 'ÉCONOMÉTRIE : partie %s ouverte dans %s (%s)' % (t[1], num, pile)
                    out.append('\\subsubsection{%s}\n\n' % t[1])
                    titres.remove(t)
                    break
        out.append(u)
    assert not titres, 'ÉCONOMÉTRIE : parties non placées %s %s' % (num, [t[0][:40] for t in titres])
    return ''.join(out)


def traductions():
    lignes = ["### Cours d'économétrie : titres des parties, généré par eco_parties.py"]
    for num in sorted(TITRES):
        lignes.append('### page %s' % num)
        for t in TITRES[num]:
            fr, en = '\\subsubsection{%s}' % t[1], '\\subsubsection{%s}' % t[2]
            cles = []
            for v in (fr, fr + '\n', fr + '\n\n'):
                if D.cle(v) not in cles:
                    cles.append(D.cle(v))
            for k in cles:
                lignes.append('@@ %s\n%s' % (k, en))
    return '\n'.join(lignes) + '\n'


if __name__ == '__main__':
    open(os.path.join(ICI, 'i18n', 'en', 'eco-parties.txt'), 'w', encoding='utf-8').write(traductions())
    print('titres', sum(len(v) for v in TITRES.values()))
