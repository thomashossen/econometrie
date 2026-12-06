"""Ajouts rédigés pour le site dans des pages existantes (décembre 2026) : questions (Q, format de
complements.Q), exercices de fin de page (FIN, TITRES) et glossaire (GL), en français et en anglais, structures
parallèles. Traductions écrites par plus/gen_trad.py dans i18n/en/donnees-plus.txt."""

Q, Q_EN = {}, {}
FIN, FIN_EN, TITRES, TITRES_EN = {}, {}, {}, {}

# ------------------------------------------------------------------ économétrie 3.2.3 : distance de Cook
Q['3.2.3'] = [
    ('Une observation a un levier élevé mais un résidu presque nul. Sa distance de Cook est :',
     ['élevée, car son levier est élevé', 'faible, car son résidu est presque nul', 'toujours supérieure à 1', 'non définie'], 1,
     'La distance de Cook est le produit du carré du résidu et d’une fonction croissante du levier : un point influent mais bien modélisé déplace peu l’estimation.'),
    ('La distance de Cook de la \\(i\\)-ème observation mesure :',
     ['l’écart entre \\(Y_i\\) et la moyenne de \\(\\textbf{Y}\\)', 'le déplacement des coefficients estimés quand on retire cette observation', 'la corrélation entre les régresseurs', 'la part de la variance expliquée'], 1,
     'Elle compare les estimations avec et sans l’observation, sans qu’il faille refaire \\(n\\) régressions.'),
]
Q_EN['3.2.3'] = [
    ('An observation has a high leverage but an almost zero residual. Its Cook’s distance is:',
     ['large, because its leverage is high', 'small, because its residual is almost zero', 'always greater than 1', 'undefined'], 1,
     'Cook’s distance is the product of the squared residual and an increasing function of leverage: an influential but well-modelled point hardly moves the estimate.'),
    ('The Cook’s distance of the \\(i\\)-th observation measures:',
     ['the gap between \\(Y_i\\) and the mean of \\(\\textbf{Y}\\)', 'the shift in the estimated coefficients when this observation is removed', 'the correlation between the regressors', 'the share of variance explained'], 1,
     'It compares the estimates with and without the observation, without having to run \\(n\\) regressions.'),
]

GL = [
    ('distance-de-cook', 'Distance de Cook', 'Cook’s distance', ['distance de Cook', 'distances de Cook'], '3.2.3',
     'Mesure de l’influence d’une observation sur une régression : déplacement des coefficients estimés lorsque l’on retire cette observation. Elle combine le carré du résidu et le levier, et seuls les points à la fois aberrants et influents ont une distance élevée.'),
]
GL_EN = [
    ('distance-de-cook', 'Cook’s distance', 'Cook’s distance', ['Cook’s distance', 'Cook’s distances'], '3.2.3',
     'Measure of the influence of an observation on a regression: the shift in the estimated coefficients when this observation is removed. It combines the squared residual and the leverage, and only points that are both outlying and influential have a large distance.'),
]


# ---------------------------------------------------------------------------- économétrie, chapitre 1 : un exercice
# corrigé en bas des pages de rappels qui n'en avaient pas (1.3.2, 1.3.3, 1.3.4, 1.3.6, 1.4.1, 1.4.4, 1.4.6)
def _ajoute(num, titre, titre_en, enonce, corrige, enonce_en, corrige_en):
    FIN[num] = [(enonce, corrige)]
    FIN_EN[num] = [(enonce_en, corrige_en)]
    TITRES[num] = [titre]
    TITRES_EN[num] = [titre_en]


_ajoute('1.3.1a', 'valeur actuelle d’une rente et série géométrique', 'present value of an annuity and geometric series',
r"""Un titre verse 100 euros à la fin de chaque année. Le taux d'intérêt annuel est \(r=4\,\%\), et l'on note \(q:=1/(1+r)\).

(a) Montrer que la valeur actuelle des \(n\) premiers versements vaut :
\[V_n=100\,\dfrac{q\left(1-q^n\right)}{1-q}\]

(b) Calculer \(V_{10}\), puis la limite de \(V_n\) lorsque \(n\) tend vers l'infini.

(c) Combien d'années faut-il pour atteindre 90 % de cette limite ?""",
r"""(a) Le versement de l'année \(k\) vaut \(100\,q^k\) aujourd'hui, d'où \(V_n=100\sum_{k=1}^nq^k\). C'est la somme des \(n\) premiers termes d'une suite géométrique de premier terme \(q\) et de raison \(q\neq 1\), ce qui donne la formule.

(b) Avec \(q=1/1{,}04\approx 0{,}9615\), \(q^{10}\approx 0{,}6756\) et \(q/(1-q)=1/r=25\) : \(V_{10}\approx 100\times 25\times 0{,}3244\approx 811\) euros. Comme \(0<q<1\), \(q^n\) tend vers 0 et \(V_n\) tend vers \(100/r=2\,500\) euros : c'est la valeur d'une rente perpétuelle.

(c) On cherche \(n\) tel que \(1-q^n\geq 0{,}9\), soit \(q^n\leq 0{,}1\), ou \(n\geq\ln(0{,}1)/\ln(q)=\ln(10)/\ln(1{,}04)\approx 58{,}7\) : il faut 59 années.""",
r"""A security pays 100 euros at the end of each year. The annual interest rate is \(r=4\%\), and we write \(q:=1/(1+r)\).

(a) Show that the present value of the first \(n\) payments is:
\[V_n=100\,\dfrac{q\left(1-q^n\right)}{1-q}\]

(b) Compute \(V_{10}\), then the limit of \(V_n\) as \(n\) tends to infinity.

(c) How many years are needed to reach 90% of this limit?""",
r"""(a) The payment of year \(k\) is worth \(100\,q^k\) today, hence \(V_n=100\sum_{k=1}^nq^k\). This is the sum of the first \(n\) terms of a geometric sequence with first term \(q\) and ratio \(q\neq 1\), which gives the formula.

(b) With \(q=1/1.04\approx 0.9615\), \(q^{10}\approx 0.6756\) and \(q/(1-q)=1/r=25\): \(V_{10}\approx 100\times 25\times 0.3244\approx 811\) euros. Since \(0<q<1\), \(q^n\) tends to 0 and \(V_n\) tends to \(100/r=2,500\) euros: this is the value of a perpetuity.

(c) We look for \(n\) such that \(1-q^n\geq 0.9\), that is \(q^n\leq 0.1\), or \(n\geq\ln(0.1)/\ln(q)=\ln(10)/\ln(1.04)\approx 58.7\): 59 years are needed.""")

_ajoute('1.3.1b', 'étudier une fonction de profit', 'studying a profit function',
r"""Une entreprise vend une quantité \(q\geq 0\) au prix \(p(q)=20-q\), et son coût total vaut \(C(q)=q^2/2+2q+10\).

(a) Écrire le profit \(\pi(q)\) et étudier ses variations sur \([0,+\infty[\).

(b) En déduire la quantité qui maximise le profit, le prix correspondant et le profit maximal.

(c) La fonction \(\pi\) est-elle concave ? Que garantit cette propriété ?""",
r"""(a) On a \(\pi(q)=q(20-q)-q^2/2-2q-10=-\frac{3}{2}q^2+18q-10\). Sa dérivée \(\pi'(q)=-3q+18\) est positive pour \(q<6\) et négative pour \(q>6\) : \(\pi\) est croissante sur \([0,6]\) puis décroissante.

(b) Le profit est maximal en \(q^\star=6\), au prix \(p(6)=14\), et vaut \(\pi(6)=-54+108-10=44\).

(c) On a \(\pi''(q)=-3<0\) : la fonction est strictement concave. Un point où la dérivée s'annule est alors l'unique maximum global : la condition du premier ordre suffit.""",
r"""A firm sells a quantity \(q\geq 0\) at price \(p(q)=20-q\), and its total cost is \(C(q)=q^2/2+2q+10\).

(a) Write the profit \(\pi(q)\) and study its variations on \([0,+\infty[\).

(b) Deduce the quantity that maximises profit, the corresponding price and the maximum profit.

(c) Is the function \(\pi\) concave? What does this property guarantee?""",
r"""(a) We have \(\pi(q)=q(20-q)-q^2/2-2q-10=-\frac{3}{2}q^2+18q-10\). Its derivative \(\pi'(q)=-3q+18\) is positive for \(q<6\) and negative for \(q>6\): \(\pi\) is increasing on \([0,6]\) then decreasing.

(b) Profit is maximal at \(q^\star=6\), at price \(p(6)=14\), and equals \(\pi(6)=-54+108-10=44\).

(c) We have \(\pi''(q)=-3<0\): the function is strictly concave. A point where the derivative vanishes is then the unique global maximum: the first-order condition is sufficient.""")

_ajoute('1.3.1c', 'élasticité et surplus du consommateur', 'elasticity and consumer surplus',
r"""La demande d'un bien est \(q(p)=100\,\mathrm{e}^{-0{,}2p}\), pour un prix \(p\geq 0\).

(a) Calculer l'élasticité-prix de la demande \(\varepsilon(p)=p\,q'(p)/q(p)\). Pour quels prix la demande est-elle élastique ?

(b) Le prix vaut 5. Calculer le surplus des consommateurs, égal à l'aire sous la courbe de demande au-dessus de ce prix :
\[S=\displaystyle\int_5^{+\infty}q(p)\,\mathrm{d}p\]

(c) Comment ce surplus varie-t-il si le prix passe de 5 à 6 ?""",
r"""(a) On a \(q'(p)=-20\,\mathrm{e}^{-0{,}2p}\), donc \(\varepsilon(p)=-0{,}2p\). La demande est élastique, \(|\varepsilon|>1\), pour \(p>5\).

(b) Une primitive de \(q\) est \(-500\,\mathrm{e}^{-0{,}2p}\), qui tend vers 0 en l'infini : \(S=500\,\mathrm{e}^{-1}\approx 183{,}9\).

(c) Au prix 6, \(S=500\,\mathrm{e}^{-1{,}2}\approx 150{,}6\) : le surplus baisse d'environ 33,3, soit à peu près la quantité achetée au prix 5, \(q(5)=100\,\mathrm{e}^{-1}\approx 36{,}8\), multipliée par la hausse du prix, moins la perte liée à la baisse de la quantité.""",
r"""The demand for a good is \(q(p)=100\,\mathrm{e}^{-0.2p}\), for a price \(p\geq 0\).

(a) Compute the price elasticity of demand \(\varepsilon(p)=p\,q'(p)/q(p)\). For which prices is demand elastic?

(b) The price is 5. Compute the consumer surplus, equal to the area under the demand curve above this price:
\[S=\displaystyle\int_5^{+\infty}q(p)\,\mathrm{d}p\]

(c) How does this surplus change if the price rises from 5 to 6?""",
r"""(a) We have \(q'(p)=-20\,\mathrm{e}^{-0.2p}\), so \(\varepsilon(p)=-0.2p\). Demand is elastic, \(|\varepsilon|>1\), for \(p>5\).

(b) An antiderivative of \(q\) is \(-500\,\mathrm{e}^{-0.2p}\), which tends to 0 at infinity: \(S=500\,\mathrm{e}^{-1}\approx 183.9\).

(c) At price 6, \(S=500\,\mathrm{e}^{-1.2}\approx 150.6\): the surplus falls by about 33.3, roughly the quantity bought at price 5, \(q(5)=100\,\mathrm{e}^{-1}\approx 36.8\), times the price increase, minus the loss due to the fall in quantity.""")

_ajoute('1.3.2a', 'différentielle totale d’une fonction de production', 'total differential of a production function',
r"""La production d'une entreprise est \(Y=F(K,L)=K^{0{,}3}L^{0{,}7}\), avec \(K=100\) et \(L=50\).

(a) Calculer les productivités marginales \(\partial F/\partial K\) et \(\partial F/\partial L\) en ce point.

(b) Écrire la différentielle totale de \(F\), et en déduire une approximation de la variation de la production si \(K\) augmente de 2 et \(L\) diminue de 1.

(c) De combien \(K\) doit-il augmenter pour compenser exactement, au premier ordre, une baisse de \(L\) d'une unité ? Interpréter ce rapport.""",
r"""(a) On a \(Y=100^{0{,}3}\times 50^{0{,}7}\approx 3{,}981\times 15{,}46\approx 61{,}56\). Pour une fonction de Cobb-Douglas, \(\partial F/\partial K=0{,}3\,Y/K\approx 0{,}185\) et \(\partial F/\partial L=0{,}7\,Y/L\approx 0{,}862\).

(b) La différentielle totale s'écrit :
\[\mathrm{d}Y=\dfrac{\partial F}{\partial K}\,\mathrm{d}K+\dfrac{\partial F}{\partial L}\,\mathrm{d}L\]
d'où \(\mathrm{d}Y\approx 0{,}185\times 2-0{,}862\times 1\approx -0{,}49\) : la production baisse d'environ 0,49.

(c) Il faut \(\mathrm{d}Y=0\), soit \(\mathrm{d}K=-(\partial F/\partial L)/(\partial F/\partial K)\,\mathrm{d}L\approx 0{,}862/0{,}185\approx 4{,}67\) : c'est le taux marginal de substitution technique, égal ici à \((0{,}7/0{,}3)(K/L)\approx 4{,}67\).""",
r"""A firm's output is \(Y=F(K,L)=K^{0.3}L^{0.7}\), with \(K=100\) and \(L=50\).

(a) Compute the marginal products \(\partial F/\partial K\) and \(\partial F/\partial L\) at this point.

(b) Write the total differential of \(F\), and deduce an approximation of the change in output if \(K\) increases by 2 and \(L\) decreases by 1.

(c) By how much must \(K\) increase to offset exactly, to first order, a one-unit fall in \(L\)? Interpret this ratio.""",
r"""(a) We have \(Y=100^{0.3}\times 50^{0.7}\approx 3.981\times 15.46\approx 61.56\). For a Cobb-Douglas function, \(\partial F/\partial K=0.3\,Y/K\approx 0.185\) and \(\partial F/\partial L=0.7\,Y/L\approx 0.862\).

(b) The total differential is:
\[\mathrm{d}Y=\dfrac{\partial F}{\partial K}\,\mathrm{d}K+\dfrac{\partial F}{\partial L}\,\mathrm{d}L\]
hence \(\mathrm{d}Y\approx 0.185\times 2-0.862\times 1\approx -0.49\): output falls by about 0.49.

(c) We need \(\mathrm{d}Y=0\), that is \(\mathrm{d}K=-(\partial F/\partial L)/(\partial F/\partial K)\,\mathrm{d}L\approx 0.862/0.185\approx 4.67\): this is the marginal rate of technical substitution, equal here to \((0.7/0.3)(K/L)\approx 4.67\).""")

_ajoute('1.4.0a', 'moyenne, médiane, écart-type et valeur extrême', 'mean, median, standard deviation and extreme value',
r"""Les salaires mensuels nets, en milliers d'euros, de huit salariés d'une petite entreprise sont : 1,8 ; 2,0 ; 2,1 ; 2,3 ; 2,4 ; 2,6 ; 3,0 ; 9,8.

(a) Calculer la moyenne, la médiane et l'écart-type empirique (en divisant par \(n\)).

(b) Recalculer ces trois indicateurs sans le salaire du dirigeant, 9,8. Lequel est le plus affecté ?

(c) Quel indicateur de position et quel indicateur de dispersion conseiller pour décrire ces salaires ?""",
r"""(a) La somme vaut 26, donc la moyenne 3,25. La médiane est la moyenne des quatrième et cinquième valeurs, \((2{,}3+2{,}4)/2=2{,}35\). La somme des carrés vaut 134,5, d'où une variance de \(134{,}5/8-3{,}25^2=16{,}8125-10{,}5625=6{,}25\) et un écart-type de 2,5.

(b) Sans 9,8 : moyenne \(16{,}2/7\approx 2{,}31\), médiane 2,3, et variance \(38{,}46/7-2{,}314^2\approx 5{,}494-5{,}356=0{,}138\), soit un écart-type d'environ 0,37. L'écart-type est divisé par près de sept, la moyenne baisse de 29 %, la médiane presque pas.

(c) La médiane et l'écart interquartile, qui ne dépendent pas de la valeur extrême, décrivent mieux le salaire typique ; on peut mentionner la moyenne en signalant qu'elle est tirée vers le haut par un salaire.""",
r"""The monthly net salaries, in thousands of euros, of eight employees of a small firm are: 1.8; 2.0; 2.1; 2.3; 2.4; 2.6; 3.0; 9.8.

(a) Compute the mean, the median and the empirical standard deviation (dividing by \(n\)).

(b) Recompute these three indicators without the manager's salary, 9.8. Which is most affected?

(c) Which indicator of location and which indicator of dispersion should be recommended to describe these salaries?""",
r"""(a) The sum is 26, so the mean is 3.25. The median is the mean of the fourth and fifth values, \((2.3+2.4)/2=2.35\). The sum of squares is 134.5, hence a variance of \(134.5/8-3.25^2=16.8125-10.5625=6.25\) and a standard deviation of 2.5.

(b) Without 9.8: mean \(16.2/7\approx 2.31\), median 2.3, and variance \(38.46/7-2.314^2\approx 5.494-5.356=0.138\), that is a standard deviation of about 0.37. The standard deviation is divided by nearly seven, the mean falls by 29%, the median hardly changes.

(c) The median and the interquartile range, which do not depend on the extreme value, better describe the typical salary; the mean can be mentioned while pointing out that it is pulled upwards by one salary.""")

_ajoute('1.4.2a', 'loi binomiale, loi de Poisson et loi normale', 'binomial, Poisson and normal distributions',
r"""Un contrôle qualité prélève 50 pièces dans une production où 2 % des pièces sont défectueuses. On note \(X\) le nombre de pièces défectueuses.

(a) Quelle est la loi de \(X\) ? Donner son espérance et sa variance.

(b) Calculer \(\P(X=0)\) et \(\P(X\leq 1)\) exactement, puis avec l'approximation par une loi de Poisson.

(c) Le poids \(W\) d'une pièce suit une loi normale d'espérance 200 g et d'écart-type 4 g. Quelle est la probabilité qu'une pièce pèse plus de 208 g ? On donne \(\Phi(2)\approx 0{,}977\).""",
r"""(a) On remarque que \(X\) suit une loi binomiale \(\mathcal B(50\,;\,0{,}02)\), d'espérance \(50\times 0{,}02=1\) et de variance \(50\times 0{,}02\times 0{,}98=0{,}98\).

(b) On a \(\P(X=0)=0{,}98^{50}\approx 0{,}364\) et \(\P(X=1)=50\times 0{,}02\times 0{,}98^{49}\approx 0{,}372\), d'où \(\P(X\leq 1)\approx 0{,}736\). Avec la loi de Poisson de paramètre 1 : \(\mathrm{e}^{-1}\approx 0{,}368\) et \(2\,\mathrm{e}^{-1}\approx 0{,}736\). L'approximation est excellente, car \(n\) est grand et \(p\) petit.

(c) On a \(\P(W>208)=\P\left(Z>(208-200)/4\right)=1-\Phi(2)\approx 0{,}023\), où \(Z\) suit la loi normale centrée réduite.""",
r"""A quality control draws 50 parts from a production in which 2% of parts are defective. Let \(X\) be the number of defective parts.

(a) What is the distribution of \(X\)? Give its expectation and variance.

(b) Compute \(\P(X=0)\) and \(\P(X\leq 1)\) exactly, then with the Poisson approximation.

(c) The weight \(W\) of a part follows a normal distribution with expectation 200 g and standard deviation 4 g. What is the probability that a part weighs more than 208 g? We give \(\Phi(2)\approx 0.977\).""",
r"""(a) Note that \(X\) follows a binomial distribution \(\mathcal B(50\,;\,0.02)\), with expectation \(50\times 0.02=1\) and variance \(50\times 0.02\times 0.98=0.98\).

(b) We have \(\P(X=0)=0.98^{50}\approx 0.364\) and \(\P(X=1)=50\times 0.02\times 0.98^{49}\approx 0.372\), hence \(\P(X\leq 1)\approx 0.736\). With the Poisson distribution of parameter 1: \(\mathrm{e}^{-1}\approx 0.368\) and \(2\,\mathrm{e}^{-1}\approx 0.736\). The approximation is excellent, because \(n\) is large and \(p\) small.

(c) We have \(\P(W>208)=\P\left(Z>(208-200)/4\right)=1-\Phi(2)\approx 0.023\), where \(Z\) follows the standard normal distribution.""")

_ajoute('1.4.4', 'intervalle de confiance et test sur une moyenne', 'confidence interval and test on a mean',
r"""Sur un échantillon de 100 ménages, la dépense alimentaire mensuelle moyenne vaut 520 euros, avec un écart-type corrigé de 150 euros.

(a) Construire un intervalle de confiance à 95 % pour la dépense moyenne de la population.

(b) Une étude antérieure l'estimait à 490 euros. Tester \((H_0):\mu=490\) contre \((H_1):\mu\neq 490\) au niveau de 5 %.

(c) Quelle taille d'échantillon faudrait-il pour que la demi-largeur de l'intervalle soit de 10 euros ?""",
r"""(a) L'écart-type de la moyenne est estimé à \(150/\sqrt{100}=15\). Avec \(n=100\), on utilise le quantile 1,96 : l'intervalle vaut \(520\pm 1{,}96\times 15\), soit \([490{,}6\,;\,549{,}4]\).

(b) La statistique de test vaut \((520-490)/15=2\), supérieure à 1,96 en valeur absolue : on rejette \((H_0)\) au niveau de 5 %. On le voit aussi sur l'intervalle, qui ne contient pas 490, de justesse.

(c) Il faut \(1{,}96\times 150/\sqrt{n}\leq 10\), soit \(\sqrt{n}\geq 29{,}4\) et \(n\geq 864{,}4\) : 865 ménages. Diviser la demi-largeur par 2,94 demande de multiplier l'échantillon par \(2{,}94^2\approx 8{,}6\).""",
r"""In a sample of 100 households, the mean monthly food expenditure is 520 euros, with a corrected standard deviation of 150 euros.

(a) Build a 95% confidence interval for the mean expenditure of the population.

(b) A previous study estimated it at 490 euros. Test \((H_0):\mu=490\) against \((H_1):\mu\neq 490\) at the 5% level.

(c) What sample size would be needed for the half-width of the interval to be 10 euros?""",
r"""(a) The standard error of the mean is estimated at \(150/\sqrt{100}=15\). With \(n=100\), the quantile 1.96 is used: the interval is \(520\pm 1.96\times 15\), that is \([490.6\,;\,549.4]\).

(b) The test statistic is \((520-490)/15=2\), greater than 1.96 in absolute value: \((H_0)\) is rejected at the 5% level. This can also be seen from the interval, which narrowly excludes 490.

(c) We need \(1.96\times 150/\sqrt{n}\leq 10\), that is \(\sqrt{n}\geq 29.4\) and \(n\geq 864.4\): 865 households. Dividing the half-width by 2.94 requires multiplying the sample by \(2.94^2\approx 8.6\).""")


# ---------------------------------------------------------------------------- décembre 2026 : test de Jarque-Bera
# (4.1.3), test RESET (4.2.3), régression lasso (3.6.3), méthode des moments généralisés (page 5.2.4)
R, R_EN = {}, {}
P, P_EN = {}, {}
VF = ['Vrai', 'Faux']
VF_EN = ['True', 'False']

R['4.1.3'] = ['Le test de Jarque-Bera compare l’asymétrie \\(S\\) et l’aplatissement \\(K\\) des résidus à ceux de la loi normale : \\(\\text{JB}=\\frac{n}{6}\\left(S^2+\\frac{(K-3)^2}{4}\\right)\\) suit asymptotiquement une loi du \\(\\chi^2\\) à deux degrés de liberté.']
R_EN['4.1.3'] = ['The Jarque-Bera test compares the skewness \\(S\\) and the kurtosis \\(K\\) of the residuals with those of the normal distribution: \\(\\text{JB}=\\frac{n}{6}\\left(S^2+\\frac{(K-3)^2}{4}\\right)\\) asymptotically follows a \\(\\chi^2\\) distribution with two degrees of freedom.']
Q['4.1.3'] = [
    ('Pour une loi normale, le coefficient d’asymétrie et le coefficient d’aplatissement valent respectivement :', ['0 et 0', '0 et 3', '1 et 3', '3 et 0'], 1,
     'La loi normale est symétrique (asymétrie nulle) et son moment centré d’ordre 4 vaut \\(3\\sigma^4\\), d’où un aplatissement de 3.'),
    ('Sous l’hypothèse de normalité, la statistique de Jarque-Bera suit asymptotiquement :', ['une loi normale centrée réduite', 'une loi de Student', 'une loi du \\(\\chi^2\\) à deux degrés de liberté', 'une loi de Fisher'], 2,
     'Elle est la somme des carrés de deux variables asymptotiquement normales centrées réduites, construites à partir de l’asymétrie et de l’aplatissement.'),
    ('Sur un échantillon de 15 résidus, le test de Jarque-Bera est préférable au test de Shapiro-Wilk.', VF, 1,
     'Le test de Jarque-Bera est asymptotique : sa loi de référence est mal approchée dans les petits échantillons, où l’on préfère le test de Shapiro-Wilk.'),
]
Q_EN['4.1.3'] = [
    ('For a normal distribution, the skewness and the kurtosis are respectively:', ['0 and 0', '0 and 3', '1 and 3', '3 and 0'], 1,
     'The normal distribution is symmetric (zero skewness) and its fourth central moment is \\(3\\sigma^4\\), hence a kurtosis of 3.'),
    ('Under the normality assumption, the Jarque-Bera statistic asymptotically follows:', ['a standard normal distribution', 'a Student distribution', 'a \\(\\chi^2\\) distribution with two degrees of freedom', 'a Fisher distribution'], 2,
     'It is the sum of the squares of two asymptotically standard normal variables, built from the skewness and the kurtosis.'),
    ('On a sample of 15 residuals, the Jarque-Bera test is preferable to the Shapiro-Wilk test.', VF_EN, 1,
     'The Jarque-Bera test is asymptotic: its reference distribution is poorly approximated in small samples, where the Shapiro-Wilk test is preferred.'),
]
FIN['4.1.3'] = [(r"""On a estimé une régression sur \(n=120\) observations. Les résidus ont un coefficient d'asymétrie \(S=-0{,}5\) et un coefficient d'aplatissement \(K=4{,}2\).

(a) Calculer la statistique de Jarque-Bera.

(b) Conclure au niveau de 5 %, sachant que le quantile d'ordre 0,95 de la loi du \(\chi^2\) à deux degrés de liberté vaut 5,99.

(c) Que décrivent ces deux coefficients, et quelles conséquences un rejet a-t-il sur les tests de Student et de Fisher ?""",
r"""(a) On a \(\text{JB}=\dfrac{120}{6}\left(0{,}25+\dfrac{1{,}2^2}{4}\right)=20\times(0{,}25+0{,}36)=12{,}2\).

(b) On a \(12{,}2>5{,}99\) : on rejette l'hypothèse de normalité des perturbations au niveau de 5 %.

(c) L'asymétrie négative indique une queue de distribution étirée vers la gauche (quelques résidus très négatifs) ; un aplatissement supérieur à 3 indique des queues plus épaisses que celles de la loi normale, donc des valeurs extrêmes plus fréquentes. Sans normalité, les lois de Student et de Fisher ne sont plus exactes ; avec 120 observations, elles restent valables approximativement grâce au théorème central limite (chapitre 5), mais il est prudent d'examiner les résidus extrêmes et d'utiliser des écarts-types robustes.""")]
FIN_EN['4.1.3'] = [(r"""A regression has been estimated on \(n=120\) observations. The residuals have a skewness \(S=-0.5\) and a kurtosis \(K=4.2\).

(a) Compute the Jarque-Bera statistic.

(b) Conclude at the 5% level, given that the 0.95 quantile of the \(\chi^2\) distribution with two degrees of freedom is 5.99.

(c) What do these two coefficients describe, and what consequences does a rejection have for the Student and Fisher tests?""",
r"""(a) We have \(\text{JB}=\dfrac{120}{6}\left(0.25+\dfrac{1.2^2}{4}\right)=20\times(0.25+0.36)=12.2\).

(b) We have \(12.2>5.99\): the normality assumption for the disturbances is rejected at the 5% level.

(c) The negative skewness indicates a distribution tail stretched to the left (a few very negative residuals); a kurtosis above 3 indicates tails thicker than those of the normal distribution, hence more frequent extreme values. Without normality, the Student and Fisher distributions are no longer exact; with 120 observations, they remain approximately valid thanks to the central limit theorem (chapter 5), but it is prudent to examine the extreme residuals and to use robust standard errors.""")]
TITRES['4.1.3'] = ['statistique de Jarque-Bera']
TITRES_EN['4.1.3'] = ['Jarque-Bera statistic']

R['4.2.4'] = ['Le test CUSUM cumule les résidus récursifs, erreurs de prévision normalisées obtenues en estimant le modèle sur les observations passées : sans rupture, la somme erre autour de zéro ; si elle sort de la bande de Brown, Durbin et Evans, on rejette la stabilité des coefficients, sans avoir eu à fixer la date de la rupture.']
R_EN['4.2.4'] = ['The CUSUM test cumulates the recursive residuals, normalised forecast errors obtained by estimating the model on the past observations: without a break, the sum wanders around zero; if it leaves the Brown, Durbin and Evans band, the stability of the coefficients is rejected, without having had to fix the date of the break.']
Q['4.2.4'] = [
    ('Le résidu récursif de la date \\(t\\) est :', ['le résidu de la régression sur tout l’échantillon', 'l’erreur de prévision de \\(Y_t\\) par le modèle estimé sur les \\(t-1\\) premières observations, normalisée', 'la différence entre \\(Y_t\\) et \\(Y_{t-1}\\)', 'le résidu de la régression sur les observations postérieures à \\(t\\)'], 1,
     'On estime le modèle sur le passé, on prévoit \\(Y_t\\), et l’on divise l’erreur de prévision par le facteur qui lui donne la variance \\(\\sigma^2\\).'),
    ('Par rapport au test de Chow, le principal avantage du test CUSUM est :', ['d’être plus puissant quand la date de rupture est connue', 'de ne pas demander de fixer la date de la rupture', 'de ne pas supposer les observations ordonnées', 'de tester l’égalité des variances'], 1,
     'Le test de Chow compare deux sous-échantillons délimités par une date choisie a priori ; le test CUSUM suit les erreurs de prévision au fil des dates.'),
    ('Sous l’hypothèse de stabilité, la bande du test CUSUM s’élargit avec la date \\(t\\).', VF, 0,
     'La somme cumulée se comporte comme une marche aléatoire, dont la dispersion croît avec le nombre de termes cumulés.'),
]
Q_EN['4.2.4'] = [
    ('The recursive residual at date \\(t\\) is:', ['the residual of the regression on the whole sample', 'the forecast error of \\(Y_t\\) by the model estimated on the first \\(t-1\\) observations, normalised', 'the difference between \\(Y_t\\) and \\(Y_{t-1}\\)', 'the residual of the regression on the observations after \\(t\\)'], 1,
     'The model is estimated on the past, \\(Y_t\\) is forecast, and the forecast error is divided by the factor that gives it the variance \\(\\sigma^2\\).'),
    ('Compared with the Chow test, the main advantage of the CUSUM test is:', ['to be more powerful when the break date is known', 'not to require fixing the date of the break', 'not to assume ordered observations', 'to test the equality of variances'], 1,
     'The Chow test compares two subsamples delimited by a date chosen a priori; the CUSUM test follows the forecast errors date after date.'),
    ('Under the stability hypothesis, the band of the CUSUM test widens with the date \\(t\\).', VF_EN, 0,
     'The cumulated sum behaves like a random walk, whose dispersion grows with the number of terms cumulated.'),
]

R['4.2.3'] = ['Le test RESET de Ramsey est un test de Fisher de la nullité des coefficients des puissances \\(\\widehat{Y}_i^2,\\ldots,\\widehat{Y}_i^q\\) ajoutées au modèle : un rejet signale une forme fonctionnelle mal spécifiée.']
R_EN['4.2.3'] = ['Ramsey’s RESET test is a Fisher test of the nullity of the coefficients of the powers \\(\\widehat{Y}_i^2,\\ldots,\\widehat{Y}_i^q\\) added to the model: a rejection signals a misspecified functional form.']
Q['4.2.3'] = [
    ('Le test RESET de Ramsey teste principalement :', ['l’homoscédasticité des perturbations', 'la forme fonctionnelle du modèle', 'l’absence d’autocorrélation', 'la normalité des résidus'], 1,
     'Il vérifie si des puissances des valeurs ajustées, donc des fonctions non linéaires des régresseurs, améliorent significativement l’ajustement.'),
    ('Dans le test RESET avec \\(q=3\\), le nombre de contraintes testées est :', ['1', '2', '3', '\\(k+1\\)'], 1,
     'On teste \\(\\gamma_2=\\gamma_3=0\\) : deux contraintes, celles des coefficients du carré et du cube des valeurs ajustées.'),
    ('Un rejet du test RESET indique quelle transformation des variables retenir.', VF, 1,
     'Il signale seulement que la forme linéaire est mal spécifiée ; il faut ensuite essayer des logarithmes, des termes quadratiques ou des interactions.'),
]
Q_EN['4.2.3'] = [
    ('Ramsey’s RESET test mainly tests:', ['the homoskedasticity of the disturbances', 'the functional form of the model', 'the absence of autocorrelation', 'the normality of the residuals'], 1,
     'It checks whether powers of the fitted values, hence non-linear functions of the regressors, significantly improve the fit.'),
    ('In the RESET test with \\(q=3\\), the number of constraints tested is:', ['1', '2', '3', '\\(k+1\\)'], 1,
     'We test \\(\\gamma_2=\\gamma_3=0\\): two constraints, those on the coefficients of the square and the cube of the fitted values.'),
    ('A rejection of the RESET test indicates which transformation of the variables to adopt.', VF_EN, 1,
     'It only signals that the linear form is misspecified; logarithms, quadratic terms or interactions must then be tried.'),
]
FIN['4.2.3'] = [(r"""On estime par les MCO un modèle de salaire horaire \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+b_3X_{3,i}+u_i\) sur \(n=80\) individus, où \(X_1\) est l'âge, \(X_2\) l'ancienneté et \(X_3\) le nombre d'années d'études. La somme des carrés des résidus vaut 2 400. On ajoute ensuite \(\widehat{Y}_i^2\) et \(\widehat{Y}_i^3\) comme régresseurs : la somme des carrés des résidus devient 2 100.

(a) Écrire les hypothèses du test RESET.

(b) Calculer la statistique de test et donner ses degrés de liberté.

(c) Conclure au niveau de 5 %, sachant que le quantile d'ordre 0,95 de la loi de Fisher correspondante vaut environ 3,12, et proposer une modification du modèle.""",
r"""(a) Dans le modèle augmenté \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+b_3X_{3,i}+\gamma_2\widehat{Y}_i^2+\gamma_3\widehat{Y}_i^3+v_i\), on teste \((H_0):\gamma_2=\gamma_3=0\) (forme linéaire correcte) contre \((H_1)\) : au moins un des deux coefficients est non nul.

(b) Avec \(p=2\) contraintes et \(n-(k+1)-(q-1)=80-4-2=74\) degrés de liberté au dénominateur : \(\widehat{F}=\dfrac{2\,400-2\,100}{2\,100}\times\dfrac{74}{2}\approx 0{,}1429\times 37\approx 5{,}29\), à comparer à une loi de Fisher à 2 et 74 degrés de liberté.

(c) On a \(5{,}29>3{,}12\) : on rejette la forme linéaire au niveau de 5 %. Le salaire croît souvent de façon concave avec l'âge : on peut ajouter le carré de l'âge, ou modéliser le logarithme du salaire, puis refaire le test.""")]
FIN_EN['4.2.3'] = [(r"""An hourly wage model \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+b_3X_{3,i}+u_i\) is estimated by OLS on \(n=80\) individuals, where \(X_1\) is age, \(X_2\) tenure and \(X_3\) years of schooling. The residual sum of squares is 2,400. Then \(\widehat{Y}_i^2\) and \(\widehat{Y}_i^3\) are added as regressors: the residual sum of squares becomes 2,100.

(a) Write the hypotheses of the RESET test.

(b) Compute the test statistic and give its degrees of freedom.

(c) Conclude at the 5% level, given that the 0.95 quantile of the corresponding Fisher distribution is about 3.12, and suggest a change to the model.""",
r"""(a) In the augmented model \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+b_3X_{3,i}+\gamma_2\widehat{Y}_i^2+\gamma_3\widehat{Y}_i^3+v_i\), we test \((H_0):\gamma_2=\gamma_3=0\) (correct linear form) against \((H_1)\): at least one of the two coefficients is non-zero.

(b) With \(p=2\) constraints and \(n-(k+1)-(q-1)=80-4-2=74\) degrees of freedom in the denominator: \(\widehat{F}=\dfrac{2\,400-2\,100}{2\,100}\times\dfrac{74}{2}\approx 0.1429\times 37\approx 5.29\), to be compared with a Fisher distribution with 2 and 74 degrees of freedom.

(c) We have \(5.29>3.12\): the linear form is rejected at the 5% level. Wages often increase concavely with age: the square of age can be added, or the logarithm of the wage modelled, and the test run again.""")]
TITRES['4.2.3'] = ['test RESET d’un modèle de salaire']
TITRES_EN['4.2.3'] = ['RESET test of a wage model']

R['3.6.3'] = ['Le lasso pénalise la somme des carrés des résidus par \\(\\lambda\\sum_j|b_j|\\) : il réduit les coefficients et annule les plus petits, ce qui sélectionne les variables ; la régression ridge les réduit sans en annuler aucun.']
R_EN['3.6.3'] = ['The lasso penalises the residual sum of squares by \\(\\lambda\\sum_j|b_j|\\): it shrinks the coefficients and sets the smallest ones to zero, which selects variables; ridge regression shrinks them without setting any to zero.']
Q['3.6.3'] = [
    ('Avec des régresseurs orthonormés et \\(\\lambda=2\\), un coefficient estimé à 0,7 par les MCO est estimé par le lasso à :', ['0', '0,35', '0,7', '\\(-0{,}3\\)'], 0,
     'Le lasso donne \\(\\text{signe}(\\widehat{b}_j)\\max(|\\widehat{b}_j|-\\lambda/2,0)=\\max(0{,}7-1,0)=0\\) : le coefficient est annulé.'),
    ('Contrairement à la régression ridge, le lasso :', ['n’introduit aucun biais', 'peut annuler exactement certains coefficients', 'a toujours une expression explicite', 'ne dépend d’aucun paramètre'], 1,
     'La valeur absolue, non dérivable en 0, conduit à des coefficients exactement nuls : le lasso sélectionne les variables.'),
    ('Avant d’estimer un lasso, on centre et on réduit les régresseurs pour que :', ['les résidus soient normaux', 'la pénalité traite toutes les variables de la même façon', 'la constante soit nulle', 'le \\(R^2\\) augmente'], 1,
     'Sans réduction, la pénalité dépendrait des unités de mesure : un coefficient exprimé dans une petite unité serait plus pénalisé.'),
]
Q_EN['3.6.3'] = [
    ('With orthonormal regressors and \\(\\lambda=2\\), a coefficient estimated at 0.7 by OLS is estimated by the lasso at:', ['0', '0.35', '0.7', '\\(-0.3\\)'], 0,
     'The lasso gives \\(\\text{sign}(\\widehat{b}_j)\\max(|\\widehat{b}_j|-\\lambda/2,0)=\\max(0.7-1,0)=0\\): the coefficient is set to zero.'),
    ('Unlike ridge regression, the lasso:', ['introduces no bias', 'can set some coefficients exactly to zero', 'always has an explicit expression', 'depends on no parameter'], 1,
     'The absolute value, not differentiable at 0, leads to coefficients exactly equal to zero: the lasso selects variables.'),
    ('Before estimating a lasso, the regressors are centred and scaled so that:', ['the residuals are normal', 'the penalty treats all variables in the same way', 'the intercept is zero', 'the \\(R^2\\) increases'], 1,
     'Without scaling, the penalty would depend on the units of measurement: a coefficient expressed in a small unit would be penalised more.'),
]
FIN['3.6.3'] = [(r"""On considère un modèle sans constante, à régresseurs centrés et orthonormés (\(\textbf{X}^T\textbf{X}=\textbf{I}_4\)). Les estimations des MCO valent \(\widehat{\textbf{b}}=(3\,;\,-1{,}2\,;\,0{,}4\,;\,-0{,}1)\).

(a) Calculer les estimations ridge et lasso pour \(\lambda=1\).

(b) Mêmes questions pour \(\lambda=3\).

(c) À partir de quelle valeur de \(\lambda\) le lasso ne retient-il plus que la première variable ? Plus aucune variable ?""",
r"""(a) Ridge : \(\widehat{b}_j/(1+\lambda)=\widehat{b}_j/2\), soit \((1{,}5\,;\,-0{,}6\,;\,0{,}2\,;\,-0{,}05)\). Lasso : on retranche \(\lambda/2=0{,}5\) aux valeurs absolues, en remplaçant par 0 les résultats négatifs, soit \((2{,}5\,;\,-0{,}7\,;\,0\,;\,0)\).

(b) Ridge : \(\widehat{b}_j/4\), soit \((0{,}75\,;\,-0{,}3\,;\,0{,}1\,;\,-0{,}025)\). Lasso : seuil \(\lambda/2=1{,}5\), soit \((1{,}5\,;\,0\,;\,0\,;\,0)\).

(c) La \(j\)-ème variable est éliminée dès que \(\lambda/2\geq|\widehat{b}_j|\). Le lasso ne retient plus que la première variable dès que \(\lambda\geq 2\times 1{,}2=2{,}4\), et plus aucune dès que \(\lambda\geq 6\). La régression ridge, elle, garde les quatre variables pour tout \(\lambda\).""")]
FIN_EN['3.6.3'] = [(r"""Consider a model without intercept, with centred and orthonormal regressors (\(\textbf{X}^T\textbf{X}=\textbf{I}_4\)). The OLS estimates are \(\widehat{\textbf{b}}=(3,\,-1.2,\,0.4,\,-0.1)\).

(a) Compute the ridge and lasso estimates for \(\lambda=1\).

(b) Same questions for \(\lambda=3\).

(c) From which value of \(\lambda\) does the lasso keep only the first variable? No variable at all?""",
r"""(a) Ridge: \(\widehat{b}_j/(1+\lambda)=\widehat{b}_j/2\), that is \((1.5,\,-0.6,\,0.2,\,-0.05)\). Lasso: subtract \(\lambda/2=0.5\) from the absolute values, replacing negative results by 0, that is \((2.5,\,-0.7,\,0,\,0)\).

(b) Ridge: \(\widehat{b}_j/4\), that is \((0.75,\,-0.3,\,0.1,\,-0.025)\). Lasso: threshold \(\lambda/2=1.5\), that is \((1.5,\,0,\,0,\,0)\).

(c) The \(j\)-th variable is eliminated as soon as \(\lambda/2\geq|\widehat{b}_j|\). The lasso keeps only the first variable as soon as \(\lambda\geq 2\times 1.2=2.4\), and no variable at all as soon as \(\lambda\geq 6\). Ridge regression, for its part, keeps the four variables for every \(\lambda\).""")]
TITRES['3.6.3'] = ['estimations ridge et lasso de régresseurs orthonormés']
TITRES_EN['3.6.3'] = ['ridge and lasso estimates with orthonormal regressors']

P['5.2.4'] = dict(
    retenir=['La méthode des moments généralisés minimise \\(\\overline{\\textbf{g}}_n(\\textbf{b})^T\\textbf{W}\\,\\overline{\\textbf{g}}_n(\\textbf{b})\\), où \\(\\overline{\\textbf{g}}_n\\) est la moyenne empirique des conditions de moments ; avec \\(\\textbf{W}=(\\textbf{Z}^T\\textbf{Z})^{-1}\\), on retrouve les doubles moindres carrés.',
             'La pondération optimale est l’inverse de la variance des conditions de moments : l’estimateur efficace en deux étapes la calcule à partir des résidus des doubles moindres carrés.',
             'Si le modèle est suridentifié (\\(L>K\\)), la statistique \\(J\\) de Hansen teste la validité des conditions en surnombre ; elle suit asymptotiquement une loi du \\(\\chi^2\\) à \\(L-K\\) degrés de liberté.'],
    qcm=[('Un modèle compte \\(K=3\\) paramètres et \\(L=5\\) instruments. Le test \\(J\\) de Hansen suit asymptotiquement une loi du \\(\\chi^2\\) à :', ['2 degrés de liberté', '3 degrés de liberté', '5 degrés de liberté', '8 degrés de liberté'], 0,
          'Il y a \\(L-K=2\\) conditions en surnombre ; les \\(K\\) autres servent à estimer les paramètres.'),
         ('Dans un modèle juste identifié (\\(L=K\\)), l’estimateur des moments généralisés :', ['dépend fortement de la matrice de pondération', 'coïncide avec l’estimateur des variables instrumentales quelle que soit la pondération', 'n’existe pas', 'coïncide toujours avec les MCO'], 1,
          'On peut annuler exactement les conditions empiriques : \\(\\widehat{\\textbf{b}}=(\\textbf{Z}^T\\textbf{X})^{-1}\\textbf{Z}^T\\textbf{Y}\\), sans que la pondération intervienne.'),
         ('Si les perturbations sont homoscédastiques, l’estimateur efficace des moments généralisés est :', ['l’estimateur des MCO', 'l’estimateur des doubles moindres carrés', 'l’estimateur du maximum de vraisemblance', 'l’estimateur ridge'], 1,
          'La variance des conditions de moments est alors proportionnelle à \\(\\mathbb{E}[\\textbf{z}_i\\textbf{z}_i^T]\\), et la pondération optimale est celle des doubles moindres carrés.'),
         ('Un non-rejet du test \\(J\\) de Hansen prouve que tous les instruments sont exogènes.', VF, 1,
          'Le test suppose qu’au moins \\(K\\) instruments sont valides et ne détecte pas des instruments tous biaisés dans le même sens.')])
P_EN['5.2.4'] = dict(
    retenir=['The generalized method of moments minimises \\(\\overline{\\textbf{g}}_n(\\textbf{b})^T\\textbf{W}\\,\\overline{\\textbf{g}}_n(\\textbf{b})\\), where \\(\\overline{\\textbf{g}}_n\\) is the sample mean of the moment conditions; with \\(\\textbf{W}=(\\textbf{Z}^T\\textbf{Z})^{-1}\\), two-stage least squares is recovered.',
             'The optimal weighting is the inverse of the variance of the moment conditions: the efficient two-step estimator computes it from the residuals of two-stage least squares.',
             'If the model is overidentified (\\(L>K\\)), Hansen’s \\(J\\) statistic tests the validity of the surplus conditions; it asymptotically follows a \\(\\chi^2\\) distribution with \\(L-K\\) degrees of freedom.'],
    qcm=[('A model has \\(K=3\\) parameters and \\(L=5\\) instruments. Hansen’s \\(J\\) test asymptotically follows a \\(\\chi^2\\) distribution with:', ['2 degrees of freedom', '3 degrees of freedom', '5 degrees of freedom', '8 degrees of freedom'], 0,
          'There are \\(L-K=2\\) surplus conditions; the other \\(K\\) are used to estimate the parameters.'),
         ('In a just-identified model (\\(L=K\\)), the generalized method of moments estimator:', ['depends strongly on the weighting matrix', 'coincides with the instrumental variables estimator whatever the weighting', 'does not exist', 'always coincides with OLS'], 1,
          'The empirical conditions can be set exactly to zero: \\(\\widehat{\\textbf{b}}=(\\textbf{Z}^T\\textbf{X})^{-1}\\textbf{Z}^T\\textbf{Y}\\), without the weighting playing any role.'),
         ('If the disturbances are homoskedastic, the efficient generalized method of moments estimator is:', ['the OLS estimator', 'the two-stage least squares estimator', 'the maximum likelihood estimator', 'the ridge estimator'], 1,
          'The variance of the moment conditions is then proportional to \\(\\mathbb{E}[\\textbf{z}_i\\textbf{z}_i^T]\\), and the optimal weighting is that of two-stage least squares.'),
         ('A non-rejection of Hansen’s \\(J\\) test proves that all the instruments are exogenous.', VF_EN, 1,
          'The test assumes that at least \\(K\\) instruments are valid and does not detect instruments that are all biased in the same direction.')])
FIN['5.2.4'] = [(r"""On estime \(Y_i=b\,X_i+u_i\) (une seule variable, sans constante) avec deux instruments \(Z_{1,i}\) et \(Z_{2,i}\). Sur \(n\) observations, on a calculé \(\frac{1}{n}\textbf{Z}^T\textbf{X}=(2\,;\,1)\) et \(\frac{1}{n}\textbf{Z}^T\textbf{Y}=(4\,;\,3)\), écrits en colonne.

(a) Écrire les conditions de moments empiriques \(\overline{\textbf{g}}_n(b)\). Peut-on les annuler toutes les deux ?

(b) Calculer l'estimateur des moments généralisés avec \(\textbf{W}=\textbf{I}_2\).

(c) Même question avec \(\textbf{W}=\begin{pmatrix}1&0\\0&4\end{pmatrix}\). Pourquoi les deux estimations diffèrent-elles ?

(d) Combien de degrés de liberté aurait le test \(J\) de Hansen ?""",
r"""(a) On a \(\overline{\textbf{g}}_n(b)=\frac{1}{n}\textbf{Z}^T(\textbf{Y}-\textbf{X}b)=(4-2b\,;\,3-b)\). La première s'annule en \(b=2\), la seconde en \(b=3\) : on ne peut pas les annuler simultanément, le modèle est suridentifié.

(b) On minimise \((4-2b)^2+(3-b)^2\) : la dérivée \(-4(4-2b)-2(3-b)=10b-22\) s'annule en \(b=2{,}2\). La formule \(\widehat{b}=(\textbf{X}^T\textbf{Z}\textbf{W}\textbf{Z}^T\textbf{X})^{-1}\textbf{X}^T\textbf{Z}\textbf{W}\textbf{Z}^T\textbf{Y}\) donne de même \((2\times 4+1\times 3)/(2^2+1^2)=11/5=2{,}2\).

(c) On minimise \((4-2b)^2+4(3-b)^2\) : la dérivée \(-4(4-2b)-8(3-b)=16b-40\) s'annule en \(b=2{,}5\). La seconde condition, plus pondérée, tire l'estimation vers 3. Dans un modèle suridentifié, la pondération change l'estimation ; la pondération optimale donne le plus de poids aux conditions les plus précises.

(d) On a \(L-K=2-1=1\) degré de liberté.""")]
FIN_EN['5.2.4'] = [(r"""We estimate \(Y_i=b\,X_i+u_i\) (a single variable, without intercept) with two instruments \(Z_{1,i}\) and \(Z_{2,i}\). On \(n\) observations, we have computed \(\frac{1}{n}\textbf{Z}^T\textbf{X}=(2,\,1)\) and \(\frac{1}{n}\textbf{Z}^T\textbf{Y}=(4,\,3)\), written as columns.

(a) Write the empirical moment conditions \(\overline{\textbf{g}}_n(b)\). Can both be set to zero?

(b) Compute the generalized method of moments estimator with \(\textbf{W}=\textbf{I}_2\).

(c) Same question with \(\textbf{W}=\begin{pmatrix}1&0\\0&4\end{pmatrix}\). Why do the two estimates differ?

(d) How many degrees of freedom would Hansen’s \(J\) test have?""",
r"""(a) We have \(\overline{\textbf{g}}_n(b)=\frac{1}{n}\textbf{Z}^T(\textbf{Y}-\textbf{X}b)=(4-2b,\,3-b)\). The first vanishes at \(b=2\), the second at \(b=3\): they cannot both be set to zero, the model is overidentified.

(b) We minimise \((4-2b)^2+(3-b)^2\): the derivative \(-4(4-2b)-2(3-b)=10b-22\) vanishes at \(b=2.2\). The formula \(\widehat{b}=(\textbf{X}^T\textbf{Z}\textbf{W}\textbf{Z}^T\textbf{X})^{-1}\textbf{X}^T\textbf{Z}\textbf{W}\textbf{Z}^T\textbf{Y}\) likewise gives \((2\times 4+1\times 3)/(2^2+1^2)=11/5=2.2\).

(c) We minimise \((4-2b)^2+4(3-b)^2\): the derivative \(-4(4-2b)-8(3-b)=16b-40\) vanishes at \(b=2.5\). The second condition, more heavily weighted, pulls the estimate towards 3. In an overidentified model, the weighting changes the estimate; the optimal weighting gives the most weight to the most precise conditions.

(d) We have \(L-K=2-1=1\) degree of freedom.""")]
TITRES['5.2.4'] = ['moments généralisés avec deux instruments']
TITRES_EN['5.2.4'] = ['generalized method of moments with two instruments']

GL += [
    ('test-jarque-bera', 'Test de Jarque-Bera', 'Jarque-Bera test', ['test de Jarque-Bera'], '4.1.3',
     'Test de normalité fondé sur l’asymétrie \\(S\\) et l’aplatissement \\(K\\) des observations : \\(\\frac{n}{6}\\left(S^2+\\frac{(K-3)^2}{4}\\right)\\) suit asymptotiquement, sous l’hypothèse de normalité, une loi du \\(\\chi^2\\) à deux degrés de liberté.'),
    ('test-reset', 'Test RESET', 'RESET test', ['test RESET'], '4.2.3',
     'Test de Fisher de la forme fonctionnelle d’un modèle linéaire, proposé par Ramsey : on ajoute au modèle des puissances des valeurs ajustées et l’on teste la nullité de leurs coefficients.'),
    ('lasso', 'Lasso', 'lasso', ['lasso'], '3.6.3',
     'Régression pénalisée par la somme des valeurs absolues des coefficients, \\(\\lambda\\sum_j|b_j|\\). Elle réduit les coefficients et en annule certains, ce qui sélectionne les variables.'),
    ('moments-generalises', 'Méthode des moments généralisés', 'generalized method of moments', ['méthode des moments généralisés', 'moments généralisés'], '5.2.4',
     'Méthode d’estimation qui rend aussi proches que possible de zéro les contreparties empiriques de conditions de moments, en minimisant une forme quadratique pondérée. Elle englobe les MCO, les variables instrumentales et les doubles moindres carrés.'),
    ('test-j-hansen', 'Test J de Hansen', 'Hansen’s J test', ['test J de Hansen', 'test de suridentification'], '5.2.4',
     'Test de la validité des conditions de moments en surnombre dans un modèle suridentifié : la valeur minimale de la forme quadratique, multipliée par \\(n\\), suit asymptotiquement une loi du \\(\\chi^2\\) à \\(L-K\\) degrés de liberté.'),
]
GL_EN += [
    ('test-jarque-bera', 'Jarque-Bera test', 'Jarque-Bera test', ['Jarque-Bera test'], '4.1.3',
     'Normality test based on the skewness \\(S\\) and the kurtosis \\(K\\) of the observations: \\(\\frac{n}{6}\\left(S^2+\\frac{(K-3)^2}{4}\\right)\\) asymptotically follows, under the normality assumption, a \\(\\chi^2\\) distribution with two degrees of freedom.'),
    ('test-reset', 'RESET test', 'RESET test', ['RESET test'], '4.2.3',
     'Fisher test of the functional form of a linear model, proposed by Ramsey: powers of the fitted values are added to the model and the nullity of their coefficients is tested.'),
    ('lasso', 'Lasso', 'lasso', ['lasso'], '3.6.3',
     'Regression penalised by the sum of the absolute values of the coefficients, \\(\\lambda\\sum_j|b_j|\\). It shrinks the coefficients and sets some of them to zero, which selects variables.'),
    ('moments-generalises', 'Generalized method of moments', 'generalized method of moments', ['generalized method of moments', 'GMM'], '5.2.4',
     'Estimation method that makes the empirical counterparts of moment conditions as close to zero as possible, by minimising a weighted quadratic form. It encompasses OLS, instrumental variables and two-stage least squares.'),
    ('test-j-hansen', 'Hansen’s J test', 'Hansen’s J test', ['Hansen’s J test', 'overidentification test'], '5.2.4',
     'Test of the validity of the surplus moment conditions in an overidentified model: the minimum value of the quadratic form, multiplied by \\(n\\), asymptotically follows a \\(\\chi^2\\) distribution with \\(L-K\\) degrees of freedom.'),
]

PY = {
    '5.2.4': ['import numpy as np\nimport statsmodels.api as sm\nfrom scipy import stats\ncig = sm.datasets.get_rdataset("CigarettesSW", "AER").data\nc95 = cig[cig["year"] == 1995].copy()\nc95["rprice"] = c95["price"] / c95["cpi"]  # Prix réel du paquet\nc95["rincome"] = c95["income"] / c95["population"] / c95["cpi"]  # Revenu réel par habitant\nc95["salestax"] = (c95["taxs"] - c95["tax"]) / c95["cpi"]  # Taxe générale sur les ventes, en termes réels\nc95["cigtax"] = c95["tax"] / c95["cpi"]  # Taxe spécifique sur les cigarettes, en termes réels\ny = np.log(c95["packs"]).to_numpy()\nX = np.column_stack([np.ones(len(y)), np.log(c95["rprice"]), np.log(c95["rincome"])])  # Constante, prix (endogène), revenu\nZ = np.column_stack([np.ones(len(y)), np.log(c95["rincome"]), c95["salestax"], c95["cigtax"]])  # L = 4 conditions pour K = 3 paramètres\nn = len(y)\ndef gmm(W):\n    A = X.T @ Z @ W @ Z.T\n    return np.linalg.solve(A @ X, A @ y)\nb1 = gmm(np.linalg.inv(Z.T @ Z / n))  # Première étape : doubles moindres carrés\nu1 = y - X @ b1\nS = (Z * u1[:, None]).T @ (Z * u1[:, None]) / n  # Variance estimée des conditions de moments\nb2 = gmm(np.linalg.inv(S))  # Seconde étape : matrice de pondération optimale\ngbar = Z.T @ (y - X @ b2) / n\nJ = n * gbar @ np.linalg.inv(S) @ gbar  # Statistique J de Hansen\nV = n * np.linalg.inv(X.T @ Z @ np.linalg.inv(S) @ Z.T @ X)  # Variance estimée de l\'estimateur\nprint(np.column_stack([b1, b2, np.sqrt(np.diag(V))]).round(3))\nprint(round(J, 3), round(stats.chi2.sf(J, 1), 3))'],
}


# ---------------------------------------------------------------------------- fiches de conclusion (décembre 2026) :
# intelligence artificielle 1 à 4, économétrie appliquée 1 à 3, et questions des fiches 7.3, B.2.1c et EA.4.5
def _fiche(num, retenir, qcm, retenir_en, qcm_en):
    P[num] = dict(retenir=retenir, qcm=qcm)
    P_EN[num] = dict(retenir=retenir_en, qcm=qcm_en)


_fiche('B.1.4',
       ['L’intelligence artificielle est un champ de recherche ; l’apprentissage automatique une méthode, l’apprentissage profond une architecture, le traitement automatique du langage un objet, l’IA générative un geste.',
        'Un modèle de langage génératif prédit le mot suivant le plus probable : il produit du vraisemblable, dont l’exactitude doit être vérifiée.'],
       [('Le traitement automatique du langage se définit par :', ['sa méthode, les réseaux de neurones', 'son objet, la langue', 'son geste, produire du contenu', 'son matériel'], 1,
         'Il regroupe toutes les méthodes, symboliques ou statistiques, appliquées à la langue.'),
        ('Un modèle de langage qui répond avec assurance donne nécessairement une réponse exacte.', VF, 1,
         'Il produit la suite la plus vraisemblable, qui peut être fausse : la vérification reste nécessaire.')],
       ['Artificial intelligence is a field of research; machine learning a method, deep learning an architecture, natural language processing an object, generative AI an act.',
        'A generative language model predicts the most probable next word: it produces what is plausible, whose accuracy must be checked.'],
       [('Natural language processing is defined by:', ['its method, neural networks', 'its object, language', 'its act, producing content', 'its hardware'], 1,
         'It gathers all methods, symbolic or statistical, applied to language.'),
        ('A language model that answers confidently necessarily gives an accurate answer.', VF_EN, 1,
         'It produces the most plausible continuation, which may be false: verification remains necessary.')])

_fiche('IA2.4',
       ['On choisit une version précise et datée d’un modèle, la moins puissante qui suffit à la tâche, après un essai sur des cas réels.',
        'L’abonnement convient à l’usage humain interactif, l’API facturée aux tokens à l’automatisation ; les tokens de sortie coûtent environ cinq fois plus cher que ceux d’entrée.',
        'Les paramètres de génération règlent le style et la stabilité, jamais l’exactitude ; on ne soumet pas de données sensibles à un compte grand public.'],
       [('Un appel envoie 2 000 tokens et en reçoit 500, à 2 dollars par million de tokens d’entrée et 10 dollars par million de tokens de sortie. Il coûte :', ['0,005 dollar', '0,009 dollar', '0,025 dollar', '9 dollars'], 1,
         '\\((2\\,000\\times 2+500\\times 10)/10^6=9\\,000/10^6=0{,}009\\) dollar.'),
        ('Pour extraire des données d’un formulaire de façon constante, on choisit plutôt :', ['une température élevée', 'une température basse', 'un top-p élevé', 'le modèle le plus puissant disponible'], 1,
         'Une température basse rend les réponses plus constantes ; elle ne garantit pas leur exactitude.')],
       ['One chooses a precise and dated version of a model, the least powerful that suffices for the task, after a test on real cases.',
        'The subscription suits interactive human use, the API billed per token suits automation; output tokens cost about five times more than input tokens.',
        'Generation parameters set style and stability, never accuracy; sensitive data are not submitted to a consumer account.'],
       [('A call sends 2,000 tokens and receives 500, at 2 dollars per million input tokens and 10 dollars per million output tokens. It costs:', ['0.005 dollar', '0.009 dollar', '0.025 dollar', '9 dollars'], 1,
         '\\((2{,}000\\times 2+500\\times 10)/10^6=9{,}000/10^6=0.009\\) dollar.'),
        ('To extract data from a form consistently, one rather chooses:', ['a high temperature', 'a low temperature', 'a high top-p', 'the most powerful model available'], 1,
         'A low temperature makes answers more constant; it does not guarantee their accuracy.')])

_fiche('IA3.4',
       ['L’IA locale garde les données dans l’organisation et remplace un coût à l’usage par un coût fixe ; sa qualité est plafonnée par le matériel.',
        'Un modèle doit tenir en mémoire : environ \\(1{,}2\\times N\\times b/8\\) octets pour \\(N\\) paramètres codés sur \\(b\\) bits.',
        'Le RAG apporte des faits, l’ajustement fin un comportement, l’appel d’outils la capacité d’agir ; l’exécution locale ne dispense pas du RGPD.'],
       [('Un modèle de 14 milliards de paramètres quantifié sur 4 bits occupe, avec 20 % de marge, environ :', ['3,5 Go', '8,4 Go', '28 Go', '56 Go'], 1,
         r"""Il faut \(14\times 10^9\times 0{,}5\) octets, soit 7 Go ; avec 20 % de marge, 8,4 Go."""),
        ('Pour qu’un modèle local réponde à partir des documents internes d’une entreprise, on utilise d’abord :', ['l’ajustement fin', 'le RAG', 'une température élevée', 'un modèle plus petit'], 1,
         'Le RAG fournit au modèle les passages pertinents des documents ; l’ajustement fin apprend un comportement, non des faits.')],
       ['Local AI keeps data within the organisation and replaces a usage-based cost with a fixed cost; its quality is capped by the hardware.',
        'A model must fit in memory: about \\(1.2\\times N\\times b/8\\) bytes for \\(N\\) parameters coded on \\(b\\) bits.',
        'RAG brings facts, fine-tuning a behaviour, tool calling the ability to act; running locally does not exempt from the GDPR.'],
       [('A 14-billion-parameter model quantised to 4 bits takes, with a 20% margin, about:', ['3.5 GB', '8.4 GB', '28 GB', '56 GB'], 1,
         r"""The weights take \(14\times 10^9\times 0.5\) bytes, that is 7 GB; with a 20% margin, 8.4 GB."""),
        ('For a local model to answer from a company’s internal documents, one first uses:', ['fine-tuning', 'RAG', 'a high temperature', 'a smaller model'], 1,
         'RAG provides the model with the relevant passages of the documents; fine-tuning teaches a behaviour, not facts.')])

_fiche('IA4.4',
       ['Une invite efficace précise le rôle, la tâche, le contexte, le format et des exemples ; une chaîne d’invites décompose une tâche complexe.',
        'Les secrets restent hors du code, dans un fichier .env non versionné, et l’appel au modèle se fait depuis la dorsale.',
        'Si chaque étape réussit avec la probabilité \\(p\\), une chaîne de \\(k\\) étapes indépendantes réussit avec la probabilité \\(p^k\\) : un agent exige des plafonds et une supervision.'],
       [('Un agent enchaîne 10 étapes indépendantes, réussies chacune avec la probabilité 0,95. Il mène la tâche à bien avec une probabilité d’environ :', ['0,95', '0,77', '0,60', '0,50'], 2,
         r"""On a \(0{,}95^{10}\approx 0{,}60\) : la fiabilité baisse vite avec le nombre d’étapes."""),
        ('Le fichier .env qui contient une clef API doit être :', ['versionné avec le code', 'inscrit dans .gitignore', 'placé dans la façade', 'envoyé avec chaque requête'], 1,
         'Il ne doit jamais être versionné ; son modèle .env.example, sans valeurs réelles, documente sa structure.')],
       ['An effective prompt specifies the role, the task, the context, the format and examples; a prompt chain breaks a complex task down.',
        'Secrets stay out of the code, in an unversioned .env file, and the model is called from the back end.',
        'If each step succeeds with probability \\(p\\), a chain of \\(k\\) independent steps succeeds with probability \\(p^k\\): an agent requires caps and supervision.'],
       [('An agent chains 10 independent steps, each succeeding with probability 0.95. It completes the task with a probability of about:', ['0.95', '0.77', '0.60', '0.50'], 2,
         r"""We have \(0.95^{10}\approx 0.60\): reliability falls quickly with the number of steps."""),
        ('The .env file that contains an API key must be:', ['versioned with the code', 'listed in .gitignore', 'placed in the front end', 'sent with each request'], 1,
         'It must never be versioned; its template .env.example, without real values, documents its structure.')])

_fiche('A.5.4',
       ['R et Python offrent les mêmes outils : import de tables, statistiques descriptives, régressions (lm, smf.ols), autocorrélations.',
        'Une étude économétrique suit une démarche : littérature, collecte et description des données, modèle, estimation, tests des hypothèses, interprétation, simplification, comparaison des modèles, puis prévision.',
        'On n’interprète les coefficients qu’après avoir testé les hypothèses du modèle : normalité, homoscédasticité, absence d’autocorrélation et de multicolinéarité.'],
       [('Pour comparer deux modèles qui n’ont pas le même nombre de variables explicatives, on utilise :', ['le \\(R^2\\)', 'le \\(R^2\\) ajusté ou un critère d’information', 'la somme des carrés expliqués', 'le nombre d’observations'], 1,
         'Le \\(R^2\\) augmente toujours quand on ajoute une variable ; le \\(R^2\\) ajusté et les critères d’information pénalisent le nombre de variables.'),
        ('En R comme en Python, les variables prix et Prix désignent le même objet.', VF, 1,
         'Les deux langages distinguent les majuscules des minuscules.')],
       ['R and Python offer the same tools: importing tables, descriptive statistics, regressions (lm, smf.ols), autocorrelations.',
        'An econometric study follows an approach: literature, collection and description of the data, model, estimation, tests of the assumptions, interpretation, simplification, comparison of the models, then forecasting.',
        'The coefficients are only interpreted after testing the assumptions of the model: normality, homoskedasticity, absence of autocorrelation and multicollinearity.'],
       [('To compare two models that do not have the same number of explanatory variables, one uses:', ['the \\(R^2\\)', 'the adjusted \\(R^2\\) or an information criterion', 'the explained sum of squares', 'the number of observations'], 1,
         'The \\(R^2\\) always increases when a variable is added; the adjusted \\(R^2\\) and information criteria penalise the number of variables.'),
        ('In R as in Python, the variables price and Price refer to the same object.', VF_EN, 1,
         'Both languages distinguish upper case from lower case.')])

_fiche('B.9.4',
       ['Les bandes de Bollinger, le MACD et le RSI se calculent à partir de moyennes mobiles ; le RSI signale un surachat au-delà de 70 et une survente en deçà de 30.',
        'Une stratégie se juge sur une période distincte de celle qui a servi à la construire, frais compris, par sa rentabilité et par son risque : valeur en risque, expected shortfall, drawdown maximal.'],
       [('Choisir les paramètres d’une stratégie sur la période de test :', ['rend le backtest plus fiable', 'surestime la performance future', 'réduit les frais', 'n’a aucun effet'], 1,
         'C’est du surapprentissage : la stratégie est ajustée au hasard de cette période, qui ne mesure plus sa performance sur de nouvelles données.'),
        ('Le drawdown maximal mesure :', ['la perte moyenne au-delà de la valeur en risque', 'la plus forte baisse entre un sommet et un creux', 'le rendement moyen', 'la volatilité'], 1,
         'L’expected shortfall est la perte moyenne au-delà de la valeur en risque.')],
       ['Bollinger bands, the MACD and the RSI are computed from moving averages; the RSI signals overbought conditions above 70 and oversold conditions below 30.',
        'A strategy is judged on a period distinct from the one used to build it, fees included, by its return and by its risk: value at risk, expected shortfall, maximum drawdown.'],
       [('Choosing the parameters of a strategy on the test period:', ['makes the backtest more reliable', 'overestimates future performance', 'reduces fees', 'has no effect'], 1,
         'This is overfitting: the strategy is fitted to the randomness of this period, which no longer measures its performance on new data.'),
        ('The maximum drawdown measures:', ['the average loss beyond the value at risk', 'the largest fall between a peak and a trough', 'the average return', 'volatility'], 1,
         'The expected shortfall is the average loss beyond the value at risk.')])

_fiche('EA.3.5',
       ['Les effets fixes éliminent l’effet individuel inobservé ; les effets aléatoires le supposent indépendant des régresseurs, et le test de Hausman les départage.',
        'Les doubles différences retranchent à l’évolution du groupe traité celle du groupe de contrôle ; elles supposent des tendances parallèles, que l’étude d’événement permet de vérifier.'],
       [('Le groupe traité passe de 20 à 26, le groupe de contrôle de 18 à 21. L’estimateur des doubles différences vaut :', ['6', '3', '2', '5'], 1,
         '\\((26-20)-(21-18)=6-3=3\\).'),
        ('Si le test de Hausman rejette l’hypothèse nulle, on retient :', ['les effets aléatoires', 'les effets fixes', 'les moindres carrés empilés', 'aucun modèle'], 1,
         'Le rejet signale une corrélation entre l’effet individuel et les régresseurs : seuls les effets fixes restent convergents.')],
       ['Fixed effects remove the unobserved individual effect; random effects assume it independent of the regressors, and the Hausman test decides between them.',
        'Difference-in-differences subtracts from the change in the treated group that of the control group; it assumes parallel trends, which the event study makes it possible to check.'],
       [('The treated group goes from 20 to 26, the control group from 18 to 21. The difference-in-differences estimator equals:', ['6', '3', '2', '5'], 1,
         '\\((26-20)-(21-18)=6-3=3\\).'),
        ('If the Hausman test rejects the null hypothesis, one keeps:', ['random effects', 'fixed effects', 'pooled least squares', 'no model'], 1,
         'Rejection signals a correlation between the individual effect and the regressors: only fixed effects remain consistent.')])

_fiche('7.5',
       ['Un comptage appelle un modèle de Poisson, ou binomial négatif en cas de surdispersion ; une variable nulle pour une partie de la population, un modèle Tobit ; une variable observée sur un sous-échantillon sélectionné, un modèle de Heckman.',
        'Une variable qualitative à plusieurs modalités appelle un logit multinomial, ou un logit ordonné si ses modalités sont ordonnées.',
        'La régression quantile décrit toute la distribution conditionnelle ; le bootstrap estime la précision d’un estimateur sans formule.'],
       [('Pour expliquer le nombre de visites d’un client dans un magasin au cours d’un mois, on utilise d’abord :', ['un modèle Tobit', 'une régression de Poisson', 'un logit ordonné', 'une régression quantile'], 1,
         'Le nombre de visites est un comptage : entier, positif, souvent petit.'),
        ('Une enquête classe les répondants en « pas d’accord », « neutre » et « d’accord ». Le modèle le plus économe est :', ['le logit multinomial', 'le logit ordonné', 'le modèle de Heckman', 'le modèle Tobit'], 1,
         'Les modalités sont ordonnées : le logit ordonné compte \\(k+2\\) paramètres, contre \\(2(k+1)\\) pour le logit multinomial.')],
       ['A count calls for a Poisson model, or a negative binomial one in case of overdispersion; a variable that is zero for part of the population, a Tobit model; a variable observed on a selected subsample, a Heckman model.',
        'A qualitative variable with several categories calls for a multinomial logit, or an ordered logit if its categories are ordered.',
        'Quantile regression describes the whole conditional distribution; the bootstrap estimates the precision of an estimator without a formula.'],
       [('To explain the number of visits of a customer to a shop during a month, one first uses:', ['a Tobit model', 'a Poisson regression', 'an ordered logit', 'a quantile regression'], 1,
         'The number of visits is a count: an integer, non-negative, often small.'),
        ('A survey classifies respondents as “disagree”, “neutral” and “agree”. The most parsimonious model is:', ['the multinomial logit', 'the ordered logit', 'the Heckman model', 'the Tobit model'], 1,
         'The categories are ordered: the ordered logit has \\(k+2\\) parameters, against \\(2(k+1)\\) for the multinomial logit.')])

_fiche('B.2.1c',
       ['Un modèle se juge sur un jeu de test qui n’a servi ni à l’entraîner ni à choisir ses hyperparamètres, que l’on règle par validation croisée.',
        'La régularisation pénalise la taille des coefficients ; le boosting combine des modèles simples construits l’un après l’autre.'],
       [('On choisit le nombre de voisins d’un modèle en comparant son erreur sur le jeu de test. L’erreur de test ainsi obtenue :', ['mesure fidèlement l’erreur de généralisation', 'sous-estime l’erreur de généralisation', 'surestime l’erreur de généralisation', 'est nulle'], 1,
         'Le jeu de test a servi au choix : il n’est plus indépendant du modèle retenu. On choisit les hyperparamètres par validation croisée sur le jeu d’entraînement.'),
        ('Avec 95 % d’individus de classe 0, un modèle qui prédit toujours 0 a une accuracy de :', ['50 %', '95 %', '5 %', '0 %'], 1,
         'Il ne détecte pourtant aucun individu de classe 1 : son recall est nul.')],
       ['A model is judged on a test set that was used neither to train it nor to choose its hyperparameters, which are tuned by cross-validation.',
        'Regularisation penalises the size of the coefficients; boosting combines simple models built one after the other.'],
       [('The number of neighbours of a model is chosen by comparing its error on the test set. The test error thus obtained:', ['faithfully measures the generalisation error', 'underestimates the generalisation error', 'overestimates the generalisation error', 'is zero'], 1,
         'The test set was used for the choice: it is no longer independent of the model kept. Hyperparameters are chosen by cross-validation on the training set.'),
        ('With 95% of individuals of class 0, a model that always predicts 0 has an accuracy of:', ['50%', '95%', '5%', '0%'], 1,
         'Yet it detects no individual of class 1: its recall is zero.')])

_fiche('EA.4.5',
       ['Chaque méthode quasi expérimentale repose sur une hypothèse non testable en entier : exogénéité et exclusion de l’instrument, continuité au seuil, absence de confusion inobservée, ou qualité de l’unité synthétique.',
        'Les variables instrumentales et la régression sur discontinuité floue estiment un effet local, sur les complieurs ; l’appariement et le contrôle synthétique, un effet sur les traités.'],
       [('Une aide est attribuée aux communes de moins de 3 500 habitants. La méthode la plus adaptée pour en mesurer l’effet est :', ['l’appariement sur le score de propension', 'la régression sur discontinuité', 'le contrôle synthétique', 'les moindres carrés ordinaires'], 1,
         'L’attribution dépend d’un seuil sur une variable observée : on compare les communes juste en dessous et juste au-dessus.'),
        ('L’estimateur des variables instrumentales avec un instrument binaire mesure, en général :', ['l’effet moyen dans toute la population', 'l’effet sur les complieurs', 'l’effet sur les non-traités', 'le biais de sélection'], 1,
         'C’est l’effet local du traitement, sur les individus dont l’instrument modifie le traitement.')],
       ['Each quasi-experimental method rests on an assumption that cannot be fully tested: exogeneity and exclusion of the instrument, continuity at the threshold, absence of unobserved confounding, or quality of the synthetic unit.',
        'Instrumental variables and the fuzzy regression discontinuity estimate a local effect, on the compliers; matching and synthetic control, an effect on the treated.'],
       [('An aid is granted to municipalities with fewer than 3,500 inhabitants. The most suitable method to measure its effect is:', ['propensity score matching', 'regression discontinuity', 'synthetic control', 'ordinary least squares'], 1,
         'Allocation depends on a threshold on an observed variable: municipalities just below and just above it are compared.'),
        ('The instrumental variables estimator with a binary instrument measures, in general:', ['the average effect in the whole population', 'the effect on the compliers', 'the effect on the untreated', 'the selection bias'], 1,
         'It is the local average treatment effect, on the individuals whose treatment the instrument changes.')])


# ---------------------------------------------------------------------------- intelligence artificielle, chapitre 2 :
# les fondements de l'IA générative (iaf/chF.tex) — questions et exercices
def _qcm(num, fr, en):
    P.setdefault(num, {})['qcm'] = fr
    P_EN.setdefault(num, {})['qcm'] = en


def _exo(num, titre, titre_en, enonce, corrige, enonce_en, corrige_en):
    FIN[num] = [(enonce, corrige)]
    FIN_EN[num] = [(enonce_en, corrige_en)]
    TITRES[num] = [titre]
    TITRES_EN[num] = [titre_en]


_qcm('IAF.1.1',
     [('Un mot rare absent du vocabulaire :', ['ne peut pas être traité par le modèle', 'est découpé en plusieurs tokens plus courts', 'est remplacé par un synonyme', 'est ignoré'], 1,
       'Le vocabulaire contient des morceaux de mots et, au besoin, des caractères : tout texte reste représentable.'),
      ("L'algorithme BPE construit le vocabulaire en fusionnant à chaque étape :", ['les deux mots les plus longs', 'la paire de symboles adjacents la plus fréquente', 'les deux tokens les plus rares', 'les voyelles et les consonnes'], 1,
       'On répète la fusion de la paire la plus fréquente jusqu’à atteindre la taille de vocabulaire voulue.')],
     [('A rare word missing from the vocabulary:', ['cannot be processed by the model', 'is split into several shorter tokens', 'is replaced by a synonym', 'is ignored'], 1,
       'The vocabulary contains pieces of words and, if need be, characters: any text remains representable.'),
      ('The BPE algorithm builds the vocabulary by merging at each step:', ['the two longest words', 'the most frequent pair of adjacent symbols', 'the two rarest tokens', 'vowels and consonants'], 1,
       'The merge of the most frequent pair is repeated until the desired vocabulary size is reached.')])
_qcm('IAF.1.2',
     [('Deux vecteurs de même direction ont une similarité cosinus de :', ['0', '1', '−1', 'leur produit scalaire'], 1,
       'Le cosinus de l’angle nul vaut 1, quelle que soit la norme des vecteurs.'),
      ("Le plongement initial d'un token :", ['dépend de la phrase', 'est le même dans toutes les phrases', 'est choisi par un linguiste', 'est un nombre entier'], 1,
       'Ce sont les couches du Transformer qui le rendent dépendant du contexte.')],
     [('Two vectors with the same direction have a cosine similarity of:', ['0', '1', '−1', 'their dot product'], 1,
       'The cosine of the zero angle is 1, whatever the norms of the vectors.'),
      ('The initial embedding of a token:', ['depends on the sentence', 'is the same in every sentence', 'is chosen by a linguist', 'is an integer'], 1,
       'It is the layers of the Transformer that make it depend on the context.')])
_qcm('IAF.2.1',
     [("Les poids d'attention d'un token :", ['sont tous égaux', 'sont positifs et de somme 1', 'peuvent être négatifs', 'valent 0 ou 1'], 1,
       'La fonction softmax donne des poids strictement positifs de somme 1 : la sortie est une moyenne pondérée des valeurs.'),
      ("Doubler la longueur du texte multiplie le coût de l'attention par :", ['2', '4', '8', '1'], 1,
       'Chaque token calcule un score avec tous les autres : le coût croît comme le carré de la longueur.')],
     [('The attention weights of a token:', ['are all equal', 'are positive and sum to 1', 'can be negative', 'are 0 or 1'], 1,
       'The softmax function gives strictly positive weights summing to 1: the output is a weighted average of the values.'),
      ('Doubling the length of the text multiplies the cost of attention by:', ['2', '4', '8', '1'], 1,
       'Each token computes a score with all the others: the cost grows as the square of the length.')])
_qcm('IAF.2.2',
     [('Un modèle de 40 blocs de dimension 5 120 compte environ :', ['12,6 milliards de paramètres', '2,5 milliards de paramètres', '126 milliards de paramètres', '200 000 paramètres'], 0,
       '\\(12\\times 40\\times 5\\,120^2\\approx 1{,}26\\times 10^{10}\\).'),
      ('Les connexions résiduelles :', ['suppriment le bruit des données', 'ajoutent à la sortie de chaque traitement le vecteur qui y est entré', 'remplacent la fonction softmax', 'réduisent la taille du vocabulaire'], 1,
       'Chaque couche n’apporte qu’une correction au vecteur, ce qui permet d’empiler des dizaines de couches.')],
     [('A model with 40 blocks of dimension 5,120 has about:', ['12.6 billion parameters', '2.5 billion parameters', '126 billion parameters', '200,000 parameters'], 0,
       '\\(12\\times 40\\times 5{,}120^2\\approx 1.26\\times 10^{10}\\).'),
      ('Residual connections:', ['remove noise from the data', 'add to the output of each treatment the vector that entered it', 'replace the softmax function', 'reduce the size of the vocabulary'], 1,
       'Each layer only brings a correction to the vector, which makes it possible to stack dozens of layers.')])
_qcm('IAF.3.1',
     [('Un modèle attribue en moyenne géométrique la probabilité 0,1 au bon token. Sa perplexité vaut :', ['0,1', '10', '2,3', '1'], 1,
       'La perplexité est l’inverse de la moyenne géométrique des probabilités des bons tokens.'),
      ('Le pré-entraînement demande :', ['des textes annotés à la main', 'seulement des textes bruts', 'des paires de réponses comparées', 'un modèle de récompense'], 1,
       'Chaque token sert de réponse à la prédiction faite à partir des précédents.')],
     [('A model assigns, as a geometric mean, probability 0.1 to the right token. Its perplexity is:', ['0.1', '10', '2.3', '1'], 1,
       'Perplexity is the inverse of the geometric mean of the probabilities of the right tokens.'),
      ('Pre-training requires:', ['hand-annotated texts', 'only raw texts', 'pairs of compared answers', 'a reward model'], 1,
       'Each token serves as the answer to the prediction made from the previous ones.')])
_qcm('IAF.3.2',
     [('Dans le RLHF, les annotateurs :', ['rédigent toutes les réponses du modèle', 'comparent deux réponses et indiquent leur préférée', 'corrigent les paramètres du modèle', 'choisissent la température'], 1,
       'Ces comparaisons servent à entraîner le modèle de récompense.'),
      ("La connaissance d'un assistant vient surtout :", ['de l’alignement', 'du pré-entraînement', 'de la température', 'du masque causal'], 1,
       'L’ajustement et l’alignement apprennent surtout un format et un comportement.')],
     [('In RLHF, annotators:', ['write all the answers of the model', 'compare two answers and indicate their favourite', 'correct the parameters of the model', 'choose the temperature'], 1,
       'These comparisons are used to train the reward model.'),
      ('The knowledge of an assistant comes mostly from:', ['alignment', 'pre-training', 'the temperature', 'the causal mask'], 1,
       'Fine-tuning and alignment mainly teach a format and a behaviour.')])
_qcm('IAF.3.3',
     [('Abaisser la température :', ['rend les réponses plus variées', 'concentre la probabilité sur les tokens les plus probables', 'garantit des réponses exactes', 'augmente le nombre de tokens produits'], 1,
       'Elle rend les réponses plus constantes, sans garantir leur exactitude.'),
      ('Une hallucination est :', ['une panne rare du serveur', 'une suite vraisemblable mais fausse', 'un token inconnu', 'une erreur de tokenisation'], 1,
       'Elle découle du principe même de la génération, qui produit le vraisemblable et ne consulte aucune base de faits.')],
     [('Lowering the temperature:', ['makes answers more varied', 'concentrates probability on the most probable tokens', 'guarantees accurate answers', 'increases the number of tokens produced'], 1,
       'It makes answers more consistent, without guaranteeing their accuracy.'),
      ('A hallucination is:', ['a rare server failure', 'a plausible but false continuation', 'an unknown token', 'a tokenisation error'], 1,
       'It follows from the very principle of generation, which produces the plausible and consults no database of facts.')])
_qcm('IAF.4',
     [("La sortie d'un modèle de langage à une étape de génération est :", ['un mot certain', 'une loi de probabilité sur le vocabulaire', 'un plongement', 'une requête'], 1,
       'Le texte est ensuite produit en tirant un token selon cette loi.'),
      ('Le coût d’un pré-entraînement de \\(N\\) paramètres sur \\(D\\) tokens vaut environ :', ['\\(ND\\)', '\\(6ND\\)', '\\(12Nd^2\\)', '\\(N/D\\)'], 1,
       'Deux opérations par paramètre et par token pour les prédictions, quatre pour les gradients.')],
     [('The output of a language model at a generation step is:', ['a certain word', 'a probability distribution over the vocabulary', 'an embedding', 'a query'], 1,
       'The text is then produced by drawing a token according to this distribution.'),
      ('The cost of pre-training \\(N\\) parameters on \\(D\\) tokens is about:', ['\\(ND\\)', '\\(6ND\\)', '\\(12Nd^2\\)', '\\(N/D\\)'], 1,
       'Two operations per parameter and per token for the predictions, four for the gradients.')])

_exo('IAF.1.1', 'construire un vocabulaire par fusion de paires', 'building a vocabulary by pair merging',
     r"""Un corpus contient les mots « lent » (5 fois), « lente » (3 fois) et « ent » (2 fois).

(a) Compter les paires de caractères adjacents et donner la première fusion de l'algorithme BPE.

(b) Recompter les paires après cette fusion et donner la deuxième fusion.

(c) Comment le mot « lente » est-il découpé après ces deux fusions ?""",
     r"""(a) Les paires sont « l e » (5 + 3 = 8 fois), « e n » (5 + 3 + 2 = 10 fois), « n t » (10 fois) et « t e » (3 fois). Deux paires sont à égalité avec 10 occurrences ; on fusionne par exemple la première rencontrée, « e n », qui devient le symbole « en ».

(b) Les mots deviennent « l en t », « l en t e » et « en t ». Les paires sont « l en » (8 fois), « en t » (10 fois) et « t e » (3 fois) : la deuxième fusion donne « ent ».

(c) Après ces deux fusions, « lente » se découpe en « l », « ent », « e ». Une troisième fusion produirait « lent », présent 8 fois.""",
     r"""A corpus contains the words “lent” (5 times), “lente” (3 times) and “ent” (2 times).

(a) Count the pairs of adjacent characters and give the first merge of the BPE algorithm.

(b) Count the pairs again after this merge and give the second merge.

(c) How is the word “lente” split after these two merges?""",
     r"""(a) The pairs are “l e” (5 + 3 = 8 times), “e n” (5 + 3 + 2 = 10 times), “n t” (10 times) and “t e” (3 times). Two pairs are tied with 10 occurrences; one merges for instance the first one met, “e n”, which becomes the symbol “en”.

(b) The words become “l en t”, “l en t e” and “en t”. The pairs are “l en” (8 times), “en t” (10 times) and “t e” (3 times): the second merge gives “ent”.

(c) After these two merges, “lente” is split into “l”, “ent”, “e”. A third merge would produce “lent”, present 8 times.""")

_exo('IAF.1.2', 'similarité cosinus de plongements', 'cosine similarity of embeddings',
     r"""Trois tokens ont pour plongements, en dimension 3, \(\textbf{u}=(2,1,0)\), \(\textbf{v}=(1,2,0)\) et \(\textbf{w}=(0,0,3)\).

(a) Calculer \(\cos(\textbf{u},\textbf{v})\) et \(\cos(\textbf{u},\textbf{w})\).

(b) Quels tokens sont employés dans des contextes semblables ?

(c) Que devient \(\cos(\textbf{u},\textbf{v})\) si l'on multiplie \(\textbf{v}\) par 10 ?""",
     r"""(a) On a \(\textbf{u}^T\textbf{v}=2+2=4\) et \(\Vert\textbf{u}\Vert=\Vert\textbf{v}\Vert=\sqrt{5}\), donc \(\cos(\textbf{u},\textbf{v})=4/5=0{,}8\). On a \(\textbf{u}^T\textbf{w}=0\), donc \(\cos(\textbf{u},\textbf{w})=0\).

(b) Les tokens de plongements \(\textbf{u}\) et \(\textbf{v}\), proches au sens du cosinus ; \(\textbf{w}\) est orthogonal aux deux.

(c) Il reste égal à 0,8 : la similarité cosinus ne dépend que de la direction des vecteurs, pas de leur norme.""",
     r"""Three tokens have embeddings, in dimension 3, \(\textbf{u}=(2,1,0)\), \(\textbf{v}=(1,2,0)\) and \(\textbf{w}=(0,0,3)\).

(a) Compute \(\cos(\textbf{u},\textbf{v})\) and \(\cos(\textbf{u},\textbf{w})\).

(b) Which tokens are used in similar contexts?

(c) What becomes of \(\cos(\textbf{u},\textbf{v})\) if \(\textbf{v}\) is multiplied by 10?""",
     r"""(a) We have \(\textbf{u}^T\textbf{v}=2+2=4\) and \(\Vert\textbf{u}\Vert=\Vert\textbf{v}\Vert=\sqrt{5}\), so \(\cos(\textbf{u},\textbf{v})=4/5=0.8\). We have \(\textbf{u}^T\textbf{w}=0\), so \(\cos(\textbf{u},\textbf{w})=0\).

(b) The tokens with embeddings \(\textbf{u}\) and \(\textbf{v}\), close in the cosine sense; \(\textbf{w}\) is orthogonal to both.

(c) It remains equal to 0.8: cosine similarity depends only on the direction of the vectors, not on their norm.""")

_exo('IAF.2.1', "calculer une sortie d'attention", 'computing an attention output',
     r"""Deux tokens ont pour requêtes, clefs et valeurs, en dimension \(d_k=4\) : \(\textbf{q}_1=(1,0,1,0)\), \(\textbf{k}_1=(2,0,0,0)\), \(\textbf{k}_2=(0,0,2,2)\), \(\textbf{v}_1=(1,0)\) et \(\textbf{v}_2=(0,1)\).

(a) Calculer les scores \(s_{1,1}\) et \(s_{1,2}\).

(b) En déduire les poids d'attention \(a_{1,1}\) et \(a_{1,2}\), puis la sortie \(\textbf{z}_1\).

(c) Avec un masque causal, que vaut \(\textbf{z}_1\) ?""",
     r"""(a) On a \(\textbf{q}_1^T\textbf{k}_1=2\) et \(\textbf{q}_1^T\textbf{k}_2=2\) ; divisés par \(\sqrt{4}=2\), les scores valent \(s_{1,1}=s_{1,2}=1\).

(b) Les scores étant égaux, les poids valent \(a_{1,1}=a_{1,2}=0{,}5\), et \(\textbf{z}_1=0{,}5\,\textbf{v}_1+0{,}5\,\textbf{v}_2=(0{,}5\,;\,0{,}5)\).

(c) Le premier token ne peut consulter que lui-même : \(a_{1,1}=1\), \(a_{1,2}=0\) et \(\textbf{z}_1=\textbf{v}_1=(1\,;\,0)\).""",
     r"""Two tokens have queries, keys and values, in dimension \(d_k=4\): \(\textbf{q}_1=(1,0,1,0)\), \(\textbf{k}_1=(2,0,0,0)\), \(\textbf{k}_2=(0,0,2,2)\), \(\textbf{v}_1=(1,0)\) and \(\textbf{v}_2=(0,1)\).

(a) Compute the scores \(s_{1,1}\) and \(s_{1,2}\).

(b) Deduce the attention weights \(a_{1,1}\) and \(a_{1,2}\), then the output \(\textbf{z}_1\).

(c) With a causal mask, what is \(\textbf{z}_1\)?""",
     r"""(a) We have \(\textbf{q}_1^T\textbf{k}_1=2\) and \(\textbf{q}_1^T\textbf{k}_2=2\); divided by \(\sqrt{4}=2\), the scores are \(s_{1,1}=s_{1,2}=1\).

(b) The scores being equal, the weights are \(a_{1,1}=a_{1,2}=0.5\), and \(\textbf{z}_1=0.5\,\textbf{v}_1+0.5\,\textbf{v}_2=(0.5,\,0.5)\).

(c) The first token can only consult itself: \(a_{1,1}=1\), \(a_{1,2}=0\) and \(\textbf{z}_1=\textbf{v}_1=(1,\,0)\).""")

_exo('IAF.2.2', "taille et mémoire d'un modèle", 'size and memory of a model',
     r"""Un modèle compte \(L=48\) blocs de dimension \(d=6\,144\) et un vocabulaire de 128 000 tokens.

(a) Estimer le nombre de paramètres des blocs, puis celui des plongements.

(b) Combien de mémoire faut-il pour stocker ces paramètres sur 16 bits, puis sur 4 bits ?

(c) Pourquoi ce modèle ne peut-il pas tourner sur un ordinateur portable de 16 Go ?""",
     r"""(a) Les blocs comptent environ \(12\times 48\times 6\,144^2\approx 2{,}17\times 10^{10}\) paramètres ; les plongements \(128\,000\times 6\,144\approx 7{,}9\times 10^8\). Le modèle compte donc environ 22,5 milliards de paramètres.

(b) Sur 16 bits, soit 2 octets par paramètre, il faut environ 45 Go ; sur 4 bits, soit un demi-octet, environ 11 Go, sans compter la marge pour les calculs.

(c) Même quantifié sur 4 bits, le modèle occupe l'essentiel de la mémoire, qu'il partage avec le système et les autres programmes : il faut une machine plus généreuse ou un modèle plus petit.""",
     r"""A model has \(L=48\) blocks of dimension \(d=6{,}144\) and a vocabulary of 128,000 tokens.

(a) Estimate the number of parameters of the blocks, then that of the embeddings.

(b) How much memory is needed to store these parameters on 16 bits, then on 4 bits?

(c) Why can this model not run on a 16 GB laptop?""",
     r"""(a) The blocks have about \(12\times 48\times 6{,}144^2\approx 2.17\times 10^{10}\) parameters; the embeddings \(128{,}000\times 6{,}144\approx 7.9\times 10^8\). The model therefore has about 22.5 billion parameters.

(b) On 16 bits, that is 2 bytes per parameter, about 45 GB are needed; on 4 bits, half a byte, about 11 GB, not counting the margin for computations.

(c) Even quantised on 4 bits, the model takes up most of the memory, which it shares with the system and other programs: a better-equipped machine or a smaller model is needed.""")

_exo('IAF.3.1', 'perte, perplexité et coût du pré-entraînement', 'loss, perplexity and cost of pre-training',
     r"""Sur un texte de quatre tokens, un modèle attribue aux bons tokens les probabilités 0,5 ; 0,25 ; 0,5 et 0,125.

(a) Calculer la perte d'entropie croisée et la perplexité.

(b) Un modèle de \(N=8\times 10^9\) paramètres est entraîné sur \(D=1{,}5\times 10^{13}\) tokens. Estimer le calcul nécessaire.

(c) Combien de tokens par paramètre ce modèle a-t-il vus ? Comparer à l'optimum de Hoffmann et al. (2022).""",
     r"""(a) La perte vaut \(-\frac{1}{4}(\ln 0{,}5+\ln 0{,}25+\ln 0{,}5+\ln 0{,}125)=\frac{1}{4}(1+2+1+3)\ln 2=\frac{7}{4}\ln 2\approx 1{,}213\). La perplexité vaut \(\exp(1{,}213)=2^{7/4}\approx 3{,}36\) : le modèle hésite comme entre un peu plus de trois tokens équiprobables.

(b) On a \(C\approx 6ND=6\times 8\times 10^9\times 1{,}5\times 10^{13}=7{,}2\times 10^{23}\) opérations.

(c) On a \(D/N=1\,875\) tokens par paramètre, près de cent fois plus que l'optimum d'une vingtaine : à calcul égal, on a préféré un modèle plus petit, moins coûteux à utiliser.""",
     r"""On a text of four tokens, a model assigns the right tokens the probabilities 0.5, 0.25, 0.5 and 0.125.

(a) Compute the cross-entropy loss and the perplexity.

(b) A model with \(N=8\times 10^9\) parameters is trained on \(D=1.5\times 10^{13}\) tokens. Estimate the computation required.

(c) How many tokens per parameter has this model seen? Compare with the optimum of Hoffmann et al. (2022).""",
     r"""(a) The loss is \(-\frac{1}{4}(\ln 0.5+\ln 0.25+\ln 0.5+\ln 0.125)=\frac{1}{4}(1+2+1+3)\ln 2=\frac{7}{4}\ln 2\approx 1.213\). The perplexity is \(\exp(1.213)=2^{7/4}\approx 3.36\): the model hesitates as if between slightly more than three equally likely tokens.

(b) We have \(C\approx 6ND=6\times 8\times 10^9\times 1.5\times 10^{13}=7.2\times 10^{23}\) operations.

(c) We have \(D/N=1{,}875\) tokens per parameter, nearly a hundred times the optimum of about twenty: for the same computation, a smaller model, cheaper to use, was preferred.""")

_exo('IAF.3.2', 'modèle de récompense et préférences', 'reward model and preferences',
     r"""Un modèle de récompense attribue la note \(r(a)=1{,}5\) à une réponse \(a\) et \(r(b)=0{,}5\) à une réponse \(b\).

(a) Quelle probabilité le modèle donne-t-il à la préférence pour \(a\) ?

(b) Que devient cette probabilité si l'on ajoute 3 aux deux notes ?

(c) Pourquoi pénalise-t-on le modèle ajusté s'il s'éloigne trop du modèle de départ ?""",
     r"""(a) On a \(\sigma(1{,}5-0{,}5)=\sigma(1)=1/(1+\mathrm{e}^{-1})\approx 0{,}731\).

(b) Elle ne change pas : seule compte la différence des notes.

(c) Le modèle de récompense est imparfait ; un modèle libre de s'en écarter trouverait des réponses qui trompent ce modèle, notées haut sans être meilleures. La pénalité le maintient près d'un modèle qui écrit déjà bien.""",
     r"""A reward model gives the score \(r(a)=1.5\) to an answer \(a\) and \(r(b)=0.5\) to an answer \(b\).

(a) What probability does the model give to the preference for \(a\)?

(b) What becomes of this probability if 3 is added to both scores?

(c) Why is the fine-tuned model penalised if it moves too far from the starting model?""",
     r"""(a) We have \(\sigma(1.5-0.5)=\sigma(1)=1/(1+\mathrm{e}^{-1})\approx 0.731\).

(b) It does not change: only the difference of the scores matters.

(c) The reward model is imperfect; a model free to depart from it would find answers that fool this model, scored highly without being better. The penalty keeps it close to a model that already writes well.""")

_exo('IAF.3.3', 'température et tirage du token suivant', 'temperature and drawing the next token',
     r"""Trois tokens ont pour logits 3, 1 et 0.

(a) Calculer leurs probabilités à la température 1.

(b) Même question à la température 0,5.

(c) Avec l'échantillonnage top-p de seuil 0,9 à la température 1, parmi quels tokens tire-t-on ?""",
     r"""(a) On a \(\mathrm{e}^3\approx 20{,}09\), \(\mathrm{e}^1\approx 2{,}72\) et \(\mathrm{e}^0=1\), de somme \(23{,}80\) : les probabilités valent environ 0,844 ; 0,114 et 0,042.

(b) Les logits divisés par 0,5 valent 6, 2 et 0 ; \(\mathrm{e}^6\approx 403{,}4\), \(\mathrm{e}^2\approx 7{,}39\), de somme \(411{,}8\) avec 1 : les probabilités valent environ 0,980 ; 0,018 et 0,002.

(c) Le premier token seul totalise 0,844, moins que 0,9 ; avec le deuxième, on atteint 0,958. On tire donc entre les deux premiers tokens, après avoir renormalisé leurs probabilités.""",
     r"""Three tokens have logits 3, 1 and 0.

(a) Compute their probabilities at temperature 1.

(b) Same question at temperature 0.5.

(c) With top-p sampling with threshold 0.9 at temperature 1, among which tokens is the draw made?""",
     r"""(a) We have \(\mathrm{e}^3\approx 20.09\), \(\mathrm{e}^1\approx 2.72\) and \(\mathrm{e}^0=1\), with sum \(23.80\): the probabilities are about 0.844, 0.114 and 0.042.

(b) The logits divided by 0.5 are 6, 2 and 0; \(\mathrm{e}^6\approx 403.4\), \(\mathrm{e}^2\approx 7.39\), with sum \(411.8\) together with 1: the probabilities are about 0.980, 0.018 and 0.002.

(c) The first token alone totals 0.844, less than 0.9; with the second, 0.958 is reached. The draw is therefore made between the first two tokens, after renormalising their probabilities.""")


# Intelligence artificielle, chapitre 2 (les fondements de l'IA générative)
GL += [
    ('perplexite', 'Perplexité', 'perplexity', ['perplexité'], 'IAF.3.1',
     'Mesure de la qualité d’un modèle de langage sur un texte : exponentielle de la perte d’entropie croisée moyenne, c’est-à-dire inverse de la moyenne géométrique des probabilités que le modèle attribue aux bons tokens. Une perplexité de \\(k\\) signifie que le modèle hésite, en moyenne, comme entre \\(k\\) tokens équiprobables ; elle vaut 1 pour un modèle qui ne se trompe jamais.'),
    ('pre-entrainement', 'Pré-entraînement', 'pre-training', ['pré-entraînement'], 'IAF.3.1',
     'Première phase de l’apprentissage d’un grand modèle de langage, de loin la plus coûteuse : le modèle apprend à prédire le token suivant sur des milliers de milliards de tokens de textes, en minimisant la perte d’entropie croisée, sans aucune annotation. Il en sort un modèle de fondation qui prolonge des textes mais ne suit pas encore des consignes ; l’ajustement supervisé puis l’alignement en font un assistant.'),
    ('rlhf', 'RLHF (apprentissage par renforcement à partir de retours humains)', 'RLHF (reinforcement learning from human feedback)', ['RLHF'], 'IAF.3.2',
     'Méthode d’alignement d’un modèle de langage en trois temps : des annotateurs comparent des paires de réponses, un modèle de récompense apprend à prédire leurs préférences, puis le modèle de langage est ajusté pour produire des réponses de forte récompense, sous une pénalité qui l’empêche de trop s’éloigner du modèle de départ. La méthode DPO vise le même objectif sans modèle de récompense explicite.'),
    ('lois-echelle', 'Lois d’échelle', 'scaling laws', ['lois d’échelle', "lois d'échelle"], 'IAF.3.1',
     'Régularités empiriques selon lesquelles la perte d’un modèle de langage baisse comme une loi puissance du nombre de paramètres, du volume de données et du calcul d’entraînement. Elles permettent de prévoir la performance d’un grand modèle à partir de modèles plus petits et de répartir un budget de calcul : à calcul donné, l’optimum se situe vers une vingtaine de tokens d’entraînement par paramètre.'),
]
GL_EN += [
    ('perplexite', 'Perplexity', 'perplexity', ['perplexity'], 'IAF.3.1',
     'Measure of the quality of a language model on a text: the exponential of the average cross-entropy loss, that is, the inverse of the geometric mean of the probabilities that the model assigns to the right tokens. A perplexity of \\(k\\) means that the model hesitates, on average, as if between \\(k\\) equally likely tokens; it equals 1 for a model that is never wrong.'),
    ('pre-entrainement', 'Pre-training', 'pre-training', ['pre-training'], 'IAF.3.1',
     'First phase of the training of a large language model, by far the most costly: the model learns to predict the next token on trillions of tokens of text, by minimising the cross-entropy loss, without any annotation. The result is a foundation model that continues texts but does not yet follow instructions; supervised fine-tuning and then alignment turn it into an assistant.'),
    ('rlhf', 'RLHF (reinforcement learning from human feedback)', 'RLHF (reinforcement learning from human feedback)', ['RLHF'], 'IAF.3.2',
     'Method for aligning a language model in three steps: annotators compare pairs of answers, a reward model learns to predict their preferences, then the language model is adjusted to produce high-reward answers, under a penalty that prevents it from drifting too far from the initial model. The DPO method pursues the same objective without an explicit reward model.'),
    ('lois-echelle', 'Scaling laws', 'scaling laws', ['scaling laws', 'scaling law'], 'IAF.3.1',
     'Empirical regularities according to which the loss of a language model falls as a power law of the number of parameters, the volume of data and the training compute. They make it possible to predict the performance of a large model from smaller models and to allocate a compute budget: for a given compute, the optimum lies around twenty training tokens per parameter.'),
]


# ---------------------------------------------------------------------------- économétrie appliquée 1.1.4 (décembre 2026)
# représentations graphiques : équivalents Python des sept codes R de la page, dans l'ordre
PY['A.5.1p4'] = [
    'import numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\njo = pd.read_csv("jeux-olympiques-2020.csv", sep=";", decimal=",")  # Import (séparateur ; et virgule décimale)\nprint(jo["Medals"].describe())                                      # Résumé numérique\nplt.hist(jo["Medals"], bins=30); plt.xlabel("Medals"); plt.show()   # Histogramme\nplt.hist(np.log1p(jo["Medals"]), bins=15)                           # Après transformation\nplt.xlabel("log(1 + Medals)"); plt.show()',
    'jo["logM"] = np.log1p(jo["Medals"])\njo.boxplot(column="logM", by="Development_tier"); plt.show()        # Boîtes à moustaches par groupe\njo["Development_tier"].value_counts().sort_index().plot.bar()       # Diagramme en barres\nplt.ylabel("Effectif"); plt.show()',
    'import statsmodels.formula.api as smf\nplt.scatter(jo["Competitors"], jo["Medals"])                        # Nuage de points\nreg = smf.ols("Medals ~ Competitors", data=jo).fit()                # Régression linéaire simple\nx = np.linspace(0, jo["Competitors"].max(), 100)\nplt.plot(x, reg.params["Intercept"] + reg.params["Competitors"] * x, color="red")  # Droite des MCO\nplt.xlabel("Competitors"); plt.ylabel("Medals"); plt.show()\nplt.scatter(np.log(jo["PIB_hab"]), np.log1p(jo["Medals"])); plt.show()  # Nuage après passage au logarithme',
    'vars_ = jo[["PIB_hab", "Population", "Competitors", "Medals"]].dropna()\nprint(vars_.corr().round(2))                                        # Matrice des corrélations\npd.plotting.scatter_matrix(vars_, figsize=(8, 8)); plt.show()       # Matrice de nuages de points',
    'btc = pd.read_csv("BTCUSDT_1h.csv", sep=",", decimal=".")           # Import\np = btc["Close"].iloc[::24].reset_index(drop=True)                  # Un cours par jour\nplt.plot(p, color="black")                                          # Courbe du cours\nplt.plot(p.rolling(30).mean(), color="red")                         # Moyenne mobile sur 30 jours\nplt.xlabel("t"); plt.ylabel("Close"); plt.show()\nr = np.log(p).diff()                                                # Rendements logarithmiques quotidiens\nplt.plot(r); plt.xlabel("t"); plt.ylabel("r"); plt.show()           # Courbe des rendements',
    'from scipy import stats\nplt.scatter(reg.fittedvalues, reg.resid)                            # Résidus et valeurs prédites\nplt.axhline(0, linestyle="--")                                      # Droite horizontale en 0\nplt.xlabel("Valeurs prédites"); plt.ylabel("Résidus"); plt.show()\nstats.probplot(reg.resid, dist="norm", plot=plt); plt.show()        # Diagramme quantile-quantile',
    'plt.hist(jo["Medals"], bins=30); plt.xlabel("Medals")\nplt.savefig("histogramme.png", dpi=150, bbox_inches="tight")        # Export au format PNG\nplt.close()                                                         # Fermeture de la figure',
]


# ---------------------------------------------------------------------------- data mining 2.5.2 (décembre 2026)
# apprentissage d'un réseau de neurones : un neurone sigmoïde entraîné par descente de gradient (deux codes R)
PY['B.2.4p2'] = [
    """import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
iris = load_iris(as_frame=True).frame
d = iris[iris["target"] != 0]                               # Versicolor et virginica
z = d[["petal length (cm)", "petal width (cm)"]]
z = (z - z.mean()) / z.std()                                # Variables réduites
X = np.column_stack([np.ones(len(d)), z])                   # Constante et variables réduites
y = (d["target"] == 2).astype(float).values                 # 1 pour virginica
def sigmoide(v):
    return 1 / (1 + np.exp(-v))
def entrainer(eta, iterations=300):
    w = np.zeros(3); perte = np.zeros(iterations)
    for t in range(iterations):
        p = sigmoide(X @ w)                                 # Propagation avant
        perte[t] = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))  # Entropie croisée
        w = w - eta * X.T @ (p - y) / len(y)                # Pas de descente de gradient
    return w, perte""",
    """import statsmodels.api as sm
(w1, p1), (w2, p2), (w3, p3) = [entrainer(eta) for eta in (0.05, 0.5, 5)]
plt.plot(p1, ":"); plt.plot(p2, "--"); plt.plot(p3)         # Trois taux d'apprentissage
plt.xlabel("t"); plt.ylabel("L(w)"); plt.show()
print(w3.round(3))                                          # Poids appris
print(sm.Logit(y, X).fit(disp=0).params.round(3))           # Estimations du logit""",
]

