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
r"""(a) \(\pi(q)=q(20-q)-q^2/2-2q-10=-\frac{3}{2}q^2+18q-10\). Sa dérivée \(\pi'(q)=-3q+18\) est positive pour \(q<6\) et négative pour \(q>6\) : \(\pi\) est croissante sur \([0,6]\) puis décroissante.

(b) Le profit est maximal en \(q^\star=6\), au prix \(p(6)=14\), et vaut \(\pi(6)=-54+108-10=44\).

(c) \(\pi''(q)=-3<0\) : la fonction est strictement concave. Un point où la dérivée s'annule est alors l'unique maximum global : la condition du premier ordre suffit.""",
r"""A firm sells a quantity \(q\geq 0\) at price \(p(q)=20-q\), and its total cost is \(C(q)=q^2/2+2q+10\).

(a) Write the profit \(\pi(q)\) and study its variations on \([0,+\infty[\).

(b) Deduce the quantity that maximises profit, the corresponding price and the maximum profit.

(c) Is the function \(\pi\) concave? What does this property guarantee?""",
r"""(a) \(\pi(q)=q(20-q)-q^2/2-2q-10=-\frac{3}{2}q^2+18q-10\). Its derivative \(\pi'(q)=-3q+18\) is positive for \(q<6\) and negative for \(q>6\): \(\pi\) is increasing on \([0,6]\) then decreasing.

(b) Profit is maximal at \(q^\star=6\), at price \(p(6)=14\), and equals \(\pi(6)=-54+108-10=44\).

(c) \(\pi''(q)=-3<0\): the function is strictly concave. A point where the derivative vanishes is then the unique global maximum: the first-order condition is sufficient.""")

_ajoute('1.3.1c', 'élasticité et surplus du consommateur', 'elasticity and consumer surplus',
r"""La demande d'un bien est \(q(p)=100\,\mathrm{e}^{-0{,}2p}\), pour un prix \(p\geq 0\).

(a) Calculer l'élasticité-prix de la demande \(\varepsilon(p)=p\,q'(p)/q(p)\). Pour quels prix la demande est-elle élastique ?

(b) Le prix vaut 5. Calculer le surplus des consommateurs, égal à l'aire sous la courbe de demande au-dessus de ce prix :
\[S=\displaystyle\int_5^{+\infty}q(p)\,\mathrm{d}p\]

(c) Comment ce surplus varie-t-il si le prix passe de 5 à 6 ?""",
r"""(a) \(q'(p)=-20\,\mathrm{e}^{-0{,}2p}\), donc \(\varepsilon(p)=-0{,}2p\). La demande est élastique, \(|\varepsilon|>1\), pour \(p>5\).

(b) Une primitive de \(q\) est \(-500\,\mathrm{e}^{-0{,}2p}\), qui tend vers 0 en l'infini : \(S=500\,\mathrm{e}^{-1}\approx 183{,}9\).

(c) Au prix 6, \(S=500\,\mathrm{e}^{-1{,}2}\approx 150{,}6\) : le surplus baisse d'environ 33,3, soit à peu près la quantité achetée au prix 5, \(q(5)=100\,\mathrm{e}^{-1}\approx 36{,}8\), multipliée par la hausse du prix, moins la perte liée à la baisse de la quantité.""",
r"""The demand for a good is \(q(p)=100\,\mathrm{e}^{-0.2p}\), for a price \(p\geq 0\).

(a) Compute the price elasticity of demand \(\varepsilon(p)=p\,q'(p)/q(p)\). For which prices is demand elastic?

(b) The price is 5. Compute the consumer surplus, equal to the area under the demand curve above this price:
\[S=\displaystyle\int_5^{+\infty}q(p)\,\mathrm{d}p\]

(c) How does this surplus change if the price rises from 5 to 6?""",
r"""(a) \(q'(p)=-20\,\mathrm{e}^{-0.2p}\), so \(\varepsilon(p)=-0.2p\). Demand is elastic, \(|\varepsilon|>1\), for \(p>5\).

(b) An antiderivative of \(q\) is \(-500\,\mathrm{e}^{-0.2p}\), which tends to 0 at infinity: \(S=500\,\mathrm{e}^{-1}\approx 183.9\).

(c) At price 6, \(S=500\,\mathrm{e}^{-1.2}\approx 150.6\): the surplus falls by about 33.3, roughly the quantity bought at price 5, \(q(5)=100\,\mathrm{e}^{-1}\approx 36.8\), times the price increase, minus the loss due to the fall in quantity.""")

_ajoute('1.3.2a', 'différentielle totale d’une fonction de production', 'total differential of a production function',
r"""La production d'une entreprise est \(Y=F(K,L)=K^{0{,}3}L^{0{,}7}\), avec \(K=100\) et \(L=50\).

(a) Calculer les productivités marginales \(\partial F/\partial K\) et \(\partial F/\partial L\) en ce point.

(b) Écrire la différentielle totale de \(F\), et en déduire une approximation de la variation de la production si \(K\) augmente de 2 et \(L\) diminue de 1.

(c) De combien \(K\) doit-il augmenter pour compenser exactement, au premier ordre, une baisse de \(L\) d'une unité ? Interpréter ce rapport.""",
r"""(a) \(Y=100^{0{,}3}\times 50^{0{,}7}\approx 3{,}981\times 15{,}46\approx 61{,}56\). Pour une fonction de Cobb-Douglas, \(\partial F/\partial K=0{,}3\,Y/K\approx 0{,}185\) et \(\partial F/\partial L=0{,}7\,Y/L\approx 0{,}862\).

(b) La différentielle totale s'écrit :
\[\mathrm{d}Y=\dfrac{\partial F}{\partial K}\,\mathrm{d}K+\dfrac{\partial F}{\partial L}\,\mathrm{d}L\]
d'où \(\mathrm{d}Y\approx 0{,}185\times 2-0{,}862\times 1\approx -0{,}49\) : la production baisse d'environ 0,49.

(c) Il faut \(\mathrm{d}Y=0\), soit \(\mathrm{d}K=-(\partial F/\partial L)/(\partial F/\partial K)\,\mathrm{d}L\approx 0{,}862/0{,}185\approx 4{,}67\) : c'est le taux marginal de substitution technique, égal ici à \((0{,}7/0{,}3)(K/L)\approx 4{,}67\).""",
r"""A firm's output is \(Y=F(K,L)=K^{0.3}L^{0.7}\), with \(K=100\) and \(L=50\).

(a) Compute the marginal products \(\partial F/\partial K\) and \(\partial F/\partial L\) at this point.

(b) Write the total differential of \(F\), and deduce an approximation of the change in output if \(K\) increases by 2 and \(L\) decreases by 1.

(c) By how much must \(K\) increase to offset exactly, to first order, a one-unit fall in \(L\)? Interpret this ratio.""",
r"""(a) \(Y=100^{0.3}\times 50^{0.7}\approx 3.981\times 15.46\approx 61.56\). For a Cobb-Douglas function, \(\partial F/\partial K=0.3\,Y/K\approx 0.185\) and \(\partial F/\partial L=0.7\,Y/L\approx 0.862\).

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
r"""(a) \(X\) suit une loi binomiale \(\mathcal B(50\,;\,0{,}02)\), d'espérance \(50\times 0{,}02=1\) et de variance \(50\times 0{,}02\times 0{,}98=0{,}98\).

(b) \(\P(X=0)=0{,}98^{50}\approx 0{,}364\) et \(\P(X=1)=50\times 0{,}02\times 0{,}98^{49}\approx 0{,}372\), d'où \(\P(X\leq 1)\approx 0{,}736\). Avec la loi de Poisson de paramètre 1 : \(\mathrm{e}^{-1}\approx 0{,}368\) et \(2\,\mathrm{e}^{-1}\approx 0{,}736\). L'approximation est excellente, car \(n\) est grand et \(p\) petit.

(c) \(\P(W>208)=\P\left(Z>(208-200)/4\right)=1-\Phi(2)\approx 0{,}023\), où \(Z\) suit la loi normale centrée réduite.""",
r"""A quality control draws 50 parts from a production in which 2% of parts are defective. Let \(X\) be the number of defective parts.

(a) What is the distribution of \(X\)? Give its expectation and variance.

(b) Compute \(\P(X=0)\) and \(\P(X\leq 1)\) exactly, then with the Poisson approximation.

(c) The weight \(W\) of a part follows a normal distribution with expectation 200 g and standard deviation 4 g. What is the probability that a part weighs more than 208 g? We give \(\Phi(2)\approx 0.977\).""",
r"""(a) \(X\) follows a binomial distribution \(\mathcal B(50\,;\,0.02)\), with expectation \(50\times 0.02=1\) and variance \(50\times 0.02\times 0.98=0.98\).

(b) \(\P(X=0)=0.98^{50}\approx 0.364\) and \(\P(X=1)=50\times 0.02\times 0.98^{49}\approx 0.372\), hence \(\P(X\leq 1)\approx 0.736\). With the Poisson distribution of parameter 1: \(\mathrm{e}^{-1}\approx 0.368\) and \(2\,\mathrm{e}^{-1}\approx 0.736\). The approximation is excellent, because \(n\) is large and \(p\) small.

(c) \(\P(W>208)=\P\left(Z>(208-200)/4\right)=1-\Phi(2)\approx 0.023\), where \(Z\) follows the standard normal distribution.""")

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
