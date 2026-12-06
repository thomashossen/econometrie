"""Second exercice corrigé des pages des chapitres 3 et 4 d'économétrie appliquée (décembre 2026) : données de panel,
doubles différences, variables instrumentales, régression sur discontinuité, score de propension et contrôle
synthétique."""
from exos_denses import ex

# ---------------------------------------------------------------------------------------------- 3.1 (panel)
ex('EA.3.1p1', 'variabilité inter et intra d’un régresseur',
   r"""On observe deux entreprises à trois dates. La première a un effectif de 1, 2 et 3 centaines de salariés, la seconde de 5, 5 et 5.

(a) Combien de lignes compte le fichier en format long ? Quelles colonnes contient-il ?

(b) Calculer la moyenne générale, la somme totale des carrés des écarts, puis ses parts inter-individuelle et intra-individuelle.

(c) Pourquoi l'effet d'une variable qui ne varie pas dans le temps, comme l'effectif de la seconde entreprise, ne peut-il pas être estimé à partir de la seule variabilité intra-individuelle ?""",
   r"""(a) En format long, chaque ligne est un couple (entreprise, date) : le fichier compte \(2\times 3=6\) lignes, avec une colonne pour l'identifiant de l'entreprise, une pour la date et une par variable. Le panel est cylindré, puisque chaque entreprise est observée aux trois dates.

(b) La moyenne générale vaut \((1+2+3+5+5+5)/6=3{,}5\). La somme totale des carrés vaut \(6{,}25+2{,}25+0{,}25+3\times 2{,}25=15{,}5\). Les moyennes individuelles valent 2 et 5 ; la part inter-individuelle vaut \(3\left[(2-3{,}5)^2+(5-3{,}5)^2\right]=13{,}5\), et la part intra-individuelle \((1+0+1)+0=2\). On vérifie que \(15{,}5=13{,}5+2\) : l'essentiel de la variabilité oppose les deux entreprises.

(c) La transformation intra-individuelle retranche à chaque observation la moyenne de son entreprise. Pour la seconde, l'effectif devient \(0\), \(0\) et \(0\) : il ne reste aucune variation à relier à celle de la variable expliquée. Plus généralement, une variable constante dans le temps pour tous les individus disparaît entièrement, confondue avec l'effet individuel : c'est le prix de l'élimination de l'hétérogénéité inobservée.""",
   'between and within variability of a regressor',
   r"""Two firms are observed at three dates. The first has a workforce of 1, 2 and 3 hundred employees, the second of 5, 5 and 5.

(a) How many rows does the file have in long format? Which columns does it contain?

(b) Compute the overall mean, the total sum of squared deviations, then its between and within parts.

(c) Why can the effect of a variable that does not vary over time, like the workforce of the second firm, not be estimated from the within variability alone?""",
   r"""(a) In long format, each row is a pair (firm, date): the file has \(2\times 3=6\) rows, with one column for the firm identifier, one for the date and one per variable. The panel is balanced, since each firm is observed at the three dates.

(b) The overall mean is \((1+2+3+5+5+5)/6=3.5\). The total sum of squares is \(6.25+2.25+0.25+3\times 2.25=15.5\). The individual means are 2 and 5; the between part is \(3\left[(2-3.5)^2+(5-3.5)^2\right]=13.5\), and the within part \((1+0+1)+0=2\). Indeed \(15.5=13.5+2\): most of the variability sets the two firms apart.

(c) The within transformation subtracts from each observation the mean of its firm. For the second firm, the workforce becomes \(0\), \(0\) and \(0\): no variation remains to be related to that of the dependent variable. More generally, a variable constant over time for all individuals disappears entirely, confounded with the individual effect: this is the price of eliminating unobserved heterogeneity.""", 1)

ex('EA.3.1p2', 'moindres carrés empilés et différences premières sur deux entreprises',
   r"""On observe deux entreprises à deux dates, avec un régresseur \(x\) et une variable \(y\) : la première a \((x,y)=(2,10)\) puis \((3,12)\), la seconde \((6,14)\) puis \((7,16)\). Le modèle est \(y_{it}=\alpha_i+bx_{it}+u_{it}\).

(a) Calculer l'estimateur en différences premières de \(b\).

(b) Calculer la pente des moindres carrés empilés, qui ignorent les effets individuels.

(c) Calculer les effets individuels implicites \(\alpha_i=\overline{y}_i-b\,\overline{x}_i\) avec \(b=2\). Expliquer le sens du biais des moindres carrés empilés.""",
   r"""(a) Pour chaque entreprise, \(\Delta x=1\) et \(\Delta y=2\). L'estimateur en différences premières régresse \(\Delta y\) sur \(\Delta x\) sans constante : \(b=2\).

(b) Les moyennes valent \(\overline{x}=4{,}5\) et \(\overline{y}=13\). Les écarts valent \((-2{,}5;-1{,}5;1{,}5;2{,}5)\) pour \(x\) et \((-3;-1;1;3)\) pour \(y\), d'où :
\[\widehat{b}_{\text{MCO}}=\dfrac{7{,}5+1{,}5+1{,}5+7{,}5}{6{,}25+2{,}25+2{,}25+6{,}25}=\dfrac{18}{17}\approx 1{,}06\]

(c) Les effets individuels valent \(11-2\times 2{,}5=6\) pour la première entreprise et \(15-2\times 6{,}5=2\) pour la seconde. L'entreprise qui a le plus grand \(x\) a le plus petit effet individuel : \(\alpha_i\) est corrélé négativement à \(x\). Les moindres carrés empilés, qui laissent \(\alpha_i\) dans la perturbation, attribuent à \(x\) une partie de cet écart et sous-estiment la pente, \(1{,}06\) au lieu de 2. Les différences premières éliminent \(\alpha_i\) et suppriment ce biais.""",
   'pooled least squares and first differences on two firms',
   r"""Two firms are observed at two dates, with a regressor \(x\) and a variable \(y\): the first has \((x,y)=(2,10)\) then \((3,12)\), the second \((6,14)\) then \((7,16)\). The model is \(y_{it}=\alpha_i+bx_{it}+u_{it}\).

(a) Compute the first-difference estimator of \(b\).

(b) Compute the slope of pooled least squares, which ignore the individual effects.

(c) Compute the implicit individual effects \(\alpha_i=\overline{y}_i-b\,\overline{x}_i\) with \(b=2\). Explain the direction of the bias of pooled least squares.""",
   r"""(a) For each firm, \(\Delta x=1\) and \(\Delta y=2\). The first-difference estimator regresses \(\Delta y\) on \(\Delta x\) without a constant: \(b=2\).

(b) The means are \(\overline{x}=4.5\) and \(\overline{y}=13\). The deviations are \((-2.5;-1.5;1.5;2.5)\) for \(x\) and \((-3;-1;1;3)\) for \(y\), hence:
\[\widehat{b}_{\text{MCO}}=\dfrac{7.5+1.5+1.5+7.5}{6.25+2.25+2.25+6.25}=\dfrac{18}{17}\approx 1.06\]

(c) The individual effects are \(11-2\times 2.5=6\) for the first firm and \(15-2\times 6.5=2\) for the second. The firm with the larger \(x\) has the smaller individual effect: \(\alpha_i\) is negatively correlated with \(x\). Pooled least squares, which leave \(\alpha_i\) in the disturbance, attribute part of this gap to \(x\) and underestimate the slope, \(1.06\) instead of 2. First differences eliminate \(\alpha_i\) and remove this bias.""", 2)

ex('EA.3.1p3', 'deux États, une taxe et un paradoxe',
   r"""Deux États sont observés en 1982 et en 1988. L'État A taxe la bière à \(0{,}2\) dollar par caisse les deux années ; l'État B à \(1\) dollar en 1982, puis \(1{,}3\) dollar en 1988. Le taux de mortalité routière, pour 10 000 habitants, vaut \(1{,}8\) puis \(1{,}7\) dans l'État A, \(2{,}4\) puis \(2{,}0\) dans l'État B.

(a) Calculer la pente de la relation entre la mortalité et la taxe dans la coupe de 1982.

(b) Calculer la pente de la régression en différences, de 1982 à 1988.

(c) Comment expliquer que le signe s'inverse ? Quelle hypothèse la régression en différences exige-t-elle ?""",
   r"""(a) En 1982, la mortalité est plus forte de \(2{,}4-1{,}8=0{,}6\) dans l'État B, dont la taxe est plus élevée de \(0{,}8\) : la pente vaut \(0{,}6/0{,}8=0{,}75\). La coupe suggère que taxer la bière augmente la mortalité routière.

(b) La mortalité baisse de \(0{,}1\) dans l'État A, dont la taxe ne change pas, et de \(0{,}4\) dans l'État B, dont la taxe augmente de \(0{,}3\). La pente vaut \((-0{,}4+0{,}1)/(0{,}3-0)=-1\) : une hausse de la taxe d'un dollar irait de pair avec une baisse de la mortalité d'un décès pour 10 000 habitants.

(c) Les deux États diffèrent par des caractéristiques stables, comme l'état des routes, la part des trajets ruraux ou les habitudes de conduite, qui rendent l'État B plus dangereux et qui peuvent aussi y expliquer une fiscalité plus lourde. La coupe attribue cet écart à la taxe. La régression en différences élimine les caractéristiques constantes entre 1982 et 1988 et compare des évolutions. Elle suppose que, sans la hausse de la taxe, la mortalité aurait évolué de la même façon dans les deux États : la baisse de \(0{,}1\) observée dans l'État A mesure alors la tendance commune.""",
   'two states, a tax and a paradox',
   r"""Two states are observed in 1982 and in 1988. State A taxes beer at \(0.2\) dollar per case both years; state B at \(1\) dollar in 1982, then \(1.3\) dollars in 1988. The road fatality rate, per 10,000 inhabitants, is \(1.8\) then \(1.7\) in state A, \(2.4\) then \(2.0\) in state B.

(a) Compute the slope of the relationship between fatalities and the tax in the 1982 cross-section.

(b) Compute the slope of the regression in differences, from 1982 to 1988.

(c) How can the reversal of the sign be explained? Which assumption does the regression in differences require?""",
   r"""(a) In 1982, fatalities are higher by \(2.4-1.8=0.6\) in state B, whose tax is higher by \(0.8\): the slope is \(0.6/0.8=0.75\). The cross-section suggests that taxing beer increases road fatalities.

(b) Fatalities fall by \(0.1\) in state A, whose tax does not change, and by \(0.4\) in state B, whose tax rises by \(0.3\). The slope is \((-0.4+0.1)/(0.3-0)=-1\): a one-dollar rise in the tax would go with a fall in fatalities of one death per 10,000 inhabitants.

(c) The two states differ by stable characteristics, such as the state of the roads, the share of rural trips or driving habits, which make state B more dangerous and may also explain a heavier taxation there. The cross-section attributes this gap to the tax. The regression in differences eliminates the characteristics that are constant between 1982 and 1988 and compares changes. It assumes that, without the rise in the tax, fatalities would have changed in the same way in the two states: the fall of \(0.1\) observed in state A then measures the common trend.""", 2)

# ---------------------------------------------------------------------------------------------- 3.2 (effets fixes et aléatoires)
ex('EA.3.2p1', 'l’estimateur intra-individuel à la main',
   r"""On observe deux individus à trois dates. Pour le premier, \(x=(1,2,3)\) et \(y=(2,4,5)\) ; pour le second, \(x=(4,5,6)\) et \(y=(1,3,3)\).

(a) Appliquer la transformation intra-individuelle, puis calculer l'estimateur à effets fixes de la pente.

(b) En déduire les effets individuels estimés \(\widehat{\alpha}_i=\overline{y}_i-\widehat{b}\,\overline{x}_i\). Calculer aussi la pente des moindres carrés empilés.

(c) Quelle régression donnerait exactement la même pente que l'estimateur intra-individuel ?""",
   r"""(a) Les moyennes individuelles valent \(\overline{x}_1=2\), \(\overline{y}_1=11/3\), \(\overline{x}_2=5\) et \(\overline{y}_2=7/3\). Les écarts valent \((-1,0,1)\) pour \(x\) chez les deux individus, \((-5/3;\,1/3;\,4/3)\) pour \(y\) chez le premier et \((-4/3;\,2/3;\,2/3)\) chez le second. On obtient :
\[\widehat{b}_{\text{FE}}=\dfrac{(5/3+0+4/3)+(4/3+0+2/3)}{1+0+1+1+0+1}=\dfrac{3+2}{4}=1{,}25\]

(b) Les effets individuels valent \(11/3-1{,}25\times 2\approx 1{,}17\) et \(7/3-1{,}25\times 5\approx -3{,}92\). Les moindres carrés empilés, eux, utilisent les écarts à la moyenne générale, \(\overline{x}=3{,}5\) et \(\overline{y}=3\) : on trouve \(\sum(x-3{,}5)(y-3)=-1\) et \(\sum(x-3{,}5)^2=17{,}5\), d'où une pente de \(-0{,}06\). Le second individu a des \(x\) plus élevés et un effet individuel beaucoup plus faible : en mélangeant les comparaisons entre individus et dans le temps, les moindres carrés empilés trouvent une relation nulle, alors que \(y\) augmente avec \(x\) pour chaque individu.

(c) La régression de \(y\) sur \(x\) et une indicatrice par individu, sans constante, donne exactement la même pente : c'est l'estimateur LSDV. Les coefficients des indicatrices sont les effets individuels de la question (b).""",
   'the within estimator by hand',
   r"""Two individuals are observed at three dates. For the first, \(x=(1,2,3)\) and \(y=(2,4,5)\); for the second, \(x=(4,5,6)\) and \(y=(1,3,3)\).

(a) Apply the within transformation, then compute the fixed effects estimator of the slope.

(b) Deduce the estimated individual effects \(\widehat{\alpha}_i=\overline{y}_i-\widehat{b}\,\overline{x}_i\). Also compute the slope of pooled least squares.

(c) Which regression would give exactly the same slope as the within estimator?""",
   r"""(a) The individual means are \(\overline{x}_1=2\), \(\overline{y}_1=11/3\), \(\overline{x}_2=5\) and \(\overline{y}_2=7/3\). The deviations are \((-1,0,1)\) for \(x\) for both individuals, \((-5/3;\,1/3;\,4/3)\) for \(y\) for the first and \((-4/3;\,2/3;\,2/3)\) for the second. This gives:
\[\widehat{b}_{\text{FE}}=\dfrac{(5/3+0+4/3)+(4/3+0+2/3)}{1+0+1+1+0+1}=\dfrac{3+2}{4}=1.25\]

(b) The individual effects are \(11/3-1.25\times 2\approx 1.17\) and \(7/3-1.25\times 5\approx -3.92\). Pooled least squares, for their part, use the deviations from the overall mean, \(\overline{x}=3.5\) and \(\overline{y}=3\): this gives \(\sum(x-3.5)(y-3)=-1\) and \(\sum(x-3.5)^2=17.5\), hence a slope of \(-0.06\). The second individual has higher \(x\) and a much lower individual effect: by mixing comparisons between individuals and over time, pooled least squares find no relationship, whereas \(y\) increases with \(x\) for each individual.

(c) The regression of \(y\) on \(x\) and one dummy per individual, without a constant, gives exactly the same slope: this is the LSDV estimator. The coefficients of the dummies are the individual effects of question (b).""", 2)

ex('EA.3.2p2', 'le quasi-centrage entre deux extrêmes',
   r"""Un modèle à effets aléatoires est estimé sur un panel de \(T=5\) dates, avec \(\sigma_u^2=1\) et \(\sigma_\alpha^2=2\).

(a) Calculer \(\theta=1-\sqrt{\sigma_u^2/(\sigma_u^2+T\sigma_\alpha^2)}\) et décrire la transformation appliquée aux données.

(b) Que devient \(\theta\) lorsque \(\sigma_\alpha^2\) tend vers 0 ? Lorsque \(T\) tend vers l'infini ? Interpréter.

(c) Sur quelle hypothèse repose l'estimateur à effets aléatoires, et pourquoi est-elle souvent douteuse en économie ?""",
   r"""(a) On a \(\sigma_u^2+T\sigma_\alpha^2=1+10=11\), d'où \(\theta=1-\sqrt{1/11}\approx 1-0{,}302=0{,}698\). On retranche à chaque observation \(0{,}698\) fois la moyenne de son individu : \(y_{it}-0{,}698\,\overline{y}_i\), et de même pour les régresseurs, puis l'on applique les moindres carrés à ces données quasi centrées.

(b) Si \(\sigma_\alpha^2\) tend vers 0, \(\theta\) tend vers 0 : il n'y a pas d'effet individuel, et l'estimateur rejoint les moindres carrés empilés. Si \(T\) tend vers l'infini, \(\theta\) tend vers 1 : on retranche toute la moyenne individuelle, et l'estimateur rejoint l'estimateur à effets fixes. L'estimateur à effets aléatoires est un intermédiaire, d'autant plus proche des effets fixes que les effets individuels pèsent lourd et que la période est longue.

(c) Il suppose que l'effet individuel n'est pas corrélé aux régresseurs, faute de quoi il est biaisé, comme les moindres carrés empilés. En économie, l'effet individuel représente souvent des caractéristiques, comme la productivité d'une entreprise ou les aptitudes d'un salarié, qui influencent aussi les régresseurs : l'hypothèse est alors fausse. Le test de Hausman compare les deux estimateurs pour la mettre à l'épreuve.""",
   'quasi-demeaning between two extremes',
   r"""A random effects model is estimated on a panel of \(T=5\) dates, with \(\sigma_u^2=1\) and \(\sigma_\alpha^2=2\).

(a) Compute \(\theta=1-\sqrt{\sigma_u^2/(\sigma_u^2+T\sigma_\alpha^2)}\) and describe the transformation applied to the data.

(b) What becomes of \(\theta\) when \(\sigma_\alpha^2\) tends to 0? When \(T\) tends to infinity? Interpret.

(c) On which assumption does the random effects estimator rest, and why is it often doubtful in economics?""",
   r"""(a) We have \(\sigma_u^2+T\sigma_\alpha^2=1+10=11\), hence \(\theta=1-\sqrt{1/11}\approx 1-0.302=0.698\). From each observation, \(0.698\) times the mean of its individual is subtracted: \(y_{it}-0.698\,\overline{y}_i\), and likewise for the regressors, then least squares are applied to these quasi-demeaned data.

(b) If \(\sigma_\alpha^2\) tends to 0, \(\theta\) tends to 0: there is no individual effect, and the estimator comes down to pooled least squares. If \(T\) tends to infinity, \(\theta\) tends to 1: the whole individual mean is subtracted, and the estimator comes down to the fixed effects estimator. The random effects estimator is an intermediate, all the closer to fixed effects as the individual effects weigh heavily and the period is long.

(c) It assumes that the individual effect is uncorrelated with the regressors, failing which it is biased, like pooled least squares. In economics, the individual effect often represents characteristics, such as the productivity of a firm or the abilities of an employee, which also influence the regressors: the assumption is then false. The Hausman test compares the two estimators to put it to the test.""", 2)

ex('EA.3.2p3', 'tester la présence d’effets individuels',
   r"""Un panel compte \(N=20\) entreprises observées pendant \(T=5\) ans, et le modèle a un régresseur. La somme des carrés des résidus vaut 120 pour les moindres carrés empilés et 80 pour l'estimateur à effets fixes. Le quantile d'ordre 95 % d'une loi \(\mathcal{F}(19,79)\) vaut \(1{,}72\).

(a) Calculer les degrés de liberté du modèle à effets fixes et la statistique de Fisher du test de nullité des effets individuels.

(b) Conclure. Quel modèle retenir à ce stade ?

(c) Pourquoi calcule-t-on en général des erreurs-types groupées par entreprise ?""",
   r"""(a) Le modèle à effets fixes estime \(N=20\) effets individuels et une pente, sur \(NT=100\) observations : il reste \(100-20-1=79\) degrés de liberté. Le test porte sur \(N-1=19\) contraintes, l'égalité des 20 effets individuels :
\[F=\dfrac{(120-80)/19}{80/79}\approx\dfrac{2{,}105}{1{,}013}\approx 2{,}08\]

(b) Comme \(2{,}08>1{,}72\), on rejette l'égalité des effets individuels au niveau de 5 % : les entreprises ont des niveaux propres, et les moindres carrés empilés sont inadaptés. Il reste à choisir entre effets fixes et effets aléatoires, ce que fait le test de Hausman.

(c) Les perturbations d'une même entreprise restent souvent corrélées d'une année à l'autre, même après l'élimination de l'effet individuel, et leur variance peut différer d'une entreprise à l'autre. Les erreurs-types usuelles, qui supposent des perturbations indépendantes et de même variance, sont alors trop petites. Les erreurs-types groupées autorisent toute corrélation à l'intérieur d'une entreprise ; elles demandent un nombre suffisant d'entreprises, ce qui est le cas avec 20, mais devient fragile en deçà.""",
   'testing for individual effects',
   r"""A panel has \(N=20\) firms observed for \(T=5\) years, and the model has one regressor. The residual sum of squares is 120 for pooled least squares and 80 for the fixed effects estimator. The quantile of order 95 % of an \(\mathcal{F}(19,79)\) distribution is \(1.72\).

(a) Compute the degrees of freedom of the fixed effects model and the Fisher statistic of the test of nullity of the individual effects.

(b) Conclude. Which model should be kept at this stage?

(c) Why are standard errors clustered by firm generally computed?""",
   r"""(a) The fixed effects model estimates \(N=20\) individual effects and one slope, on \(NT=100\) observations: \(100-20-1=79\) degrees of freedom remain. The test bears on \(N-1=19\) constraints, the equality of the 20 individual effects:
\[F=\dfrac{(120-80)/19}{80/79}\approx\dfrac{2.105}{1.013}\approx 2.08\]

(b) Since \(2.08>1.72\), the equality of the individual effects is rejected at the 5 % level: the firms have their own levels, and pooled least squares are unsuitable. It remains to choose between fixed and random effects, which is what the Hausman test does.

(c) The disturbances of the same firm often remain correlated from one year to the next, even after the individual effect has been eliminated, and their variance can differ from one firm to another. The usual standard errors, which assume independent disturbances with the same variance, are then too small. Clustered standard errors allow any correlation within a firm; they require a sufficient number of firms, which is the case with 20, but becomes fragile below that.""", 2)

# ---------------------------------------------------------------------------------------------- 3.3 (causalité et doubles différences)
ex('EA.3.3p1', 'décomposer une différence naïve',
   r"""Un programme de formation est suivi volontairement. Le revenu mensuel moyen des participants vaut 2 500 euros, celui des non-participants 2 000 euros. On suppose connu, ce qui n'arrive jamais, le revenu qu'auraient eu les participants sans le programme : 2 200 euros en moyenne.

(a) Calculer la différence naïve entre participants et non-participants.

(b) La décomposer en effet moyen du traitement sur les traités et biais de sélection. Interpréter le biais de sélection.

(c) Pourquoi une affectation au hasard du programme supprimerait-elle ce biais ?""",
   r"""(a) La différence naïve vaut \(2~500-2~000=500\) euros.

(b) L'effet moyen sur les traités compare le revenu des participants avec et sans le programme : \(2~500-2~200=300\) euros. Le biais de sélection compare, sans le programme, les participants aux non-participants : \(2~200-2~000=200\) euros. On vérifie que \(500=300+200\). Les participants auraient gagné davantage que les autres même sans le programme, par exemple parce qu'ils sont plus motivés ou plus qualifiés : la différence naïve surestime l'effet de 200 euros.

(c) Avec une affectation au hasard, participants et non-participants ne diffèrent, en moyenne, que par le programme : leurs revenus sans programme ont la même espérance, et le biais de sélection est nul. La différence des moyennes estime alors sans biais l'effet du programme. C'est pourquoi l'expérience aléatoire sert de référence aux méthodes d'évaluation.""",
   'breaking down a naive difference',
   r"""A training programme is followed voluntarily. The average monthly income of participants is 2,500 euros, that of non-participants 2,000 euros. Assume known, which never happens, the income participants would have had without the programme: 2,200 euros on average.

(a) Compute the naive difference between participants and non-participants.

(b) Break it down into the average treatment effect on the treated and selection bias. Interpret the selection bias.

(c) Why would a random assignment of the programme remove this bias?""",
   r"""(a) The naive difference is \(2~500-2~000=500\) euros.

(b) The average effect on the treated compares the income of participants with and without the programme: \(2~500-2~200=300\) euros. The selection bias compares, without the programme, participants with non-participants: \(2~200-2~000=200\) euros. Indeed \(500=300+200\). Participants would have earned more than the others even without the programme, for instance because they are more motivated or more qualified: the naive difference overestimates the effect by 200 euros.

(c) With a random assignment, participants and non-participants differ, on average, only by the programme: their incomes without the programme have the same expectation, and the selection bias is zero. The difference in means then estimates the effect of the programme without bias. This is why the random experiment serves as the reference for evaluation methods.""", 1)

ex('EA.3.3p2', 'vérifier les tendances avant la réforme',
   r"""Un groupe traité et un groupe de contrôle sont observés à trois dates ; la réforme intervient entre les dates 2 et 3. Le résultat moyen vaut 10, 12 et 18 dans le groupe traité, 8, 10 et 13 dans le groupe de contrôle.

(a) Calculer l'estimateur des doubles différences entre les dates 2 et 3.

(b) Calculer la double différence « placebo » entre les dates 1 et 2. Que montre-t-elle ?

(c) Écrire la régression qui donne l'estimation de la question (a), sur les dates 2 et 3. Quel coefficient l'estimation fournit-elle ?""",
   r"""(a) Le groupe traité progresse de \(18-12=6\), le groupe de contrôle de \(13-10=3\). L'estimateur vaut \(6-3=3\).

(b) Entre les dates 1 et 2, avant la réforme, les deux groupes progressent de 2 : la double différence placebo vaut \(2-2=0\). Les deux groupes suivaient la même tendance avant la réforme, ce qui rend crédible l'hypothèse de tendances parallèles après. Un placebo non nul aurait signalé une différence de tendance, qui aurait biaisé l'estimation.

(c) On estime \(Y=b_0+b_1T+b_2P+b_3T\times P+u\), où \(T\) vaut 1 pour le groupe traité et \(P\) vaut 1 à la date 3. Avec les quatre moyennes, \(b_0=10\), \(b_1=2\), \(b_2=3\) et \(b_3=18-10-2-3=3\) : le coefficient de l'interaction est l'estimateur des doubles différences. La régression a l'avantage de fournir une erreur-type et de permettre l'ajout de variables de contrôle.""",
   'checking the trends before the reform',
   r"""A treated group and a control group are observed at three dates; the reform takes place between dates 2 and 3. The mean outcome is 10, 12 and 18 in the treated group, 8, 10 and 13 in the control group.

(a) Compute the difference-in-differences estimator between dates 2 and 3.

(b) Compute the “placebo” double difference between dates 1 and 2. What does it show?

(c) Write the regression that gives the estimate of question (a), on dates 2 and 3. Which coefficient provides the estimate?""",
   r"""(a) The treated group rises by \(18-12=6\), the control group by \(13-10=3\). The estimator is \(6-3=3\).

(b) Between dates 1 and 2, before the reform, both groups rise by 2: the placebo double difference is \(2-2=0\). The two groups followed the same trend before the reform, which makes the assumption of parallel trends afterwards credible. A non-zero placebo would have signalled a difference in trend, which would have biased the estimate.

(c) The regression is \(Y=b_0+b_1T+b_2P+b_3T\times P+u\), where \(T\) equals 1 for the treated group and \(P\) equals 1 at date 3. With the four means, \(b_0=10\), \(b_1=2\), \(b_2=3\) and \(b_3=18-10-2-3=3\): the coefficient of the interaction is the difference-in-differences estimator. The regression has the advantage of providing a standard error and of allowing control variables to be added.""", 1)

ex('EA.3.3p3', 'des erreurs-types trop optimistes',
   r"""Une réforme est évaluée par les doubles différences sur des données annuelles de 10 États pendant 20 ans, dont 5 États traités. L'estimation vaut \(2{,}0\). L'erreur-type usuelle vaut \(0{,}5\), l'erreur-type groupée par État \(1{,}2\).

(a) Calculer les deux statistiques \(t\). Conclure au niveau de 5 % avec chacune, en prenant 1,96 comme seuil.

(b) Pourquoi l'erreur-type usuelle est-elle si faible ? Laquelle retenir ?

(c) Avec seulement 10 États, quelle précaution supplémentaire prendre ?""",
   r"""(a) Avec l'erreur-type usuelle, \(t=2/0{,}5=4\), très significatif ; avec l'erreur-type groupée, \(t=2/1{,}2\approx 1{,}67\), non significatif au niveau de 5 %.

(b) Le résultat d'un État varie lentement : ses perturbations sont fortement autocorrélées d'une année à l'autre, et l'indicatrice de traitement est elle-même très persistante, à 0 puis à 1. L'erreur-type usuelle traite les 200 observations comme indépendantes, alors que l'information réellement disponible tient plutôt au nombre d'États. Elle surestime fortement la précision, et conduit à trouver des effets là où il n'y en a pas. On retient l'erreur-type groupée par État, qui autorise toute corrélation entre les années d'un même État.

(c) Les erreurs-types groupées sont fiables lorsque le nombre de groupes est grand ; avec 10 États, elles restent souvent trop petites. On compare alors la statistique à une loi de Student à \(G-1=9\) degrés de liberté, dont le quantile à \(97{,}5\) % vaut \(2{,}26\), plutôt qu'à la loi normale, ou l'on utilise des méthodes d'inférence adaptées aux petits nombres de groupes, comme le bootstrap sauvage par groupes ou les tests par permutation.""",
   'overly optimistic standard errors',
   r"""A reform is evaluated by differences in differences on annual data for 10 states over 20 years, 5 of which are treated. The estimate is \(2.0\). The usual standard error is \(0.5\), the standard error clustered by state \(1.2\).

(a) Compute the two \(t\) statistics. Conclude at the 5 % level with each, taking 1.96 as the threshold.

(b) Why is the usual standard error so small? Which one should be kept?

(c) With only 10 states, which additional precaution should be taken?""",
   r"""(a) With the usual standard error, \(t=2/0.5=4\), highly significant; with the clustered standard error, \(t=2/1.2\approx 1.67\), not significant at the 5 % level.

(b) The outcome of a state changes slowly: its disturbances are strongly autocorrelated from one year to the next, and the treatment dummy is itself very persistent, at 0 then at 1. The usual standard error treats the 200 observations as independent, whereas the information actually available rather depends on the number of states. It strongly overestimates the precision, and leads to finding effects where there are none. The standard error clustered by state, which allows any correlation between the years of the same state, is kept.

(c) Clustered standard errors are reliable when the number of groups is large; with 10 states, they often remain too small. The statistic is then compared with a Student distribution with \(G-1=9\) degrees of freedom, whose \(97.5\) % quantile is \(2.26\), rather than with the normal distribution, or inference methods suited to small numbers of groups are used, such as the wild cluster bootstrap or permutation tests.""", 2)

# ---------------------------------------------------------------------------------------------- 3.4 (double effet fixe)
ex('EA.3.4p1', 'un double effet fixe sur trois régions',
   r"""Trois régions sont observées pendant trois ans ; seule la région C est traitée, à partir de l'année 3. Le résultat vaut 5, 6 et 7 dans la région A, 7, 8 et 9 dans la région B, 4, 5 et 9 dans la région C.

(a) Vérifier que, avant le traitement, les trois régions suivent la même tendance.

(b) Calculer l'effet du traitement par les doubles différences entre les années 2 et 3, en prenant A et B ensemble comme groupe de contrôle.

(c) Le modèle à double effet fixe s'écrit \(Y_{it}=\alpha_i+\lambda_t+\delta D_{it}+u_{it}\). Pourquoi donne-t-il ici la même estimation de \(\delta\) ?""",
   r"""(a) Entre les années 1 et 2, les trois régions progressent de 1 : les tendances sont parallèles avant le traitement.

(b) Entre les années 2 et 3, la région C progresse de \(9-5=4\), les régions A et B de 1 chacune. L'effet estimé vaut \(4-1=3\).

(c) Le modèle explique chaque observation par un niveau propre à la région, un effet propre à l'année et l'effet du traitement. Sans le traitement, les données sont exactement additives : les effets de région et d'année reproduisent toutes les observations non traitées, et l'année 3 de la région C serait prédite à \(9-3=6\), soit 4 plus 2 depuis l'année 1. L'écart entre l'observation, 9, et cette prédiction, 6, est attribué au traitement : \(\widehat{\delta}=3\). Avec une seule date de traitement, commune à toutes les unités traitées, le double effet fixe est un estimateur des doubles différences.""",
   'two-way fixed effects on three regions',
   r"""Three regions are observed for three years; only region C is treated, from year 3. The outcome is 5, 6 and 7 in region A, 7, 8 and 9 in region B, 4, 5 and 9 in region C.

(a) Check that, before the treatment, the three regions follow the same trend.

(b) Compute the effect of the treatment by differences in differences between years 2 and 3, taking A and B together as the control group.

(c) The two-way fixed effects model is \(Y_{it}=\alpha_i+\lambda_t+\delta D_{it}+u_{it}\). Why does it give the same estimate of \(\delta\) here?""",
   r"""(a) Between years 1 and 2, the three regions rise by 1: the trends are parallel before the treatment.

(b) Between years 2 and 3, region C rises by \(9-5=4\), regions A and B by 1 each. The estimated effect is \(4-1=3\).

(c) The model explains each observation by a level specific to the region, an effect specific to the year and the effect of the treatment. Without the treatment, the data are exactly additive: the region and year effects reproduce all the untreated observations, and year 3 of region C would be predicted at \(9-3=6\), that is 4 plus 2 since year 1. The gap between the observation, 9, and this prediction, 6, is attributed to the treatment: \(\widehat{\delta}=3\). With a single treatment date, common to all treated units, two-way fixed effects is a difference-in-differences estimator.""", 2)

ex('EA.3.4p2', 'construire une étude d’événement',
   r"""Une réforme entre en vigueur à la date 0. Le résultat moyen du groupe traité vaut 10, 11, 12, 15 et 17 aux dates \(-3\), \(-2\), \(-1\), 0 et 1 ; celui du groupe de contrôle, 8, 9, 10, 11 et 12.

(a) Calculer l'écart entre les deux groupes à chaque date.

(b) En prenant la date \(-1\) comme référence, calculer les coefficients de l'étude d'événement, écarts entre l'écart de chaque date et celui de la date de référence.

(c) Que montrent les coefficients avant la réforme ? Et après ?""",
   r"""(a) Les écarts valent 2, 2, 2, 4 et 5.

(b) L'écart de référence vaut 2. Les coefficients valent \(2-2=0\) aux dates \(-3\) et \(-2\), \(4-2=2\) à la date 0 et \(5-2=3\) à la date 1 ; celui de la date \(-1\) est nul par construction.

(c) Les coefficients antérieurs à la réforme sont nuls : avant la réforme, l'écart entre les groupes était stable, ce qui soutient l'hypothèse de tendances parallèles. Après, ils deviennent positifs et croissants : l'effet de la réforme est de 2 l'année de son entrée en vigueur, puis de 3 l'année suivante. L'étude d'événement montre ainsi la dynamique de l'effet, qu'un estimateur unique des doubles différences résumerait par une moyenne de \(2{,}5\).""",
   'building an event study',
   r"""A reform comes into force at date 0. The mean outcome of the treated group is 10, 11, 12, 15 and 17 at dates \(-3\), \(-2\), \(-1\), 0 and 1; that of the control group, 8, 9, 10, 11 and 12.

(a) Compute the gap between the two groups at each date.

(b) Taking date \(-1\) as the reference, compute the coefficients of the event study, the differences between the gap at each date and that of the reference date.

(c) What do the coefficients before the reform show? And after?""",
   r"""(a) The gaps are 2, 2, 2, 4 and 5.

(b) The reference gap is 2. The coefficients are \(2-2=0\) at dates \(-3\) and \(-2\), \(4-2=2\) at date 0 and \(5-2=3\) at date 1; that of date \(-1\) is zero by construction.

(c) The coefficients before the reform are zero: before the reform, the gap between the groups was stable, which supports the assumption of parallel trends. Afterwards, they become positive and growing: the effect of the reform is 2 in the year it comes into force, then 3 the following year. The event study thus shows the dynamics of the effect, which a single difference-in-differences estimator would sum up by an average of \(2.5\).""", 1)

ex('EA.3.4p3', 'des effets moyens par cohorte',
   r"""Trois groupes sont observés aux dates 1, 2 et 3, sans tendance et avec un résultat nul sans traitement. Le groupe précoce est traité à partir de la date 2, avec un effet de 2 à la date 2 et de 4 à la date 3. Le groupe tardif est traité à partir de la date 3, avec un effet de 2. Le troisième groupe n'est jamais traité.

(a) Calculer les effets moyens par cohorte et par date, en comparant chaque groupe traité au groupe jamais traité.

(b) Agréger ces effets en un effet moyen simple, puis selon la durée d'exposition au traitement.

(c) Pourquoi les estimateurs robustes évitent-ils de comparer le groupe tardif au groupe précoce déjà traité ?""",
   r"""(a) Le groupe jamais traité a un résultat nul à toutes les dates, comme les groupes traités avant leur traitement. Pour le groupe précoce, les effets valent 2 à la date 2 et 4 à la date 3 ; pour le groupe tardif, 2 à la date 3.

(b) L'effet moyen simple des trois effets vaut \((2+4+2)/3\approx 2{,}67\). Selon la durée d'exposition, l'effet vaut \((2+2)/2=2\) l'année de l'entrée dans le traitement, et 4 un an après, observé seulement pour le groupe précoce : l'effet croît avec la durée d'exposition.

(c) Entre les dates 2 et 3, le groupe précoce progresse de 2 parce que son effet grandit, et non parce qu'il suit une tendance. Si l'on s'en sert comme contrôle pour le groupe tardif, qui progresse de 2, on obtient \(2-2=0\) au lieu de 2 : la croissance de l'effet du groupe précoce est retranchée à tort. Le modèle à double effet fixe mélange ce type de comparaison avec les autres, avec des poids qui peuvent même être négatifs. Les estimateurs robustes, comme celui de Callaway et Sant'Anna, ne comparent chaque cohorte qu'à des unités pas encore ou jamais traitées.""",
   'average effects by cohort',
   r"""Three groups are observed at dates 1, 2 and 3, with no trend and a zero outcome without treatment. The early group is treated from date 2, with an effect of 2 at date 2 and 4 at date 3. The late group is treated from date 3, with an effect of 2. The third group is never treated.

(a) Compute the average effects by cohort and date, comparing each treated group with the never-treated group.

(b) Aggregate these effects into a simple average effect, then according to the length of exposure to the treatment.

(c) Why do robust estimators avoid comparing the late group with the early group, already treated?""",
   r"""(a) The never-treated group has a zero outcome at all dates, like the treated groups before their treatment. For the early group, the effects are 2 at date 2 and 4 at date 3; for the late group, 2 at date 3.

(b) The simple average of the three effects is \((2+4+2)/3\approx 2.67\). According to the length of exposure, the effect is \((2+2)/2=2\) in the year of entry into treatment, and 4 one year later, observed only for the early group: the effect grows with the length of exposure.

(c) Between dates 2 and 3, the early group rises by 2 because its effect grows, not because it follows a trend. If it is used as a control for the late group, which rises by 2, this gives \(2-2=0\) instead of 2: the growth of the early group's effect is wrongly subtracted. The two-way fixed effects model mixes this type of comparison with the others, with weights that can even be negative. Robust estimators, such as that of Callaway and Sant'Anna, only compare each cohort with units not yet or never treated.""", 3)

# ---------------------------------------------------------------------------------------------- 4.1 (variables instrumentales)
ex('EA.4.1p1', 'une loterie comme instrument',
   r"""(a) Pour chacune des situations suivantes, dire quelle source d'endogénéité menace la régression de \(Y\) sur \(X\) : le salaire régressé sur le nombre d'heures de formation, les plus motivés se formant davantage ; la consommation régressée sur le revenu déclaré, mesuré avec erreur ; la quantité vendue régressée sur le prix, l'offre et la demande se déterminant ensemble.

(b) Une loterie désigne une partie des jeunes d'une génération pour un service militaire. Parmi les désignés, 35 % ont servi, contre 19 % parmi les autres. Le revenu annuel moyen vaut 15 400 dollars chez les désignés et 15 900 chez les autres. Calculer l'estimateur de Wald de l'effet du service sur le revenu.

(c) Discuter les deux conditions que doit remplir la loterie pour être un instrument valable.""",
   r"""(a) Pour la formation, c'est une variable omise, la motivation, qui influence à la fois les heures de formation et le salaire. Pour la consommation, c'est une erreur de mesure sur le régresseur, qui biaise la pente vers 0. Pour la quantité et le prix, c'est la simultanéité : le prix dépend des chocs de demande qui affectent aussi la quantité.

(b) L'estimateur de Wald divise l'effet de l'instrument sur le revenu par son effet sur le service :
\[\dfrac{15~400-15~900}{0{,}35-0{,}19}=\dfrac{-500}{0{,}16}=-3~125\]
Le service militaire réduirait le revenu annuel d'environ 3 100 dollars pour ceux qu'il concerne.

(c) La première condition est la pertinence : la loterie doit modifier la probabilité de servir, ce qui est le cas, avec un écart de 16 points. La seconde est l'exogénéité : tirée au hasard, la loterie n'est liée à aucune caractéristique des jeunes, et elle ne doit agir sur le revenu qu'à travers le service. Cette restriction d'exclusion ne se teste pas ; elle serait violée si, par exemple, les désignés avaient prolongé leurs études pour échapper au service.""",
   'a lottery as an instrument',
   r"""(a) For each of the following situations, say which source of endogeneity threatens the regression of \(Y\) on \(X\): the wage regressed on the number of training hours, the most motivated training more; consumption regressed on declared income, measured with error; the quantity sold regressed on the price, supply and demand being determined together.

(b) A lottery designates part of the young people of a cohort for military service. Among those designated, 35 % served, against 19 % among the others. The average annual income is 15,400 dollars among those designated and 15,900 among the others. Compute the Wald estimator of the effect of service on income.

(c) Discuss the two conditions the lottery must meet to be a valid instrument.""",
   r"""(a) For training, it is an omitted variable, motivation, which influences both training hours and the wage. For consumption, it is a measurement error on the regressor, which biases the slope towards 0. For quantity and price, it is simultaneity: the price depends on demand shocks that also affect the quantity.

(b) The Wald estimator divides the effect of the instrument on income by its effect on service:
\[\dfrac{15~400-15~900}{0.35-0.19}=\dfrac{-500}{0.16}=-3~125\]
Military service would reduce annual income by about 3,100 dollars for those it concerns.

(c) The first condition is relevance: the lottery must change the probability of serving, which is the case, with a gap of 16 points. The second is exogeneity: drawn at random, the lottery is unrelated to any characteristic of the young people, and it must only act on income through service. This exclusion restriction cannot be tested; it would be violated if, for instance, those designated had extended their studies to escape service.""", 2)

ex('EA.4.1p2', 'les deux étapes des doubles moindres carrés',
   r"""On estime l'effet d'une variable endogène \(X\) sur \(Y\) avec deux instruments \(Z_1\) et \(Z_2\), sur \(n=200\) observations.

(a) La première étape donne \(\widehat{X}=2+0{,}5Z_1+0{,}3Z_2\), avec une statistique de Fisher de nullité jointe des deux coefficients égale à 25. Les instruments sont-ils faibles ?

(b) La seconde étape régresse \(Y\) sur \(\widehat{X}\) et donne une pente de \(1{,}8\). Pourquoi ne faut-il pas utiliser les erreurs-types affichées par cette seconde régression ?

(c) Pour tester la validité des instruments, on régresse les résidus des doubles moindres carrés sur \(Z_1\) et \(Z_2\) : le \(R^2\) vaut \(0{,}01\). Calculer la statistique de Sargan \(nR^2\) et conclure, sachant que le quantile d'ordre 95 % d'une loi \(\chi^2(1)\) vaut \(3{,}84\). Que ce test ne peut-il pas établir ?""",
   r"""(a) La règle usuelle juge les instruments faibles lorsque la statistique de Fisher de la première étape est inférieure à 10. Avec 25, les instruments sont suffisamment liés à \(X\) : le biais des doubles moindres carrés vers les moindres carrés ordinaires reste limité, et l'inférence usuelle est fiable.

(b) La seconde régression calcule ses résidus avec \(\widehat{X}\), et non avec \(X\) : la variance des perturbations est mal estimée, et les erreurs-types affichées sont fausses. Les logiciels de doubles moindres carrés calculent les résidus avec la variable \(X\) observée et les coefficients estimés, ce qui donne les bonnes erreurs-types. On n'effectue donc jamais les deux étapes à la main pour l'inférence.

(c) La statistique vaut \(200\times 0{,}01=2\), à comparer à une loi \(\chi^2\) dont le nombre de degrés de liberté est le nombre d'instruments moins le nombre de variables endogènes, soit 1. Comme \(2<3{,}84\), on ne rejette pas la validité des restrictions de suridentification. Le test vérifie seulement que les deux instruments donnent des estimations compatibles : si les deux étaient invalides de la même façon, il ne le détecterait pas. Il ne prouve donc pas l'exogénéité des instruments, qui repose d'abord sur un argument économique.""",
   'the two stages of two-stage least squares',
   r"""The effect of an endogenous variable \(X\) on \(Y\) is estimated with two instruments \(Z_1\) and \(Z_2\), on \(n=200\) observations.

(a) The first stage gives \(\widehat{X}=2+0.5Z_1+0.3Z_2\), with a Fisher statistic for the joint nullity of the two coefficients equal to 25. Are the instruments weak?

(b) The second stage regresses \(Y\) on \(\widehat{X}\) and gives a slope of \(1.8\). Why should the standard errors displayed by this second regression not be used?

(c) To test the validity of the instruments, the two-stage least squares residuals are regressed on \(Z_1\) and \(Z_2\): the \(R^2\) is \(0.01\). Compute the Sargan statistic \(nR^2\) and conclude, given that the quantile of order 95 % of a \(\chi^2(1)\) distribution is \(3.84\). What can this test not establish?""",
   r"""(a) The usual rule deems the instruments weak when the Fisher statistic of the first stage is below 10. With 25, the instruments are sufficiently related to \(X\): the bias of two-stage least squares towards ordinary least squares remains limited, and the usual inference is reliable.

(b) The second regression computes its residuals with \(\widehat{X}\), not with \(X\): the variance of the disturbances is poorly estimated, and the displayed standard errors are wrong. Two-stage least squares software computes the residuals with the observed variable \(X\) and the estimated coefficients, which gives the right standard errors. The two stages are therefore never carried out by hand for inference.

(c) The statistic is \(200\times 0.01=2\), to be compared with a \(\chi^2\) distribution whose number of degrees of freedom is the number of instruments minus the number of endogenous variables, that is 1. Since \(2<3.84\), the validity of the overidentifying restrictions is not rejected. The test only checks that the two instruments give compatible estimates: if both were invalid in the same way, it would not detect it. It therefore does not prove the exogeneity of the instruments, which rests first on an economic argument.""", 2)

ex('EA.4.1p3', 'effet local, effet naïf et proportion de dociles',
   r"""Un dispositif d'accompagnement est proposé par tirage au sort. Parmi les personnes tirées au sort, 80 % y entrent ; parmi les autres, 30 % y entrent par une autre voie. Le revenu moyen vaut 110 chez les tirés au sort et 100 chez les autres. Par ailleurs, le revenu moyen des personnes entrées dans le dispositif vaut 115, et celui des autres 98.

(a) Sous l'hypothèse de monotonie, calculer les proportions de dociles, de toujours-preneurs et de jamais-preneurs.

(b) Calculer l'effet local moyen du traitement. Le comparer à la différence naïve entre entrés et non-entrés.

(c) Quelle population l'effet local concerne-t-il ? Pourquoi peut-il différer de l'effet moyen dans toute la population ?""",
   r"""(a) Les toujours-preneurs entrent dans le dispositif quel que soit le tirage : ce sont les 30 % qui entrent sans être tirés au sort. Les jamais-preneurs n'entrent jamais : ce sont les 20 % de tirés au sort qui n'entrent pas. Les dociles, qui entrent si et seulement s'ils sont tirés au sort, représentent le reste : \(80-30=50\) %.

(b) L'effet local divise l'effet du tirage sur le revenu par son effet sur l'entrée :
\[\dfrac{110-100}{0{,}8-0{,}3}=\dfrac{10}{0{,}5}=20\]
La différence naïve vaut \(115-98=17\). Elle compare des personnes qui ont choisi d'entrer ou non, et mélange l'effet du dispositif et les différences entre ces groupes ; l'effet local, fondé sur le seul tirage, en est protégé.

(c) L'effet local est l'effet moyen du dispositif sur les dociles, la moitié de la population dont le comportement dépend du tirage. Les toujours-preneurs, qui entreraient de toute façon, et les jamais-preneurs, qui refuseraient toujours, peuvent avoir des effets différents : les premiers sont peut-être ceux qui en tirent le plus de bénéfice. L'effet local répond donc à une question précise, celle de l'effet d'une extension de l'offre aux personnes qui y réagissent, et non à celle de l'effet moyen dans la population.""",
   'local effect, naive effect and share of compliers',
   r"""A support scheme is offered by lottery. Among the people drawn, 80 % enter it; among the others, 30 % enter by another route. The average income is 110 among those drawn and 100 among the others. In addition, the average income of the people who entered the scheme is 115, and that of the others 98.

(a) Under the monotonicity assumption, compute the shares of compliers, always-takers and never-takers.

(b) Compute the local average treatment effect. Compare it with the naive difference between those who entered and those who did not.

(c) Which population does the local effect concern? Why can it differ from the average effect in the whole population?""",
   r"""(a) Always-takers enter the scheme whatever the draw: they are the 30 % who enter without being drawn. Never-takers never enter: they are the 20 % of those drawn who do not enter. Compliers, who enter if and only if they are drawn, make up the rest: \(80-30=50\) %.

(b) The local effect divides the effect of the draw on income by its effect on entry:
\[\dfrac{110-100}{0.8-0.3}=\dfrac{10}{0.5}=20\]
The naive difference is \(115-98=17\). It compares people who chose to enter or not, and mixes the effect of the scheme with the differences between these groups; the local effect, based on the draw alone, is protected from this.

(c) The local effect is the average effect of the scheme on compliers, the half of the population whose behaviour depends on the draw. Always-takers, who would enter anyway, and never-takers, who would always refuse, can have different effects: the former may be those who benefit most from it. The local effect therefore answers a precise question, that of the effect of extending the offer to the people who respond to it, and not that of the average effect in the population.""", 2)

# ---------------------------------------------------------------------------------------------- 4.2 (régression sur discontinuité)
ex('EA.4.2p1', 'une discontinuité nette et ses menaces',
   r"""Une bourse est attribuée automatiquement aux étudiants dont la note au baccalauréat atteint 14. Juste au-dessous de ce seuil, 30 % des étudiants obtiennent leur licence en trois ans ; juste au-dessus, 42 %.

(a) S'agit-il d'une discontinuité nette ou floue ? Estimer l'effet de la bourse.

(b) Pour quels étudiants cet effet est-il identifié ? Peut-on l'étendre aux étudiants qui ont 11 ou 18 ?

(c) On compte 340 étudiants dont la note est comprise entre 13,5 et 14, et 520 entre 14 et 14,5. Qu'est-ce que cela peut signaler, et pourquoi est-ce grave ?""",
   r"""(a) La bourse est attribuée à tous les étudiants au-dessus du seuil et à aucun au-dessous : la probabilité de traitement passe de 0 à 1, la discontinuité est nette. L'effet estimé est le saut du taux de réussite au seuil : \(42-30=12\) points.

(b) L'effet est identifié pour les étudiants situés au voisinage du seuil, qui ne diffèrent, en moyenne, que par l'obtention de la bourse. Rien ne garantit qu'il soit le même pour des étudiants qui ont 11 ou 18, dont le niveau et les besoins sont différents : la méthode a une forte validité interne, mais une validité externe limitée.

(c) Si la note était sans manipulation, les effectifs juste au-dessous et juste au-dessus du seuil seraient proches. Un excès d'étudiants juste au-dessus peut signaler une manipulation : des notes remontées au-dessus de 14 par des correcteurs bienveillants ou par des recours. Les étudiants de part et d'autre du seuil ne seraient alors plus comparables, ceux qui ont obtenu le relèvement étant peut-être plus combatifs, et le saut mélangerait l'effet de la bourse et cette sélection. On teste la continuité de la densité de la note au seuil.""",
   'a sharp discontinuity and its threats',
   r"""A scholarship is automatically granted to students whose baccalaureate grade reaches 14. Just below this threshold, 30 % of students obtain their degree in three years; just above, 42 %.

(a) Is it a sharp or a fuzzy discontinuity? Estimate the effect of the scholarship.

(b) For which students is this effect identified? Can it be extended to students with 11 or 18?

(c) There are 340 students whose grade is between 13.5 and 14, and 520 between 14 and 14.5. What can this signal, and why is it serious?""",
   r"""(a) The scholarship is granted to all students above the threshold and to none below: the probability of treatment jumps from 0 to 1, the discontinuity is sharp. The estimated effect is the jump in the success rate at the threshold: \(42-30=12\) points.

(b) The effect is identified for students in the neighbourhood of the threshold, who differ, on average, only by obtaining the scholarship. Nothing guarantees that it is the same for students with 11 or 18, whose level and needs are different: the method has strong internal validity, but limited external validity.

(c) If the grade were not manipulated, the counts just below and just above the threshold would be close. An excess of students just above can signal manipulation: grades raised above 14 by lenient markers or by appeals. Students on either side of the threshold would then no longer be comparable, those who obtained the increase being perhaps more determined, and the jump would mix the effect of the scholarship with this selection. The continuity of the density of the grade at the threshold is tested.""", 1)

ex('EA.4.2p2', 'des droites locales de part et d’autre du seuil',
   r"""Dans une régression sur discontinuité de seuil 0, les régressions linéaires locales donnent \(\widehat{Y}=1+0{,}5X\) à gauche du seuil et \(\widehat{Y}=1{,}8+0{,}3X\) à droite, sur une fenêtre \([-h,h]\).

(a) Estimer l'effet du traitement au seuil.

(b) On élargit la fenêtre. Qu'y gagne-t-on, et qu'y perd-on ?

(c) Sur les mêmes données, on estime un « effet » au seuil fictif \(X=-1\), où rien ne se passe, et l'on trouve un saut de \(0{,}05\), non significatif. À quoi sert ce calcul ?""",
   r"""(a) L'effet est l'écart entre les deux droites au seuil, c'est-à-dire entre leurs constantes : \(1{,}8-1=0{,}8\). Les pentes différentes de part et d'autre n'interviennent pas au seuil, mais elles montrent que la relation entre \(X\) et \(Y\) change aussi.

(b) Une fenêtre plus large utilise plus d'observations : l'estimation est plus précise. Mais elle s'appuie sur des observations plus éloignées du seuil, pour lesquelles l'approximation linéaire de la relation est moins bonne : le biais augmente. Le choix de la fenêtre arbitre entre biais et variance ; on utilise une fenêtre optimale calculée par les données, et l'on vérifie que l'estimation ne change pas trop avec des fenêtres voisines.

(c) C'est un test placebo : à un seuil où aucun traitement ne change, on ne doit trouver aucun saut. Un saut significatif signalerait que la méthode crée des discontinuités artificielles, par exemple parce que la forme de la relation est mal approchée. Le placebo non significatif conforte la crédibilité de l'estimation au vrai seuil.""",
   'local lines on either side of the threshold',
   r"""In a regression discontinuity with threshold 0, the local linear regressions give \(\widehat{Y}=1+0.5X\) to the left of the threshold and \(\widehat{Y}=1.8+0.3X\) to the right, over a window \([-h,h]\).

(a) Estimate the effect of the treatment at the threshold.

(b) The window is widened. What is gained, and what is lost?

(c) On the same data, an “effect” is estimated at the fictitious threshold \(X=-1\), where nothing happens, and a jump of \(0.05\), not significant, is found. What is this computation for?""",
   r"""(a) The effect is the gap between the two lines at the threshold, that is between their constants: \(1.8-1=0.8\). The different slopes on either side play no role at the threshold, but they show that the relationship between \(X\) and \(Y\) also changes.

(b) A wider window uses more observations: the estimate is more precise. But it relies on observations further from the threshold, for which the linear approximation of the relationship is less good: the bias increases. The choice of window trades off bias and variance; an optimal window computed from the data is used, and one checks that the estimate does not change too much with neighbouring windows.

(c) It is a placebo test: at a threshold where no treatment changes, no jump should be found. A significant jump would signal that the method creates artificial discontinuities, for instance because the shape of the relationship is poorly approximated. The non-significant placebo reinforces the credibility of the estimate at the true threshold.""", 2)

# ---------------------------------------------------------------------------------------------- 4.3 (score de propension)
ex('EA.4.3p1', 'effet moyen et effet sur les traités par pondération',
   r"""Une population compte 50 hommes, dont 40 bénéficient d'un programme, et 50 femmes, dont 10 en bénéficient. Le résultat moyen vaut 20 chez les hommes bénéficiaires et 15 chez les autres hommes, 18 chez les femmes bénéficiaires et 12 chez les autres femmes. On suppose que, à sexe donné, l'accès au programme est indépendant des résultats potentiels.

(a) Calculer la différence naïve entre bénéficiaires et non-bénéficiaires.

(b) Calculer l'effet du programme chez les hommes et chez les femmes, puis l'effet moyen dans la population et l'effet moyen sur les bénéficiaires.

(c) Calculer le score de propension de chaque groupe et les poids \(1/e\) et \(1/(1-e)\) de la pondération inverse. Pourquoi cette pondération corrige-t-elle le biais ?""",
   r"""(a) Le résultat moyen des bénéficiaires vaut \((40\times 20+10\times 18)/50=19{,}6\), celui des non-bénéficiaires \((10\times 15+40\times 12)/50=12{,}6\) : la différence naïve vaut 7.

(b) L'effet vaut \(20-15=5\) chez les hommes et \(18-12=6\) chez les femmes. L'effet moyen dans la population pondère par les effectifs, égaux : \((5+6)/2=5{,}5\). L'effet moyen sur les bénéficiaires pondère par le nombre de bénéficiaires : \((40\times 5+10\times 6)/50=5{,}2\). La différence naïve surestime l'effet, car les bénéficiaires sont surtout des hommes, dont le résultat est plus élevé même sans le programme.

(c) Le score de propension vaut \(40/50=0{,}8\) pour les hommes et \(0{,}2\) pour les femmes. Les bénéficiaires reçoivent les poids \(1/0{,}8=1{,}25\) pour les hommes et \(1/0{,}2=5\) pour les femmes ; les non-bénéficiaires, \(1/0{,}2=5\) pour les hommes et \(1/0{,}8=1{,}25\) pour les femmes. Chaque groupe pondéré, \(40\times 1{,}25+10\times 5=100\) bénéficiaires comme \(10\times 5+40\times 1{,}25=100\) non-bénéficiaires, reproduit la composition de la population : la comparaison des moyennes pondérées, \((50\times 20+50\times 18)/100-(50\times 15+50\times 12)/100=19-13{,}5=5{,}5\), retrouve l'effet moyen.""",
   'average effect and effect on the treated by weighting',
   r"""A population has 50 men, 40 of whom benefit from a programme, and 50 women, 10 of whom benefit from it. The mean outcome is 20 among male beneficiaries and 15 among the other men, 18 among female beneficiaries and 12 among the other women. Assume that, for a given sex, access to the programme is independent of the potential outcomes.

(a) Compute the naive difference between beneficiaries and non-beneficiaries.

(b) Compute the effect of the programme among men and among women, then the average effect in the population and the average effect on the beneficiaries.

(c) Compute the propensity score of each group and the weights \(1/e\) and \(1/(1-e)\) of inverse weighting. Why does this weighting correct the bias?""",
   r"""(a) The mean outcome of beneficiaries is \((40\times 20+10\times 18)/50=19.6\), that of non-beneficiaries \((10\times 15+40\times 12)/50=12.6\): the naive difference is 7.

(b) The effect is \(20-15=5\) among men and \(18-12=6\) among women. The average effect in the population weights by the counts, which are equal: \((5+6)/2=5.5\). The average effect on the beneficiaries weights by the number of beneficiaries: \((40\times 5+10\times 6)/50=5.2\). The naive difference overestimates the effect, because the beneficiaries are mostly men, whose outcome is higher even without the programme.

(c) The propensity score is \(40/50=0.8\) for men and \(0.2\) for women. Beneficiaries receive the weights \(1/0.8=1.25\) for men and \(1/0.2=5\) for women; non-beneficiaries, \(1/0.2=5\) for men and \(1/0.8=1.25\) for women. Each weighted group, \(40\times 1.25+10\times 5=100\) beneficiaries as well as \(10\times 5+40\times 1.25=100\) non-beneficiaries, reproduces the composition of the population: the comparison of the weighted means, \((50\times 20+50\times 18)/100-(50\times 15+50\times 12)/100=19-13.5=5.5\), recovers the average effect.""", 2)

ex('EA.4.3p2', 'support commun et équilibre après appariement',
   r"""On évalue un programme par appariement sur le score de propension. Les scores des bénéficiaires vont de \(0{,}2\) à \(0{,}9\), ceux des non-bénéficiaires de \(0{,}05\) à \(0{,}6\).

(a) Quel est le support commun ? Que faire des bénéficiaires dont le score dépasse \(0{,}6\), et quelle conséquence cela a-t-il sur l'effet estimé ?

(b) Avant appariement, la différence standardisée de l'âge entre les deux groupes vaut \(0{,}45\) ; après appariement, \(0{,}05\). L'appariement a-t-il réussi à équilibrer l'âge ?

(c) Les bénéficiaires se sont portés volontaires. Pourquoi l'appariement ne garantit-il pas pour autant une estimation sans biais ?""",
   r"""(a) Le support commun est l'intervalle des scores où l'on trouve à la fois des bénéficiaires et des non-bénéficiaires, ici \([0{,}2;\,0{,}6]\). Pour les bénéficiaires de score supérieur à \(0{,}6\), aucun non-bénéficiaire n'est comparable : on les écarte. L'effet estimé ne porte alors que sur les bénéficiaires du support commun, ce qu'il faut préciser, car les bénéficiaires écartés, les plus susceptibles d'entrer dans le programme, peuvent avoir un effet différent.

(b) La différence standardisée divise l'écart des moyennes par un écart-type : on considère en général qu'une valeur inférieure à \(0{,}1\) traduit un bon équilibre. Avant appariement, l'âge était nettement déséquilibré ; après, avec \(0{,}05\), il est équilibré. On vérifie ainsi chaque variable du score : l'équilibre des variables observées est le critère de réussite de l'appariement, plutôt que la qualité de prédiction du score.

(c) L'appariement ne corrige que les différences observées. Les volontaires peuvent différer des autres par des caractéristiques inobservées, comme la motivation, qui influencent aussi le résultat : l'hypothèse d'indépendance conditionnelle est alors violée, et l'appariement laisse un biais de sélection. On discute la plausibilité de l'hypothèse, et l'on évalue la sensibilité des résultats à un facteur inobservé.""",
   'common support and balance after matching',
   r"""A programme is evaluated by matching on the propensity score. The scores of the beneficiaries range from \(0.2\) to \(0.9\), those of non-beneficiaries from \(0.05\) to \(0.6\).

(a) What is the common support? What should be done with the beneficiaries whose score exceeds \(0.6\), and what consequence does this have for the estimated effect?

(b) Before matching, the standardised difference in age between the two groups is \(0.45\); after matching, \(0.05\). Has matching succeeded in balancing age?

(c) The beneficiaries volunteered. Why does matching nevertheless not guarantee an unbiased estimate?""",
   r"""(a) The common support is the interval of scores where both beneficiaries and non-beneficiaries are found, here \([0.2;\,0.6]\). For beneficiaries with a score above \(0.6\), no non-beneficiary is comparable: they are discarded. The estimated effect then only concerns the beneficiaries within the common support, which must be stated, because the discarded beneficiaries, the most likely to enter the programme, can have a different effect.

(b) The standardised difference divides the gap in means by a standard deviation: a value below \(0.1\) is generally considered to reflect good balance. Before matching, age was clearly unbalanced; afterwards, with \(0.05\), it is balanced. Each variable of the score is checked in this way: the balance of the observed variables is the criterion of success of matching, rather than the predictive quality of the score.

(c) Matching only corrects observed differences. Volunteers can differ from the others by unobserved characteristics, such as motivation, which also influence the outcome: the conditional independence assumption is then violated, and matching leaves a selection bias. The plausibility of the assumption is discussed, and the sensitivity of the results to an unobserved factor is assessed.""", 2)

# ---------------------------------------------------------------------------------------------- 4.4 (contrôle synthétique)
ex('EA.4.4p1', 'choisir les poids d’un contrôle synthétique',
   r"""Une région adopte une politique en 2020. Son taux d'emploi a valu 50, 52 et 54 % en 2017, 2018 et 2019. Trois régions témoins ont eu 40, 41 et 42 % pour A ; 60, 63 et 66 % pour B ; 55, 55 et 55 % pour C. En 2021, le taux vaut 53 % dans la région traitée, 43 % dans A, 69 % dans B et 55 % dans C.

(a) Trouver des poids positifs \(w_A\) et \(w_B\), de somme 1, qui reproduisent exactement la région traitée de 2017 à 2019, la région C recevant un poids nul.

(b) Estimer l'effet de la politique en 2021.

(c) Pourquoi la région C ne reçoit-elle aucun poids, alors que son niveau est proche ? Pourquoi impose-t-on des poids positifs de somme 1 ?""",
   r"""(a) En 2017, il faut \(40w_A+60w_B=50\) avec \(w_A+w_B=1\), d'où \(w_B=0{,}5\) et \(w_A=0{,}5\). On vérifie 2018, \(0{,}5\times 41+0{,}5\times 63=52\), et 2019, \(0{,}5\times 42+0{,}5\times 66=54\) : le contrôle synthétique reproduit exactement la trajectoire de la région traitée.

(b) En 2021, la région synthétique vaut \(0{,}5\times 43+0{,}5\times 69=56\) %, contre 53 % observés : l'effet estimé de la politique est de \(-3\) points.

(c) La région C a un taux constant, alors que la région traitée progresse de 2 points par an : lui donner du poids dégraderait la reproduction de la tendance. Le contrôle synthétique cherche à reproduire toute la trajectoire avant la politique, pas seulement son niveau. Les poids positifs de somme 1 font du contrôle une moyenne des régions témoins : il reste à l'intérieur de leur nuage, sans extrapolation, et les poids s'interprètent comme la contribution de chaque région.""",
   'choosing the weights of a synthetic control',
   r"""A region adopts a policy in 2020. Its employment rate was 50, 52 and 54 % in 2017, 2018 and 2019. Three control regions had 40, 41 and 42 % for A; 60, 63 and 66 % for B; 55, 55 and 55 % for C. In 2021, the rate is 53 % in the treated region, 43 % in A, 69 % in B and 55 % in C.

(a) Find positive weights \(w_A\) and \(w_B\), summing to 1, that exactly reproduce the treated region from 2017 to 2019, region C receiving a zero weight.

(b) Estimate the effect of the policy in 2021.

(c) Why does region C receive no weight, although its level is close? Why are positive weights summing to 1 imposed?""",
   r"""(a) In 2017, \(40w_A+60w_B=50\) is needed with \(w_A+w_B=1\), hence \(w_B=0.5\) and \(w_A=0.5\). Checking 2018, \(0.5\times 41+0.5\times 63=52\), and 2019, \(0.5\times 42+0.5\times 66=54\): the synthetic control exactly reproduces the trajectory of the treated region.

(b) In 2021, the synthetic region is at \(0.5\times 43+0.5\times 69=56\) %, against 53 % observed: the estimated effect of the policy is \(-3\) points.

(c) Region C has a constant rate, whereas the treated region rises by 2 points a year: giving it weight would worsen the reproduction of the trend. The synthetic control seeks to reproduce the whole trajectory before the policy, not only its level. Positive weights summing to 1 make the control an average of the control regions: it stays inside their cloud, with no extrapolation, and the weights can be interpreted as the contribution of each region.""", 2)

ex('EA.4.4p2', 'placebos dans le temps et dans l’espace',
   r"""Une politique adoptée en 2020 dans une région est évaluée par contrôle synthétique, avec 19 régions témoins.

(a) On applique la méthode à chaque région témoin comme si elle avait été traitée, et l'on calcule pour chacune le rapport de l'écart quadratique moyen après 2020 à l'écart quadratique moyen avant. La région traitée a le plus grand rapport des 20. Calculer la probabilité critique du test par permutation et conclure au niveau de 5 %.

(b) On refait l'estimation en faisant comme si la politique avait été adoptée en 2017, avec les seules données antérieures à 2020. On trouve un « effet » important dès 2017. Que faut-il en conclure ?

(c) Pourquoi refaire l'estimation en retirant à tour de rôle chaque région de poids positif ?""",
   r"""(a) Sous l'hypothèse d'absence d'effet, la région traitée n'a aucune raison d'occuper un rang particulier parmi les 20 régions. La probabilité qu'elle ait par hasard le plus grand rapport vaut \(1/20=0{,}05\) : c'est la probabilité critique. Au niveau de 5 %, on rejette, de justesse, l'hypothèse d'absence d'effet. Avec moins de 19 régions témoins, aucun résultat ne pourrait être significatif à ce niveau.

(b) Aucune politique n'a été mise en place en 2017 : un écart important à cette date montre que le contrôle synthétique ne reproduit pas bien la région traitée en dehors de la période d'ajustement, ou qu'un autre choc l'a touchée. L'effet estimé en 2020 devient alors suspect, car il pourrait refléter la même défaillance plutôt que la politique.

(c) Si l'estimation repose sur une seule région témoin qui a connu un choc propre après 2020, l'effet estimé reflète ce choc. Retirer chaque région à tour de rôle montre si la conclusion dépend d'une région particulière : un effet robuste ne doit pas disparaître lorsqu'on retire l'une d'elles.""",
   'placebos in time and in space',
   r"""A policy adopted in 2020 in a region is evaluated by synthetic control, with 19 control regions.

(a) The method is applied to each control region as if it had been treated, and for each one the ratio of the root mean squared gap after 2020 to that before is computed. The treated region has the largest ratio of the 20. Compute the critical probability of the permutation test and conclude at the 5 % level.

(b) The estimation is redone as if the policy had been adopted in 2017, with only the data before 2020. A large “effect” is found from 2017. What should be concluded?

(c) Why redo the estimation removing in turn each region with a positive weight?""",
   r"""(a) Under the hypothesis of no effect, the treated region has no reason to occupy a particular rank among the 20 regions. The probability that it has the largest ratio by chance is \(1/20=0.05\): this is the critical probability. At the 5 % level, the hypothesis of no effect is narrowly rejected. With fewer than 19 control regions, no result could be significant at this level.

(b) No policy was put in place in 2017: a large gap at that date shows that the synthetic control does not reproduce the treated region well outside the fitting period, or that another shock hit it. The effect estimated in 2020 then becomes suspect, since it could reflect the same failure rather than the policy.

(c) If the estimate rests on a single control region that experienced its own shock after 2020, the estimated effect reflects this shock. Removing each region in turn shows whether the conclusion depends on a particular region: a robust effect should not disappear when one of them is removed.""", 2)
