"""Second exercice corrigé des pages du chapitre 4 d'économétrie (décembre 2026). Les jeux de données (E) et (N) des
chapitres 2 et 3 y servent de nouveau (voir exos_denses_c2 et exos_denses_c3)."""
from exos_denses import ex
from exos_denses_c2 import E_FR, E_EN
from exos_denses_c3 import N_FR, N_EN, N_RES_FR, N_RES_EN, INV_FR, INV_EN

# ---------------------------------------------------------------------------------------------- 4.1.1
ex('4.1.1', 'intervalle de confiance d’une moyenne et vecteur gaussien',
   r"""(a) Sur un échantillon de 100 salariés, le salaire mensuel moyen vaut 2 000 euros et l'écart-type 400 euros. Construire un intervalle de confiance à 95 % du salaire moyen de la population, à l'aide du théorème central limite.

(b) Combien de salariés faudrait-il interroger pour que la demi-largeur de l'intervalle soit de 20 euros ?

(c) Un vecteur gaussien \((X,Y)\) a pour variances \(\text{\textbf{Var}}(X)=4\) et \(\text{\textbf{Var}}(Y)=9\), et pour covariance \(\text{\textbf{Cov}}(X,Y)=3\). Calculer \(\text{\textbf{Var}}(X+Y)\) et \(\text{\textbf{Var}}(X-Y)\). À quelle condition \(X\) et \(Y\) seraient-elles indépendantes ?""",
   r"""(a) Par le théorème central limite, la moyenne empirique suit approximativement une loi normale d'écart-type \(\sigma/\sqrt{n}\), estimé par \(400/\sqrt{100}=40\). L'intervalle vaut \(2~000\pm 1{,}96\times 40=2~000\pm 78{,}4\), soit \([1~921{,}6;\,2~078{,}4]\) euros. L'approximation est bonne ici, même si les salaires ne sont pas gaussiens, car l'échantillon est assez grand.

(b) La demi-largeur vaut \(1{,}96\times 400/\sqrt{n}\). Elle est égale à 20 lorsque \(\sqrt{n}=1{,}96\times 400/20=39{,}2\), soit \(n=1~536{,}6\) : il faut 1 537 salariés. Diviser la demi-largeur par 4 demande d'interroger 16 fois plus de personnes, car la précision croît comme \(\sqrt{n}\).

(c) Par bilinéarité de la covariance, on obtient :
\[\text{\textbf{Var}}(X+Y)=4+9+2\times 3=19\qquad\text{\textbf{Var}}(X-Y)=4+9-2\times 3=7\]
Pour un vecteur gaussien, et pour lui seulement, l'absence de corrélation équivaut à l'indépendance : \(X\) et \(Y\) seraient indépendantes si et seulement si leur covariance était nulle, ce qui n'est pas le cas ici.""",
   'confidence interval of a mean and Gaussian vector',
   r"""(a) On a sample of 100 employees, the average monthly wage is 2,000 euros and the standard deviation 400 euros. Build a 95 % confidence interval for the average wage of the population, using the central limit theorem.

(b) How many employees would have to be surveyed for the half-width of the interval to be 20 euros?

(c) A Gaussian vector \((X,Y)\) has variances \(\text{\textbf{Var}}(X)=4\) and \(\text{\textbf{Var}}(Y)=9\), and covariance \(\text{\textbf{Cov}}(X,Y)=3\). Compute \(\text{\textbf{Var}}(X+Y)\) and \(\text{\textbf{Var}}(X-Y)\). Under which condition would \(X\) and \(Y\) be independent?""",
   r"""(a) By the central limit theorem, the sample mean approximately follows a normal distribution with standard deviation \(\sigma/\sqrt{n}\), estimated by \(400/\sqrt{100}=40\). The interval is \(2~000\pm 1.96\times 40=2~000\pm 78.4\), that is \([1~921.6;\,2~078.4]\) euros. The approximation is good here, even if wages are not Gaussian, because the sample is large enough.

(b) The half-width is \(1.96\times 400/\sqrt{n}\). It equals 20 when \(\sqrt{n}=1.96\times 400/20=39.2\), that is \(n=1~536.6\): 1,537 employees are needed. Dividing the half-width by 4 requires surveying 16 times more people, because precision grows like \(\sqrt{n}\).

(c) By bilinearity of the covariance:
\[\text{\textbf{Var}}(X+Y)=4+9+2\times 3=19\qquad\text{\textbf{Var}}(X-Y)=4+9-2\times 3=7\]
For a Gaussian vector, and only for it, the absence of correlation is equivalent to independence: \(X\) and \(Y\) would be independent if and only if their covariance were zero, which is not the case here.""", 1)

# ---------------------------------------------------------------------------------------------- 4.1.2
ex('4.1.2', 'lois des estimateurs sur le jeu de données (E)',
   E_FR + r""" On ajoute l'hypothèse de normalité des perturbations, et l'on suppose \(b=1{,}5\) et \(\sigma^2=10\). On rappelle que \(\sum_i(X_i-\overline{\textbf{X}})^2=40\).

(a) Quelle est la loi de \(\widehat{b}\) ? Calculer la probabilité que \(\widehat{b}\) dépasse \(2{,}5\), sachant que \(\Phi(2)\approx 0{,}977\).

(b) Quelle est la loi de \(\text{SCR}/\sigma^2\) ? Quelle est l'espérance de \(\widehat{\sigma^2}\) ?

(c) En pratique, \(\sigma^2\) est inconnu et remplacé par \(\widehat{\sigma^2}\). Quelle est alors la loi de \((\widehat{b}-b)/\widehat{\sigma}_{\widehat{b}}\), et pourquoi ?""",
   r"""(a) Sous l'hypothèse de normalité, \(\widehat{b}\), combinaison linéaire des \(Y_i\) gaussiens, suit une loi normale d'espérance \(b=1{,}5\) et de variance \(\sigma^2/40=0{,}25\), soit un écart-type de \(0{,}5\). Ainsi :
\[P\left(\widehat{b}>2{,}5\right)=P\left(\dfrac{\widehat{b}-1{,}5}{0{,}5}>2\right)=1-\Phi(2)\approx 0{,}023\]
Une pente estimée supérieure à \(2{,}5\) n'arrive qu'environ 2 fois sur 100.

(b) La somme des carrés des résidus divisée par \(\sigma^2\) suit une loi du \(\chi^2\) à \(n-2=3\) degrés de liberté. Son espérance vaut 3, d'où \(\mathbb{E}[\text{SCR}]=3\sigma^2\) et \(\mathbb{E}[\widehat{\sigma^2}]=\mathbb{E}[\text{SCR}/3]=\sigma^2=10\).

(c) Le rapport suit une loi de Student à 3 degrés de liberté. En effet, il s'écrit comme le quotient d'une variable normale centrée réduite, \((\widehat{b}-b)/\sigma_{\widehat{b}}\), par la racine d'un \(\chi^2(3)\) divisé par 3, \(\sqrt{\widehat{\sigma^2}/\sigma^2}\), et ces deux variables sont indépendantes, car \(\widehat{b}\) dépend de la projection de \(\textbf{u}\) sur le plan des régresseurs, et \(\text{SCR}\) de sa projection sur l'orthogonal. Avec 3 degrés de liberté, cette loi a des queues bien plus épaisses que la loi normale : c'est le prix de l'estimation de \(\sigma^2\) sur cinq observations.""",
   'distributions of the estimators on the data set (E)',
   E_EN + r""" The normality assumption of the disturbances is added, and \(b=1.5\) and \(\sigma^2=10\) are assumed. Recall that \(\sum_i(X_i-\overline{\textbf{X}})^2=40\).

(a) What is the distribution of \(\widehat{b}\)? Compute the probability that \(\widehat{b}\) exceeds \(2.5\), given that \(\Phi(2)\approx 0.977\).

(b) What is the distribution of \(\text{SCR}/\sigma^2\)? What is the expectation of \(\widehat{\sigma^2}\)?

(c) In practice, \(\sigma^2\) is unknown and replaced by \(\widehat{\sigma^2}\). What is then the distribution of \((\widehat{b}-b)/\widehat{\sigma}_{\widehat{b}}\), and why?""",
   r"""(a) Under the normality assumption, \(\widehat{b}\), a linear combination of the Gaussian \(Y_i\), follows a normal distribution with expectation \(b=1.5\) and variance \(\sigma^2/40=0.25\), that is a standard deviation of \(0.5\). Thus:
\[P\left(\widehat{b}>2.5\right)=P\left(\dfrac{\widehat{b}-1.5}{0.5}>2\right)=1-\Phi(2)\approx 0.023\]
An estimated slope above \(2.5\) only occurs about 2 times in 100.

(b) The residual sum of squares divided by \(\sigma^2\) follows a \(\chi^2\) distribution with \(n-2=3\) degrees of freedom. Its expectation is 3, hence \(\mathbb{E}[\text{SCR}]=3\sigma^2\) and \(\mathbb{E}[\widehat{\sigma^2}]=\mathbb{E}[\text{SCR}/3]=\sigma^2=10\).

(c) The ratio follows a Student distribution with 3 degrees of freedom. Indeed, it can be written as the quotient of a standard normal variable, \((\widehat{b}-b)/\sigma_{\widehat{b}}\), by the square root of a \(\chi^2(3)\) divided by 3, \(\sqrt{\widehat{\sigma^2}/\sigma^2}\), and these two variables are independent, because \(\widehat{b}\) depends on the projection of \(\textbf{u}\) onto the plane of the regressors, and \(\text{SCR}\) on its projection onto the orthogonal complement. With 3 degrees of freedom, this distribution has much thicker tails than the normal distribution: this is the price of estimating \(\sigma^2\) on five observations.""", 2)

# ---------------------------------------------------------------------------------------------- 4.1.3
ex('4.1.3', 'région de rejet, risque de deuxième espèce et puissance',
   r"""Le temps moyen de traitement d'un dossier était de 50 minutes. Après une réorganisation, on veut tester \((H_0):\mu=50\) contre \((H_1):\mu>50\) au niveau de 5 %, sur 25 dossiers dont le temps a un écart-type connu de 10 minutes. Le quantile d'ordre 95 % de la loi normale centrée réduite vaut \(1{,}645\).

(a) Déterminer la région de rejet, en fonction de la moyenne empirique \(\overline{\textbf{X}}\).

(b) On observe \(\overline{\textbf{X}}=53\). Conclure.

(c) On suppose qu'en réalité \(\mu=55\). Calculer le risque de deuxième espèce et la puissance du test, sachant que \(\Phi(-0{,}855)\approx 0{,}196\).""",
   r"""(a) Sous \((H_0)\), la moyenne empirique suit une loi normale d'espérance 50 et d'écart-type \(10/\sqrt{25}=2\). On rejette \((H_0)\) lorsque \(\overline{\textbf{X}}\) est trop grande, c'est-à-dire lorsque \((\overline{\textbf{X}}-50)/2>1{,}645\), soit \(\overline{\textbf{X}}>50+1{,}645\times 2=53{,}29\). Le risque de première espèce, rejeter \((H_0)\) à tort, vaut alors 5 %.

(b) Comme \(53<53{,}29\), on ne rejette pas \((H_0)\) : la hausse observée de 3 minutes peut s'expliquer par le hasard de l'échantillon. La \(p\)-value vaut \(1-\Phi(1{,}5)\approx 0{,}067\), un peu plus que 5 %.

(c) Le risque de deuxième espèce est la probabilité de ne pas rejeter \((H_0)\) alors qu'elle est fausse. Si \(\mu=55\), la moyenne empirique suit une loi normale d'espérance 55 et d'écart-type 2, d'où :
\[\beta=P\left(\overline{\textbf{X}}\leq 53{,}29\right)=\Phi\left(\dfrac{53{,}29-55}{2}\right)=\Phi(-0{,}855)\approx 0{,}196\]
La puissance vaut \(1-\beta\approx 0{,}80\) : une hausse réelle de 5 minutes serait détectée 4 fois sur 5. Elle serait plus faible pour une hausse plus petite, et plus forte avec davantage de dossiers.""",
   'rejection region, type II risk and power',
   r"""The average processing time of a file was 50 minutes. After a reorganisation, \((H_0):\mu=50\) is to be tested against \((H_1):\mu>50\) at the 5 % level, on 25 files whose time has a known standard deviation of 10 minutes. The quantile of order 95 % of the standard normal distribution is \(1.645\).

(a) Determine the rejection region, as a function of the sample mean \(\overline{\textbf{X}}\).

(b) The observed value is \(\overline{\textbf{X}}=53\). Conclude.

(c) Assume that in reality \(\mu=55\). Compute the type II risk and the power of the test, given that \(\Phi(-0.855)\approx 0.196\).""",
   r"""(a) Under \((H_0)\), the sample mean follows a normal distribution with expectation 50 and standard deviation \(10/\sqrt{25}=2\). The hypothesis \((H_0)\) is rejected when \(\overline{\textbf{X}}\) is too large, that is when \((\overline{\textbf{X}}-50)/2>1.645\), or \(\overline{\textbf{X}}>50+1.645\times 2=53.29\). The type I risk, wrongly rejecting \((H_0)\), is then 5 %.

(b) Since \(53<53.29\), \((H_0)\) is not rejected: the observed rise of 3 minutes can be explained by the chance of the sample. The \(p\)-value is \(1-\Phi(1.5)\approx 0.067\), slightly more than 5 %.

(c) The type II risk is the probability of not rejecting \((H_0)\) when it is false. If \(\mu=55\), the sample mean follows a normal distribution with expectation 55 and standard deviation 2, hence:
\[\beta=P\left(\overline{\textbf{X}}\leq 53.29\right)=\Phi\left(\dfrac{53.29-55}{2}\right)=\Phi(-0.855)\approx 0.196\]
The power is \(1-\beta\approx 0.80\): a real rise of 5 minutes would be detected 4 times out of 5. It would be lower for a smaller rise, and higher with more files.""", 2)

# ---------------------------------------------------------------------------------------------- 4.1.3b
ex('4.1.3b', 'la même asymétrie sur trois tailles d’échantillon',
   r"""Les résidus de trois régressions ont le même coefficient d'asymétrie \(S=0{,}3\) et le même coefficient d'aplatissement \(K=3{,}6\), mais elles portent sur \(n=50\), \(n=500\) et \(n=5~000\) observations. Le quantile d'ordre 95 % d'une loi du \(\chi^2\) à 2 degrés de liberté vaut \(5{,}99\).

(a) Calculer la statistique de Jarque-Bera \(\frac{n}{6}\left(S^2+\frac{(K-3)^2}{4}\right)\) dans les trois cas et conclure.

(b) L'écart à la normalité est-il plus grave dans le troisième cas que dans le premier ?

(c) Dans quel cas la non-normalité des perturbations pose-t-elle réellement problème pour l'inférence ?""",
   r"""(a) On a \(S^2=0{,}09\) et \((K-3)^2/4=0{,}36/4=0{,}09\), d'où \(\text{JB}=\frac{n}{6}\times 0{,}18=0{,}03n\). On trouve \(1{,}5\) pour \(n=50\), 15 pour \(n=500\) et 150 pour \(n=5~000\). On ne rejette pas la normalité dans le premier cas ; on la rejette nettement dans les deux autres.

(b) Non : l'asymétrie et l'aplatissement sont les mêmes, et la distribution des résidus a la même forme dans les trois cas. Seule la taille de l'échantillon change. Avec beaucoup d'observations, le test détecte des écarts minimes à la normalité, qui n'ont souvent aucune importance pratique. Un test mesure si un écart est décelable, pas s'il est important.

(c) La normalité sert à établir les lois exactes des statistiques de test en petit échantillon. Sur un grand échantillon, le théorème central limite assure que les estimateurs sont approximativement gaussiens, même si les perturbations ne le sont pas : les tests de Student et de Fisher restent approximativement valables. C'est donc avec 50 observations que la non-normalité poserait problème, précisément là où le test a le moins de puissance pour la détecter. On complète alors le test par un examen graphique, histogramme et diagramme quantile-quantile des résidus.""",
   'the same skewness on three sample sizes',
   r"""The residuals of three regressions have the same skewness coefficient \(S=0.3\) and the same kurtosis coefficient \(K=3.6\), but they deal with \(n=50\), \(n=500\) and \(n=5~000\) observations. The quantile of order 95 % of a \(\chi^2\) distribution with 2 degrees of freedom is \(5.99\).

(a) Compute the Jarque-Bera statistic \(\frac{n}{6}\left(S^2+\frac{(K-3)^2}{4}\right)\) in the three cases and conclude.

(b) Is the departure from normality more serious in the third case than in the first?

(c) In which case does the non-normality of the disturbances really raise a problem for inference?""",
   r"""(a) We have \(S^2=0.09\) and \((K-3)^2/4=0.36/4=0.09\), hence \(\text{JB}=\frac{n}{6}\times 0.18=0.03n\). This gives \(1.5\) for \(n=50\), 15 for \(n=500\) and 150 for \(n=5~000\). Normality is not rejected in the first case; it is clearly rejected in the other two.

(b) No: the skewness and kurtosis are the same, and the distribution of the residuals has the same shape in the three cases. Only the sample size changes. With many observations, the test detects tiny departures from normality, which often have no practical importance. A test measures whether a departure is detectable, not whether it is important.

(c) Normality is used to establish the exact distributions of the test statistics in small samples. In a large sample, the central limit theorem ensures that the estimators are approximately Gaussian, even if the disturbances are not: the Student and Fisher tests remain approximately valid. It is therefore with 50 observations that non-normality would raise a problem, precisely where the test has the least power to detect it. The test is then complemented by a graphical check, histogram and quantile-quantile plot of the residuals.""", 2)

# ---------------------------------------------------------------------------------------------- 4.2.1
ex('4.2.1', 'intervalle de confiance et test sur la variance avec le jeu de données (E)',
   E_FR + r""" On suppose les perturbations gaussiennes. La somme des carrés des résidus vaut 30. Les quantiles d'ordre \(2{,}5\) %, 95 % et \(97{,}5\) % de la loi du \(\chi^2\) à 3 degrés de liberté valent \(0{,}216\), \(7{,}815\) et \(9{,}348\).

(a) Construire un intervalle de confiance à 95 % de \(\sigma^2\).

(b) Tester \((H_0):\sigma^2=4\) contre \((H_1):\sigma^2>4\) au niveau de 5 %.

(c) Rappeler l'espérance et la variance d'une loi du \(\chi^2\) à \(k\) degrés de liberté. Pourquoi l'intervalle de la question (a) est-il si large et si asymétrique ?""",
   r"""(a) On a \(\text{SCR}/\sigma^2\sim\chi^2(3)\). Avec probabilité 95 %, ce rapport est compris entre \(0{,}216\) et \(9{,}348\). En inversant les inégalités, on obtient :
\[\dfrac{30}{9{,}348}\leq\sigma^2\leq\dfrac{30}{0{,}216}\qquad\text{soit}\qquad 3{,}21\leq\sigma^2\leq 139\]
L'estimation ponctuelle, \(\widehat{\sigma^2}=10\), est bien dans l'intervalle, mais loin de son milieu.

(b) Sous \((H_0)\), la statistique \(\text{SCR}/4=7{,}5\) suit une loi \(\chi^2(3)\). On rejette \((H_0)\) si elle dépasse le quantile d'ordre 95 %, \(7{,}815\). Comme \(7{,}5<7{,}815\), on ne rejette pas \((H_0)\), de justesse : avec cinq observations, une variance estimée de 10 reste compatible avec une variance vraie de 4.

(c) Une loi \(\chi^2(k)\) a pour espérance \(k\) et pour variance \(2k\). Avec \(k=3\), son écart-type, \(\sqrt{6}\approx 2{,}45\), est presque égal à son espérance : la variance estimée est elle-même très incertaine. La loi est en outre très asymétrique, avec une longue queue à droite, ce qui rend l'intervalle asymétrique autour de l'estimation. Avec davantage de degrés de liberté, la loi \(\chi^2(k)/k\) se resserre autour de 1, et l'intervalle se rétrécit.""",
   'confidence interval and test on the variance with the data set (E)',
   E_EN + r""" The disturbances are assumed Gaussian. The residual sum of squares is 30. The quantiles of order \(2.5\) %, 95 % and \(97.5\) % of the \(\chi^2\) distribution with 3 degrees of freedom are \(0.216\), \(7.815\) and \(9.348\).

(a) Build a 95 % confidence interval for \(\sigma^2\).

(b) Test \((H_0):\sigma^2=4\) against \((H_1):\sigma^2>4\) at the 5 % level.

(c) Recall the expectation and the variance of a \(\chi^2\) distribution with \(k\) degrees of freedom. Why is the interval of question (a) so wide and so asymmetric?""",
   r"""(a) We have \(\text{SCR}/\sigma^2\sim\chi^2(3)\). With probability 95 %, this ratio lies between \(0.216\) and \(9.348\). Inverting the inequalities gives:
\[\dfrac{30}{9.348}\leq\sigma^2\leq\dfrac{30}{0.216}\qquad\text{soit}\qquad 3.21\leq\sigma^2\leq 139\]
The point estimate, \(\widehat{\sigma^2}=10\), is indeed in the interval, but far from its middle.

(b) Under \((H_0)\), the statistic \(\text{SCR}/4=7.5\) follows a \(\chi^2(3)\) distribution. The hypothesis \((H_0)\) is rejected if it exceeds the quantile of order 95 %, \(7.815\). Since \(7.5<7.815\), \((H_0)\) is narrowly not rejected: with five observations, an estimated variance of 10 remains compatible with a true variance of 4.

(c) A \(\chi^2(k)\) distribution has expectation \(k\) and variance \(2k\). With \(k=3\), its standard deviation, \(\sqrt{6}\approx 2.45\), is almost equal to its expectation: the estimated variance is itself very uncertain. The distribution is also very skewed, with a long right tail, which makes the interval asymmetric around the estimate. With more degrees of freedom, the distribution \(\chi^2(k)/k\) tightens around 1, and the interval narrows.""", 2)

# ---------------------------------------------------------------------------------------------- 4.2.2
ex('4.2.2', 'tester une somme et une différence de coefficients sur le jeu de données (N)',
   N_FR + N_RES_FR + r""" On suppose les perturbations gaussiennes. La matrice de variance estimée des deux pentes vaut :
\[\widehat{\text{\textbf{Var}}}\begin{pmatrix}\widehat{b}_1\\\widehat{b}_2\end{pmatrix}=\begin{pmatrix}8/15&-2/3\\-2/3&4/3\end{pmatrix}\]
Le quantile d'ordre \(97{,}5\) % de la loi de Student à 3 degrés de liberté vaut \(3{,}182\).

(a) Tester \((H_0):b_1+b_2=0\) au niveau de 5 %.

(b) Tester \((H_0):b_1=b_2\) au niveau de 5 %.

(c) Pourquoi la première hypothèse est-elle nettement rejetée et la seconde non, alors que les pentes ne sont pas significatives une à une ?""",
   r"""(a) On estime \(b_1+b_2\) par \(\widehat{b}_1+\widehat{b}_2=3\), de variance estimée \(\frac{8}{15}+\frac{4}{3}-2\times\frac{2}{3}=\frac{8}{15}\approx 0{,}533\), soit une erreur-type de \(0{,}730\). La statistique vaut :
\[t=\dfrac{3}{0{,}730}\approx 4{,}11\]
Comme \(4{,}11>3{,}182\), on rejette \((H_0)\) : l'effet d'une hausse conjointe des deux régresseurs est significativement positif.

(b) On estime \(b_1-b_2\) par \(1-2=-1\), de variance estimée \(\frac{8}{15}+\frac{4}{3}+2\times\frac{2}{3}=3{,}2\), soit une erreur-type de \(1{,}789\). La statistique vaut \(-1/1{,}789\approx -0{,}56\), et comme \(0{,}56<3{,}182\), on ne rejette pas \((H_0)\). Son carré, \(0{,}3125\), est la statistique de Fisher du test de la même contrainte calculée à partir des sommes des carrés des résidus : pour une seule contrainte, \(F=t^2\).

(c) La covariance négative entre les deux estimateurs réduit la variance de leur somme et augmente celle de leur différence. Les données renseignent bien sur l'effet conjoint des régresseurs, qui varient ensemble, et mal sur leur différence. Un test sur une combinaison linéaire doit donc toujours utiliser la covariance des estimateurs, et non seulement leurs erreurs-types.""",
   'testing a sum and a difference of coefficients on the data set (N)',
   N_EN + N_RES_EN + r""" The disturbances are assumed Gaussian. The estimated variance matrix of the two slopes is:
\[\widehat{\text{\textbf{Var}}}\begin{pmatrix}\widehat{b}_1\\\widehat{b}_2\end{pmatrix}=\begin{pmatrix}8/15&-2/3\\-2/3&4/3\end{pmatrix}\]
The quantile of order \(97.5\) % of the Student distribution with 3 degrees of freedom is \(3.182\).

(a) Test \((H_0):b_1+b_2=0\) at the 5 % level.

(b) Test \((H_0):b_1=b_2\) at the 5 % level.

(c) Why is the first hypothesis clearly rejected and the second not, whereas the slopes are not significant one by one?""",
   r"""(a) The sum \(b_1+b_2\) is estimated by \(\widehat{b}_1+\widehat{b}_2=3\), with estimated variance \(\frac{8}{15}+\frac{4}{3}-2\times\frac{2}{3}=\frac{8}{15}\approx 0.533\), that is a standard error of \(0.730\). The statistic is:
\[t=\dfrac{3}{0.730}\approx 4.11\]
Since \(4.11>3.182\), \((H_0)\) is rejected: the effect of a joint rise in the two regressors is significantly positive.

(b) The difference \(b_1-b_2\) is estimated by \(1-2=-1\), with estimated variance \(\frac{8}{15}+\frac{4}{3}+2\times\frac{2}{3}=3.2\), that is a standard error of \(1.789\). The statistic is \(-1/1.789\approx -0.56\), and since \(0.56<3.182\), \((H_0)\) is not rejected. Its square, \(0.3125\), is the Fisher statistic of the test of the same constraint computed from the residual sums of squares: for a single constraint, \(F=t^2\).

(c) The negative covariance between the two estimators reduces the variance of their sum and increases that of their difference. The data give good information on the joint effect of the regressors, which vary together, and poor information on their difference. A test on a linear combination must therefore always use the covariance of the estimators, and not only their standard errors.""", 2)

# ---------------------------------------------------------------------------------------------- 4.2.3
ex('4.2.3', 'deux tests de Fisher sur le jeu de données (N)',
   r"""Sur le jeu de données (N), \(n=6\), \(k=2\), la somme des carrés des résidus du modèle complet vaut 6, et la somme des carrés totale 52. Sous la contrainte \(b_1=b_2\), la somme des carrés des résidus vaut \(6{,}625\). Les quantiles d'ordre 95 % des lois \(\mathcal{F}(2,3)\) et \(\mathcal{F}(1,3)\) valent \(9{,}55\) et \(10{,}13\).

(a) Quelle est la somme des carrés des résidus du modèle contraint par \(b_1=b_2=0\) ? En déduire la statistique de Fisher du test de cette hypothèse, et conclure.

(b) Calculer la statistique de Fisher du test de \(b_1=b_2\) et conclure.

(c) Vérifier que la statistique de la question (a) s'écrit aussi \(\frac{R^2/k}{(1-R^2)/(n-k-1)}\).""",
   r"""(a) Sous la contrainte \(b_1=b_2=0\), le modèle se réduit à la constante, estimée par \(\overline{\textbf{Y}}\) : la somme des carrés des résidus est la somme des carrés totale, 52. Avec \(q=2\) contraintes :
\[F=\dfrac{(52-6)/2}{6/3}=\dfrac{23}{2}=11{,}5\]
Comme \(11{,}5>9{,}55\), on rejette au niveau de 5 % l'hypothèse que les deux pentes sont nulles.

(b) Avec une seule contrainte, \(F=\frac{(6{,}625-6)/1}{6/3}=0{,}3125\). Comme \(0{,}3125<10{,}13\), on ne rejette pas l'égalité des deux pentes.

(c) On a \(R^2=1-6/52=46/52\), d'où :
\[\dfrac{R^2/k}{(1-R^2)/(n-k-1)}=\dfrac{(46/52)/2}{(6/52)/3}=\dfrac{46/2}{6/3}=11{,}5\]
Le facteur \(1/52\) se simplifie : pour le test de significativité globale, les deux écritures sont équivalentes, puisque le modèle contraint n'a que la constante. Pour une contrainte quelconque, comme celle de la question (b), seule l'écriture par les sommes des carrés des résidus s'applique.""",
   'two Fisher tests on the data set (N)',
   r"""On the data set (N), \(n=6\), \(k=2\), the residual sum of squares of the full model is 6, and the total sum of squares 52. Under the constraint \(b_1=b_2\), the residual sum of squares is \(6.625\). The quantiles of order 95 % of the \(\mathcal{F}(2,3)\) and \(\mathcal{F}(1,3)\) distributions are \(9.55\) and \(10.13\).

(a) What is the residual sum of squares of the model constrained by \(b_1=b_2=0\)? Deduce the Fisher statistic of the test of this hypothesis, and conclude.

(b) Compute the Fisher statistic of the test of \(b_1=b_2\) and conclude.

(c) Check that the statistic of question (a) can also be written \(\frac{R^2/k}{(1-R^2)/(n-k-1)}\).""",
   r"""(a) Under the constraint \(b_1=b_2=0\), the model reduces to the constant, estimated by \(\overline{\textbf{Y}}\): the residual sum of squares is the total sum of squares, 52. With \(q=2\) constraints:
\[F=\dfrac{(52-6)/2}{6/3}=\dfrac{23}{2}=11.5\]
Since \(11.5>9.55\), the hypothesis that both slopes are zero is rejected at the 5 % level.

(b) With a single constraint, \(F=\frac{(6.625-6)/1}{6/3}=0.3125\). Since \(0.3125<10.13\), the equality of the two slopes is not rejected.

(c) We have \(R^2=1-6/52=46/52\), hence:
\[\dfrac{R^2/k}{(1-R^2)/(n-k-1)}=\dfrac{(46/52)/2}{(6/52)/3}=\dfrac{46/2}{6/3}=11.5\]
The factor \(1/52\) cancels out: for the test of overall significance, the two forms are equivalent, since the constrained model only has the constant. For an arbitrary constraint, like that of question (b), only the form based on the residual sums of squares applies.""", 2)

# ---------------------------------------------------------------------------------------------- 4.2.3b
ex('4.2.3b', 'un test RESET qui révèle une forme mal choisie',
   r"""On estime par les moindres carrés la dépense de loisirs \(Y\) de 50 ménages en fonction de leur revenu et de leur taille : \(Y_i=b_0+b_1R_i+b_2T_i+u_i\). La somme des carrés des résidus vaut 120. On ajoute ensuite les régresseurs \(\widehat{Y}_i^2\) et \(\widehat{Y}_i^3\), où \(\widehat{Y}_i\) est la valeur ajustée du premier modèle ; la somme des carrés des résidus tombe à 100. Le quantile d'ordre 95 % de la loi \(\mathcal{F}(2,45)\) vaut \(3{,}20\).

(a) Quelle hypothèse le test RESET examine-t-il ? Pourquoi ajoute-t-on des puissances de \(\widehat{Y}_i\) plutôt que celles de chaque régresseur ?

(b) Calculer la statistique du test et conclure.

(c) Que faire après ce résultat ?""",
   r"""(a) Le test RESET examine l'hypothèse nulle d'une forme fonctionnelle correcte : si le modèle linéaire est bien spécifié, des fonctions non linéaires des régresseurs ne devraient rien ajouter à l'explication. Les puissances de \(\widehat{Y}_i\) sont des combinaisons non linéaires de tous les régresseurs à la fois, carrés et produits croisés compris : deux régresseurs supplémentaires suffisent ainsi à détecter de nombreuses formes de non-linéarité, sans multiplier les paramètres.

(b) Le modèle complet compte \(k=4\) régresseurs, d'où \(n-k-1=50-4-1=45\) degrés de liberté, et l'on teste \(q=2\) contraintes, la nullité des coefficients de \(\widehat{Y}_i^2\) et \(\widehat{Y}_i^3\) :
\[F=\dfrac{(120-100)/2}{100/45}=\dfrac{10}{2{,}22}=4{,}5\]
Comme \(4{,}5>3{,}20\), on rejette la forme linéaire au niveau de 5 %.

(c) Le test indique que la forme est mal choisie, sans dire laquelle choisir. On essaie des formes plus plausibles, comme un modèle en logarithmes, où l'effet du revenu est une élasticité, ou un terme quadratique en revenu, puis l'on refait le test sur le nouveau modèle. Le test peut aussi réagir à une variable omise corrélée aux valeurs ajustées : la réflexion économique sur les déterminants des dépenses de loisirs reste nécessaire.""",
   'a RESET test that reveals a poorly chosen form',
   r"""The leisure expenditure \(Y\) of 50 households is estimated by least squares as a function of their income and size: \(Y_i=b_0+b_1R_i+b_2T_i+u_i\). The residual sum of squares is 120. The regressors \(\widehat{Y}_i^2\) and \(\widehat{Y}_i^3\) are then added, where \(\widehat{Y}_i\) is the fitted value of the first model; the residual sum of squares falls to 100. The quantile of order 95 % of the \(\mathcal{F}(2,45)\) distribution is \(3.20\).

(a) Which hypothesis does the RESET test examine? Why are powers of \(\widehat{Y}_i\) added rather than those of each regressor?

(b) Compute the statistic of the test and conclude.

(c) What should be done after this result?""",
   r"""(a) The RESET test examines the null hypothesis of a correct functional form: if the linear model is well specified, non-linear functions of the regressors should add nothing to the explanation. The powers of \(\widehat{Y}_i\) are non-linear combinations of all the regressors at once, squares and cross products included: two additional regressors are thus enough to detect many forms of non-linearity, without multiplying the parameters.

(b) The full model has \(k=4\) regressors, hence \(n-k-1=50-4-1=45\) degrees of freedom, and \(q=2\) constraints are tested, the nullity of the coefficients of \(\widehat{Y}_i^2\) and \(\widehat{Y}_i^3\):
\[F=\dfrac{(120-100)/2}{100/45}=\dfrac{10}{2.22}=4.5\]
Since \(4.5>3.20\), the linear form is rejected at the 5 % level.

(c) The test indicates that the form is poorly chosen, without saying which one to choose. More plausible forms are tried, such as a model in logarithms, where the effect of income is an elasticity, or a quadratic term in income, then the test is redone on the new model. The test can also react to an omitted variable correlated with the fitted values: economic thinking about the determinants of leisure expenditure remains necessary.""", 2)

# ---------------------------------------------------------------------------------------------- 4.2.5 (affichée 4.2.6)
ex('4.2.5', 'prévoir les ventes d’un magasin avec le jeu de données (E)',
   E_FR + r""" On a \(\widehat{Y}=3+1{,}5X\), \(\widehat{\sigma^2}=10\), \(\overline{\textbf{X}}=6\) et \(\sum_i(X_i-\overline{\textbf{X}})^2=40\). Le quantile d'ordre \(97{,}5\) % de la loi de Student à 3 degrés de liberté vaut \(3{,}182\).

(a) Un nouveau magasin dépense 7 000 euros de publicité. Calculer la prévision ponctuelle de ses ventes et l'intervalle de prévision à 95 %.

(b) Calculer l'intervalle de confiance à 95 % des ventes moyennes des magasins qui dépensent 7 000 euros. Pourquoi est-il plus étroit ?

(c) Que deviendrait l'erreur-type de prévision pour un magasin qui dépense 20 000 euros ? Quelle autre réserve faut-il formuler ?""",
   r"""(a) La prévision vaut \(3+1{,}5\times 7=13{,}5\), soit 135 000 euros. La variance de l'erreur de prévision ajoute à l'incertitude sur la droite la variance de la perturbation du nouveau magasin :
\[\widehat{\sigma^2}\left(1+\dfrac{1}{n}+\dfrac{(X_0-\overline{\textbf{X}})^2}{\sum_i(X_i-\overline{\textbf{X}})^2}\right)=10\left(1+0{,}2+\dfrac{1}{40}\right)=12{,}25\]
L'erreur-type vaut \(3{,}5\), et l'intervalle \(13{,}5\pm 3{,}182\times 3{,}5=13{,}5\pm 11{,}14\), soit \([2{,}36;\,24{,}64]\), entre 23 600 et 246 400 euros.

(b) Pour les ventes moyennes, seul compte l'incertitude sur la droite : la variance vaut \(10(0{,}2+1/40)=2{,}25\), l'erreur-type \(1{,}5\), et l'intervalle \(13{,}5\pm 4{,}77\), soit \([8{,}73;\,18{,}27]\). Il est plus étroit car il ne contient pas la perturbation propre à un magasin, qui ne diminue pas avec la taille de l'échantillon : même si la droite était parfaitement connue, un magasin donné s'en écarterait d'environ \(\sqrt{10}\approx 3{,}2\).

(c) Pour \(X_0=20\), le terme \((20-6)^2/40=4{,}9\) domine : la variance vaut \(10(1+0{,}2+4{,}9)=61\) et l'erreur-type \(7{,}8\), plus du double. Surtout, 20 000 euros sont très au-delà des dépenses observées, comprises entre 2 000 et 10 000 euros : rien ne garantit que la relation reste linéaire si loin des données. L'intervalle ne tient compte que de l'incertitude d'échantillonnage, pas du risque d'une forme fonctionnelle fausse.""",
   'forecasting a shop’s sales with the data set (E)',
   E_EN + r""" We have \(\widehat{Y}=3+1.5X\), \(\widehat{\sigma^2}=10\), \(\overline{\textbf{X}}=6\) and \(\sum_i(X_i-\overline{\textbf{X}})^2=40\). The quantile of order \(97.5\) % of the Student distribution with 3 degrees of freedom is \(3.182\).

(a) A new shop spends 7,000 euros on advertising. Compute the point forecast of its sales and the 95 % prediction interval.

(b) Compute the 95 % confidence interval of the average sales of the shops that spend 7,000 euros. Why is it narrower?

(c) What would the forecast standard error become for a shop that spends 20,000 euros? Which other reservation must be expressed?""",
   r"""(a) The forecast is \(3+1.5\times 7=13.5\), that is 135,000 euros. The variance of the forecast error adds to the uncertainty about the line the variance of the disturbance of the new shop:
\[\widehat{\sigma^2}\left(1+\dfrac{1}{n}+\dfrac{(X_0-\overline{\textbf{X}})^2}{\sum_i(X_i-\overline{\textbf{X}})^2}\right)=10\left(1+0.2+\dfrac{1}{40}\right)=12.25\]
The standard error is \(3.5\), and the interval \(13.5\pm 3.182\times 3.5=13.5\pm 11.14\), that is \([2.36;\,24.64]\), between 23,600 and 246,400 euros.

(b) For the average sales, only the uncertainty about the line matters: the variance is \(10(0.2+1/40)=2.25\), the standard error \(1.5\), and the interval \(13.5\pm 4.77\), that is \([8.73;\,18.27]\). It is narrower because it does not contain the disturbance specific to a shop, which does not decrease with the sample size: even if the line were perfectly known, a given shop would deviate from it by about \(\sqrt{10}\approx 3.2\).

(c) For \(X_0=20\), the term \((20-6)^2/40=4.9\) dominates: the variance is \(10(1+0.2+4.9)=61\) and the standard error \(7.8\), more than double. Above all, 20,000 euros is far beyond the observed expenditures, between 2,000 and 10,000 euros: nothing guarantees that the relationship remains linear so far from the data. The interval only accounts for sampling uncertainty, not for the risk of a wrong functional form.""", 2)

# ---------------------------------------------------------------------------------------------- 4.3.1
ex('4.3.1', 'calculer une statistique de Durbin-Watson',
   r"""(a) Une régression sur six années donne les résidus \((2,1,1,-1,-2,-1)\). Calculer la statistique de Durbin-Watson, puis en déduire une estimation du coefficient d'autocorrélation d'ordre 1.

(b) Pourquoi la statistique de Durbin-Watson est-elle comprise entre 0 et 4 ? Que signifient des valeurs proches de 0, de 2 et de 4 ?

(c) Un modèle comprend la variable expliquée retardée parmi ses régresseurs. Sur \(n=50\) observations, \(\widehat{\rho}=0{,}2\) et la variance estimée du coefficient de la variable retardée vaut \(0{,}004\). Calculer la statistique \(h\) de Durbin, \(\widehat{\rho}\sqrt{n/(1-n\widehat{\sigma}^2_{\widehat{\alpha}})}\), et conclure au niveau de 5 %.""",
   r"""(a) Les différences successives des résidus valent \(-1\), \(0\), \(-2\), \(-1\) et \(1\), de somme des carrés \(1+0+4+1+1=7\). La somme des carrés des résidus vaut \(4+1+1+1+4+1=12\), d'où :
\[\text{DW}=\dfrac{\sum_{t=2}^{n}(\widehat{u}_t-\widehat{u}_{t-1})^2}{\sum_{t=1}^{n}\widehat{u}_t^2}=\dfrac{7}{12}\approx 0{,}58\]
On en déduit \(\widehat{\rho}\approx 1-\text{DW}/2\approx 0{,}71\) : les résidus successifs se ressemblent, signe d'une autocorrélation positive. Avec six observations, la table de Durbin-Watson laisse toutefois une large zone d'indécision.

(b) En développant le numérateur, on obtient approximativement \(\text{DW}\approx 2(1-\widehat{\rho})\), et \(\widehat{\rho}\) est compris entre \(-1\) et 1. Une valeur proche de 0 signale une forte autocorrélation positive (\(\widehat{\rho}\approx 1\)), une valeur proche de 2 l'absence d'autocorrélation, et une valeur proche de 4 une forte autocorrélation négative, les résidus changeant de signe à chaque date.

(c) On a \(n\widehat{\sigma}^2_{\widehat{\alpha}}=50\times 0{,}004=0{,}2\), d'où \(h=0{,}2\sqrt{50/0{,}8}=0{,}2\times 7{,}91\approx 1{,}58\). Sous l'hypothèse d'absence d'autocorrélation, \(h\) suit approximativement une loi normale centrée réduite ; comme \(1{,}58<1{,}96\), on ne rejette pas l'absence d'autocorrélation. La statistique de Durbin-Watson ne convient pas ici, car la variable retardée la biaise vers 2.""",
   'computing a Durbin-Watson statistic',
   r"""(a) A regression over six years gives the residuals \((2,1,1,-1,-2,-1)\). Compute the Durbin-Watson statistic, then deduce an estimate of the first-order autocorrelation coefficient.

(b) Why does the Durbin-Watson statistic lie between 0 and 4? What do values close to 0, 2 and 4 mean?

(c) A model includes the lagged dependent variable among its regressors. On \(n=50\) observations, \(\widehat{\rho}=0.2\) and the estimated variance of the coefficient of the lagged variable is \(0.004\). Compute Durbin's \(h\) statistic, \(\widehat{\rho}\sqrt{n/(1-n\widehat{\sigma}^2_{\widehat{\alpha}})}\), and conclude at the 5 % level.""",
   r"""(a) The successive differences of the residuals are \(-1\), \(0\), \(-2\), \(-1\) and \(1\), with sum of squares \(1+0+4+1+1=7\). The residual sum of squares is \(4+1+1+1+4+1=12\), hence:
\[\text{DW}=\dfrac{\sum_{t=2}^{n}(\widehat{u}_t-\widehat{u}_{t-1})^2}{\sum_{t=1}^{n}\widehat{u}_t^2}=\dfrac{7}{12}\approx 0.58\]
This gives \(\widehat{\rho}\approx 1-\text{DW}/2\approx 0.71\): successive residuals look alike, a sign of positive autocorrelation. With six observations, however, the Durbin-Watson table leaves a wide zone of indecision.

(b) Expanding the numerator gives approximately \(\text{DW}\approx 2(1-\widehat{\rho})\), and \(\widehat{\rho}\) lies between \(-1\) and 1. A value close to 0 signals strong positive autocorrelation (\(\widehat{\rho}\approx 1\)), a value close to 2 the absence of autocorrelation, and a value close to 4 strong negative autocorrelation, the residuals changing sign at each date.

(c) We have \(n\widehat{\sigma}^2_{\widehat{\alpha}}=50\times 0.004=0.2\), hence \(h=0.2\sqrt{50/0.8}=0.2\times 7.91\approx 1.58\). Under the hypothesis of no autocorrelation, \(h\) approximately follows a standard normal distribution; since \(1.58<1.96\), the absence of autocorrelation is not rejected. The Durbin-Watson statistic is not suitable here, because the lagged variable biases it towards 2.""", 2)

# ---------------------------------------------------------------------------------------------- 4.3.2
ex('4.3.2', 'un test de Breusch-Godfrey avec une variable retardée',
   r"""On estime sur \(n=80\) trimestres le modèle \(Y_t=b_0+b_1X_t+b_2Y_{t-1}+u_t\). Pour tester l'absence d'autocorrélation jusqu'à l'ordre 2, on régresse les résidus \(\widehat{u}_t\) sur la constante, \(X_t\), \(Y_{t-1}\), \(\widehat{u}_{t-1}\) et \(\widehat{u}_{t-2}\) ; le \(R^2\) de cette régression auxiliaire vaut \(0{,}09\). Le quantile d'ordre 95 % d'une loi du \(\chi^2\) à 2 degrés de liberté vaut \(5{,}99\).

(a) Calculer la statistique de Breusch-Godfrey \(nR^2\) et conclure.

(b) Pourquoi n'a-t-on pas utilisé le test de Durbin-Watson, ni celui de Box-Pierce ?

(c) Les données sont trimestrielles. Pourquoi serait-il prudent de tester aussi l'autocorrélation jusqu'à l'ordre 4 ?""",
   r"""(a) La statistique vaut \(80\times 0{,}09=7{,}2\). Sous l'hypothèse nulle d'absence d'autocorrélation jusqu'à l'ordre 2, elle suit approximativement une loi du \(\chi^2\) à 2 degrés de liberté, autant que de résidus retardés. Comme \(7{,}2>5{,}99\), on rejette l'absence d'autocorrélation.

(b) La variable expliquée retardée figure parmi les régresseurs : elle est corrélée aux perturbations passées, si bien que les résidus sous-estiment l'autocorrélation et que les statistiques de Durbin-Watson et de Box-Pierce sont biaisées vers l'absence d'autocorrélation. La régression auxiliaire de Breusch-Godfrey inclut tous les régresseurs du modèle, ce qui corrige cet effet.

(c) Avec des données trimestrielles, une perturbation peut être liée à celle du même trimestre de l'année précédente, quatre périodes plus tôt, par exemple à cause d'une saisonnalité mal prise en compte. Un test limité à l'ordre 2 ne verrait pas cette autocorrélation d'ordre 4 ; on ajoute donc \(\widehat{u}_{t-3}\) et \(\widehat{u}_{t-4}\) à la régression auxiliaire, et l'on compare \(nR^2\) au quantile d'une loi \(\chi^2(4)\).""",
   'a Breusch-Godfrey test with a lagged variable',
   r"""The model \(Y_t=b_0+b_1X_t+b_2Y_{t-1}+u_t\) is estimated over \(n=80\) quarters. To test for no autocorrelation up to order 2, the residuals \(\widehat{u}_t\) are regressed on the constant, \(X_t\), \(Y_{t-1}\), \(\widehat{u}_{t-1}\) and \(\widehat{u}_{t-2}\); the \(R^2\) of this auxiliary regression is \(0.09\). The quantile of order 95 % of a \(\chi^2\) distribution with 2 degrees of freedom is \(5.99\).

(a) Compute the Breusch-Godfrey statistic \(nR^2\) and conclude.

(b) Why was neither the Durbin-Watson test nor the Box-Pierce test used?

(c) The data are quarterly. Why would it be prudent to also test for autocorrelation up to order 4?""",
   r"""(a) The statistic is \(80\times 0.09=7.2\). Under the null hypothesis of no autocorrelation up to order 2, it approximately follows a \(\chi^2\) distribution with 2 degrees of freedom, as many as there are lagged residuals. Since \(7.2>5.99\), the absence of autocorrelation is rejected.

(b) The lagged dependent variable is among the regressors: it is correlated with past disturbances, so that the residuals underestimate the autocorrelation and the Durbin-Watson and Box-Pierce statistics are biased towards no autocorrelation. The Breusch-Godfrey auxiliary regression includes all the regressors of the model, which corrects this effect.

(c) With quarterly data, a disturbance can be related to that of the same quarter of the previous year, four periods earlier, for instance because of seasonality that has been poorly taken into account. A test limited to order 2 would not see this fourth-order autocorrelation; \(\widehat{u}_{t-3}\) and \(\widehat{u}_{t-4}\) are therefore added to the auxiliary regression, and \(nR^2\) is compared with the quantile of a \(\chi^2(4)\) distribution.""", 2)

# ---------------------------------------------------------------------------------------------- 4.3.3
ex('4.3.3', 'le test de Fisher d’autocorrélation à partir des sommes des carrés',
   r"""Un modèle à \(k=2\) régresseurs est estimé sur \(n=60\) observations, et la somme des carrés de ses résidus vaut 50. On régresse ensuite les résidus \(\widehat{u}_t\) sur la constante, les deux régresseurs, \(\widehat{u}_{t-1}\) et \(\widehat{u}_{t-2}\) : la somme des carrés des résidus de cette régression auxiliaire vaut 44. Le quantile d'ordre 95 % d'une loi \(\mathcal{F}(2,55)\) vaut \(3{,}16\).

(a) Pourquoi la somme des carrés des résidus de la régression auxiliaire sans les résidus retardés vaut-elle aussi 50 ?

(b) Calculer la statistique de Fisher du test de nullité des coefficients des deux résidus retardés et conclure.

(c) Comparer avec la statistique \(nR^2\) de Breusch-Godfrey calculée sur la même régression auxiliaire, sachant que le quantile d'ordre 95 % d'une loi \(\chi^2(2)\) vaut \(5{,}99\).""",
   r"""(a) Les résidus des moindres carrés sont orthogonaux à la constante et aux régresseurs : leur régression sur ces seules variables donne des coefficients nuls, et ses résidus sont les \(\widehat{u}_t\) eux-mêmes. Sa somme des carrés des résidus vaut donc 50 : c'est le modèle contraint du test.

(b) Le modèle non contraint compte la constante et quatre régresseurs, d'où \(60-4-1=55\) degrés de liberté, et l'on teste \(q=2\) contraintes :
\[F=\dfrac{(50-44)/2}{44/55}=\dfrac{3}{0{,}8}=3{,}75\]
Comme \(3{,}75>3{,}16\), on rejette l'absence d'autocorrélation jusqu'à l'ordre 2 au niveau de 5 %.

(c) La somme des carrés totale de la régression auxiliaire vaut 50, puisque les résidus sont de moyenne nulle : son \(R^2\) vaut \(1-44/50=0{,}12\), et \(nR^2=60\times 0{,}12=7{,}2>5{,}99\). Les deux versions concluent de la même façon. La version de Fisher, fondée sur une loi exacte sous normalité, est souvent préférée sur des échantillons de taille modeste.""",
   'the Fisher test of autocorrelation from sums of squares',
   r"""A model with \(k=2\) regressors is estimated on \(n=60\) observations, and the sum of its squared residuals is 50. The residuals \(\widehat{u}_t\) are then regressed on the constant, the two regressors, \(\widehat{u}_{t-1}\) and \(\widehat{u}_{t-2}\): the residual sum of squares of this auxiliary regression is 44. The quantile of order 95 % of an \(\mathcal{F}(2,55)\) distribution is \(3.16\).

(a) Why is the residual sum of squares of the auxiliary regression without the lagged residuals also 50?

(b) Compute the Fisher statistic of the test of nullity of the coefficients of the two lagged residuals and conclude.

(c) Compare with the Breusch-Godfrey statistic \(nR^2\) computed on the same auxiliary regression, given that the quantile of order 95 % of a \(\chi^2(2)\) distribution is \(5.99\).""",
   r"""(a) The least squares residuals are orthogonal to the constant and to the regressors: their regression on these variables alone gives zero coefficients, and its residuals are the \(\widehat{u}_t\) themselves. Its residual sum of squares is therefore 50: this is the constrained model of the test.

(b) The unconstrained model has the constant and four regressors, hence \(60-4-1=55\) degrees of freedom, and \(q=2\) constraints are tested:
\[F=\dfrac{(50-44)/2}{44/55}=\dfrac{3}{0.8}=3.75\]
Since \(3.75>3.16\), the absence of autocorrelation up to order 2 is rejected at the 5 % level.

(c) The total sum of squares of the auxiliary regression is 50, since the residuals have zero mean: its \(R^2\) is \(1-44/50=0.12\), and \(nR^2=60\times 0.12=7.2>5.99\). Both versions reach the same conclusion. The Fisher version, based on an exact distribution under normality, is often preferred on samples of modest size.""", 2)

# ---------------------------------------------------------------------------------------------- 4.4.1
ex('4.4.1', 'mener un test de Goldfeld-Quandt',
   r"""On soupçonne que la variance des perturbations d'un modèle \(Y_i=a+bX_i+u_i\) croît avec \(X\). On classe les 30 observations par valeurs croissantes de \(X\), on retire les 6 observations centrales, et l'on estime le modèle sur les 12 premières puis sur les 12 dernières : les sommes des carrés des résidus valent 20 et 60. Le quantile d'ordre 95 % d'une loi \(\mathcal{F}(10,10)\) vaut \(2{,}98\).

(a) Calculer la statistique du test et conclure.

(b) Pourquoi retire-t-on les observations centrales ?

(c) Pourquoi ce test ne détecterait-il pas une variance qui dépend d'une autre variable que \(X\) ?""",
   r"""(a) Chaque sous-échantillon compte 12 observations et deux paramètres estimés, soit 10 degrés de liberté. La statistique est le rapport des variances estimées, la plus grande au numérateur :
\[F=\dfrac{60/10}{20/10}=3\]
Sous l'hypothèse d'homoscédasticité, elle suit une loi \(\mathcal{F}(10,10)\). Comme \(3>2{,}98\), on rejette l'homoscédasticité au niveau de 5 %, de justesse.

(b) Retirer les observations centrales éloigne les deux sous-échantillons l'un de l'autre : si la variance croît avec \(X\), l'écart entre les variances des deux groupes est plus net, et le test plus puissant. Le prix est une perte de degrés de liberté ; on retire en général entre un sixième et un tiers des observations.

(c) Le test compare les observations à faibles et à fortes valeurs de \(X\) : il ne détecte que l'hétéroscédasticité liée à l'ordre choisi. Si la variance dépend d'une autre variable, ou de \(X\) de façon non monotone, les deux groupes peuvent avoir des variances semblables. Les tests de Breusch-Pagan et de White, fondés sur une régression des carrés des résidus sur plusieurs variables, sont plus généraux.""",
   'carrying out a Goldfeld-Quandt test',
   r"""The variance of the disturbances of a model \(Y_i=a+bX_i+u_i\) is suspected to grow with \(X\). The 30 observations are sorted by increasing values of \(X\), the 6 central observations are removed, and the model is estimated on the first 12 then on the last 12: the residual sums of squares are 20 and 60. The quantile of order 95 % of an \(\mathcal{F}(10,10)\) distribution is \(2.98\).

(a) Compute the statistic of the test and conclude.

(b) Why are the central observations removed?

(c) Why would this test not detect a variance that depends on a variable other than \(X\)?""",
   r"""(a) Each subsample has 12 observations and two estimated parameters, that is 10 degrees of freedom. The statistic is the ratio of the estimated variances, the larger in the numerator:
\[F=\dfrac{60/10}{20/10}=3\]
Under the homoskedasticity assumption, it follows an \(\mathcal{F}(10,10)\) distribution. Since \(3>2.98\), homoskedasticity is narrowly rejected at the 5 % level.

(b) Removing the central observations moves the two subsamples apart: if the variance grows with \(X\), the gap between the variances of the two groups is sharper, and the test more powerful. The price is a loss of degrees of freedom; between a sixth and a third of the observations are generally removed.

(c) The test compares the observations with low and high values of \(X\): it only detects heteroskedasticity linked to the chosen order. If the variance depends on another variable, or on \(X\) in a non-monotonic way, the two groups can have similar variances. The Breusch-Pagan and White tests, based on a regression of the squared residuals on several variables, are more general.""", 2)

# ---------------------------------------------------------------------------------------------- 4.4.2
ex('4.4.2', 'les deux versions du test de Breusch-Pagan',
   r"""Un modèle à deux régresseurs est estimé sur \(n=120\) observations. La régression auxiliaire des carrés des résidus sur une constante et les deux régresseurs a un \(R^2\) de \(0{,}04\). Les quantiles d'ordre 95 % d'une loi \(\chi^2(2)\) et d'une loi \(\mathcal{F}(2,117)\) valent \(5{,}99\) et \(3{,}07\).

(a) Calculer la statistique \(nR^2\) et conclure.

(b) Calculer la statistique de Fisher de la régression auxiliaire et conclure.

(c) Le résultat prouve-t-il que les perturbations sont homoscédastiques ? Quelle précaution peut-on prendre malgré tout ?""",
   r"""(a) La statistique vaut \(120\times 0{,}04=4{,}8\). Sous l'hypothèse d'homoscédasticité, elle suit approximativement une loi du \(\chi^2\) à 2 degrés de liberté, autant que de régresseurs dans la régression auxiliaire. Comme \(4{,}8<5{,}99\), on ne rejette pas l'homoscédasticité au niveau de 5 %.

(b) La statistique de Fisher de significativité globale de la régression auxiliaire vaut :
\[F=\dfrac{R^2/2}{(1-R^2)/(n-2-1)}=\dfrac{0{,}02}{0{,}96/117}\approx 2{,}44\]
Comme \(2{,}44<3{,}07\), la conclusion est la même : les deux versions du test diffèrent peu sur un échantillon de cette taille.

(c) Non. Le test ne trouve pas de liaison linéaire entre la variance des perturbations et les deux régresseurs ; il peut manquer une hétéroscédasticité d'une autre forme, ou liée à d'autres variables, et sa puissance est limitée. Par précaution, on peut calculer des erreurs-types robustes à l'hétéroscédasticité : si elles sont proches des erreurs-types usuelles, les conclusions sont confortées ; sinon, on retient les erreurs-types robustes.""",
   'the two versions of the Breusch-Pagan test',
   r"""A model with two regressors is estimated on \(n=120\) observations. The auxiliary regression of the squared residuals on a constant and the two regressors has an \(R^2\) of \(0.04\). The quantiles of order 95 % of a \(\chi^2(2)\) distribution and of an \(\mathcal{F}(2,117)\) distribution are \(5.99\) and \(3.07\).

(a) Compute the statistic \(nR^2\) and conclude.

(b) Compute the Fisher statistic of the auxiliary regression and conclude.

(c) Does the result prove that the disturbances are homoskedastic? Which precaution can be taken nevertheless?""",
   r"""(a) The statistic is \(120\times 0.04=4.8\). Under the homoskedasticity assumption, it approximately follows a \(\chi^2\) distribution with 2 degrees of freedom, as many as there are regressors in the auxiliary regression. Since \(4.8<5.99\), homoskedasticity is not rejected at the 5 % level.

(b) The Fisher statistic of overall significance of the auxiliary regression is:
\[F=\dfrac{R^2/2}{(1-R^2)/(n-2-1)}=\dfrac{0.02}{0.96/117}\approx 2.44\]
Since \(2.44<3.07\), the conclusion is the same: the two versions of the test differ little on a sample of this size.

(c) No. The test finds no linear link between the variance of the disturbances and the two regressors; it can miss heteroskedasticity of another form, or linked to other variables, and its power is limited. As a precaution, heteroskedasticity-robust standard errors can be computed: if they are close to the usual standard errors, the conclusions are reinforced; otherwise, the robust standard errors are kept.""", 1)

# ---------------------------------------------------------------------------------------------- 4.4.3
ex('4.4.3', 'le test de White complet et sa version simplifiée',
   r"""Un modèle à trois régresseurs \(X_1\), \(X_2\) et \(X_3\) est estimé sur \(n=100\) observations.

(a) Combien de régresseurs compte la régression auxiliaire du test de White complet ? Elle a un \(R^2\) de \(0{,}15\) : conclure au niveau de 5 %, sachant que le quantile d'ordre 95 % d'une loi \(\chi^2(9)\) vaut \(16{,}92\).

(b) La version simplifiée régresse les carrés des résidus sur \(\widehat{Y}_i\) et \(\widehat{Y}_i^2\). Son \(R^2\) vaut \(0{,}08\) : conclure, sachant que le quantile d'ordre 95 % d'une loi \(\chi^2(2)\) vaut \(5{,}99\).

(c) Comment expliquer que les deux versions ne concluent pas de la même façon ?""",
   r"""(a) La régression auxiliaire du test complet contient, outre la constante, les trois régresseurs, leurs trois carrés et leurs trois produits croisés, soit 9 régresseurs. La statistique vaut \(nR^2=100\times 0{,}15=15\). Comme \(15<16{,}92\), on ne rejette pas l'homoscédasticité au niveau de 5 %.

(b) La statistique vaut \(100\times 0{,}08=8\), à comparer à un \(\chi^2(2)\). Comme \(8>5{,}99\), on rejette l'homoscédasticité.

(c) Le test complet détecte toutes les formes d'hétéroscédasticité liées aux régresseurs, leurs carrés et leurs produits, mais il le paie de 9 degrés de liberté : son seuil est élevé, et il manque de puissance contre une forme précise. La version simplifiée concentre le test sur une seule direction, une variance qui dépend du niveau prédit de \(Y\), et elle est beaucoup plus puissante lorsque l'hétéroscédasticité a cette forme, fréquente en pratique. Ici, l'hétéroscédasticité est probable ; on utilise des erreurs-types robustes.""",
   'the full White test and its simplified version',
   r"""A model with three regressors \(X_1\), \(X_2\) and \(X_3\) is estimated on \(n=100\) observations.

(a) How many regressors does the auxiliary regression of the full White test have? It has an \(R^2\) of \(0.15\): conclude at the 5 % level, given that the quantile of order 95 % of a \(\chi^2(9)\) distribution is \(16.92\).

(b) The simplified version regresses the squared residuals on \(\widehat{Y}_i\) and \(\widehat{Y}_i^2\). Its \(R^2\) is \(0.08\): conclude, given that the quantile of order 95 % of a \(\chi^2(2)\) distribution is \(5.99\).

(c) How can it be explained that the two versions do not reach the same conclusion?""",
   r"""(a) Besides the constant, the auxiliary regression of the full test contains the three regressors, their three squares and their three cross products, that is 9 regressors. The statistic is \(nR^2=100\times 0.15=15\). Since \(15<16.92\), homoskedasticity is not rejected at the 5 % level.

(b) The statistic is \(100\times 0.08=8\), to be compared with a \(\chi^2(2)\). Since \(8>5.99\), homoskedasticity is rejected.

(c) The full test detects all forms of heteroskedasticity linked to the regressors, their squares and their products, but it pays for this with 9 degrees of freedom: its threshold is high, and it lacks power against a precise form. The simplified version focuses the test on a single direction, a variance that depends on the predicted level of \(Y\), and it is much more powerful when heteroskedasticity has this form, common in practice. Here, heteroskedasticity is likely; robust standard errors are used.""", 2)

# ---------------------------------------------------------------------------------------------- 4.4.4
ex('4.4.4', 'quand l’erreur-type robuste change la conclusion',
   r"""Un modèle estimé sur 400 observations donne une pente \(\widehat{b}=0{,}8\), avec une erreur-type usuelle de \(0{,}25\) et une erreur-type robuste de White de \(0{,}45\).

(a) Calculer les deux statistiques \(t\) de nullité de la pente. Conclure au niveau de 5 % dans chaque cas.

(b) Laquelle des deux conclusions retenir ? Pourquoi la pente estimée est-elle la même dans les deux cas ?

(c) Avec des données temporelles autocorrélées, on utilise l'estimateur de Newey-West. Une règle usuelle fixe le nombre de retards pris en compte à la partie entière de \(0{,}75n^{1/3}\). Le calculer pour \(n=100\). Que se passe-t-il si l'on prend trop peu de retards ?""",
   r"""(a) Avec l'erreur-type usuelle, \(t=0{,}8/0{,}25=3{,}2\) ; avec l'erreur-type robuste, \(t=0{,}8/0{,}45\approx 1{,}78\). Sur 400 observations, on compare au quantile de la loi normale, \(1{,}96\) : la pente est significative avec l'erreur-type usuelle, mais pas avec l'erreur-type robuste.

(b) Un écart aussi net entre les deux erreurs-types signale une hétéroscédasticité marquée, sous laquelle l'erreur-type usuelle est fausse ; ici, elle sous-estime l'incertitude de près de moitié. On retient donc la conclusion robuste : la pente n'est pas significativement différente de 0 au niveau de 5 %. L'estimation elle-même ne change pas, car l'hétéroscédasticité ne biaise pas les moindres carrés : seule la mesure de leur précision est corrigée.

(c) On a \(100^{1/3}\approx 4{,}64\), et \(0{,}75\times 4{,}64\approx 3{,}48\) : on prend 3 retards. Avec trop peu de retards, l'estimateur ignore une partie de l'autocorrélation des perturbations et sous-estime encore les erreurs-types, ce qui conduit à rejeter trop souvent la nullité des coefficients. Avec trop de retards, il devient imprécis. La règle cherche un compromis qui croît lentement avec \(n\).""",
   'when the robust standard error changes the conclusion',
   r"""A model estimated on 400 observations gives a slope \(\widehat{b}=0.8\), with a usual standard error of \(0.25\) and a White robust standard error of \(0.45\).

(a) Compute the two \(t\) statistics for the nullity of the slope. Conclude at the 5 % level in each case.

(b) Which of the two conclusions should be kept? Why is the estimated slope the same in both cases?

(c) With autocorrelated time data, the Newey-West estimator is used. A usual rule sets the number of lags taken into account to the integer part of \(0.75n^{1/3}\). Compute it for \(n=100\). What happens if too few lags are taken?""",
   r"""(a) With the usual standard error, \(t=0.8/0.25=3.2\); with the robust standard error, \(t=0.8/0.45\approx 1.78\). On 400 observations, the comparison is with the quantile of the normal distribution, \(1.96\): the slope is significant with the usual standard error, but not with the robust standard error.

(b) Such a clear gap between the two standard errors signals marked heteroskedasticity, under which the usual standard error is wrong; here, it underestimates the uncertainty by almost half. The robust conclusion is therefore kept: the slope is not significantly different from 0 at the 5 % level. The estimate itself does not change, because heteroskedasticity does not bias least squares: only the measure of their precision is corrected.

(c) We have \(100^{1/3}\approx 4.64\), and \(0.75\times 4.64\approx 3.48\): 3 lags are taken. With too few lags, the estimator ignores part of the autocorrelation of the disturbances and still underestimates the standard errors, which leads to rejecting the nullity of the coefficients too often. With too many lags, it becomes imprecise. The rule seeks a compromise that grows slowly with \(n\).""", 2)

# ---------------------------------------------------------------------------------------------- 4.5.1
ex('4.5.1', 'une relation cachée entre trois régresseurs',
   r"""La matrice des corrélations entre trois régresseurs est la suivante :
\[\textbf{R}=\begin{pmatrix}1&0&0{,}7\\0&1&0{,}7\\0{,}7&0{,}7&1\end{pmatrix}\]

(a) Selon les seuils usuels, l'une des corrélations deux à deux signale-t-elle une forte multicolinéarité ?

(b) Calculer le déterminant de \(\textbf{R}\). Que conclure ?

(c) Montrer que si \(X_3=X_1+X_2\), avec \(X_1\) et \(X_2\) non corrélés et de même variance, alors \(r_{13}=r_{23}=1/\sqrt{2}\approx 0{,}71\). Que montre cet exemple ?""",
   r"""(a) Non. La corrélation entre \(X_1\) et \(X_2\) est nulle, et les deux autres valent \(0{,}7\) : elles sont fortes, mais en dessous du seuil de \(0{,}8\) au-delà duquel on s'inquiète en général d'une multicolinéarité entre deux régresseurs.

(b) En développant selon la première ligne, on obtient :
\[\det\textbf{R}=1\times(1-0{,}49)-0+0{,}7\times(0-0{,}7)=0{,}51-0{,}49=0{,}02\]
Le déterminant, compris entre 0 et 1, vaut 1 pour des régresseurs non corrélés et 0 pour des régresseurs liés exactement. Une valeur de \(0{,}02\) signale une quasi-colinéarité forte entre les trois régresseurs pris ensemble.

(c) Si \(\text{\textbf{Var}}(X_1)=\text{\textbf{Var}}(X_2)=s^2\) et \(\text{\textbf{Cov}}(X_1,X_2)=0\), alors \(\text{\textbf{Var}}(X_3)=2s^2\) et \(\text{\textbf{Cov}}(X_1,X_3)=s^2\), d'où \(r_{13}=s^2/\sqrt{s^2\times 2s^2}=1/\sqrt{2}\), et de même pour \(r_{23}\). Une relation exacte entre trois variables peut donc ne produire que des corrélations deux à deux modérées. L'examen de la matrice des corrélations ne suffit pas : il faut des outils qui considèrent tous les régresseurs ensemble, comme le déterminant, les facteurs d'inflation de la variance ou l'indice de conditionnement.""",
   'a hidden relationship between three regressors',
   r"""The correlation matrix between three regressors is the following:
\[\textbf{R}=\begin{pmatrix}1&0&0.7\\0&1&0.7\\0.7&0.7&1\end{pmatrix}\]

(a) According to the usual thresholds, does any of the pairwise correlations signal strong multicollinearity?

(b) Compute the determinant of \(\textbf{R}\). What can be concluded?

(c) Show that if \(X_3=X_1+X_2\), with \(X_1\) and \(X_2\) uncorrelated and with the same variance, then \(r_{13}=r_{23}=1/\sqrt{2}\approx 0.71\). What does this example show?""",
   r"""(a) No. The correlation between \(X_1\) and \(X_2\) is zero, and the other two are \(0.7\): they are strong, but below the threshold of \(0.8\) beyond which multicollinearity between two regressors is generally a concern.

(b) Expanding along the first row:
\[\det\textbf{R}=1\times(1-0.49)-0+0.7\times(0-0.7)=0.51-0.49=0.02\]
The determinant, between 0 and 1, equals 1 for uncorrelated regressors and 0 for exactly related regressors. A value of \(0.02\) signals strong near collinearity between the three regressors taken together.

(c) If \(\text{\textbf{Var}}(X_1)=\text{\textbf{Var}}(X_2)=s^2\) and \(\text{\textbf{Cov}}(X_1,X_2)=0\), then \(\text{\textbf{Var}}(X_3)=2s^2\) and \(\text{\textbf{Cov}}(X_1,X_3)=s^2\), hence \(r_{13}=s^2/\sqrt{s^2\times 2s^2}=1/\sqrt{2}\), and likewise for \(r_{23}\). An exact relationship between three variables can therefore produce only moderate pairwise correlations. Examining the correlation matrix is not enough: tools that consider all the regressors together are needed, such as the determinant, the variance inflation factors or the condition index.""", 3)

# ---------------------------------------------------------------------------------------------- 4.5.2
ex('4.5.2', 'un test de Farrar-Glauber à trois régresseurs',
   r"""On reprend trois régresseurs dont la matrice des corrélations a pour déterminant \(D=0{,}02\), et l'on dispose de \(n=40\) observations. Le quantile d'ordre 95 % d'une loi \(\chi^2(3)\) vaut \(7{,}81\).

(a) Calculer la statistique de Farrar-Glauber \(-\left(n-1-\frac{2k+5}{6}\right)\ln D\) et son nombre de degrés de liberté, \(k(k-1)/2\). Conclure.

(b) Quelle est l'hypothèse nulle du test ? Que vaudrait la statistique si les régresseurs étaient non corrélés dans l'échantillon ?

(c) Avec \(n=1~000\) observations et \(D=0{,}9\), que donnerait le test ? Quelle limite cela montre-t-il ?""",
   r"""(a) Avec \(k=3\), on a \((2k+5)/6=11/6\approx 1{,}83\) et \(\ln(0{,}02)\approx -3{,}91\), d'où :
\[-\left(40-1-1{,}83\right)\times(-3{,}91)\approx 37{,}17\times 3{,}91\approx 145\]
à comparer au quantile d'une loi \(\chi^2\) à \(3\times 2/2=3\) degrés de liberté. Comme \(145>7{,}81\), on rejette très nettement l'hypothèse nulle.

(b) L'hypothèse nulle est l'orthogonalité des régresseurs, c'est-à-dire une matrice des corrélations égale à l'identité dans la population. Si les régresseurs étaient non corrélés dans l'échantillon, le déterminant vaudrait 1, son logarithme 0, et la statistique serait nulle.

(c) On a \(\ln(0{,}9)\approx -0{,}105\), et \((1~000-1-1{,}83)\times 0{,}105\approx 105\) : le test rejetterait encore très nettement l'orthogonalité, alors que \(D=0{,}9\) correspond à des régresseurs presque non corrélés. Sur un grand échantillon, le test détecte des corrélations minimes, sans conséquence sur la précision des estimateurs. Il répond à la question de l'orthogonalité, et non à celle qui intéresse l'économètre, l'ampleur de la multicolinéarité : on le complète par les facteurs d'inflation de la variance ou l'indice de conditionnement.""",
   'a Farrar-Glauber test with three regressors',
   r"""Consider three regressors whose correlation matrix has determinant \(D=0.02\), with \(n=40\) observations. The quantile of order 95 % of a \(\chi^2(3)\) distribution is \(7.81\).

(a) Compute the Farrar-Glauber statistic \(-\left(n-1-\frac{2k+5}{6}\right)\ln D\) and its number of degrees of freedom, \(k(k-1)/2\). Conclude.

(b) What is the null hypothesis of the test? What would the statistic be if the regressors were uncorrelated in the sample?

(c) With \(n=1~000\) observations and \(D=0.9\), what would the test give? Which limitation does this show?""",
   r"""(a) With \(k=3\), \((2k+5)/6=11/6\approx 1.83\) and \(\ln(0.02)\approx -3.91\), hence:
\[-\left(40-1-1.83\right)\times(-3.91)\approx 37.17\times 3.91\approx 145\]
to be compared with the quantile of a \(\chi^2\) distribution with \(3\times 2/2=3\) degrees of freedom. Since \(145>7.81\), the null hypothesis is very clearly rejected.

(b) The null hypothesis is the orthogonality of the regressors, that is a correlation matrix equal to the identity in the population. If the regressors were uncorrelated in the sample, the determinant would be 1, its logarithm 0, and the statistic would be zero.

(c) We have \(\ln(0.9)\approx -0.105\), and \((1~000-1-1.83)\times 0.105\approx 105\): the test would still very clearly reject orthogonality, whereas \(D=0.9\) corresponds to almost uncorrelated regressors. On a large sample, the test detects tiny correlations, with no consequence on the precision of the estimators. It answers the question of orthogonality, and not the one that interests the econometrician, the extent of multicollinearity: it is complemented by the variance inflation factors or the condition index.""", 2)

# ---------------------------------------------------------------------------------------------- 4.5.3
ex('4.5.3', 'valeurs propres et indice de conditionnement d’une relation cachée',
   r"""On reprend la matrice des corrélations de trois régresseurs :
\[\textbf{R}=\begin{pmatrix}1&0&0{,}7\\0&1&0{,}7\\0{,}7&0{,}7&1\end{pmatrix}\]

(a) Vérifier que \((1,-1,0)^T\) est un vecteur propre de \(\textbf{R}\), de valeur propre 1. Sachant que la trace de \(\textbf{R}\) vaut 3 et son déterminant \(0{,}02\), en déduire les deux autres valeurs propres.

(b) Calculer l'indice de conditionnement \(\eta=\sqrt{\lambda_{\max}/\lambda_{\min}}\) et l'interpréter avec les seuils de Belsley, Kuh et Welsch.

(c) Le vecteur propre associé à la plus petite valeur propre est proportionnel à \((1,1,-1{,}41)\). Quelle relation entre les régresseurs révèle-t-il ?""",
   r"""(a) On a \(\textbf{R}(1,-1,0)^T=(1-0,\,0-1,\,0{,}7-0{,}7)^T=(1,-1,0)^T\) : c'est bien un vecteur propre de valeur propre 1. Les deux autres valeurs propres \(\lambda_2\) et \(\lambda_3\) vérifient \(1+\lambda_2+\lambda_3=3\) et \(1\times\lambda_2\lambda_3=0{,}02\). Elles sont donc racines de \(\lambda^2-2\lambda+0{,}02=0\), soit \(\lambda=1\pm\sqrt{0{,}98}\), c'est-à-dire \(1{,}99\) et \(0{,}01\).

(b) On obtient :
\[\eta=\sqrt{\dfrac{1{,}99}{0{,}01005}}\approx\sqrt{198}\approx 14{,}1\]
L'indice est compris entre 10 et 30 : la multicolinéarité est moyenne selon Belsley, Kuh et Welsch. Une valeur propre aussi proche de 0 signale à elle seule une combinaison linéaire des régresseurs presque constante.

(c) Une valeur propre presque nulle signifie que la combinaison des régresseurs centrés réduits définie par le vecteur propre a une variance presque nulle : \(X_1^*+X_2^*-1{,}41X_3^*\approx 0\), où l'astérisque désigne les variables centrées réduites. Comme \(1{,}41\approx\sqrt{2}\), c'est la relation \(X_3^*\approx(X_1^*+X_2^*)/\sqrt{2}\), autrement dit \(X_3\approx X_1+X_2\) pour des variables de même variance. Les trois régresseurs sont impliqués, ce que la matrice des corrélations ne montrait pas.""",
   'eigenvalues and condition index of a hidden relationship',
   r"""Consider again the correlation matrix of three regressors:
\[\textbf{R}=\begin{pmatrix}1&0&0.7\\0&1&0.7\\0.7&0.7&1\end{pmatrix}\]

(a) Check that \((1,-1,0)^T\) is an eigenvector of \(\textbf{R}\), with eigenvalue 1. Given that the trace of \(\textbf{R}\) is 3 and its determinant \(0.02\), deduce the other two eigenvalues.

(b) Compute the condition index \(\eta=\sqrt{\lambda_{\max}/\lambda_{\min}}\) and interpret it with the Belsley, Kuh and Welsch thresholds.

(c) The eigenvector associated with the smallest eigenvalue is proportional to \((1,1,-1.41)\). Which relationship between the regressors does it reveal?""",
   r"""(a) We have \(\textbf{R}(1,-1,0)^T=(1-0,\,0-1,\,0.7-0.7)^T=(1,-1,0)^T\): it is indeed an eigenvector with eigenvalue 1. The other two eigenvalues \(\lambda_2\) and \(\lambda_3\) satisfy \(1+\lambda_2+\lambda_3=3\) and \(1\times\lambda_2\lambda_3=0.02\). They are therefore the roots of \(\lambda^2-2\lambda+0.02=0\), that is \(\lambda=1\pm\sqrt{0.98}\), or \(1.99\) and \(0.01\).

(b) This gives:
\[\eta=\sqrt{\dfrac{1.99}{0.01005}}\approx\sqrt{198}\approx 14.1\]
The index lies between 10 and 30: multicollinearity is moderate according to Belsley, Kuh and Welsch. An eigenvalue so close to 0 signals on its own an almost constant linear combination of the regressors.

(c) An almost zero eigenvalue means that the combination of the standardised regressors defined by the eigenvector has an almost zero variance: \(X_1^*+X_2^*-1.41X_3^*\approx 0\), where the asterisk denotes the standardised variables. Since \(1.41\approx\sqrt{2}\), this is the relationship \(X_3^*\approx(X_1^*+X_2^*)/\sqrt{2}\), in other words \(X_3\approx X_1+X_2\) for variables with the same variance. All three regressors are involved, which the correlation matrix did not show.""", 3)
