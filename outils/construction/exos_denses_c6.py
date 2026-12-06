"""Second exercice corrigé des pages du chapitre 6 d'économétrie, endogénéité et inférence asymptotique (décembre 2026).
Les identifiants de pages sont ceux du LaTeX (5.x), affichés 6.x sur le site."""
from exos_denses import ex

# ---------------------------------------------------------------------------------------------- 5.1.1
ex('5.1.1', 'erreur de mesure, ratio de fiabilité et correction du biais',
   r"""On étudie le modèle \(Y_i=a+bX^*_i+u_i\), où le régresseur \(X^*_i\) n'est observé qu'avec une erreur : on observe \(X_i=X^*_i+v_i\), où \(v_i\) est centrée, de variance \(\sigma_v^2\), et indépendante de \(X^*_i\) et de \(u_i\). On suppose \(b=2\), \(\text{\textbf{Var}}(X^*)=9\) et \(\sigma_v^2=3\).

(a) Montrer que l'estimateur des MCO de la régression de \(Y\) sur \(X\) converge vers \(\lambda b\), où \(\lambda:=\text{\textbf{Var}}(X^*)/\text{\textbf{Var}}(X)\) est le ratio de fiabilité de la mesure. Calculer \(\lambda\) et la limite.

(b) L'erreur de mesure porte maintenant sur la variable expliquée : on observe \(Y_i=Y^*_i+w_i\), avec \(w_i\) centrée, indépendante des autres variables, tandis que le régresseur est mesuré sans erreur. L'estimateur des MCO reste-t-il convergent ? Que perd-on ?

(c) Sur un échantillon, la variance empirique du régresseur observé vaut \(12{,}4\) et l'estimation des MCO \(\widehat{b}=1{,}47\). Des mesures répétées ont permis d'estimer \(\sigma_v^2=3\). Proposer une estimation corrigée de \(b\).""",
   r"""(a) On réécrit le modèle en fonction de la variable observée : \(Y_i=a+bX_i+(u_i-bv_i)\). La perturbation composite \(u_i-bv_i\) est corrélée au régresseur, puisque \(\text{\textbf{Cov}}(X_i,u_i-bv_i)=-b\sigma_v^2\neq 0\). La pente des MCO converge vers le rapport des moments théoriques :
\[\dfrac{\text{\textbf{Cov}}(X,Y)}{\text{\textbf{Var}}(X)}=\dfrac{b\,\text{\textbf{Var}}(X^*)}{\text{\textbf{Var}}(X^*)+\sigma_v^2}=\lambda b\]
Ici, \(\lambda=9/(9+3)=0{,}75\), et l'estimateur converge vers \(0{,}75\times 2=1{,}5\) au lieu de 2 : il sous-estime l'effet d'un quart. C'est le biais d'atténuation, toujours dirigé vers zéro, d'autant plus fort que la mesure est bruitée.

(b) Le modèle s'écrit alors \(Y_i=a+bX_i+(u_i+w_i)\). La nouvelle perturbation \(u_i+w_i\) reste non corrélée au régresseur : l'estimateur des MCO reste sans biais et convergent. On perd seulement de la précision, car la variance de la perturbation passe de \(\sigma^2\) à \(\sigma^2+\sigma_w^2\), ce qui élargit les intervalles de confiance. L'erreur de mesure n'est donc grave que lorsqu'elle affecte les régresseurs.

(c) Le ratio de fiabilité s'estime par \(\widehat{\lambda}=(12{,}4-3)/12{,}4\approx 0{,}758\), et l'estimateur corrigé vaut :
\[\widetilde{b}=\dfrac{\widehat{b}}{\widehat{\lambda}}=\dfrac{1{,}47}{0{,}758}\approx 1{,}94\]
Cette correction suppose connue la variance de l'erreur de mesure. Sans cette information, on recourt aux variables instrumentales, par exemple une seconde mesure indépendante de \(X^*\), dont l'erreur n'est pas corrélée à \(v_i\).""",
   'measurement error, reliability ratio and bias correction',
   r"""Consider the model \(Y_i=a+bX^*_i+u_i\), where the regressor \(X^*_i\) is only observed with an error: one observes \(X_i=X^*_i+v_i\), where \(v_i\) is centred, with variance \(\sigma_v^2\), and independent of \(X^*_i\) and \(u_i\). Assume \(b=2\), \(\text{\textbf{Var}}(X^*)=9\) and \(\sigma_v^2=3\).

(a) Show that the OLS estimator of the regression of \(Y\) on \(X\) converges to \(\lambda b\), where \(\lambda:=\text{\textbf{Var}}(X^*)/\text{\textbf{Var}}(X)\) is the reliability ratio of the measurement. Compute \(\lambda\) and the limit.

(b) The measurement error now affects the explained variable: one observes \(Y_i=Y^*_i+w_i\), with \(w_i\) centred and independent of the other variables, while the regressor is measured without error. Does the OLS estimator remain consistent? What is lost?

(c) On a sample, the empirical variance of the observed regressor is \(12.4\) and the OLS estimate is \(\widehat{b}=1.47\). Repeated measurements have made it possible to estimate \(\sigma_v^2=3\). Propose a corrected estimate of \(b\).""",
   r"""(a) The model is rewritten in terms of the observed variable: \(Y_i=a+bX_i+(u_i-bv_i)\). The composite disturbance \(u_i-bv_i\) is correlated with the regressor, since \(\text{\textbf{Cov}}(X_i,u_i-bv_i)=-b\sigma_v^2\neq 0\). The OLS slope converges to the ratio of the theoretical moments:
\[\dfrac{\text{\textbf{Cov}}(X,Y)}{\text{\textbf{Var}}(X)}=\dfrac{b\,\text{\textbf{Var}}(X^*)}{\text{\textbf{Var}}(X^*)+\sigma_v^2}=\lambda b\]
Here, \(\lambda=9/(9+3)=0.75\), and the estimator converges to \(0.75\times 2=1.5\) instead of 2: it underestimates the effect by a quarter. This is attenuation bias, always directed towards zero, and all the stronger as the measurement is noisy.

(b) The model then reads \(Y_i=a+bX_i+(u_i+w_i)\). The new disturbance \(u_i+w_i\) remains uncorrelated with the regressor: the OLS estimator remains unbiased and consistent. Only precision is lost, since the variance of the disturbance rises from \(\sigma^2\) to \(\sigma^2+\sigma_w^2\), which widens the confidence intervals. Measurement error is therefore serious only when it affects the regressors.

(c) The reliability ratio is estimated by \(\widehat{\lambda}=(12.4-3)/12.4\approx 0.758\), and the corrected estimator is:
\[\widetilde{b}=\dfrac{\widehat{b}}{\widehat{\lambda}}=\dfrac{1.47}{0.758}\approx 1.94\]
This correction assumes that the variance of the measurement error is known. Without this information, one turns to instrumental variables, for instance a second independent measurement of \(X^*\), whose error is uncorrelated with \(v_i\).""", 3)

# ---------------------------------------------------------------------------------------------- 5.1.2
ex('5.1.2', 'non-corrélation sans indépendance',
   r"""La variable \(X\) prend les valeurs \(-1\), 0 et 1 avec la même probabilité \(1/3\), et l'on pose \(Y=X^2\).

(a) Déterminer la loi de \(Y\), puis calculer \(\mathbb{E}[X]\), \(\mathbb{E}[Y]\) et \(\text{\textbf{Cov}}(X,Y)\).

(b) Les variables \(X\) et \(Y\) sont-elles indépendantes ? Calculer \(\mathbb{E}[Y\,|\,X]\) et \(\mathbb{E}[X\,|\,Y]\).

(c) On considère le modèle \(Y=a+bX+u\). Montrer que la meilleure approximation affine de \(Y\) par \(X\) a une pente nulle, et que la perturbation correspondante vérifie \(\text{\textbf{Cov}}(X,u)=0\) mais pas \(\mathbb{E}[u\,|\,X]=0\). Qu'en conclure sur la portée de chacune de ces deux hypothèses ?""",
   r"""(a) La variable \(Y\) vaut 1 lorsque \(X=\pm 1\), avec probabilité \(2/3\), et 0 lorsque \(X=0\), avec probabilité \(1/3\). On a donc \(\mathbb{E}[X]=(-1+0+1)/3=0\) et \(\mathbb{E}[Y]=2/3\). Comme \(XY=X^3\), il vient :
\[\text{\textbf{Cov}}(X,Y)=\mathbb{E}[X^3]-\mathbb{E}[X]\,\mathbb{E}[Y]=\dfrac{-1+0+1}{3}-0=0\]

(b) Elles ne sont pas indépendantes : on a par exemple \(\mathbb{P}(X=0,Y=1)=0\), alors que \(\mathbb{P}(X=0)\,\mathbb{P}(Y=1)=1/3\times 2/3=2/9\). La connaissance de \(X\) détermine même entièrement \(Y\) : \(\mathbb{E}[Y\,|\,X]=X^2\). En sens inverse, sachant \(Y=1\), la variable \(X\) vaut \(-1\) ou 1 avec la même probabilité, et sachant \(Y=0\) elle est nulle : \(\mathbb{E}[X\,|\,Y]=0\) dans les deux cas. La covariance ne mesure que la dépendance linéaire.

(c) La pente de la meilleure approximation affine vaut \(\text{\textbf{Cov}}(X,Y)/\text{\textbf{Var}}(X)=0\), et la constante \(\mathbb{E}[Y]=2/3\). La perturbation \(u=X^2-2/3\) vérifie \(\text{\textbf{Cov}}(X,u)=\text{\textbf{Cov}}(X,Y)=0\), mais \(\mathbb{E}[u\,|\,X]=X^2-2/3\), qui vaut \(1/3\) ou \(-2/3\) selon la valeur de \(X\). La non-corrélation suffit à la convergence des MCO vers les coefficients de la meilleure approximation affine ; seule l'hypothèse plus forte \(\mathbb{E}[u\,|\,X]=0\) garantit que cette approximation est l'espérance conditionnelle, c'est-à-dire que le modèle linéaire est bien spécifié. Ici, une régression de \(Y\) sur \(X\) conclurait à l'absence de lien, alors que \(Y\) est une fonction exacte de \(X\).""",
   'uncorrelated but not independent',
   r"""The variable \(X\) takes the values \(-1\), 0 and 1 with the same probability \(1/3\), and one sets \(Y=X^2\).

(a) Determine the distribution of \(Y\), then compute \(\mathbb{E}[X]\), \(\mathbb{E}[Y]\) and \(\text{\textbf{Cov}}(X,Y)\).

(b) Are \(X\) and \(Y\) independent? Compute \(\mathbb{E}[Y\,|\,X]\) and \(\mathbb{E}[X\,|\,Y]\).

(c) Consider the model \(Y=a+bX+u\). Show that the best affine approximation of \(Y\) by \(X\) has a zero slope, and that the corresponding disturbance satisfies \(\text{\textbf{Cov}}(X,u)=0\) but not \(\mathbb{E}[u\,|\,X]=0\). What does this say about the scope of each of these two assumptions?""",
   r"""(a) The variable \(Y\) equals 1 when \(X=\pm 1\), with probability \(2/3\), and 0 when \(X=0\), with probability \(1/3\). Hence \(\mathbb{E}[X]=(-1+0+1)/3=0\) and \(\mathbb{E}[Y]=2/3\). Since \(XY=X^3\), we get:
\[\text{\textbf{Cov}}(X,Y)=\mathbb{E}[X^3]-\mathbb{E}[X]\,\mathbb{E}[Y]=\dfrac{-1+0+1}{3}-0=0\]

(b) They are not independent: for instance \(\mathbb{P}(X=0,Y=1)=0\), whereas \(\mathbb{P}(X=0)\,\mathbb{P}(Y=1)=1/3\times 2/3=2/9\). Knowing \(X\) even determines \(Y\) entirely: \(\mathbb{E}[Y\,|\,X]=X^2\). Conversely, given \(Y=1\), the variable \(X\) equals \(-1\) or 1 with the same probability, and given \(Y=0\) it is zero: \(\mathbb{E}[X\,|\,Y]=0\) in both cases. Covariance only measures linear dependence.

(c) The slope of the best affine approximation is \(\text{\textbf{Cov}}(X,Y)/\text{\textbf{Var}}(X)=0\), and the constant is \(\mathbb{E}[Y]=2/3\). The disturbance \(u=X^2-2/3\) satisfies \(\text{\textbf{Cov}}(X,u)=\text{\textbf{Cov}}(X,Y)=0\), but \(\mathbb{E}[u\,|\,X]=X^2-2/3\), which equals \(1/3\) or \(-2/3\) depending on the value of \(X\). Zero correlation is enough for OLS to converge to the coefficients of the best affine approximation; only the stronger assumption \(\mathbb{E}[u\,|\,X]=0\) guarantees that this approximation is the conditional expectation, that is, that the linear model is correctly specified. Here, a regression of \(Y\) on \(X\) would conclude that there is no relationship, whereas \(Y\) is an exact function of \(X\).""", 2)

# ---------------------------------------------------------------------------------------------- 5.1.3
ex('5.1.3', 'l’espérance conditionnelle, meilleure prévision',
   r"""La variable \(X\) prend les valeurs 1, 2 et 3 avec la même probabilité. Sachant \(X\), la variable \(Y\) a pour espérance \(\mathbb{E}[Y\,|\,X]=X^2\) et pour variance \(\text{\textbf{Var}}(Y\,|\,X)=X\).

(a) Calculer \(\mathbb{E}[Y]\) par la formule de l'espérance totale, puis \(\text{\textbf{Var}}(Y)\) par la formule de la variance totale.

(b) Quelle est l'erreur quadratique moyenne de la prévision de \(Y\) par \(\mathbb{E}[Y\,|\,X]\) ? Quelle part de la variance de \(Y\) cette prévision explique-t-elle ?

(c) Calculer la meilleure prévision affine de \(Y\) par \(X\), \(\alpha+\beta X\) avec \(\beta=\text{\textbf{Cov}}(X,Y)/\text{\textbf{Var}}(X)\), puis son erreur quadratique moyenne. Comparer et commenter.""",
   r"""(a) Par la formule de l'espérance totale, \(\mathbb{E}[Y]=\mathbb{E}[X^2]=(1+4+9)/3=14/3\approx 4{,}667\). La variance totale se décompose en variance expliquée et variance résiduelle :
\[\text{\textbf{Var}}(Y)=\text{\textbf{Var}}\left(\mathbb{E}[Y\,|\,X]\right)+\mathbb{E}\left[\text{\textbf{Var}}(Y\,|\,X)\right]=\left(\dfrac{98}{3}-\dfrac{196}{9}\right)+2=\dfrac{98}{9}+2\approx 12{,}889\]
puisque \(\mathbb{E}[X^4]=(1+16+81)/3=98/3\) et \(\mathbb{E}[X]=2\).

(b) L'erreur de prévision \(Y-\mathbb{E}[Y\,|\,X]\) a pour carré moyen \(\mathbb{E}[\text{\textbf{Var}}(Y\,|\,X)]=2\). La prévision explique donc la part \((98/9)/12{,}889\approx 0{,}845\) de la variance de \(Y\). Aucune fonction de \(X\) ne fait mieux : l'espérance conditionnelle minimise l'erreur quadratique moyenne parmi toutes les prévisions fondées sur \(X\).

(c) On a \(\text{\textbf{Var}}(X)=2/3\) et \(\text{\textbf{Cov}}(X,Y)=\text{\textbf{Cov}}(X,X^2)=\mathbb{E}[X^3]-\mathbb{E}[X]\,\mathbb{E}[X^2]=12-28/3=8/3\), d'où \(\beta=4\) et \(\alpha=14/3-4\times 2=-10/3\). Les prévisions affines valent \(2/3\), \(14/3\) et \(26/3\) pour \(X=1\), 2 et 3, contre 1, 4 et 9 pour l'espérance conditionnelle. Les écarts entre les deux valent \(1/3\), \(-2/3\) et \(1/3\), de carré moyen \(2/9\approx 0{,}222\), d'où une erreur quadratique moyenne de \(2+0{,}222=2{,}222\) et une part expliquée de \(0{,}828\). La droite fait presque aussi bien que la parabole, mais pas tout à fait : la régression linéaire estime la meilleure approximation affine de l'espérance conditionnelle, qui ne coïncide avec elle que si cette dernière est affine.""",
   'conditional expectation, the best prediction',
   r"""The variable \(X\) takes the values 1, 2 and 3 with the same probability. Given \(X\), the variable \(Y\) has expectation \(\mathbb{E}[Y\,|\,X]=X^2\) and variance \(\text{\textbf{Var}}(Y\,|\,X)=X\).

(a) Compute \(\mathbb{E}[Y]\) with the law of total expectation, then \(\text{\textbf{Var}}(Y)\) with the law of total variance.

(b) What is the mean squared error of the prediction of \(Y\) by \(\mathbb{E}[Y\,|\,X]\)? What share of the variance of \(Y\) does this prediction explain?

(c) Compute the best affine prediction of \(Y\) by \(X\), \(\alpha+\beta X\) with \(\beta=\text{\textbf{Cov}}(X,Y)/\text{\textbf{Var}}(X)\), then its mean squared error. Compare and comment.""",
   r"""(a) By the law of total expectation, \(\mathbb{E}[Y]=\mathbb{E}[X^2]=(1+4+9)/3=14/3\approx 4.667\). The total variance splits into explained variance and residual variance:
\[\text{\textbf{Var}}(Y)=\text{\textbf{Var}}\left(\mathbb{E}[Y\,|\,X]\right)+\mathbb{E}\left[\text{\textbf{Var}}(Y\,|\,X)\right]=\left(\dfrac{98}{3}-\dfrac{196}{9}\right)+2=\dfrac{98}{9}+2\approx 12.889\]
since \(\mathbb{E}[X^4]=(1+16+81)/3=98/3\) and \(\mathbb{E}[X]=2\).

(b) The prediction error \(Y-\mathbb{E}[Y\,|\,X]\) has mean square \(\mathbb{E}[\text{\textbf{Var}}(Y\,|\,X)]=2\). The prediction therefore explains the share \((98/9)/12.889\approx 0.845\) of the variance of \(Y\). No function of \(X\) does better: the conditional expectation minimises the mean squared error among all predictions based on \(X\).

(c) We have \(\text{\textbf{Var}}(X)=2/3\) and \(\text{\textbf{Cov}}(X,Y)=\text{\textbf{Cov}}(X,X^2)=\mathbb{E}[X^3]-\mathbb{E}[X]\,\mathbb{E}[X^2]=12-28/3=8/3\), hence \(\beta=4\) and \(\alpha=14/3-4\times 2=-10/3\). The affine predictions are \(2/3\), \(14/3\) and \(26/3\) for \(X=1\), 2 and 3, against 1, 4 and 9 for the conditional expectation. The gaps between the two are \(1/3\), \(-2/3\) and \(1/3\), with mean square \(2/9\approx 0.222\), hence a mean squared error of \(2+0.222=2.222\) and an explained share of \(0.828\). The line does almost as well as the parabola, but not quite: linear regression estimates the best affine approximation of the conditional expectation, which coincides with it only if the latter is affine.""", 3)

# ---------------------------------------------------------------------------------------------- 5.1.4
ex('5.1.4', 'variable dépendante retardée et perturbations autocorrélées',
   r"""On considère le modèle dynamique \(Y_t=\rho Y_{t-1}+u_t\), avec \(|\rho|<1\), estimé par les MCO sur une longue série stationnaire.

(a) On suppose les \(u_t\) indépendantes, centrées, de variance \(\sigma^2\). Le régresseur \(Y_{t-1}\) est-il exogène au sens où \(\mathbb{E}[u_t\,|\,Y_{t-1}]=0\) ? Au sens strict, c'est-à-dire non corrélé aux perturbations de toutes les dates ? Que peut-on dire du biais et de la convergence de l'estimateur des MCO ?

(b) On suppose désormais \(u_t=\varphi u_{t-1}+\varepsilon_t\), où les \(\varepsilon_t\) sont indépendantes, centrées, et \(\text{\textbf{Var}}(u_t)=\sigma_u^2\). Montrer que \(\text{\textbf{Cov}}(Y_{t-1},u_t)=\varphi\sigma_u^2/(1-\rho\varphi)\).

(c) On admet que \(\text{\textbf{Var}}(Y_t)=\sigma_u^2(1+\rho\varphi)/\left((1-\rho^2)(1-\rho\varphi)\right)\). Avec \(\rho=\varphi=0{,}5\) et \(\sigma_u^2=1\), calculer la limite en probabilité de l'estimateur des MCO de \(\rho\). Conclure.""",
   r"""(a) La variable \(Y_{t-1}\) ne dépend que de \(u_{t-1},u_{t-2},\ldots\), qui sont indépendantes de \(u_t\) : on a bien \(\mathbb{E}[u_t\,|\,Y_{t-1}]=0\), l'exogénéité contemporaine. En revanche, le régresseur de la date \(t+1\), \(Y_t\), dépend de \(u_t\) : le régresseur n'est pas strictement exogène. L'estimateur des MCO est donc biaisé en échantillon fini, le calcul de son espérance faisant intervenir les perturbations passées et futures, mais il reste convergent, puisque le régresseur n'est pas corrélé à la perturbation de la même date.

(b) On note \(c:=\text{\textbf{Cov}}(Y_t,u_t)\), qui ne dépend pas de \(t\) par stationnarité. Comme \(\varepsilon_t\) est indépendante du passé, il vient \(\text{\textbf{Cov}}(Y_{t-1},u_t)=\text{\textbf{Cov}}(Y_{t-1},\varphi u_{t-1}+\varepsilon_t)=\varphi c\). Par ailleurs :
\[c=\text{\textbf{Cov}}(\rho Y_{t-1}+u_t,u_t)=\rho\varphi c+\sigma_u^2\]
d'où \(c=\sigma_u^2/(1-\rho\varphi)\) et \(\text{\textbf{Cov}}(Y_{t-1},u_t)=\varphi\sigma_u^2/(1-\rho\varphi)\).

(c) Avec les valeurs données, \(\text{\textbf{Cov}}(Y_{t-1},u_t)=0{,}5/0{,}75\approx 0{,}667\) et \(\text{\textbf{Var}}(Y_t)=1{,}25/(0{,}75\times 0{,}75)\approx 2{,}222\). L'estimateur des MCO converge vers :
\[\rho+\dfrac{\text{\textbf{Cov}}(Y_{t-1},u_t)}{\text{\textbf{Var}}(Y_{t-1})}=0{,}5+\dfrac{0{,}667}{2{,}222}=0{,}8\]
L'autocorrélation des perturbations rend le régresseur retardé endogène : l'estimateur est non convergent et surestime ici fortement la persistance. Dans un modèle dynamique, un test d'autocorrélation des résidus n'est donc pas une formalité : il conditionne la validité même des estimations. Le test de Durbin-Watson est d'ailleurs biaisé dans ce cadre, et l'on lui préfère celui de Breusch-Godfrey.""",
   'lagged dependent variable and autocorrelated disturbances',
   r"""Consider the dynamic model \(Y_t=\rho Y_{t-1}+u_t\), with \(|\rho|<1\), estimated by OLS on a long stationary series.

(a) Assume the \(u_t\) are independent, centred, with variance \(\sigma^2\). Is the regressor \(Y_{t-1}\) exogenous in the sense that \(\mathbb{E}[u_t\,|\,Y_{t-1}]=0\)? In the strict sense, that is, uncorrelated with the disturbances of all dates? What can be said about the bias and the consistency of the OLS estimator?

(b) Assume now that \(u_t=\varphi u_{t-1}+\varepsilon_t\), where the \(\varepsilon_t\) are independent and centred, and \(\text{\textbf{Var}}(u_t)=\sigma_u^2\). Show that \(\text{\textbf{Cov}}(Y_{t-1},u_t)=\varphi\sigma_u^2/(1-\rho\varphi)\).

(c) Take for granted that \(\text{\textbf{Var}}(Y_t)=\sigma_u^2(1+\rho\varphi)/\left((1-\rho^2)(1-\rho\varphi)\right)\). With \(\rho=\varphi=0.5\) and \(\sigma_u^2=1\), compute the probability limit of the OLS estimator of \(\rho\). Conclude.""",
   r"""(a) The variable \(Y_{t-1}\) depends only on \(u_{t-1},u_{t-2},\ldots\), which are independent of \(u_t\): we do have \(\mathbb{E}[u_t\,|\,Y_{t-1}]=0\), contemporaneous exogeneity. On the other hand, the regressor at date \(t+1\), \(Y_t\), depends on \(u_t\): the regressor is not strictly exogenous. The OLS estimator is therefore biased in finite samples, since computing its expectation involves past and future disturbances, but it remains consistent, because the regressor is uncorrelated with the disturbance of the same date.

(b) Let \(c:=\text{\textbf{Cov}}(Y_t,u_t)\), which does not depend on \(t\) by stationarity. Since \(\varepsilon_t\) is independent of the past, \(\text{\textbf{Cov}}(Y_{t-1},u_t)=\text{\textbf{Cov}}(Y_{t-1},\varphi u_{t-1}+\varepsilon_t)=\varphi c\). Moreover:
\[c=\text{\textbf{Cov}}(\rho Y_{t-1}+u_t,u_t)=\rho\varphi c+\sigma_u^2\]
hence \(c=\sigma_u^2/(1-\rho\varphi)\) and \(\text{\textbf{Cov}}(Y_{t-1},u_t)=\varphi\sigma_u^2/(1-\rho\varphi)\).

(c) With the given values, \(\text{\textbf{Cov}}(Y_{t-1},u_t)=0.5/0.75\approx 0.667\) and \(\text{\textbf{Var}}(Y_t)=1.25/(0.75\times 0.75)\approx 2.222\). The OLS estimator converges to:
\[\rho+\dfrac{\text{\textbf{Cov}}(Y_{t-1},u_t)}{\text{\textbf{Var}}(Y_{t-1})}=0.5+\dfrac{0.667}{2.222}=0.8\]
Autocorrelation of the disturbances makes the lagged regressor endogenous: the estimator is inconsistent and here strongly overstates persistence. In a dynamic model, a test for residual autocorrelation is therefore not a formality: the very validity of the estimates depends on it. The Durbin-Watson test is moreover biased in this setting, and the Breusch-Godfrey test is preferred.""", 3)

# ---------------------------------------------------------------------------------------------- 5.2.1
ex('5.2.1', 'un estimateur biaisé mais convergent, et plus précis',
   r"""Dans un modèle linéaire à \(K=3\) coefficients, estimé sur \(n=50\) observations, les perturbations sont gaussiennes de variance \(\sigma^2=10\). On rappelle que \(\text{SCR}/\sigma^2\) suit alors une loi du \(\chi^2\) à \(n-K\) degrés de liberté, d'espérance \(n-K\) et de variance \(2(n-K)\). On compare l'estimateur sans biais \(\widehat{\sigma^2}=\text{SCR}/(n-K)\) et l'estimateur \(\widetilde{\sigma^2}=\text{SCR}/n\).

(a) Calculer le biais de \(\widetilde{\sigma^2}\). Montrer qu'il tend vers zéro quand \(n\) tend vers l'infini.

(b) Calculer les variances des deux estimateurs. Montrer que \(\widetilde{\sigma^2}\) est convergent.

(c) Comparer les erreurs quadratiques moyennes, égales à la variance augmentée du carré du biais. Quel estimateur est le plus précis ? Pourquoi le cours retient-il pourtant \(\widehat{\sigma^2}\) ?""",
   r"""(a) On a \(\mathbb{E}[\widetilde{\sigma^2}]=(n-K)\sigma^2/n\), d'où un biais de \(-K\sigma^2/n=-3\times 10/50=-0{,}6\). L'estimateur sous-estime en moyenne la variance, car les résidus sont plus petits que les perturbations : les MCO ajustent la droite au mieux sur l'échantillon. Le biais, en \(1/n\), tend vers zéro.

(b) La variance de \(\text{SCR}\) vaut \(2(n-K)\sigma^4\), d'où :
\[\text{\textbf{Var}}\left(\widehat{\sigma^2}\right)=\dfrac{2\sigma^4}{n-K}=\dfrac{200}{47}\approx 4{,}26\qquad\text{\textbf{Var}}\left(\widetilde{\sigma^2}\right)=\dfrac{2(n-K)\sigma^4}{n^2}=\dfrac{2\times 47\times 100}{2\,500}=3{,}76\]
Le biais et la variance de \(\widetilde{\sigma^2}\) tendant vers zéro, son erreur quadratique moyenne tend vers zéro, ce qui entraîne, par l'inégalité de Markov, la convergence en probabilité vers \(\sigma^2\).

(c) L'erreur quadratique moyenne de \(\widetilde{\sigma^2}\) vaut \(3{,}76+0{,}6^2=4{,}12\), celle de \(\widehat{\sigma^2}\) vaut \(4{,}26\) : l'estimateur biaisé est ici le plus précis. L'absence de biais n'est donc pas une fin en soi. Le cours retient \(\widehat{\sigma^2}\) parce que c'est lui qui intervient dans la statistique de Student : le quotient \((n-K)\widehat{\sigma^2}/\sigma^2\) suit exactement une loi du \(\chi^2(n-K)\), ce qui fonde l'inférence exacte. Asymptotiquement, les deux estimateurs sont équivalents, leur rapport \(n/(n-K)\) tendant vers 1.""",
   'a biased but consistent, and more precise, estimator',
   r"""In a linear model with \(K=3\) coefficients, estimated on \(n=50\) observations, the disturbances are Gaussian with variance \(\sigma^2=10\). Recall that \(\text{RSS}/\sigma^2\) then follows a \(\chi^2\) distribution with \(n-K\) degrees of freedom, with expectation \(n-K\) and variance \(2(n-K)\). The unbiased estimator \(\widehat{\sigma^2}=\text{RSS}/(n-K)\) is compared with the estimator \(\widetilde{\sigma^2}=\text{RSS}/n\).

(a) Compute the bias of \(\widetilde{\sigma^2}\). Show that it tends to zero as \(n\) tends to infinity.

(b) Compute the variances of the two estimators. Show that \(\widetilde{\sigma^2}\) is consistent.

(c) Compare the mean squared errors, equal to the variance plus the squared bias. Which estimator is more precise? Why does the course nevertheless use \(\widehat{\sigma^2}\)?""",
   r"""(a) We have \(\mathbb{E}[\widetilde{\sigma^2}]=(n-K)\sigma^2/n\), hence a bias of \(-K\sigma^2/n=-3\times 10/50=-0.6\). The estimator underestimates the variance on average, because the residuals are smaller than the disturbances: OLS fits the line as well as possible to the sample. The bias, of order \(1/n\), tends to zero.

(b) The variance of \(\text{RSS}\) is \(2(n-K)\sigma^4\), hence:
\[\text{\textbf{Var}}\left(\widehat{\sigma^2}\right)=\dfrac{2\sigma^4}{n-K}=\dfrac{200}{47}\approx 4.26\qquad\text{\textbf{Var}}\left(\widetilde{\sigma^2}\right)=\dfrac{2(n-K)\sigma^4}{n^2}=\dfrac{2\times 47\times 100}{2\,500}=3.76\]
Since the bias and the variance of \(\widetilde{\sigma^2}\) tend to zero, its mean squared error tends to zero, which implies, by Markov's inequality, convergence in probability to \(\sigma^2\).

(c) The mean squared error of \(\widetilde{\sigma^2}\) is \(3.76+0.6^2=4.12\), that of \(\widehat{\sigma^2}\) is \(4.26\): the biased estimator is more precise here. Unbiasedness is therefore not an end in itself. The course uses \(\widehat{\sigma^2}\) because it is the one that appears in the Student statistic: the ratio \((n-K)\widehat{\sigma^2}/\sigma^2\) follows exactly a \(\chi^2(n-K)\) distribution, which underpins exact inference. Asymptotically, the two estimators are equivalent, since their ratio \(n/(n-K)\) tends to 1.""", 3)

# ---------------------------------------------------------------------------------------------- 5.2.2b
ex('5.2.2b', 'instrument binaire et estimateur de Wald',
   r"""Pour estimer le rendement d'une année d'études, \(\ln W_i=a+bS_i+u_i\), on utilise comme instrument une variable binaire \(Z_i\), qui vaut 1 si l'individu habitait près d'une université, et 0 sinon. On observe :
- Pour \(Z=1\) : durée moyenne des études \(13{,}2\) ans, logarithme moyen du salaire \(2{,}95\).
- Pour \(Z=0\) : durée moyenne des études \(12{,}8\) ans, logarithme moyen du salaire \(2{,}91\).

(a) Montrer que, pour un instrument binaire, l'estimateur des variables instrumentales s'écrit comme un rapport de différences de moyennes, puis le calculer.

(b) L'estimateur des MCO vaut \(0{,}07\). Proposer une explication de l'écart entre les deux estimations.

(c) Quelles conditions l'instrument doit-il remplir ? Discuter leur plausibilité ici.""",
   r"""(a) Avec un instrument binaire, \(\text{\textbf{Cov}}(Z,Y)=p(1-p)(\overline{\textbf{Y}}_1-\overline{\textbf{Y}}_0)\), où \(p\) est la proportion d'individus tels que \(Z=1\), et de même pour \(S\). Le facteur \(p(1-p)\) se simplifie dans le rapport des covariances :
\[\widehat{b}_{\text{VI}}=\dfrac{\overline{\ln \textbf{W}}_1-\overline{\ln \textbf{W}}_0}{\overline{\textbf{S}}_1-\overline{\textbf{S}}_0}=\dfrac{2{,}95-2{,}91}{13{,}2-12{,}8}=\dfrac{0{,}04}{0{,}4}=0{,}10\]
C'est l'estimateur de Wald : l'écart de salaire dû à l'instrument, rapporté à l'écart d'études qu'il provoque. Une année d'études supplémentaire augmenterait le salaire d'environ 10 %.

(b) L'estimation par variables instrumentales dépasse celle des MCO. Une explication est l'erreur de mesure sur la durée des études, qui atténue l'estimateur des MCO. Une autre est que l'instrument mesure l'effet pour les individus dont la décision d'étudier dépend de la proximité d'une université, souvent issus de milieux modestes, pour lesquels le rendement d'une année d'études peut être plus élevé que la moyenne. Le biais d'aptitude, qui gonflerait l'estimateur des MCO, est donc dominé ici.

(c) L'instrument doit être pertinent, c'est-à-dire corrélé à la durée des études : l'écart de \(0{,}4\) an est faible, ce qui rend l'estimation imprécise, et il faut vérifier par la régression de première étape qu'il est significatif. Il doit aussi être exogène : la proximité d'une université ne doit affecter le salaire que par les études. Cette condition est discutable, car les villes universitaires offrent aussi des emplois mieux rémunérés ; on la rend plus plausible en contrôlant la région et le caractère urbain du lieu de résidence.""",
   'binary instrument and the Wald estimator',
   r"""To estimate the return to a year of schooling, \(\ln W_i=a+bS_i+u_i\), a binary variable \(Z_i\) is used as an instrument, equal to 1 if the individual lived near a university, and 0 otherwise. One observes:
- For \(Z=1\): mean years of schooling \(13.2\), mean log wage \(2.95\).
- For \(Z=0\): mean years of schooling \(12.8\), mean log wage \(2.91\).

(a) Show that, for a binary instrument, the instrumental variables estimator can be written as a ratio of differences in means, then compute it.

(b) The OLS estimate is \(0.07\). Suggest an explanation for the gap between the two estimates.

(c) Which conditions must the instrument satisfy? Discuss their plausibility here.""",
   r"""(a) With a binary instrument, \(\text{\textbf{Cov}}(Z,Y)=p(1-p)(\overline{\textbf{Y}}_1-\overline{\textbf{Y}}_0)\), where \(p\) is the proportion of individuals with \(Z=1\), and likewise for \(S\). The factor \(p(1-p)\) cancels in the ratio of covariances:
\[\widehat{b}_{\text{IV}}=\dfrac{\overline{\ln \textbf{W}}_1-\overline{\ln \textbf{W}}_0}{\overline{\textbf{S}}_1-\overline{\textbf{S}}_0}=\dfrac{2.95-2.91}{13.2-12.8}=\dfrac{0.04}{0.4}=0.10\]
This is the Wald estimator: the wage gap due to the instrument, divided by the schooling gap it causes. An additional year of schooling would raise wages by about 10%.

(b) The instrumental variables estimate exceeds the OLS one. One explanation is measurement error in years of schooling, which attenuates the OLS estimator. Another is that the instrument measures the effect for individuals whose decision to study depends on the proximity of a university, often from modest backgrounds, for whom the return to a year of schooling may be higher than average. The ability bias, which would inflate the OLS estimator, is therefore dominated here.

(c) The instrument must be relevant, that is, correlated with schooling: the gap of \(0.4\) year is small, which makes the estimate imprecise, and the first-stage regression must be used to check that it is significant. It must also be exogenous: the proximity of a university must affect wages only through schooling. This condition is debatable, since university towns also offer better-paid jobs; it becomes more plausible when the region and the urban character of the place of residence are controlled for.""", 2)

# ---------------------------------------------------------------------------------------------- 5.2.2c
ex('5.2.2c', 'doubles moindres carrés avec deux instruments',
   r"""Dans le modèle \(Y_i=bX_i+u_i\), sur données centrées et un grand échantillon, le régresseur \(X\) est endogène. On dispose de deux instruments \(Z_1\) et \(Z_2\), non corrélés entre eux et de variance 1. Les covariances empiriques valent \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z}_1,\textbf{X})=0{,}6\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z}_2,\textbf{X})=0{,}3\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z}_1,\textbf{Y})=1{,}2\) et \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z}_2,\textbf{Y})=0{,}9\).

(a) Calculer les deux estimateurs des variables instrumentales qui utilisent chacun un seul instrument.

(b) Effectuer la première étape des doubles moindres carrés, la régression de \(X\) sur \(Z_1\) et \(Z_2\), puis la seconde, et calculer l'estimateur des doubles moindres carrés.

(c) Montrer que cet estimateur est une moyenne pondérée des deux estimateurs de la question (a), et interpréter les poids. Que suggère l'écart entre les deux estimations de la question (a) ?""",
   r"""(a) Avec le seul instrument \(Z_1\), l'estimateur vaut \(1{,}2/0{,}6=2\) ; avec le seul instrument \(Z_2\), il vaut \(0{,}9/0{,}3=3\).

(b) Les instruments étant orthogonaux et de variance 1, les coefficients de la première étape sont les covariances : \(\widehat{X}=0{,}6\,Z_1+0{,}3\,Z_2\). La seconde étape régresse \(Y\) sur \(\widehat{X}\), d'où :
\[\widehat{b}_{\text{2SLS}}=\dfrac{\widetilde{\text{\textbf{Cov}}}(\widehat{\textbf{X}},\textbf{Y})}{\widetilde{\text{\textbf{Var}}}(\widehat{\textbf{X}})}=\dfrac{0{,}6\times 1{,}2+0{,}3\times 0{,}9}{0{,}6^2+0{,}3^2}=\dfrac{0{,}99}{0{,}45}=2{,}2\]

(c) On peut écrire le numérateur \(0{,}36\times 2+0{,}09\times 3\), d'où :
\[\widehat{b}_{\text{2SLS}}=\dfrac{0{,}36}{0{,}45}\times 2+\dfrac{0{,}09}{0{,}45}\times 3=0{,}8\times 2+0{,}2\times 3=2{,}2\]
Le poids de chaque instrument est proportionnel au carré de sa covariance avec le régresseur, c'est-à-dire à la part de la variance de \(X\) qu'il explique : les doubles moindres carrés font confiance à l'instrument le plus pertinent. L'écart entre 2 et 3 est une alerte : si les deux instruments étaient valides, les deux estimateurs convergeraient vers la même valeur. C'est l'idée du test de suridentification de Sargan, possible dès qu'on dispose de plus d'instruments que de régresseurs endogènes ; il ne dit pas lequel des deux instruments est invalide.""",
   'two-stage least squares with two instruments',
   r"""In the model \(Y_i=bX_i+u_i\), on centred data and a large sample, the regressor \(X\) is endogenous. Two instruments \(Z_1\) and \(Z_2\) are available, uncorrelated with each other and with variance 1. The empirical covariances are \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z}_1,\textbf{X})=0.6\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z}_2,\textbf{X})=0.3\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z}_1,\textbf{Y})=1.2\) and \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z}_2,\textbf{Y})=0.9\).

(a) Compute the two instrumental variables estimators that each use a single instrument.

(b) Carry out the first stage of two-stage least squares, the regression of \(X\) on \(Z_1\) and \(Z_2\), then the second, and compute the two-stage least squares estimator.

(c) Show that this estimator is a weighted average of the two estimators of question (a), and interpret the weights. What does the gap between the two estimates of question (a) suggest?""",
   r"""(a) With the instrument \(Z_1\) alone, the estimator is \(1.2/0.6=2\); with the instrument \(Z_2\) alone, it is \(0.9/0.3=3\).

(b) Since the instruments are orthogonal with variance 1, the first-stage coefficients are the covariances: \(\widehat{X}=0.6\,Z_1+0.3\,Z_2\). The second stage regresses \(Y\) on \(\widehat{X}\), hence:
\[\widehat{b}_{\text{2SLS}}=\dfrac{\widetilde{\text{\textbf{Cov}}}(\widehat{\textbf{X}},\textbf{Y})}{\widetilde{\text{\textbf{Var}}}(\widehat{\textbf{X}})}=\dfrac{0.6\times 1.2+0.3\times 0.9}{0.6^2+0.3^2}=\dfrac{0.99}{0.45}=2.2\]

(c) The numerator can be written \(0.36\times 2+0.09\times 3\), hence:
\[\widehat{b}_{\text{2SLS}}=\dfrac{0.36}{0.45}\times 2+\dfrac{0.09}{0.45}\times 3=0.8\times 2+0.2\times 3=2.2\]
The weight of each instrument is proportional to the square of its covariance with the regressor, that is, to the share of the variance of \(X\) that it explains: two-stage least squares trusts the more relevant instrument. The gap between 2 and 3 is a warning: if both instruments were valid, the two estimators would converge to the same value. This is the idea of the Sargan overidentification test, available as soon as there are more instruments than endogenous regressors; it does not say which of the two instruments is invalid.""", 3)

# ---------------------------------------------------------------------------------------------- 5.2.3
ex('5.2.3', 'le multiplicateur keynésien et le biais de simultanéité',
   r"""On reprend le modèle \(C_t=c_0+c_1Y_t+u_t\), \(Y_t=C_t+I_t\), où l'investissement \(I_t\) est exogène, de variance \(\sigma_I^2\), et \(u_t\) une perturbation de variance \(\sigma_u^2\), indépendante de \(I_t\).

(a) Exprimer \(Y_t\) en fonction de \(I_t\) et de \(u_t\). En déduire \(\text{\textbf{Cov}}(Y_t,u_t)\) et \(\text{\textbf{Var}}(Y_t)\).

(b) Montrer que l'estimateur des MCO de \(c_1\) converge vers \(c_1+(1-c_1)\sigma_u^2/(\sigma_I^2+\sigma_u^2)\). Calculer cette limite pour \(c_1=0{,}8\), \(\sigma_u^2=1\) et \(\sigma_I^2=4\).

(c) La régression de la forme réduite de \(Y_t\) sur \(I_t\) donne une pente estimée de \(4{,}8\). En déduire une estimation convergente de \(c_1\) et du multiplicateur d'investissement.""",
   r"""(a) En reportant la première équation dans la seconde, on obtient la forme réduite :
\[Y_t=\dfrac{c_0}{1-c_1}+\dfrac{1}{1-c_1}I_t+\dfrac{1}{1-c_1}u_t\]
Comme \(I_t\) et \(u_t\) sont indépendantes, il vient \(\text{\textbf{Cov}}(Y_t,u_t)=\sigma_u^2/(1-c_1)\) et \(\text{\textbf{Var}}(Y_t)=(\sigma_I^2+\sigma_u^2)/(1-c_1)^2\). Le revenu est corrélé à la perturbation de la fonction de consommation : un choc positif sur la consommation augmente le revenu.

(b) La pente des MCO converge vers \(c_1+\text{\textbf{Cov}}(Y_t,u_t)/\text{\textbf{Var}}(Y_t)\), soit :
\[c_1+\dfrac{\sigma_u^2/(1-c_1)}{(\sigma_I^2+\sigma_u^2)/(1-c_1)^2}=c_1+(1-c_1)\dfrac{\sigma_u^2}{\sigma_I^2+\sigma_u^2}=0{,}8+0{,}2\times\dfrac{1}{5}=0{,}84\]
La propension marginale à consommer est surestimée : c'est le biais de simultanéité, d'autant plus fort que les chocs de consommation pèsent lourd dans les fluctuations du revenu.

(c) La pente de la forme réduite estime \(1/(1-c_1)\), le multiplicateur d'investissement, ici \(4{,}8\). On en déduit \(\widehat{c}_1=1-1/4{,}8\approx 0{,}792\) : c'est l'estimateur des moindres carrés indirects, qui coïncide ici avec l'estimateur des variables instrumentales utilisant \(I_t\) comme instrument. Il est convergent, car \(I_t\) est exogène et corrélé au revenu. Un supplément d'investissement d'un euro augmente le revenu d'environ \(4{,}8\) euros.""",
   'the Keynesian multiplier and simultaneity bias',
   r"""Consider again the model \(C_t=c_0+c_1Y_t+u_t\), \(Y_t=C_t+I_t\), where investment \(I_t\) is exogenous, with variance \(\sigma_I^2\), and \(u_t\) is a disturbance with variance \(\sigma_u^2\), independent of \(I_t\).

(a) Express \(Y_t\) as a function of \(I_t\) and \(u_t\). Deduce \(\text{\textbf{Cov}}(Y_t,u_t)\) and \(\text{\textbf{Var}}(Y_t)\).

(b) Show that the OLS estimator of \(c_1\) converges to \(c_1+(1-c_1)\sigma_u^2/(\sigma_I^2+\sigma_u^2)\). Compute this limit for \(c_1=0.8\), \(\sigma_u^2=1\) and \(\sigma_I^2=4\).

(c) The regression of the reduced form of \(Y_t\) on \(I_t\) gives an estimated slope of \(4.8\). Deduce a consistent estimate of \(c_1\) and of the investment multiplier.""",
   r"""(a) Substituting the first equation into the second gives the reduced form:
\[Y_t=\dfrac{c_0}{1-c_1}+\dfrac{1}{1-c_1}I_t+\dfrac{1}{1-c_1}u_t\]
Since \(I_t\) and \(u_t\) are independent, \(\text{\textbf{Cov}}(Y_t,u_t)=\sigma_u^2/(1-c_1)\) and \(\text{\textbf{Var}}(Y_t)=(\sigma_I^2+\sigma_u^2)/(1-c_1)^2\). Income is correlated with the disturbance of the consumption function: a positive shock to consumption raises income.

(b) The OLS slope converges to \(c_1+\text{\textbf{Cov}}(Y_t,u_t)/\text{\textbf{Var}}(Y_t)\), that is:
\[c_1+\dfrac{\sigma_u^2/(1-c_1)}{(\sigma_I^2+\sigma_u^2)/(1-c_1)^2}=c_1+(1-c_1)\dfrac{\sigma_u^2}{\sigma_I^2+\sigma_u^2}=0.8+0.2\times\dfrac{1}{5}=0.84\]
The marginal propensity to consume is overestimated: this is simultaneity bias, all the stronger as consumption shocks weigh heavily in income fluctuations.

(c) The slope of the reduced form estimates \(1/(1-c_1)\), the investment multiplier, here \(4.8\). Hence \(\widehat{c}_1=1-1/4.8\approx 0.792\): this is the indirect least squares estimator, which here coincides with the instrumental variables estimator using \(I_t\) as an instrument. It is consistent, since \(I_t\) is exogenous and correlated with income. An extra euro of investment raises income by about \(4.8\) euros.""", 3)

# ---------------------------------------------------------------------------------------------- 5.2.4
ex('5.2.4', 'moments généralisés : le rôle de la matrice de pondération',
   r"""On estime un paramètre \(b\) à partir de deux conditions de moments \(\mathbb{E}[z_{j,i}(Y_i-bX_i)]=0\), \(j\in\{1,2\}\). Les moments empiriques valent \(s_1:=\frac{1}{n}\sum_i z_{1,i}X_i=0{,}5\), \(m_1:=\frac{1}{n}\sum_i z_{1,i}Y_i=1\), \(s_2:=\frac{1}{n}\sum_i z_{2,i}X_i=0{,}4\) et \(m_2:=\frac{1}{n}\sum_i z_{2,i}Y_i=1\). Le vecteur des moments empiriques est donc \(\overline{\textbf{g}}_n(b)=(m_1-bs_1,\,m_2-bs_2)^T\).

(a) Peut-on annuler les deux moments empiriques à la fois ? Calculer la valeur de \(b\) qui annule chacun d'eux.

(b) Pour une matrice de pondération diagonale \(\textbf{W}=\text{diag}(w_1,w_2)\), montrer que l'estimateur qui minimise \(Q_n(b)=\overline{\textbf{g}}_n(b)^T\textbf{W}\,\overline{\textbf{g}}_n(b)\) vaut \(\widehat{b}_{\textbf{W}}=(w_1s_1m_1+w_2s_2m_2)/(w_1s_1^2+w_2s_2^2)\). Le calculer pour \(\textbf{W}=\textbf{I}_2\), puis pour \(\textbf{W}=\text{diag}(1,4)\).

(c) Calculer la valeur du critère au minimum pour \(\textbf{W}=\textbf{I}_2\). Que mesure-t-elle ? Que deviendrait le rôle de \(\textbf{W}\) avec une seule condition de moment ?""",
   r"""(a) Le premier moment s'annule pour \(b=m_1/s_1=2\), le second pour \(b=m_2/s_2=2{,}5\). Les deux valeurs diffèrent : avec plus de conditions que de paramètres, le système est suridentifié et l'on ne peut pas annuler tous les moments empiriques ; on cherche à les rendre aussi petits que possible.

(b) Le critère vaut \(Q_n(b)=w_1(m_1-bs_1)^2+w_2(m_2-bs_2)^2\). Sa dérivée, \(-2w_1s_1(m_1-bs_1)-2w_2s_2(m_2-bs_2)\), s'annule pour la valeur annoncée, et sa dérivée seconde \(2(w_1s_1^2+w_2s_2^2)\) est positive. Il vient :
\[\widehat{b}_{\textbf{I}_2}=\dfrac{0{,}5+0{,}4}{0{,}25+0{,}16}=\dfrac{0{,}9}{0{,}41}\approx 2{,}195\qquad\widehat{b}_{\text{diag}(1,4)}=\dfrac{0{,}5+1{,}6}{0{,}25+0{,}64}=\dfrac{2{,}1}{0{,}89}\approx 2{,}360\]
L'estimateur est une moyenne pondérée de 2 et de \(2{,}5\), et donner plus de poids au second moment le rapproche de \(2{,}5\). La méthode des moments généralisés optimale choisit \(\textbf{W}\) égale à l'inverse de la variance des moments, ce qui donne plus de poids aux conditions les plus précisément estimées.

(c) Au minimum, les moments valent \(1-0{,}5\times 2{,}195\approx -0{,}098\) et \(1-0{,}4\times 2{,}195\approx 0{,}122\), d'où \(Q_n\approx 0{,}0096+0{,}0149=0{,}0244\). Cette valeur mesure la contradiction entre les deux conditions : multipliée par \(n\), avec la pondération optimale, elle fournit la statistique \(J\) de Hansen, qui suit asymptotiquement une loi du \(\chi^2\) à un degré de liberté (deux conditions pour un paramètre) si les deux conditions sont valides. Avec une seule condition, le modèle est juste identifié : le moment s'annule exactement, et le choix de \(\textbf{W}\) n'a plus aucune influence sur l'estimateur.""",
   'generalised method of moments: the role of the weighting matrix',
   r"""A parameter \(b\) is estimated from two moment conditions \(\mathbb{E}[z_{j,i}(Y_i-bX_i)]=0\), \(j\in\{1,2\}\). The empirical moments are \(s_1:=\frac{1}{n}\sum_i z_{1,i}X_i=0.5\), \(m_1:=\frac{1}{n}\sum_i z_{1,i}Y_i=1\), \(s_2:=\frac{1}{n}\sum_i z_{2,i}X_i=0.4\) and \(m_2:=\frac{1}{n}\sum_i z_{2,i}Y_i=1\). The vector of empirical moments is therefore \(\overline{\textbf{g}}_n(b)=(m_1-bs_1,\,m_2-bs_2)^T\).

(a) Can both empirical moments be set to zero at the same time? Compute the value of \(b\) that sets each of them to zero.

(b) For a diagonal weighting matrix \(\textbf{W}=\text{diag}(w_1,w_2)\), show that the estimator minimising \(Q_n(b)=\overline{\textbf{g}}_n(b)^T\textbf{W}\,\overline{\textbf{g}}_n(b)\) is \(\widehat{b}_{\textbf{W}}=(w_1s_1m_1+w_2s_2m_2)/(w_1s_1^2+w_2s_2^2)\). Compute it for \(\textbf{W}=\textbf{I}_2\), then for \(\textbf{W}=\text{diag}(1,4)\).

(c) Compute the value of the criterion at the minimum for \(\textbf{W}=\textbf{I}_2\). What does it measure? What would become of the role of \(\textbf{W}\) with a single moment condition?""",
   r"""(a) The first moment is zero for \(b=m_1/s_1=2\), the second for \(b=m_2/s_2=2.5\). The two values differ: with more conditions than parameters, the system is overidentified and all the empirical moments cannot be set to zero; one tries to make them as small as possible.

(b) The criterion is \(Q_n(b)=w_1(m_1-bs_1)^2+w_2(m_2-bs_2)^2\). Its derivative, \(-2w_1s_1(m_1-bs_1)-2w_2s_2(m_2-bs_2)\), vanishes at the stated value, and its second derivative \(2(w_1s_1^2+w_2s_2^2)\) is positive. Hence:
\[\widehat{b}_{\textbf{I}_2}=\dfrac{0.5+0.4}{0.25+0.16}=\dfrac{0.9}{0.41}\approx 2.195\qquad\widehat{b}_{\text{diag}(1,4)}=\dfrac{0.5+1.6}{0.25+0.64}=\dfrac{2.1}{0.89}\approx 2.360\]
The estimator is a weighted average of 2 and \(2.5\), and giving more weight to the second moment moves it towards \(2.5\). Optimal GMM chooses \(\textbf{W}\) equal to the inverse of the variance of the moments, which gives more weight to the most precisely estimated conditions.

(c) At the minimum, the moments are \(1-0.5\times 2.195\approx -0.098\) and \(1-0.4\times 2.195\approx 0.122\), hence \(Q_n\approx 0.0096+0.0149=0.0244\). This value measures the contradiction between the two conditions: multiplied by \(n\), with the optimal weighting, it gives Hansen's \(J\) statistic, which asymptotically follows a \(\chi^2\) distribution with one degree of freedom (two conditions for one parameter) if both conditions are valid. With a single condition, the model is just identified: the moment is exactly zero, and the choice of \(\textbf{W}\) no longer has any influence on the estimator.""", 3)

# ---------------------------------------------------------------------------------------------- 5.3.1
ex('5.3.1', 'maximum de vraisemblance d’une loi de Poisson',
   r"""On observe le nombre de sinistres déclarés par cinq assurés au cours d'une année : 2, 0, 3, 1 et 4. On les suppose indépendants et de même loi de Poisson de paramètre \(\lambda>0\), de sorte que \(\mathbb{P}(X=k)=e^{-\lambda}\lambda^k/k!\).

(a) Écrire la log-vraisemblance de l'échantillon et en déduire l'estimateur du maximum de vraisemblance de \(\lambda\). Le calculer.

(b) Calculer la dérivée seconde de la log-vraisemblance et en déduire la variance asymptotique de l'estimateur, puis son écart-type estimé.

(c) Estimer la probabilité qu'un assuré ne déclare aucun sinistre. Sur quelle propriété du maximum de vraisemblance repose cette estimation ?""",
   r"""(a) La log-vraisemblance vaut :
\[\mathcal{L}(\lambda)=\sum_{i=1}^{5}\left(-\lambda+x_i\ln\lambda-\ln(x_i!)\right)=-5\lambda+\left(\sum_{i=1}^{5}x_i\right)\ln\lambda-\sum_{i=1}^{5}\ln(x_i!)\]
Sa dérivée, \(-5+\sum_i x_i/\lambda\), s'annule pour \(\widehat{\lambda}=\overline{\textbf{x}}=(2+0+3+1+4)/5=2\). L'estimateur du maximum de vraisemblance est la moyenne empirique.

(b) La dérivée seconde vaut \(-\sum_i x_i/\lambda^2\), d'espérance \(-n\lambda/\lambda^2=-n/\lambda\). L'information de Fisher vaut donc \(n/\lambda\), et la variance asymptotique de l'estimateur son inverse, \(\lambda/n\). On l'estime par \(2/5=0{,}4\), d'où un écart-type d'environ \(0{,}63\). Avec cinq observations, l'approximation asymptotique est évidemment grossière.

(c) La probabilité cherchée vaut \(e^{-\lambda}\), estimée par \(e^{-2}\approx 0{,}135\). Cette estimation repose sur la propriété d'invariance : l'estimateur du maximum de vraisemblance d'une fonction du paramètre est cette fonction appliquée à l'estimateur du paramètre. La proportion observée d'assurés sans sinistre, \(1/5=0{,}2\), est une autre estimation, plus simple mais moins précise si le modèle de Poisson est correct.""",
   'maximum likelihood for a Poisson distribution',
   r"""One observes the number of claims filed by five policyholders over a year: 2, 0, 3, 1 and 4. They are assumed independent and identically distributed according to a Poisson distribution with parameter \(\lambda>0\), so that \(\mathbb{P}(X=k)=e^{-\lambda}\lambda^k/k!\).

(a) Write the log-likelihood of the sample and deduce the maximum likelihood estimator of \(\lambda\). Compute it.

(b) Compute the second derivative of the log-likelihood and deduce the asymptotic variance of the estimator, then its estimated standard deviation.

(c) Estimate the probability that a policyholder files no claim. Which property of maximum likelihood does this estimate rely on?""",
   r"""(a) The log-likelihood is:
\[\mathcal{L}(\lambda)=\sum_{i=1}^{5}\left(-\lambda+x_i\ln\lambda-\ln(x_i!)\right)=-5\lambda+\left(\sum_{i=1}^{5}x_i\right)\ln\lambda-\sum_{i=1}^{5}\ln(x_i!)\]
Its derivative, \(-5+\sum_i x_i/\lambda\), vanishes at \(\widehat{\lambda}=\overline{\textbf{x}}=(2+0+3+1+4)/5=2\). The maximum likelihood estimator is the sample mean.

(b) The second derivative is \(-\sum_i x_i/\lambda^2\), with expectation \(-n\lambda/\lambda^2=-n/\lambda\). The Fisher information is therefore \(n/\lambda\), and the asymptotic variance of the estimator its inverse, \(\lambda/n\). It is estimated by \(2/5=0.4\), hence a standard deviation of about \(0.63\). With five observations, the asymptotic approximation is obviously crude.

(c) The probability sought is \(e^{-\lambda}\), estimated by \(e^{-2}\approx 0.135\). This estimate relies on the invariance property: the maximum likelihood estimator of a function of the parameter is that function applied to the estimator of the parameter. The observed proportion of policyholders without claims, \(1/5=0.2\), is another estimate, simpler but less precise if the Poisson model is correct.""", 2)

# ---------------------------------------------------------------------------------------------- 5.3.1b
ex('5.3.1b', 'écart-type usuel et écart-type robuste',
   r"""Dans la régression \(Y_i=a+bX_i+u_i\) sur \(n=500\) observations, on note \(x_i:=X_i-\overline{\textbf{X}}\). On obtient \(\widehat{b}=0{,}15\), \(\sum_i x_i^2=1\,000\), \(\text{SCR}=1\,500\) et \(\sum_i x_i^2\widehat{u}_i^2=4\,000\).

(a) Calculer l'écart-type usuel de \(\widehat{b}\), fondé sur l'hypothèse d'homoscédasticité, puis la statistique de Student correspondante.

(b) Sans supposer l'homoscédasticité, la variance asymptotique de \(\widehat{b}\) s'estime par \(\sum_i x_i^2\widehat{u}_i^2/\left(\sum_i x_i^2\right)^2\) (estimateur de White). Calculer l'écart-type robuste et la nouvelle statistique de test.

(c) Conclure sur la significativité de \(\widehat{b}\) au niveau de 5 %. Que révèle l'écart entre les deux écarts-types ?""",
   r"""(a) La variance des perturbations s'estime par \(\widehat{\sigma^2}=1\,500/498\approx 3{,}012\), d'où :
\[\widehat{\sigma}_{\widehat{b}}=\sqrt{\dfrac{3{,}012}{1\,000}}\approx 0{,}0549\qquad\widehat{t}=\dfrac{0{,}15}{0{,}0549}\approx 2{,}73\]

(b) L'estimateur de White donne une variance de \(4\,000/1\,000^2=0{,}004\), soit un écart-type robuste de \(\sqrt{0{,}004}\approx 0{,}0632\), et une statistique \(0{,}15/0{,}0632\approx 2{,}37\).

(c) Les deux statistiques dépassent \(1{,}96\) : \(\widehat{b}\) est significatif au niveau de 5 % dans les deux cas, mais avec une marge plus faible pour l'écart-type robuste. L'écart-type robuste est plus grand de 15 % environ : les résidus sont plus dispersés pour les grandes valeurs de \(|x_i|\), signe d'hétéroscédasticité. Le calcul usuel sous-estime alors l'incertitude, et c'est l'écart-type robuste qu'il faut retenir. Il est valide asymptotiquement qu'il y ait ou non hétéroscédasticité, ce qui explique qu'il soit devenu la pratique courante sur les grands échantillons.""",
   'usual and robust standard errors',
   r"""In the regression \(Y_i=a+bX_i+u_i\) on \(n=500\) observations, let \(x_i:=X_i-\overline{\textbf{X}}\). One obtains \(\widehat{b}=0.15\), \(\sum_i x_i^2=1\,000\), \(\text{RSS}=1\,500\) and \(\sum_i x_i^2\widehat{u}_i^2=4\,000\).

(a) Compute the usual standard error of \(\widehat{b}\), based on the homoscedasticity assumption, then the corresponding Student statistic.

(b) Without assuming homoscedasticity, the asymptotic variance of \(\widehat{b}\) is estimated by \(\sum_i x_i^2\widehat{u}_i^2/\left(\sum_i x_i^2\right)^2\) (White estimator). Compute the robust standard error and the new test statistic.

(c) Conclude on the significance of \(\widehat{b}\) at the 5% level. What does the gap between the two standard errors reveal?""",
   r"""(a) The variance of the disturbances is estimated by \(\widehat{\sigma^2}=1\,500/498\approx 3.012\), hence:
\[\widehat{\sigma}_{\widehat{b}}=\sqrt{\dfrac{3.012}{1\,000}}\approx 0.0549\qquad\widehat{t}=\dfrac{0.15}{0.0549}\approx 2.73\]

(b) The White estimator gives a variance of \(4\,000/1\,000^2=0.004\), that is a robust standard error of \(\sqrt{0.004}\approx 0.0632\), and a statistic of \(0.15/0.0632\approx 2.37\).

(c) Both statistics exceed \(1.96\): \(\widehat{b}\) is significant at the 5% level in both cases, but with a smaller margin for the robust standard error. The robust standard error is about 15% larger: the residuals are more dispersed for large values of \(|x_i|\), a sign of heteroscedasticity. The usual computation then underestimates the uncertainty, and the robust standard error should be used. It is asymptotically valid whether or not there is heteroscedasticity, which explains why it has become standard practice on large samples.""", 2)

# ---------------------------------------------------------------------------------------------- 5.3.2b
ex('5.3.2b', 'Wald, rapport de vraisemblance et multiplicateur de Lagrange',
   r"""Dans un modèle linéaire gaussien à \(K=6\) coefficients estimé sur \(n=200\) observations, la somme des carrés des résidus vaut \(\text{SCR}=500\) ; le modèle qui impose \(p=3\) contraintes linéaires a une somme \(\text{SCR}_c=530\). On admet que les trois statistiques classiques s'écrivent :
\[W=n\,\dfrac{\text{SCR}_c-\text{SCR}}{\text{SCR}}\qquad LR=n\ln\left(\dfrac{\text{SCR}_c}{\text{SCR}}\right)\qquad LM=n\,\dfrac{\text{SCR}_c-\text{SCR}}{\text{SCR}_c}\]

(a) Calculer les trois statistiques et vérifier l'ordre \(W\geq LR\geq LM\).

(b) Sous l'hypothèse nulle, chacune suit asymptotiquement une loi du \(\chi^2(3)\), dont le quantile d'ordre \(0{,}95\) vaut \(7{,}81\). Conclure.

(c) Calculer la statistique de Fisher et comparer \(pF\) à \(W\). Quel estimateur exige chacun des tests, et quel avantage pratique en découle ?""",
   r"""(a) On obtient :
\[W=200\times\dfrac{30}{500}=12\qquad LR=200\ln(1{,}06)\approx 11{,}65\qquad LM=200\times\dfrac{30}{530}\approx 11{,}32\]
L'ordre \(W\geq LR\geq LM\) découle de l'encadrement \(x/(1+x)\leq\ln(1+x)\leq x\), appliqué à \(x=(\text{SCR}_c-\text{SCR})/\text{SCR}\).

(b) Les trois statistiques dépassent \(7{,}81\) : on rejette les contraintes au niveau de 5 %, quel que soit le test. Les trois tests sont asymptotiquement équivalents ; en échantillon fini, ils peuvent conduire à des conclusions différentes lorsque les statistiques encadrent le quantile, et le test du multiplicateur de Lagrange est alors le plus conservateur.

(c) La statistique de Fisher vaut \(F=(30/3)/(500/194)\approx 3{,}88\), d'où \(pF\approx 11{,}64\). On a \(pF=W\times(n-K)/n\) : les deux statistiques ne diffèrent que par la correction des degrés de liberté, qui disparaît asymptotiquement. Le test de Wald n'exige que l'estimation du modèle non contraint, celui du multiplicateur de Lagrange que celle du modèle contraint, et celui du rapport de vraisemblance les deux. On choisit donc le test selon le modèle le plus facile à estimer : le multiplicateur de Lagrange pour tester l'ajout de variables, par exemple dans le test d'autocorrélation de Breusch-Godfrey, le test de Wald pour tester des contraintes non linéaires.""",
   'Wald, likelihood ratio and Lagrange multiplier',
   r"""In a Gaussian linear model with \(K=6\) coefficients estimated on \(n=200\) observations, the residual sum of squares is \(\text{RSS}=500\); the model imposing \(p=3\) linear constraints has a sum \(\text{RSS}_c=530\). Take for granted that the three classical statistics are:
\[W=n\,\dfrac{\text{RSS}_c-\text{RSS}}{\text{RSS}}\qquad LR=n\ln\left(\dfrac{\text{RSS}_c}{\text{RSS}}\right)\qquad LM=n\,\dfrac{\text{RSS}_c-\text{RSS}}{\text{RSS}_c}\]

(a) Compute the three statistics and check the ordering \(W\geq LR\geq LM\).

(b) Under the null hypothesis, each follows asymptotically a \(\chi^2(3)\) distribution, whose 0.95 quantile is \(7.81\). Conclude.

(c) Compute the Fisher statistic and compare \(pF\) with \(W\). Which estimator does each test require, and what practical advantage follows?""",
   r"""(a) We get:
\[W=200\times\dfrac{30}{500}=12\qquad LR=200\ln(1.06)\approx 11.65\qquad LM=200\times\dfrac{30}{530}\approx 11.32\]
The ordering \(W\geq LR\geq LM\) follows from the bounds \(x/(1+x)\leq\ln(1+x)\leq x\), applied to \(x=(\text{RSS}_c-\text{RSS})/\text{RSS}\).

(b) All three statistics exceed \(7.81\): the constraints are rejected at the 5% level, whichever test is used. The three tests are asymptotically equivalent; in finite samples, they can lead to different conclusions when the statistics straddle the quantile, and the Lagrange multiplier test is then the most conservative.

(c) The Fisher statistic is \(F=(30/3)/(500/194)\approx 3.88\), hence \(pF\approx 11.64\). We have \(pF=W\times(n-K)/n\): the two statistics differ only by the degrees of freedom correction, which vanishes asymptotically. The Wald test requires only the estimation of the unconstrained model, the Lagrange multiplier test only that of the constrained model, and the likelihood ratio test both. The test is therefore chosen according to the model that is easier to estimate: the Lagrange multiplier test to test the addition of variables, for instance in the Breusch-Godfrey autocorrelation test, the Wald test to test non-linear constraints.""", 3)

# ---------------------------------------------------------------------------------------------- 5.3.2c
ex('5.3.2c', 'méthode delta : l’élasticité de long terme',
   r"""Un modèle d'ajustement partiel de la demande s'écrit \(Y_t=b_0+b_1X_t+\rho Y_{t-1}+u_t\), avec \(|\rho|<1\). L'effet de long terme d'une hausse permanente d'une unité de \(X\) vaut \(\theta:=b_1/(1-\rho)\). On estime \(\widehat{b}_1=0{,}2\) et \(\widehat{\rho}=0{,}6\), avec \(\widehat{\text{\textbf{Var}}}(\widehat{b}_1)=0{,}0016\), \(\widehat{\text{\textbf{Var}}}(\widehat{\rho})=0{,}0025\) et \(\widehat{\text{\textbf{Cov}}}(\widehat{b}_1,\widehat{\rho})=-0{,}001\).

(a) Justifier l'expression de l'effet de long terme, puis calculer \(\widehat{\theta}\).

(b) Par la méthode delta, la variance asymptotique de \(\widehat{\theta}=g(\widehat{b}_1,\widehat{\rho})\) s'estime par \(\nabla g^T\,\widehat{\textbf{V}}\,\nabla g\), où \(\nabla g\) est le gradient de \(g\) et \(\widehat{\textbf{V}}\) la matrice de variance-covariance estimée. Calculer l'écart-type de \(\widehat{\theta}\).

(c) Construire un intervalle de confiance asymptotique à 95 % de \(\theta\), puis tester \((H_0):\theta=1\) par un test de Wald.""",
   r"""(a) À l'équilibre de long terme, \(Y_t=Y_{t-1}=Y^*\) et \(X_t=X^*\), d'où \(Y^*(1-\rho)=b_0+b_1X^*\) en moyenne, soit \(\partial Y^*/\partial X^*=b_1/(1-\rho)\). On a \(\widehat{\theta}=0{,}2/0{,}4=0{,}5\) : l'effet de long terme est \(2{,}5\) fois l'effet immédiat.

(b) Le gradient vaut \(\partial g/\partial b_1=1/(1-\rho)=2{,}5\) et \(\partial g/\partial\rho=b_1/(1-\rho)^2=0{,}2/0{,}16=1{,}25\). Il vient :
\[\widehat{\text{\textbf{Var}}}(\widehat{\theta})=2{,}5^2\times 0{,}0016+1{,}25^2\times 0{,}0025+2\times 2{,}5\times 1{,}25\times(-0{,}001)=0{,}0100+0{,}0039-0{,}0063\approx 0{,}00766\]
d'où un écart-type de \(\sqrt{0{,}00766}\approx 0{,}0875\). La covariance négative réduit nettement l'incertitude.

(c) L'intervalle vaut \(0{,}5\pm 1{,}96\times 0{,}0875\), soit environ \([0{,}33;\,0{,}67]\). La statistique de Wald vaut \(W=(0{,}5-1)^2/0{,}00766\approx 32{,}7\), largement supérieure à \(3{,}84\), quantile d'ordre \(0{,}95\) de la loi du \(\chi^2(1)\) : on rejette l'hypothèse d'un effet de long terme unitaire, ce que confirme l'intervalle, qui ne contient pas 1. La méthode delta repose sur une linéarisation : elle est d'autant moins fiable que \(\widehat{\rho}\) est proche de 1, où \(g\) varie très vite.""",
   'delta method: the long-run elasticity',
   r"""A partial adjustment model of demand is written \(Y_t=b_0+b_1X_t+\rho Y_{t-1}+u_t\), with \(|\rho|<1\). The long-run effect of a permanent one-unit increase in \(X\) is \(\theta:=b_1/(1-\rho)\). One estimates \(\widehat{b}_1=0.2\) and \(\widehat{\rho}=0.6\), with \(\widehat{\text{\textbf{Var}}}(\widehat{b}_1)=0.0016\), \(\widehat{\text{\textbf{Var}}}(\widehat{\rho})=0.0025\) and \(\widehat{\text{\textbf{Cov}}}(\widehat{b}_1,\widehat{\rho})=-0.001\).

(a) Justify the expression of the long-run effect, then compute \(\widehat{\theta}\).

(b) By the delta method, the asymptotic variance of \(\widehat{\theta}=g(\widehat{b}_1,\widehat{\rho})\) is estimated by \(\nabla g^T\,\widehat{\textbf{V}}\,\nabla g\), where \(\nabla g\) is the gradient of \(g\) and \(\widehat{\textbf{V}}\) the estimated variance-covariance matrix. Compute the standard error of \(\widehat{\theta}\).

(c) Build an asymptotic 95% confidence interval for \(\theta\), then test \((H_0):\theta=1\) with a Wald test.""",
   r"""(a) At the long-run equilibrium, \(Y_t=Y_{t-1}=Y^*\) and \(X_t=X^*\), hence \(Y^*(1-\rho)=b_0+b_1X^*\) on average, that is \(\partial Y^*/\partial X^*=b_1/(1-\rho)\). We have \(\widehat{\theta}=0.2/0.4=0.5\): the long-run effect is \(2.5\) times the immediate effect.

(b) The gradient is \(\partial g/\partial b_1=1/(1-\rho)=2.5\) and \(\partial g/\partial\rho=b_1/(1-\rho)^2=0.2/0.16=1.25\). Hence:
\[\widehat{\text{\textbf{Var}}}(\widehat{\theta})=2.5^2\times 0.0016+1.25^2\times 0.0025+2\times 2.5\times 1.25\times(-0.001)=0.0100+0.0039-0.0063\approx 0.00766\]
hence a standard error of \(\sqrt{0.00766}\approx 0.0875\). The negative covariance markedly reduces the uncertainty.

(c) The interval is \(0.5\pm 1.96\times 0.0875\), that is about \([0.33;\,0.67]\). The Wald statistic is \(W=(0.5-1)^2/0.00766\approx 32.7\), well above \(3.84\), the 0.95 quantile of the \(\chi^2(1)\) distribution: the hypothesis of a unit long-run effect is rejected, as confirmed by the interval, which does not contain 1. The delta method relies on a linearisation: it is all the less reliable as \(\widehat{\rho}\) is close to 1, where \(g\) varies very quickly.""", 3)
