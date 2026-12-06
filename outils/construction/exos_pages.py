"""Exercices corrigés ajoutés lors de l'audit de décembre 2026 : une page de cours sans exercice, sans entraînement
et sans problème reçoit un exercice, dont le corrigé détaille chaque calcul. Les exercices sont ajoutés après
l'éclatement des pages (eclatements.remapper appelle ajouter), directement sur la page indiquée.
Chaque entrée : page, titre, énoncé, corrigé, puis leurs versions anglaises (traductions : gen_trad_audit.py)."""
E = []


def ex(page, titre, enonce, corrige, titre_en, enonce_en, corrige_en):
    E.append(dict(page=page, titre=titre, enonce=enonce.strip(), corrige=corrige.strip(), titre_en=titre_en,
                  enonce_en=enonce_en.strip(), corrige_en=corrige_en.strip()))


# ============================================================================ économétrie
ex('3.5.3', 'variance et autocorrélations d’un processus AR(1)',
   r"""Les perturbations d'une régression suivent le processus autorégressif \(u_t=0{,}6\,u_{t-1}+v_t\), où \(v_t\) est un bruit blanc de variance \(\sigma_v^2=1\), indépendant de \(u_{t-1}\). On suppose le processus stationnaire.

(a) Montrer que \(\text{\textbf{Var}}(u_t)=\dfrac{\sigma_v^2}{1-\rho^2}\), puis calculer cette variance.

(b) Calculer \(\text{\textbf{Cov}}(u_t,u_{t-1})\) et \(\text{\textbf{Cov}}(u_t,u_{t-2})\), puis les corrélations correspondantes.

(c) Pourquoi les écarts-types usuels des MCO sont-ils faux avec de telles perturbations ?""",
   r"""(a) On a \(u_t=\rho u_{t-1}+v_t\) avec \(\rho=0{,}6\). Comme \(v_t\) est indépendant de \(u_{t-1}\), la variance d'une somme de deux termes indépendants est la somme des variances :
\[\text{\textbf{Var}}(u_t)=\rho^2\,\text{\textbf{Var}}(u_{t-1})+\sigma_v^2\]
Le processus étant stationnaire, \(\text{\textbf{Var}}(u_t)=\text{\textbf{Var}}(u_{t-1})\), que l'on note \(\sigma_u^2\). On obtient \(\sigma_u^2=\rho^2\sigma_u^2+\sigma_v^2\), soit \(\sigma_u^2(1-\rho^2)=\sigma_v^2\), d'où \(\sigma_u^2=\sigma_v^2/(1-\rho^2)\). Numériquement, \(1-\rho^2=1-0{,}36=0{,}64\) et \(\sigma_u^2=1/0{,}64=1{,}5625\).

(b) En développant la covariance, on obtient :
\[\begin{aligned}\text{\textbf{Cov}}(u_t,u_{t-1})&=\text{\textbf{Cov}}(\rho u_{t-1}+v_t,u_{t-1})\\&=\rho\,\text{\textbf{Var}}(u_{t-1})+\text{\textbf{Cov}}(v_t,u_{t-1})\\&=\rho\sigma_u^2+0\end{aligned}\]
soit \(0{,}6\times 1{,}5625=0{,}9375\). En remplaçant de même \(u_{t-1}\) par \(\rho u_{t-2}+v_{t-1}\), on trouve \(\text{\textbf{Cov}}(u_t,u_{t-2})=\rho^2\sigma_u^2=0{,}36\times 1{,}5625=0{,}5625\). Les corrélations s'obtiennent en divisant par \(\sigma_u^2\) : 0,6 à l'ordre 1 et \(0{,}6^2=0{,}36\) à l'ordre 2. La corrélation décroît comme \(\rho^h\).

(c) Les formules usuelles des écarts-types des MCO supposent les perturbations non corrélées. Ici, deux perturbations successives ont une corrélation de 0,6 : les observations successives apportent moins d'information indépendante que leur nombre ne le laisse croire. Avec une autocorrélation positive et un régresseur lui-même persistant, les écarts-types usuels sont trop faibles, les statistiques de Student trop grandes, et l'on rejette trop souvent la nullité des coefficients.""",
   'variance and autocorrelations of an AR(1) process',
   r"""The disturbances of a regression follow the autoregressive process \(u_t=0{,}6\,u_{t-1}+v_t\), where \(v_t\) is a white noise with variance \(\sigma_v^2=1\), independent of \(u_{t-1}\). The process is assumed to be stationary.

(a) Show that \(\text{\textbf{Var}}(u_t)=\dfrac{\sigma_v^2}{1-\rho^2}\), then compute this variance.

(b) Compute \(\text{\textbf{Cov}}(u_t,u_{t-1})\) and \(\text{\textbf{Cov}}(u_t,u_{t-2})\), then the corresponding correlations.

(c) Why are the usual OLS standard errors wrong with such disturbances?""",
   r"""(a) We have \(u_t=\rho u_{t-1}+v_t\) with \(\rho=0{,}6\). Since \(v_t\) is independent of \(u_{t-1}\), the variance of a sum of two independent terms is the sum of the variances:
\[\text{\textbf{Var}}(u_t)=\rho^2\,\text{\textbf{Var}}(u_{t-1})+\sigma_v^2\]
The process being stationary, \(\text{\textbf{Var}}(u_t)=\text{\textbf{Var}}(u_{t-1})\), which we write \(\sigma_u^2\). We get \(\sigma_u^2=\rho^2\sigma_u^2+\sigma_v^2\), that is \(\sigma_u^2(1-\rho^2)=\sigma_v^2\), hence \(\sigma_u^2=\sigma_v^2/(1-\rho^2)\). Numerically, \(1-\rho^2=1-0{,}36=0{,}64\) and \(\sigma_u^2=1/0{,}64=1{,}5625\).

(b) Expanding the covariance, we get:
\[\begin{aligned}\text{\textbf{Cov}}(u_t,u_{t-1})&=\text{\textbf{Cov}}(\rho u_{t-1}+v_t,u_{t-1})\\&=\rho\,\text{\textbf{Var}}(u_{t-1})+\text{\textbf{Cov}}(v_t,u_{t-1})\\&=\rho\sigma_u^2+0\end{aligned}\]
that is \(0{,}6\times 1{,}5625=0{,}9375\). Replacing in the same way \(u_{t-1}\) by \(\rho u_{t-2}+v_{t-1}\), we find \(\text{\textbf{Cov}}(u_t,u_{t-2})=\rho^2\sigma_u^2=0{,}36\times 1{,}5625=0{,}5625\). The correlations are obtained by dividing by \(\sigma_u^2\): 0.6 at order 1 and \(0{,}6^2=0{,}36\) at order 2. The correlation decreases like \(\rho^h\).

(c) The usual formulas for the OLS standard errors assume uncorrelated disturbances. Here, two successive disturbances have a correlation of 0.6: successive observations bring less independent information than their number suggests. With positive autocorrelation and a regressor that is itself persistent, the usual standard errors are too small, the Student statistics too large, and the nullity of the coefficients is rejected too often.""")

ex('3.6.2b', 'variance de l’aléa et test d’une contrainte',
   r"""On estime le modèle \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) sur \(n=30\) observations. La somme des carrés des résidus des MCO vaut 54. On impose ensuite la contrainte \(b_1+b_2=1\) : la somme des carrés des résidus des moindres carrés contraints vaut 60.

(a) Calculer l'estimateur sans biais de la variance de l'aléa dans le modèle non contraint, puis dans le modèle contraint, en supposant la contrainte vraie.

(b) Tester la contrainte au niveau de 5 % par un test de Fisher (le quantile d'ordre 0,95 de la loi \(\mathcal{F}(1,27)\) vaut 4,21).

(c) Quel estimateur des coefficients retenir ?""",
   r"""(a) Le modèle compte \(K=3\) coefficients. Dans le modèle non contraint, on divise la somme des carrés des résidus par \(n-K=30-3=27\) : \(\widehat{\sigma^2}=54/27=2\). Avec \(p=1\) contrainte, il ne reste que \(K-p=2\) coefficients libres : on divise par \(n-K+p=30-3+1=28\), d'où \(\widehat{\sigma^2}_{\text{c}}=60/28\approx 2{,}14\).

(b) La statistique de Fisher compare la hausse de la somme des carrés due à la contrainte à la variance estimée dans le modèle non contraint :
\[F=\dfrac{(\text{SCR}_{\text{c}}-\text{SCR})/p}{\text{SCR}/(n-K)}=\dfrac{(60-54)/1}{54/27}=\dfrac{6}{2}=3\]
Comme \(3<4{,}21\), on ne rejette pas la contrainte au niveau de 5 % : imposer \(b_1+b_2=1\) n'augmente pas significativement la somme des carrés des résidus.

(c) La contrainte n'est pas rejetée et elle a un sens économique : on peut retenir les moindres carrés contraints, qui sont alors sans biais et plus précis que les MCO. Il faut garder en tête que ne pas rejeter une contrainte ne prouve pas qu'elle est vraie : si elle était fausse, les MCC seraient biaisés.""",
   'error variance and test of a restriction',
   r"""The model \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) is estimated on \(n=30\) observations. The OLS sum of squared residuals is 54. The restriction \(b_1+b_2=1\) is then imposed: the restricted least squares sum of squared residuals is 60.

(a) Compute the unbiased estimator of the error variance in the unrestricted model, then in the restricted model, assuming the restriction is true.

(b) Test the restriction at the 5% level with a Fisher test (the 0.95 quantile of the \(\mathcal{F}(1,27)\) distribution is 4.21).

(c) Which estimator of the coefficients should be retained?""",
   r"""(a) The model has \(K=3\) coefficients. In the unrestricted model, the sum of squared residuals is divided by \(n-K=30-3=27\): \(\widehat{\sigma^2}=54/27=2\). With \(p=1\) restriction, only \(K-p=2\) free coefficients remain: we divide by \(n-K+p=30-3+1=28\), hence \(\widehat{\sigma^2}_{\text{c}}=60/28\approx 2{,}14\).

(b) The Fisher statistic compares the increase in the sum of squares due to the restriction with the variance estimated in the unrestricted model:
\[F=\dfrac{(\text{SCR}_{\text{c}}-\text{SCR})/p}{\text{SCR}/(n-K)}=\dfrac{(60-54)/1}{54/27}=\dfrac{6}{2}=3\]
Since \(3<4{,}21\), the restriction is not rejected at the 5% level: imposing \(b_1+b_2=1\) does not significantly increase the sum of squared residuals.

(c) The restriction is not rejected and makes economic sense: restricted least squares can be retained, which are then unbiased and more precise than OLS. One should keep in mind that not rejecting a restriction does not prove it is true: if it were false, RLS would be biased.""")

ex('3.7.2', 'lire un coefficient selon la forme du modèle',
   r"""Sur des données de ménages, on note \(Y\) la dépense alimentaire mensuelle en euros et \(X\) le revenu mensuel en centaines d'euros ; dans l'échantillon, \(\overline{\textbf{X}}=20\) et \(\overline{\textbf{Y}}=400\). Quatre modèles ont été estimés :
- Modèle 1 : \(\widehat{Y}=150+12{,}5\,X\).
- Modèle 2 : \(\widehat{\ln Y}=5{,}4+0{,}02\,X\).
- Modèle 3 : \(\widehat{\ln Y}=4{,}2+0{,}6\ln X\).
- Modèle 4 : \(\widehat{Y}=-200+200\ln X\).

(a) Interpréter le coefficient de \(X\) ou de \(\ln X\) dans chacun des quatre modèles.

(b) Calculer l'élasticité de la dépense au revenu aux moyennes dans le modèle 1.

(c) Dans le modèle 2, calculer la variation exacte, en pourcentage, de la dépense lorsque le revenu augmente de 100 euros, et la comparer à l'approximation.""",
   r"""(a) Modèle 1 (niveau-niveau) : 100 euros de revenu en plus (une unité de \(X\)) vont de pair avec 12,50 euros de dépense alimentaire en plus. Modèle 2 (log-niveau) : 100 euros de revenu en plus augmentent la dépense d'environ \(100\times 0{,}02=2\) %. Modèle 3 (log-log) : le coefficient est une élasticité ; un revenu plus élevé de 1 % va de pair avec une dépense plus élevée de 0,6 %. Modèle 4 (niveau-log) : un revenu plus élevé de 1 % va de pair avec une dépense plus élevée d'environ \(200/100=2\) euros.

(b) Dans un modèle en niveau, l'élasticité vaut \(\dfrac{\partial Y}{\partial X}\times\dfrac{X}{Y}\). Aux moyennes : \(12{,}5\times\dfrac{20}{400}=0{,}625\). Un revenu plus élevé de 1 % va de pair, au point moyen, avec une dépense plus élevée d'environ 0,625 % : l'alimentation est un bien normal de première nécessité, dont la part dans le budget baisse quand le revenu augmente.

(c) Dans le modèle 2, une hausse d'une unité de \(X\) multiplie \(Y\) par \(\mathrm{e}^{0{,}02}\). On a \(\mathrm{e}^{0{,}02}\approx 1{,}0202\) : la dépense augmente de 2,02 %. L'approximation \(100\times b\) donne 2 % ; elle est excellente parce que le coefficient est petit. Pour un coefficient de 0,3, l'écart serait net : \(\mathrm{e}^{0{,}3}-1\approx 35\) %, contre 30 % pour l'approximation.""",
   'reading a coefficient according to the form of the model',
   r"""On household data, we write \(Y\) for the monthly food expenditure in euros and \(X\) for the monthly income in hundreds of euros; in the sample, \(\overline{\textbf{X}}=20\) and \(\overline{\textbf{Y}}=400\). Four models were estimated:
- Model 1: \(\widehat{Y}=150+12{,}5\,X\).
- Model 2: \(\widehat{\ln Y}=5{,}4+0{,}02\,X\).
- Model 3: \(\widehat{\ln Y}=4{,}2+0{,}6\ln X\).
- Model 4: \(\widehat{Y}=-200+200\ln X\).

(a) Interpret the coefficient of \(X\) or \(\ln X\) in each of the four models.

(b) Compute the income elasticity of expenditure at the means in model 1.

(c) In model 2, compute the exact percentage change in expenditure when income rises by 100 euros, and compare it with the approximation.""",
   r"""(a) Model 1 (level-level): 100 more euros of income (one unit of \(X\)) go together with 12.50 more euros of food expenditure. Model 2 (log-level): 100 more euros of income raise expenditure by about \(100\times 0{,}02=2\)%. Model 3 (log-log): the coefficient is an elasticity; an income higher by 1% goes together with an expenditure higher by 0.6%. Model 4 (level-log): an income higher by 1% goes together with an expenditure higher by about \(200/100=2\) euros.

(b) In a level model, the elasticity equals \(\dfrac{\partial Y}{\partial X}\times\dfrac{X}{Y}\). At the means: \(12{,}5\times\dfrac{20}{400}=0{,}625\). An income higher by 1% goes together, at the mean point, with an expenditure higher by about 0.625%: food is a normal necessity, whose share in the budget falls as income rises.

(c) In model 2, a one-unit rise in \(X\) multiplies \(Y\) by \(\mathrm{e}^{0{,}02}\). We have \(\mathrm{e}^{0{,}02}\approx 1{,}0202\): expenditure rises by 2.02%. The approximation \(100\times b\) gives 2%; it is excellent because the coefficient is small. For a coefficient of 0.3, the gap would be clear: \(\mathrm{e}^{0{,}3}-1\approx 35\)%, against 30% for the approximation.""")

ex('5.2.2', 'endogénéité et validité d’un instrument',
   r"""On considère le modèle \(Y=2X+u\), où \(X=Z+e\) et \(u=0{,}5\,e+w\). Les variables \(Z\), \(e\) et \(w\) sont indépendantes, centrées et de variance 1.

(a) Calculer \(\text{\textbf{Cov}}(X,u)\). Le régresseur \(X\) est-il exogène ?

(b) Calculer la limite en probabilité de l'estimateur des MCO de la pente, \(\text{\textbf{Cov}}(X,Y)/\text{\textbf{Var}}(X)\).

(c) Vérifier que \(Z\) est un instrument valide, puis calculer la limite de l'estimateur des variables instrumentales \(\text{\textbf{Cov}}(Z,Y)/\text{\textbf{Cov}}(Z,X)\).""",
   r"""(a) On développe la covariance en utilisant sa bilinéarité :
\[\begin{aligned}\text{\textbf{Cov}}(X,u)&=\text{\textbf{Cov}}(Z+e,\,0{,}5e+w)\\&=0{,}5\,\text{\textbf{Cov}}(Z,e)+\text{\textbf{Cov}}(Z,w)+0{,}5\,\text{\textbf{Var}}(e)+\text{\textbf{Cov}}(e,w)\end{aligned}\]
. Les variables étant indépendantes, toutes les covariances croisées sont nulles, et il reste \(0{,}5\times 1=0{,}5\). Le régresseur est corrélé avec la perturbation : il est endogène. C'est le cas d'un facteur, \(e\), qui agit à la fois sur \(X\) et sur \(Y\).

(b) On a \(\text{\textbf{Var}}(X)=\text{\textbf{Var}}(Z)+\text{\textbf{Var}}(e)=2\), et \(\text{\textbf{Cov}}(X,Y)=\text{\textbf{Cov}}(X,2X+u)=2\,\text{\textbf{Var}}(X)+\text{\textbf{Cov}}(X,u)=4+0{,}5=4{,}5\). La pente des MCO converge donc vers \(4{,}5/2=2{,}25\), soit \(2+0{,}5/2\) : le biais vaut \(\text{\textbf{Cov}}(X,u)/\text{\textbf{Var}}(X)=0{,}25\) et ne disparaît pas quand l'échantillon grandit.

(c) Pertinence : \(\text{\textbf{Cov}}(Z,X)=\text{\textbf{Cov}}(Z,Z+e)=\text{\textbf{Var}}(Z)=1\neq 0\). Exogénéité : \(\text{\textbf{Cov}}(Z,u)=\text{\textbf{Cov}}(Z,0{,}5e+w)=0\). L'instrument est valide. On a \(\text{\textbf{Cov}}(Z,Y)=\text{\textbf{Cov}}(Z,2X+u)=2\times 1+0=2\), et l'estimateur des variables instrumentales converge vers \(2/1=2\), la vraie pente.""",
   'endogeneity and validity of an instrument',
   r"""Consider the model \(Y=2X+u\), where \(X=Z+e\) and \(u=0{,}5\,e+w\). The variables \(Z\), \(e\) and \(w\) are independent, centred and have variance 1.

(a) Compute \(\text{\textbf{Cov}}(X,u)\). Is the regressor \(X\) exogenous?

(b) Compute the probability limit of the OLS estimator of the slope, \(\text{\textbf{Cov}}(X,Y)/\text{\textbf{Var}}(X)\).

(c) Check that \(Z\) is a valid instrument, then compute the limit of the instrumental variables estimator \(\text{\textbf{Cov}}(Z,Y)/\text{\textbf{Cov}}(Z,X)\).""",
   r"""(a) The covariance is expanded using its bilinearity:
\[\begin{aligned}\text{\textbf{Cov}}(X,u)&=\text{\textbf{Cov}}(Z+e,\,0{,}5e+w)\\&=0{,}5\,\text{\textbf{Cov}}(Z,e)+\text{\textbf{Cov}}(Z,w)+0{,}5\,\text{\textbf{Var}}(e)+\text{\textbf{Cov}}(e,w)\end{aligned}\]
. The variables being independent, all cross covariances are zero, and \(0{,}5\times 1=0{,}5\) remains. The regressor is correlated with the disturbance: it is endogenous. This is the case of a factor, \(e\), that acts on both \(X\) and \(Y\).

(b) We have \(\text{\textbf{Var}}(X)=\text{\textbf{Var}}(Z)+\text{\textbf{Var}}(e)=2\), and \(\text{\textbf{Cov}}(X,Y)=\text{\textbf{Cov}}(X,2X+u)=2\,\text{\textbf{Var}}(X)+\text{\textbf{Cov}}(X,u)=4+0{,}5=4{,}5\). The OLS slope therefore converges to \(4{,}5/2=2{,}25\), that is \(2+0{,}5/2\): the bias equals \(\text{\textbf{Cov}}(X,u)/\text{\textbf{Var}}(X)=0{,}25\) and does not vanish as the sample grows.

(c) Relevance: \(\text{\textbf{Cov}}(Z,X)=\text{\textbf{Cov}}(Z,Z+e)=\text{\textbf{Var}}(Z)=1\neq 0\). Exogeneity: \(\text{\textbf{Cov}}(Z,u)=\text{\textbf{Cov}}(Z,0{,}5e+w)=0\). The instrument is valid. We have \(\text{\textbf{Cov}}(Z,Y)=\text{\textbf{Cov}}(Z,2X+u)=2\times 1+0=2\), and the instrumental variables estimator converges to \(2/1=2\), the true slope.""")

ex('5.2.2b', 'calculer l’estimateur des variables instrumentales',
   r"""On dispose de cinq observations d'un instrument \(Z\), d'un régresseur \(X\) et d'une variable expliquée \(Y\) :
- Instrument \(Z\) : 1, 2, 3, 4, 5.
- Régresseur \(X\) : 2, 3, 5, 4, 6.
- Variable expliquée \(Y\) : 5, 6, 9, 8, 12.

(a) Calculer les moyennes, puis les sommes \(\sum(Z_i-\overline{\textbf{Z}})(X_i-\overline{\textbf{X}})\) et \(\sum(Z_i-\overline{\textbf{Z}})(Y_i-\overline{\textbf{Y}})\).

(b) En déduire la pente et la constante de l'estimateur des variables instrumentales du modèle \(Y_i=a+bX_i+u_i\).

(c) Calculer la pente des MCO et comparer.""",
   r"""(a) Les moyennes valent \(\overline{\textbf{Z}}=15/5=3\), \(\overline{\textbf{X}}=20/5=4\) et \(\overline{\textbf{Y}}=40/5=8\). Les écarts aux moyennes valent \(-2,-1,0,1,2\) pour \(Z\), \(-2,-1,1,0,2\) pour \(X\) et \(-3,-2,1,0,4\) pour \(Y\). On multiplie terme à terme : \(\sum(Z_i-\overline{\textbf{Z}})(X_i-\overline{\textbf{X}})=4+1+0+0+4=9\) et \(\sum(Z_i-\overline{\textbf{Z}})(Y_i-\overline{\textbf{Y}})=6+2+0+0+8=16\).

(b) Avec un seul instrument, la pente est le rapport des deux covariances empiriques ; le facteur \(1/n\) se simplifie :
\[\widehat{b}_{\text{VI}}=\dfrac{\sum(Z_i-\overline{\textbf{Z}})(Y_i-\overline{\textbf{Y}})}{\sum(Z_i-\overline{\textbf{Z}})(X_i-\overline{\textbf{X}})}=\dfrac{16}{9}\approx 1{,}778\]
La constante s'obtient, comme pour les MCO, en faisant passer la droite par le point moyen : \(\widehat{a}_{\text{VI}}=\overline{\textbf{Y}}-\widehat{b}_{\text{VI}}\overline{\textbf{X}}=8-1{,}778\times 4\approx 0{,}889\).

(c) La pente des MCO vaut \(\sum(X_i-\overline{\textbf{X}})(Y_i-\overline{\textbf{Y}})/\sum(X_i-\overline{\textbf{X}})^2\). Les produits valent \(6+2+1+0+8=17\), les carrés \(4+1+1+0+4=10\), d'où \(\widehat{b}_{\text{MCO}}=1{,}7\). Les deux estimations sont proches ici. L'estimateur des variables instrumentales n'utilise que la part de la variation de \(X\) qui accompagne celle de \(Z\) : si \(X\) était endogène, c'est lui qu'il faudrait retenir, au prix d'une précision moindre.""",
   'computing the instrumental variables estimator',
   r"""Five observations of an instrument \(Z\), a regressor \(X\) and a dependent variable \(Y\) are available:
- Instrument \(Z\): 1, 2, 3, 4, 5.
- Regressor \(X\): 2, 3, 5, 4, 6.
- Dependent variable \(Y\): 5, 6, 9, 8, 12.

(a) Compute the means, then the sums \(\sum(Z_i-\overline{\textbf{Z}})(X_i-\overline{\textbf{X}})\) and \(\sum(Z_i-\overline{\textbf{Z}})(Y_i-\overline{\textbf{Y}})\).

(b) Deduce the slope and the constant of the instrumental variables estimator of the model \(Y_i=a+bX_i+u_i\).

(c) Compute the OLS slope and compare.""",
   r"""(a) The means are \(\overline{\textbf{Z}}=15/5=3\), \(\overline{\textbf{X}}=20/5=4\) and \(\overline{\textbf{Y}}=40/5=8\). The deviations from the means are \(-2,-1,0,1,2\) for \(Z\), \(-2,-1,1,0,2\) for \(X\) and \(-3,-2,1,0,4\) for \(Y\). Multiplying term by term: \(\sum(Z_i-\overline{\textbf{Z}})(X_i-\overline{\textbf{X}})=4+1+0+0+4=9\) and \(\sum(Z_i-\overline{\textbf{Z}})(Y_i-\overline{\textbf{Y}})=6+2+0+0+8=16\).

(b) With a single instrument, the slope is the ratio of the two empirical covariances; the factor \(1/n\) cancels out:
\[\widehat{b}_{\text{VI}}=\dfrac{\sum(Z_i-\overline{\textbf{Z}})(Y_i-\overline{\textbf{Y}})}{\sum(Z_i-\overline{\textbf{Z}})(X_i-\overline{\textbf{X}})}=\dfrac{16}{9}\approx 1{,}778\]
The constant is obtained, as for OLS, by making the line go through the mean point: \(\widehat{a}_{\text{VI}}=\overline{\textbf{Y}}-\widehat{b}_{\text{VI}}\overline{\textbf{X}}=8-1{,}778\times 4\approx 0{,}889\).

(c) The OLS slope equals \(\sum(X_i-\overline{\textbf{X}})(Y_i-\overline{\textbf{Y}})/\sum(X_i-\overline{\textbf{X}})^2\). The products sum to \(6+2+1+0+8=17\), the squares to \(4+1+1+0+4=10\), hence \(\widehat{b}_{\text{MCO}}=1{,}7\). The two estimates are close here. The instrumental variables estimator only uses the part of the variation of \(X\) that goes with that of \(Z\): if \(X\) were endogenous, it is the one to retain, at the cost of lower precision.""")

ex('5.3.1b', 'intervalle de confiance asymptotique',
   r"""Sur \(n=400\) observations, on estime \(\widehat{b}_1=0{,}30\). On ne suppose pas les perturbations gaussiennes, mais on sait que \(\sqrt{n}\,(\widehat{b}_1-b_1)\) converge en loi vers une loi normale centrée, dont la variance est estimée à 16.

(a) En déduire l'écart-type estimé de \(\widehat{b}_1\).

(b) Construire un intervalle de confiance asymptotique de \(b_1\) au niveau de 95 % (\(z_{0{,}025}=1{,}96\)). Peut-on rejeter \(b_1=0\) ?

(c) Que deviendrait l'écart-type avec \(n=1\,600\) observations, la variance asymptotique restant égale à 16 ?""",
   r"""(a) Si \(\sqrt{n}\,(\widehat{b}_1-b_1)\) a approximativement la variance 16, alors \(\widehat{b}_1-b_1\) a approximativement la variance \(16/n\), puisque diviser une variable par \(\sqrt{n}\) divise sa variance par \(n\). L'écart-type vaut donc \(\sqrt{16/400}=4/20=0{,}2\).

(b) Dans un grand échantillon, \((\widehat{b}_1-b_1)/0{,}2\) suit approximativement une loi normale centrée réduite. L'intervalle vaut \(0{,}30\pm 1{,}96\times 0{,}2=0{,}30\pm 0{,}392\), soit \([-0{,}092\,;\,0{,}692]\). Il contient 0 : on ne rejette pas \(b_1=0\) au niveau de 5 %. On le voit aussi avec la statistique \(0{,}30/0{,}2=1{,}5\), inférieure à 1,96 en valeur absolue.

(c) Avec \(n=1\,600\), l'écart-type vaut \(\sqrt{16/1\,600}=4/40=0{,}1\) : quadrupler l'échantillon divise l'écart-type par deux. La statistique deviendrait \(0{,}30/0{,}1=3\), et l'on rejetterait \(b_1=0\). Ces intervalles ne demandent pas la normalité des perturbations, seulement un grand échantillon : c'est l'apport du théorème central limite.""",
   'asymptotic confidence interval',
   r"""On \(n=400\) observations, we estimate \(\widehat{b}_1=0{,}30\). The disturbances are not assumed to be Gaussian, but \(\sqrt{n}\,(\widehat{b}_1-b_1)\) is known to converge in distribution to a centred normal distribution, whose variance is estimated at 16.

(a) Deduce the estimated standard error of \(\widehat{b}_1\).

(b) Build an asymptotic 95% confidence interval for \(b_1\) (\(z_{0{,}025}=1{,}96\)). Can \(b_1=0\) be rejected?

(c) What would the standard error become with \(n=1\,600\) observations, the asymptotic variance remaining equal to 16?""",
   r"""(a) If \(\sqrt{n}\,(\widehat{b}_1-b_1)\) has approximately variance 16, then \(\widehat{b}_1-b_1\) has approximately variance \(16/n\), since dividing a variable by \(\sqrt{n}\) divides its variance by \(n\). The standard error is therefore \(\sqrt{16/400}=4/20=0{,}2\).

(b) In a large sample, \((\widehat{b}_1-b_1)/0{,}2\) approximately follows a standard normal distribution. The interval is \(0{,}30\pm 1{,}96\times 0{,}2=0{,}30\pm 0{,}392\), that is \([-0{,}092\,;\,0{,}692]\). It contains 0: \(b_1=0\) is not rejected at the 5% level. This can also be seen with the statistic \(0{,}30/0{,}2=1{,}5\), below 1.96 in absolute value.

(c) With \(n=1\,600\), the standard error is \(\sqrt{16/1\,600}=4/40=0{,}1\): quadrupling the sample halves the standard error. The statistic would become \(0{,}30/0{,}1=3\), and \(b_1=0\) would be rejected. These intervals do not require normal disturbances, only a large sample: this is what the central limit theorem brings.""")

ex('5.3.2', 'tester les rendements d’échelle constants',
   r"""Sur \(n=500\) entreprises, on estime la fonction de production \(\ln Y_i=b_0+b_1\ln K_i+b_2\ln L_i+u_i\). On obtient \(\widehat{b}_1=0{,}35\) et \(\widehat{b}_2=0{,}70\), avec \(\widehat{\text{\textbf{Var}}}(\widehat{b}_1)=0{,}0016\), \(\widehat{\text{\textbf{Var}}}(\widehat{b}_2)=0{,}0025\) et \(\widehat{\text{\textbf{Cov}}}(\widehat{b}_1,\widehat{b}_2)=-0{,}0010\). On veut tester les rendements d'échelle constants, \((H_0):b_1+b_2=1\).

(a) Écrire l'hypothèse sous la forme \(\textbf{c}^T\textbf{b}=r\) et calculer \(\textbf{c}^T\widehat{\textbf{b}}\).

(b) Calculer la variance estimée de \(\widehat{b}_1+\widehat{b}_2\), puis son écart-type.

(c) Calculer la statistique de test et conclure au niveau de 5 %, sans supposer les perturbations gaussiennes.""",
   r"""(a) Avec \(\textbf{b}=(b_0,b_1,b_2)^T\), on pose \(\textbf{c}=(0,1,1)^T\) et \(r=1\) : \(\textbf{c}^T\textbf{b}=b_1+b_2\). On a \(\textbf{c}^T\widehat{\textbf{b}}=0{,}35+0{,}70=1{,}05\).

(b) La variance d'une somme fait intervenir la covariance :
\[\begin{aligned}\widehat{\text{\textbf{Var}}}(\widehat{b}_1+\widehat{b}_2)&=\widehat{\text{\textbf{Var}}}(\widehat{b}_1)+\widehat{\text{\textbf{Var}}}(\widehat{b}_2)+2\,\widehat{\text{\textbf{Cov}}}(\widehat{b}_1,\widehat{b}_2)\\&=0{,}0016+0{,}0025-0{,}0020=0{,}0021\end{aligned}\]
. L'écart-type vaut \(\sqrt{0{,}0021}\approx 0{,}0458\). Oublier la covariance donnerait \(\sqrt{0{,}0041}\approx 0{,}064\), une valeur fausse.

(c) La statistique vaut :
\[\dfrac{\textbf{c}^T\widehat{\textbf{b}}-r}{\widehat{\sigma}_{\textbf{c}^T\widehat{\textbf{b}}}}=\dfrac{1{,}05-1}{0{,}0458}\approx 1{,}09\]
Avec 500 observations, elle suit approximativement une loi normale centrée réduite sous l'hypothèse nulle, même sans normalité des perturbations. Comme \(1{,}09<1{,}96\), on ne rejette pas les rendements d'échelle constants au niveau de 5 %.""",
   'testing constant returns to scale',
   r"""On \(n=500\) firms, the production function \(\ln Y_i=b_0+b_1\ln K_i+b_2\ln L_i+u_i\) is estimated. We obtain \(\widehat{b}_1=0{,}35\) and \(\widehat{b}_2=0{,}70\), with \(\widehat{\text{\textbf{Var}}}(\widehat{b}_1)=0{,}0016\), \(\widehat{\text{\textbf{Var}}}(\widehat{b}_2)=0{,}0025\) and \(\widehat{\text{\textbf{Cov}}}(\widehat{b}_1,\widehat{b}_2)=-0{,}0010\). We want to test constant returns to scale, \((H_0):b_1+b_2=1\).

(a) Write the hypothesis in the form \(\textbf{c}^T\textbf{b}=r\) and compute \(\textbf{c}^T\widehat{\textbf{b}}\).

(b) Compute the estimated variance of \(\widehat{b}_1+\widehat{b}_2\), then its standard error.

(c) Compute the test statistic and conclude at the 5% level, without assuming Gaussian disturbances.""",
   r"""(a) With \(\textbf{b}=(b_0,b_1,b_2)^T\), we set \(\textbf{c}=(0,1,1)^T\) and \(r=1\): \(\textbf{c}^T\textbf{b}=b_1+b_2\). We have \(\textbf{c}^T\widehat{\textbf{b}}=0{,}35+0{,}70=1{,}05\).

(b) The variance of a sum involves the covariance:
\[\begin{aligned}\widehat{\text{\textbf{Var}}}(\widehat{b}_1+\widehat{b}_2)&=\widehat{\text{\textbf{Var}}}(\widehat{b}_1)+\widehat{\text{\textbf{Var}}}(\widehat{b}_2)+2\,\widehat{\text{\textbf{Cov}}}(\widehat{b}_1,\widehat{b}_2)\\&=0{,}0016+0{,}0025-0{,}0020=0{,}0021\end{aligned}\]
. The standard error is \(\sqrt{0{,}0021}\approx 0{,}0458\). Forgetting the covariance would give \(\sqrt{0{,}0041}\approx 0{,}064\), a wrong value.

(c) The statistic is:
\[\dfrac{\textbf{c}^T\widehat{\textbf{b}}-r}{\widehat{\sigma}_{\textbf{c}^T\widehat{\textbf{b}}}}=\dfrac{1{,}05-1}{0{,}0458}\approx 1{,}09\]
With 500 observations, it approximately follows a standard normal distribution under the null hypothesis, even without normal disturbances. Since \(1{,}09<1{,}96\), constant returns to scale are not rejected at the 5% level.""")

ex('5.3.2b', 'statistique de Fisher et loi du khi-deux asymptotique',
   r"""Sur \(n=1\,000\) observations, un modèle à \(K=5\) coefficients a une somme des carrés des résidus de 2 400. Le modèle qui impose \(p=2\) contraintes linéaires a une somme des carrés des résidus de 2 424. On ne suppose pas les perturbations gaussiennes.

(a) Calculer la statistique de Fisher du test des deux contraintes.

(b) Utiliser la loi asymptotique de \(p\,F\) pour conclure au niveau de 5 % (le quantile d'ordre 0,95 de la loi du \(\chi^2\) à 2 degrés de liberté vaut 5,99).

(c) Le quantile d'ordre 0,95 de la loi \(\mathcal{F}(2,995)\) vaut environ 3,00. Comparer avec la conclusion de (b).""",
   r"""(a) On a \(n-K=1\,000-5=995\). La statistique vaut :
\[F=\dfrac{(2\,424-2\,400)/2}{2\,400/995}=\dfrac{12}{2{,}412}\approx 4{,}97\]

(b) Sans normalité, \(p\,F\) suit asymptotiquement une loi du \(\chi^2\) à \(p\) degrés de liberté sous l'hypothèse nulle. On a \(2\times 4{,}97=9{,}95>5{,}99\) : on rejette les deux contraintes au niveau de 5 %.

(c) On a aussi \(4{,}97>3{,}00\) : la conclusion est la même. Ce n'est pas un hasard : quand \(n-K\) est grand, la loi \(\mathcal{F}(p,n-K)\) est proche de la loi d'un \(\chi^2(p)\) divisé par \(p\), et le quantile 3,00 est proche de \(5{,}99/2\approx 3{,}00\). Dans un grand échantillon, le test de Fisher usuel reste donc valable même sans normalité.""",
   'Fisher statistic and asymptotic chi-squared distribution',
   r"""On \(n=1\,000\) observations, a model with \(K=5\) coefficients has a sum of squared residuals of 2,400. The model that imposes \(p=2\) linear restrictions has a sum of squared residuals of 2,424. The disturbances are not assumed to be Gaussian.

(a) Compute the Fisher statistic of the test of the two restrictions.

(b) Use the asymptotic distribution of \(p\,F\) to conclude at the 5% level (the 0.95 quantile of the \(\chi^2\) distribution with 2 degrees of freedom is 5.99).

(c) The 0.95 quantile of the \(\mathcal{F}(2,995)\) distribution is about 3.00. Compare with the conclusion of (b).""",
   r"""(a) We have \(n-K=1\,000-5=995\). The statistic is:
\[F=\dfrac{(2\,424-2\,400)/2}{2\,400/995}=\dfrac{12}{2{,}412}\approx 4{,}97\]

(b) Without normality, \(p\,F\) asymptotically follows a \(\chi^2\) distribution with \(p\) degrees of freedom under the null hypothesis. We have \(2\times 4{,}97=9{,}95>5{,}99\): the two restrictions are rejected at the 5% level.

(c) We also have \(4{,}97>3{,}00\): the conclusion is the same. This is no coincidence: when \(n-K\) is large, the \(\mathcal{F}(p,n-K)\) distribution is close to that of a \(\chi^2(p)\) divided by \(p\), and the quantile 3.00 is close to \(5{,}99/2\approx 3{,}00\). In a large sample, the usual Fisher test therefore remains valid even without normality.""")

# ============================================================================ data mining
ex('B.2.0p1', 'imputation par la moyenne',
   r"""Une variable est observée pour 8 des 10 individus d'un échantillon ; les valeurs observées sont 4, 6, 5, 7, 8, 6, 5 et 7.

(a) Calculer la moyenne et la variance empirique (divisée par le nombre de valeurs) des valeurs observées.

(b) On remplace les deux valeurs manquantes par la moyenne. Calculer la moyenne et la variance empirique des 10 valeurs obtenues, et vérifier la relation donnée dans le cours.

(c) La variable est le revenu, et ce sont les deux revenus les plus élevés qui manquent, car leurs titulaires ont refusé de répondre. De quel mécanisme s'agit-il, et que vaut alors l'imputation par la moyenne ?""",
   r"""(a) La somme des valeurs vaut \(4+6+5+7+8+6+5+7=48\), et la moyenne \(48/8=6\). Les écarts à la moyenne valent \(-2,0,-1,1,2,0,-1,1\), leurs carrés \(4,0,1,1,4,0,1,1\), de somme 12. La variance empirique vaut \(12/8=1{,}5\).

(b) On ajoute deux valeurs égales à 6 : la somme devient \(48+12=60\) et la moyenne \(60/10=6\), inchangée. Les deux valeurs ajoutées ont un écart nul à la moyenne : la somme des carrés des écarts reste égale à 12, mais elle est désormais divisée par 10. La variance vaut \(12/10=1{,}2\), soit \(1{,}5\times 8/10\) : elle est multipliée par la part \(n_1/n=0{,}8\) des valeurs observées. L'imputation par la moyenne sous-estime donc la dispersion.

(c) Le fait que la valeur manque dépend de la valeur elle-même : c'est le mécanisme non aléatoire (MNAR). La moyenne des valeurs observées sous-estime alors la vraie moyenne, et l'imputation par cette moyenne reproduit le biais au lieu de le corriger. Aucune méthode simple ne suffit dans ce cas : il faut une information supplémentaire sur la raison des non-réponses.""",
   'mean imputation',
   r"""A variable is observed for 8 of the 10 individuals of a sample; the observed values are 4, 6, 5, 7, 8, 6, 5 and 7.

(a) Compute the mean and the empirical variance (divided by the number of values) of the observed values.

(b) The two missing values are replaced by the mean. Compute the mean and the empirical variance of the 10 values obtained, and check the relation given in the course.

(c) The variable is income, and it is the two highest incomes that are missing, because their holders refused to answer. Which mechanism is this, and what is mean imputation then worth?""",
   r"""(a) The sum of the values is \(4+6+5+7+8+6+5+7=48\), and the mean \(48/8=6\). The deviations from the mean are \(-2,0,-1,1,2,0,-1,1\), their squares \(4,0,1,1,4,0,1,1\), with sum 12. The empirical variance is \(12/8=1{,}5\).

(b) Two values equal to 6 are added: the sum becomes \(48+12=60\) and the mean \(60/10=6\), unchanged. The two added values have a zero deviation from the mean: the sum of squared deviations remains equal to 12, but it is now divided by 10. The variance is \(12/10=1{,}2\), that is \(1{,}5\times 8/10\): it is multiplied by the share \(n_1/n=0{,}8\) of observed values. Mean imputation therefore underestimates the spread.

(c) Whether the value is missing depends on the value itself: this is the missing not at random mechanism (MNAR). The mean of the observed values then underestimates the true mean, and imputing this mean reproduces the bias instead of correcting it. No simple method suffices in this case: additional information on the reason for non-response is needed.""")

ex('B.2.0p3', 'indicatrices et modalité de référence',
   r"""Une variable qualitative « région » a trois modalités : Nord, Sud et Est. On régresse une variable \(Y\) sur une constante et les indicatrices \(D_{\text{Sud}}\) et \(D_{\text{Est}}\) : \(Y_i=b_0+b_1D_{\text{Sud},i}+b_2D_{\text{Est},i}+u_i\). Dans l'échantillon, la moyenne de \(Y\) vaut 10 au Nord, 12 au Sud et 9 à l'Est.

(a) Les MCO d'un tel modèle reproduisent les moyennes de chaque groupe. En déduire \(\widehat{b}_0\), \(\widehat{b}_1\) et \(\widehat{b}_2\), et les interpréter.

(b) Pourquoi ne peut-on pas ajouter aussi l'indicatrice \(D_{\text{Nord}}\) ?

(c) On code à la place la région par un entier : 1 pour le Nord, 2 pour le Sud, 3 pour l'Est. Montrer qu'une seule pente ne peut pas reproduire les trois moyennes.""",
   r"""(a) Pour un individu du Nord, les deux indicatrices valent 0 et la prédiction vaut \(b_0\) : on a donc \(\widehat{b}_0=10\). Pour un individu du Sud, la prédiction vaut \(b_0+b_1\) : \(\widehat{b}_1=12-10=2\). Pour un individu de l'Est, elle vaut \(b_0+b_2\) : \(\widehat{b}_2=9-10=-1\). La constante est la moyenne de la modalité de référence, le Nord ; chaque coefficient est l'écart entre la moyenne de sa modalité et celle du Nord.

(b) Chaque individu appartient à une et une seule région : pour tout \(i\), \(D_{\text{Nord},i}+D_{\text{Sud},i}+D_{\text{Est},i}=1\). La somme des trois colonnes d'indicatrices est égale à la colonne de la constante : les colonnes de \(\textbf{X}\) sont liées, la matrice \(\textbf{X}^T\textbf{X}\) n'est pas inversible, et les coefficients ne sont pas identifiés.

(c) Avec le codage entier, le modèle s'écrit \(Y_i=a+c\,R_i+u_i\), où \(R_i\) vaut 1, 2 ou 3. Passer du Nord au Sud ajouterait \(c\) à la moyenne, et passer du Sud à l'Est encore \(c\). Les données demandent \(+2\) puis \(-3\) : aucune valeur de \(c\) ne convient. Le codage entier impose un ordre et des écarts égaux qui n'ont pas de sens pour une variable nominale.""",
   'dummies and reference category',
   r"""A qualitative variable “region” has three categories: North, South and East. A variable \(Y\) is regressed on a constant and the dummies \(D_{\text{Sud}}\) and \(D_{\text{Est}}\): \(Y_i=b_0+b_1D_{\text{Sud},i}+b_2D_{\text{Est},i}+u_i\). In the sample, the mean of \(Y\) is 10 in the North, 12 in the South and 9 in the East.

(a) The OLS of such a model reproduce the means of each group. Deduce \(\widehat{b}_0\), \(\widehat{b}_1\) and \(\widehat{b}_2\), and interpret them.

(b) Why can the dummy \(D_{\text{Nord}}\) not be added as well?

(c) The region is instead coded by an integer: 1 for the North, 2 for the South, 3 for the East. Show that a single slope cannot reproduce the three means.""",
   r"""(a) For an individual from the North, both dummies equal 0 and the prediction is \(b_0\): hence \(\widehat{b}_0=10\). For an individual from the South, the prediction is \(b_0+b_1\): \(\widehat{b}_1=12-10=2\). For an individual from the East, it is \(b_0+b_2\): \(\widehat{b}_2=9-10=-1\). The constant is the mean of the reference category, the North; each coefficient is the gap between the mean of its category and that of the North.

(b) Each individual belongs to one and only one region: for all \(i\), \(D_{\text{Nord},i}+D_{\text{Sud},i}+D_{\text{Est},i}=1\). The sum of the three dummy columns equals the constant column: the columns of \(\textbf{X}\) are linearly dependent, the matrix \(\textbf{X}^T\textbf{X}\) is not invertible, and the coefficients are not identified.

(c) With integer coding, the model reads \(Y_i=a+c\,R_i+u_i\), where \(R_i\) equals 1, 2 or 3. Going from North to South would add \(c\) to the mean, and going from South to East another \(c\). The data require \(+2\) then \(-3\): no value of \(c\) works. Integer coding imposes an order and equal gaps that make no sense for a nominal variable.""")

ex('B.2.1p1', 'fonction de perte et meilleur prédicteur constant',
   r"""Une variable \(Y\) prend les valeurs 2, 4 et 9 avec les probabilités 0,5, 0,3 et 0,2. On cherche le meilleur prédicteur constant \(c\).

(a) Pour la perte quadratique, le risque vaut \(R(c)=\mathbb{E}\left[(Y-c)^2\right]\). Montrer qu'il est minimal en \(c=\mathbb{E}[Y]\), puis calculer ce minimum.

(b) Pour la perte absolue, le risque vaut \(\mathbb{E}\left[|Y-c|\right]\). Calculer ce risque pour \(c=2\), \(c=3\) et \(c=4\). Que remarque-t-on ?

(c) Quelle leçon en tirer pour le choix d'une fonction de perte ?""",
   r"""(a) On développe : \(R(c)=\mathbb{E}[Y^2]-2c\,\mathbb{E}[Y]+c^2\). C'est un polynôme du second degré en \(c\), de dérivée \(-2\mathbb{E}[Y]+2c\), nulle en \(c=\mathbb{E}[Y]\), où il est minimal. On a \(\mathbb{E}[Y]=0{,}5\times 2+0{,}3\times 4+0{,}2\times 9=1+1{,}2+1{,}8=4\). Le minimum vaut \(R(4)=\text{\textbf{Var}}(Y)=\mathbb{E}[Y^2]-16\), avec \(\mathbb{E}[Y^2]=0{,}5\times 4+0{,}3\times 16+0{,}2\times 81=2+4{,}8+16{,}2=23\), d'où \(R(4)=7\).

(b) Pour \(c=2\) : \(0{,}5\times 0+0{,}3\times 2+0{,}2\times 7=0{,}6+1{,}4=2\). Pour \(c=3\) : \(0{,}5\times 1+0{,}3\times 1+0{,}2\times 6=0{,}5+0{,}3+1{,}2=2\). Pour \(c=4\) : \(0{,}5\times 2+0{,}3\times 0+0{,}2\times 5=1+1=2\). Le risque est constant, égal à 2, entre 2 et 4 : tout point de \([2\,;\,4]\) est une médiane, puisque \(\P(Y\leq 2)=0{,}5\) et \(\P(Y\geq 4)=0{,}5\). La moyenne 4 est ici aussi une médiane, mais ce n'est pas le cas en général.

(c) Le meilleur prédicteur dépend de la perte : la perte quadratique conduit à la moyenne, sensible aux valeurs extrêmes comme 9 ; la perte absolue conduit à la médiane, qui ne l'est pas. On choisit la perte selon ce que coûte réellement une erreur dans l'application.""",
   'loss function and best constant predictor',
   r"""A variable \(Y\) takes the values 2, 4 and 9 with probabilities 0.5, 0.3 and 0.2. We look for the best constant predictor \(c\).

(a) For the quadratic loss, the risk is \(R(c)=\mathbb{E}\left[(Y-c)^2\right]\). Show that it is minimal at \(c=\mathbb{E}[Y]\), then compute this minimum.

(b) For the absolute loss, the risk is \(\mathbb{E}\left[|Y-c|\right]\). Compute this risk for \(c=2\), \(c=3\) and \(c=4\). What do you notice?

(c) What lesson can be drawn for the choice of a loss function?""",
   r"""(a) Expanding: \(R(c)=\mathbb{E}[Y^2]-2c\,\mathbb{E}[Y]+c^2\). It is a second-degree polynomial in \(c\), with derivative \(-2\mathbb{E}[Y]+2c\), zero at \(c=\mathbb{E}[Y]\), where it is minimal. We have \(\mathbb{E}[Y]=0{,}5\times 2+0{,}3\times 4+0{,}2\times 9=1+1{,}2+1{,}8=4\). The minimum is \(R(4)=\text{\textbf{Var}}(Y)=\mathbb{E}[Y^2]-16\), with \(\mathbb{E}[Y^2]=0{,}5\times 4+0{,}3\times 16+0{,}2\times 81=2+4{,}8+16{,}2=23\), hence \(R(4)=7\).

(b) For \(c=2\): \(0{,}5\times 0+0{,}3\times 2+0{,}2\times 7=0{,}6+1{,}4=2\). For \(c=3\): \(0{,}5\times 1+0{,}3\times 1+0{,}2\times 6=0{,}5+0{,}3+1{,}2=2\). For \(c=4\): \(0{,}5\times 2+0{,}3\times 0+0{,}2\times 5=1+1=2\). The risk is constant, equal to 2, between 2 and 4: every point of \([2\,;\,4]\) is a median, since \(\P(Y\leq 2)=0{,}5\) and \(\P(Y\geq 4)=0{,}5\). The mean 4 is also a median here, but this is not the case in general.

(c) The best predictor depends on the loss: the quadratic loss leads to the mean, sensitive to extreme values such as 9; the absolute loss leads to the median, which is not. The loss is chosen according to what an error really costs in the application.""")

ex('B.2.1ap1', 'décomposition biais-variance et validation croisée',
   r"""En un point \(x\), le bruit a une variance \(\sigma^2=4\). Un modèle simple A a un biais de 2 et une variance de 0,5 ; un modèle souple B a un biais de 0,5 et une variance de 3.

(a) Calculer l'erreur quadratique de prédiction de chaque modèle en \(x\). Lequel est préférable ?

(b) Une validation croisée à 5 blocs du modèle B donne les erreurs 7,1, 6,8, 7,5, 7,0 et 7,6. Quelle estimation de son erreur de généralisation en tire-t-on ?

(c) Pourquoi ne choisit-on pas entre A et B en comparant leurs erreurs sur le jeu de test ?""",
   r"""(a) L'erreur se décompose en \(\sigma^2+\text{biais}^2+\text{variance}\). Pour A : \(4+2^2+0{,}5=8{,}5\). Pour B : \(4+0{,}5^2+3=4+0{,}25+3=7{,}25\). Le modèle B est préférable : sa variance plus forte est plus que compensée par un biais beaucoup plus faible. Aucun modèle ne descend sous 4, l'erreur irréductible due au bruit.

(b) On fait la moyenne des cinq erreurs : \((7{,}1+6{,}8+7{,}5+7{,}0+7{,}6)/5=36/5=7{,}2\). C'est l'estimation de l'erreur de généralisation de B, proche de la valeur théorique 7,25. L'écart entre blocs, de 6,8 à 7,6, donne une idée de l'incertitude de cette estimation.

(c) Si l'on choisit le modèle d'après le jeu de test, celui-ci sert à la décision, et l'erreur mesurée sur lui devient trop optimiste : il ne joue plus le rôle de données inédites. On choisit donc par validation croisée sur le seul jeu d'entraînement, et le jeu de test ne sert qu'une fois, à la fin, pour mesurer l'erreur du modèle retenu.""",
   'bias-variance decomposition and cross-validation',
   r"""At a point \(x\), the noise has variance \(\sigma^2=4\). A simple model A has a bias of 2 and a variance of 0.5; a flexible model B has a bias of 0.5 and a variance of 3.

(a) Compute the squared prediction error of each model at \(x\). Which one is preferable?

(b) A 5-fold cross-validation of model B gives the errors 7.1, 6.8, 7.5, 7.0 and 7.6. What estimate of its generalisation error does this give?

(c) Why is the choice between A and B not made by comparing their errors on the test set?""",
   r"""(a) The error splits into \(\sigma^2+\text{bias}^2+\text{variance}\). For A: \(4+2^2+0{,}5=8{,}5\). For B: \(4+0{,}5^2+3=4+0{,}25+3=7{,}25\). Model B is preferable: its larger variance is more than offset by a much smaller bias. No model goes below 4, the irreducible error due to the noise.

(b) The five errors are averaged: \((7{,}1+6{,}8+7{,}5+7{,}0+7{,}6)/5=36/5=7{,}2\). This is the estimate of the generalisation error of B, close to the theoretical value 7.25. The spread between folds, from 6.8 to 7.6, gives an idea of the uncertainty of this estimate.

(c) If the model is chosen according to the test set, the test set is used for the decision, and the error measured on it becomes too optimistic: it no longer plays the role of unseen data. The choice is therefore made by cross-validation on the training set only, and the test set is used only once, at the end, to measure the error of the retained model.""")

ex('B.2.1bp2', 'une étape de gradient boosting à la main',
   r"""On ajuste un gradient boosting pour la perte quadratique à quatre observations, \(y=3, 5, 8, 12\), avec un taux d'apprentissage \(\nu=0{,}1\).

(a) Le modèle de départ \(F_0\) est la constante qui minimise la perte. La calculer, puis calculer les pseudo-résidus.

(b) Le premier arbre sépare les deux premières observations des deux dernières, et chaque feuille prédit la moyenne des pseudo-résidus qu'elle contient. Calculer \(F_1=F_0+\nu h_1\) pour chaque observation, puis la somme des carrés des résidus avant et après cette étape.

(c) Pour une variable \(y\in\{0,1\}\) et la perte logistique, les pseudo-résidus valent \(y_i-p_i\). Les calculer pour deux individus de probabilité prédite \(p=0{,}7\), l'un avec \(y=1\), l'autre avec \(y=0\).""",
   r"""(a) Pour la perte quadratique, la meilleure constante est la moyenne : \(F_0=(3+5+8+12)/4=28/4=7\). Les pseudo-résidus sont les résidus \(y_i-F_0\) : \(-4\), \(-2\), 1 et 5.

(b) La première feuille contient les résidus \(-4\) et \(-2\), de moyenne \(-3\) ; la seconde 1 et 5, de moyenne 3. On a donc \(F_1=7+0{,}1\times(-3)=6{,}7\) pour les deux premières observations et \(F_1=7+0{,}1\times 3=7{,}3\) pour les deux dernières. Les nouveaux résidus valent \(3-6{,}7=-3{,}7\), \(5-6{,}7=-1{,}7\), \(8-7{,}3=0{,}7\) et \(12-7{,}3=4{,}7\). La somme des carrés passe de \(16+4+1+25=46\) à \(13{,}69+2{,}89+0{,}49+22{,}09=39{,}16\). Le petit taux d'apprentissage fait un pas prudent : il faudra de nombreux arbres, mais chacun corrige un peu les erreurs des précédents.

(c) Pour \(y=1\) : \(1-0{,}7=0{,}3\) ; pour \(y=0\) : \(0-0{,}7=-0{,}7\). Le prochain arbre poussera vers le haut la prédiction du premier individu, bien classé mais pas assez sûrement, et vers le bas celle du second, mal classé, avec plus de force.""",
   'one step of gradient boosting by hand',
   r"""A gradient boosting for the quadratic loss is fitted to four observations, \(y=3, 5, 8, 12\), with a learning rate \(\nu=0{,}1\).

(a) The starting model \(F_0\) is the constant that minimises the loss. Compute it, then compute the pseudo-residuals.

(b) The first tree separates the first two observations from the last two, and each leaf predicts the mean of the pseudo-residuals it contains. Compute \(F_1=F_0+\nu h_1\) for each observation, then the sum of squared residuals before and after this step.

(c) For a variable \(y\in\{0,1\}\) and the logistic loss, the pseudo-residuals are \(y_i-p_i\). Compute them for two individuals with predicted probability \(p=0{,}7\), one with \(y=1\), the other with \(y=0\).""",
   r"""(a) For the quadratic loss, the best constant is the mean: \(F_0=(3+5+8+12)/4=28/4=7\). The pseudo-residuals are the residuals \(y_i-F_0\): \(-4\), \(-2\), 1 and 5.

(b) The first leaf contains the residuals \(-4\) and \(-2\), with mean \(-3\); the second 1 and 5, with mean 3. Hence \(F_1=7+0{,}1\times(-3)=6{,}7\) for the first two observations and \(F_1=7+0{,}1\times 3=7{,}3\) for the last two. The new residuals are \(3-6{,}7=-3{,}7\), \(5-6{,}7=-1{,}7\), \(8-7{,}3=0{,}7\) and \(12-7{,}3=4{,}7\). The sum of squares goes from \(16+4+1+25=46\) to \(13{,}69+2{,}89+0{,}49+22{,}09=39{,}16\). The small learning rate takes a cautious step: many trees will be needed, but each corrects a little of the errors of the previous ones.

(c) For \(y=1\): \(1-0{,}7=0{,}3\); for \(y=0\): \(0-0{,}7=-0{,}7\). The next tree will push up the prediction of the first individual, correctly classified but not confidently enough, and push down that of the second, misclassified, more strongly.""")

ex('B.2.3p1', 'marge d’un hyperplan séparateur',
   r"""Dans le plan, on considère la règle \(f(\textbf{x})=x_1+x_2-3\) : on prédit la classe \(+1\) si \(f(\textbf{x})>0\) et la classe \(-1\) sinon. Quatre points sont donnés : \(A=(1,1)\) et \(D=(0,2)\), de classe \(-1\) ; \(B=(3,2)\) et \(C=(2,2)\), de classe \(+1\).

(a) Vérifier que l'hyperplan sépare les deux classes.

(b) Calculer la distance de chaque point à l'hyperplan, \(|f(\textbf{x})|/\lVert\textbf{w}\rVert\), avec \(\textbf{w}=(1,1)\).

(c) Quels sont les vecteurs de support ? Quelle est la largeur de la marge ?""",
   r"""(a) On calcule \(f(A)=1+1-3=-1<0\), \(f(D)=0+2-3=-1<0\), \(f(B)=3+2-3=2>0\) et \(f(C)=2+2-3=1>0\). Les points de classe \(-1\) sont du côté négatif, ceux de classe \(+1\) du côté positif : l'hyperplan sépare les classes.

(b) On a \(\lVert\textbf{w}\rVert=\sqrt{1^2+1^2}=\sqrt{2}\approx 1{,}414\). Les distances valent \(1/\sqrt{2}\approx 0{,}707\) pour \(A\), \(C\) et \(D\), et \(2/\sqrt{2}=\sqrt{2}\approx 1{,}414\) pour \(B\).

(c) Les vecteurs de support sont les points les plus proches de l'hyperplan, pour lesquels \(|f(\textbf{x})|=1\) : \(A\), \(C\) et \(D\). La marge, bande entre les droites \(f=-1\) et \(f=+1\), a pour largeur \(2/\lVert\textbf{w}\rVert=2/\sqrt{2}=\sqrt{2}\approx 1{,}414\). Déplacer \(B\), qui n'est pas un vecteur de support, sans franchir la marge ne changerait pas l'hyperplan.""",
   'margin of a separating hyperplane',
   r"""In the plane, consider the rule \(f(\textbf{x})=x_1+x_2-3\): class \(+1\) is predicted if \(f(\textbf{x})>0\) and class \(-1\) otherwise. Four points are given: \(A=(1,1)\) and \(D=(0,2)\), of class \(-1\); \(B=(3,2)\) and \(C=(2,2)\), of class \(+1\).

(a) Check that the hyperplane separates the two classes.

(b) Compute the distance of each point to the hyperplane, \(|f(\textbf{x})|/\lVert\textbf{w}\rVert\), with \(\textbf{w}=(1,1)\).

(c) Which are the support vectors? What is the width of the margin?""",
   r"""(a) We compute \(f(A)=1+1-3=-1<0\), \(f(D)=0+2-3=-1<0\), \(f(B)=3+2-3=2>0\) and \(f(C)=2+2-3=1>0\). The points of class \(-1\) lie on the negative side, those of class \(+1\) on the positive side: the hyperplane separates the classes.

(b) We have \(\lVert\textbf{w}\rVert=\sqrt{1^2+1^2}=\sqrt{2}\approx 1{,}414\). The distances are \(1/\sqrt{2}\approx 0{,}707\) for \(A\), \(C\) and \(D\), and \(2/\sqrt{2}=\sqrt{2}\approx 1{,}414\) for \(B\).

(c) The support vectors are the points closest to the hyperplane, for which \(|f(\textbf{x})|=1\): \(A\), \(C\) and \(D\). The margin, the band between the lines \(f=-1\) and \(f=+1\), has width \(2/\lVert\textbf{w}\rVert=2/\sqrt{2}=\sqrt{2}\approx 1{,}414\). Moving \(B\), which is not a support vector, without crossing the margin would not change the hyperplane.""")

ex('B.2.4ip1', 'importance des variables par permutation',
   r"""Un modèle a une erreur quadratique moyenne de 10 sur le jeu de test. Quand on permute les valeurs d'une variable entre les individus du jeu de test, l'erreur devient 25 pour \(X_1\), 11 pour \(X_2\) et 10,2 pour \(X_3\).

(a) Calculer l'importance de chaque variable, en différence puis en rapport, et classer les variables.

(b) Les variables \(X_2\) et \(X_3\) ont une corrélation de 0,95. Peut-on conclure que \(X_3\) est inutile ?

(c) Peut-on conclure qu'une hausse de \(X_1\) fait varier la variable expliquée ?""",
   r"""(a) En différence : \(25-10=15\) pour \(X_1\), \(11-10=1\) pour \(X_2\), \(10{,}2-10=0{,}2\) pour \(X_3\). En rapport : \(25/10=2{,}5\), \(11/10=1{,}1\) et \(10{,}2/10=1{,}02\). Le classement est le même : \(X_1\) est de loin la variable dont le modèle se sert le plus ; sans elle, l'erreur est multipliée par 2,5.

(b) Non. Quand on permute \(X_3\), le modèle peut se reporter sur \(X_2\), qui porte presque la même information : l'erreur augmente peu. Les deux variables se partagent l'importance, et chacune paraît peu importante prise isolément. Il faudrait permuter \(X_2\) et \(X_3\) ensemble pour mesurer l'importance de l'information qu'elles portent.

(c) Non. L'importance mesure l'usage que le modèle fait de la variable pour prédire, pas son effet causal : \(X_1\) peut être corrélée à une cause du résultat sans en être une elle-même.""",
   'permutation importance of variables',
   r"""A model has a mean squared error of 10 on the test set. When the values of a variable are shuffled between the individuals of the test set, the error becomes 25 for \(X_1\), 11 for \(X_2\) and 10.2 for \(X_3\).

(a) Compute the importance of each variable, as a difference then as a ratio, and rank the variables.

(b) The variables \(X_2\) and \(X_3\) have a correlation of 0.95. Can it be concluded that \(X_3\) is useless?

(c) Can it be concluded that a rise in \(X_1\) changes the dependent variable?""",
   r"""(a) As a difference: \(25-10=15\) for \(X_1\), \(11-10=1\) for \(X_2\), \(10{,}2-10=0{,}2\) for \(X_3\). As a ratio: \(25/10=2{,}5\), \(11/10=1{,}1\) and \(10{,}2/10=1{,}02\). The ranking is the same: \(X_1\) is by far the variable the model uses most; without it, the error is multiplied by 2.5.

(b) No. When \(X_3\) is shuffled, the model can fall back on \(X_2\), which carries almost the same information: the error rises little. The two variables share the importance, and each seems unimportant taken alone. Both \(X_2\) and \(X_3\) would have to be shuffled together to measure the importance of the information they carry.

(c) No. Importance measures the use the model makes of the variable to predict, not its causal effect: \(X_1\) may be correlated with a cause of the outcome without being one itself.""")

ex('B.2.4ip2', 'courbes individuelles et dépendance partielle',
   r"""Un modèle prédit \(\widehat{f}(x_1,x_2)=2x_1+x_1x_2\). Trois individus ont pour valeurs de \(x_2\) respectivement 0, 1 et 2.

(a) Écrire la courbe individuelle de chaque individu, \(z\mapsto\widehat{f}(z,x_{2,i})\), et donner sa pente.

(b) Calculer la dépendance partielle de \(x_1\), moyenne des trois courbes individuelles.

(c) Que révèlent les courbes individuelles que la dépendance partielle masque ?""",
   r"""(a) Pour \(x_2=0\) : \(z\mapsto 2z\), de pente 2. Pour \(x_2=1\) : \(z\mapsto 2z+z=3z\), de pente 3. Pour \(x_2=2\) : \(z\mapsto 2z+2z=4z\), de pente 4.

(b) On fait la moyenne des trois courbes : \(z\mapsto(2z+3z+4z)/3=3z\). La dépendance partielle est une droite de pente 3 : en moyenne, augmenter \(x_1\) d'une unité augmente la prédiction de 3.

(c) Les pentes individuelles vont de 2 à 4 : l'effet de \(x_1\) dépend de \(x_2\). C'est une interaction, due au terme \(x_1x_2\). La dépendance partielle, droite unique de pente 3, ne la montre pas ; les courbes individuelles, non parallèles, la font voir.""",
   'individual curves and partial dependence',
   r"""A model predicts \(\widehat{f}(x_1,x_2)=2x_1+x_1x_2\). Three individuals have the values 0, 1 and 2 of \(x_2\) respectively.

(a) Write the individual curve of each individual, \(z\mapsto\widehat{f}(z,x_{2,i})\), and give its slope.

(b) Compute the partial dependence of \(x_1\), the mean of the three individual curves.

(c) What do the individual curves reveal that partial dependence hides?""",
   r"""(a) For \(x_2=0\): \(z\mapsto 2z\), with slope 2. For \(x_2=1\): \(z\mapsto 2z+z=3z\), with slope 3. For \(x_2=2\): \(z\mapsto 2z+2z=4z\), with slope 4.

(b) The three curves are averaged: \(z\mapsto(2z+3z+4z)/3=3z\). Partial dependence is a line with slope 3: on average, raising \(x_1\) by one unit raises the prediction by 3.

(c) The individual slopes range from 2 to 4: the effect of \(x_1\) depends on \(x_2\). This is an interaction, due to the term \(x_1x_2\). Partial dependence, a single line with slope 3, does not show it; the individual curves, which are not parallel, make it visible.""")

ex('B.3.1p1', 'test de Levene à la main',
   r"""Deux groupes de trois observations sont comparés : le groupe A a pour valeurs 4, 6 et 8 ; le groupe B, 5, 9 et 13. On veut tester l'égalité de leurs variances par le test de Levene, qui applique une ANOVA à un facteur aux écarts absolus de chaque observation à la moyenne de son groupe.

(a) Calculer les moyennes des groupes, puis les écarts absolus.

(b) Calculer les sommes des carrés inter-groupes et intra-groupes des écarts absolus, puis la statistique de Fisher.

(c) Conclure au niveau de 5 % (le quantile d'ordre 0,95 de la loi \(\mathcal{F}(1,4)\) vaut 7,71).""",
   r"""(a) Les moyennes valent \((4+6+8)/3=6\) pour A et \((5+9+13)/3=9\) pour B. Les écarts absolus valent \(|4-6|=2\), \(|6-6|=0\), \(|8-6|=2\) pour A, et \(|5-9|=4\), \(|9-9|=0\), \(|13-9|=4\) pour B.

(b) Les moyennes des écarts absolus valent \(4/3\) pour A et \(8/3\) pour B ; leur moyenne générale vaut \((4+8)/6=2\). Somme des carrés inter-groupes : \(3\times(4/3-2)^2+3\times(8/3-2)^2=3\times 4/9+3\times 4/9=8/3\approx 2{,}67\). Somme des carrés intra-groupes : pour A, \((2-4/3)^2+(0-4/3)^2+(2-4/3)^2=4/9+16/9+4/9=24/9\) ; pour B, \((4-8/3)^2+(0-8/3)^2+(4-8/3)^2=16/9+64/9+16/9=96/9\) ; au total \(120/9=40/3\approx 13{,}33\). Avec \(k=2\) groupes et \(n=6\) observations :
\[F=\dfrac{(8/3)/(2-1)}{(40/3)/(6-2)}=\dfrac{8/3}{10/3}=0{,}8\]

(c) Comme \(0{,}8<7{,}71\), on ne rejette pas l'égalité des variances au niveau de 5 %. Le groupe B paraît pourtant deux fois plus dispersé : avec trois observations par groupe, le test manque de puissance, et l'on se garde de conclure que les variances sont égales.""",
   'Levene test by hand',
   r"""Two groups of three observations are compared: group A has values 4, 6 and 8; group B, 5, 9 and 13. We want to test the equality of their variances with the Levene test, which applies a one-way ANOVA to the absolute deviations of each observation from the mean of its group.

(a) Compute the group means, then the absolute deviations.

(b) Compute the between-group and within-group sums of squares of the absolute deviations, then the Fisher statistic.

(c) Conclude at the 5% level (the 0.95 quantile of the \(\mathcal{F}(1,4)\) distribution is 7.71).""",
   r"""(a) The means are \((4+6+8)/3=6\) for A and \((5+9+13)/3=9\) for B. The absolute deviations are \(|4-6|=2\), \(|6-6|=0\), \(|8-6|=2\) for A, and \(|5-9|=4\), \(|9-9|=0\), \(|13-9|=4\) for B.

(b) The means of the absolute deviations are \(4/3\) for A and \(8/3\) for B; their overall mean is \((4+8)/6=2\). Between-group sum of squares: \(3\times(4/3-2)^2+3\times(8/3-2)^2=3\times 4/9+3\times 4/9=8/3\approx 2{,}67\). Within-group sum of squares: for A, \((2-4/3)^2+(0-4/3)^2+(2-4/3)^2=4/9+16/9+4/9=24/9\); for B, \((4-8/3)^2+(0-8/3)^2+(4-8/3)^2=16/9+64/9+16/9=96/9\); in total \(120/9=40/3\approx 13{,}33\). With \(k=2\) groups and \(n=6\) observations:
\[F=\dfrac{(8/3)/(2-1)}{(40/3)/(6-2)}=\dfrac{8/3}{10/3}=0{,}8\]

(c) Since \(0{,}8<7{,}71\), equality of variances is not rejected at the 5% level. Group B nevertheless looks twice as spread out: with three observations per group, the test lacks power, and one refrains from concluding that the variances are equal.""")

ex('B.3.2p1', 'effets principaux et interaction',
   r"""Dans un plan équilibré à deux facteurs, A (niveaux \(a_1\), \(a_2\)) et B (niveaux \(b_1\), \(b_2\)), les moyennes par case valent 10 pour \((a_1,b_1)\), 14 pour \((a_1,b_2)\), 12 pour \((a_2,b_1)\) et 20 pour \((a_2,b_2)\).

(a) Calculer la moyenne générale et les effets principaux de A et de B, écarts des moyennes de ligne et de colonne à la moyenne générale.

(b) Calculer l'effet d'interaction de chaque case, écart entre la moyenne de la case et la somme de la moyenne générale et des deux effets principaux.

(c) Interpréter en comparant l'effet de B à chaque niveau de A.""",
   r"""(a) La moyenne générale vaut \((10+14+12+20)/4=14\). Les moyennes de ligne valent \((10+14)/2=12\) pour \(a_1\) et \((12+20)/2=16\) pour \(a_2\) : les effets de A valent \(12-14=-2\) et \(16-14=+2\). Les moyennes de colonne valent \((10+12)/2=11\) pour \(b_1\) et \((14+20)/2=17\) pour \(b_2\) : les effets de B valent \(-3\) et \(+3\).

(b) Case \((a_1,b_1)\) : \(10-(14-2-3)=10-9=1\). Case \((a_1,b_2)\) : \(14-(14-2+3)=14-15=-1\). Case \((a_2,b_1)\) : \(12-(14+2-3)=12-13=-1\). Case \((a_2,b_2)\) : \(20-(14+2+3)=20-19=1\). Les effets d'interaction sont de somme nulle sur chaque ligne et chaque colonne.

(c) Passer de \(b_1\) à \(b_2\) augmente la moyenne de \(14-10=4\) au niveau \(a_1\) et de \(20-12=8\) au niveau \(a_2\) : l'effet de B dépend du niveau de A. C'est l'interaction ; sans elle, l'effet de B serait le même, \(+6\), aux deux niveaux de A.""",
   'main effects and interaction',
   r"""In a balanced design with two factors, A (levels \(a_1\), \(a_2\)) and B (levels \(b_1\), \(b_2\)), the cell means are 10 for \((a_1,b_1)\), 14 for \((a_1,b_2)\), 12 for \((a_2,b_1)\) and 20 for \((a_2,b_2)\).

(a) Compute the overall mean and the main effects of A and B, the gaps between the row and column means and the overall mean.

(b) Compute the interaction effect of each cell, the gap between the cell mean and the sum of the overall mean and the two main effects.

(c) Interpret by comparing the effect of B at each level of A.""",
   r"""(a) The overall mean is \((10+14+12+20)/4=14\). The row means are \((10+14)/2=12\) for \(a_1\) and \((12+20)/2=16\) for \(a_2\): the effects of A are \(12-14=-2\) and \(16-14=+2\). The column means are \((10+12)/2=11\) for \(b_1\) and \((14+20)/2=17\) for \(b_2\): the effects of B are \(-3\) and \(+3\).

(b) Cell \((a_1,b_1)\): \(10-(14-2-3)=10-9=1\). Cell \((a_1,b_2)\): \(14-(14-2+3)=14-15=-1\). Cell \((a_2,b_1)\): \(12-(14+2-3)=12-13=-1\). Cell \((a_2,b_2)\): \(20-(14+2+3)=20-19=1\). The interaction effects sum to zero on each row and each column.

(c) Going from \(b_1\) to \(b_2\) raises the mean by \(14-10=4\) at level \(a_1\) and by \(20-12=8\) at level \(a_2\): the effect of B depends on the level of A. This is the interaction; without it, the effect of B would be the same, \(+6\), at both levels of A.""")

ex('B.4.2p1', 'premier axe d’une ACP à deux variables',
   r"""Deux variables centrées ont pour matrice de variance :
\[\textbf{V}=\begin{pmatrix}3&1\\1&3\end{pmatrix}\]

(a) Calculer les valeurs propres de \(\textbf{V}\), racines de \(\det(\textbf{V}-\lambda\textbf{I})=0\).

(b) Trouver un vecteur propre unitaire associé à la plus grande valeur propre : c'est le premier axe principal.

(c) Quelle part de l'inertie le premier axe explique-t-il ? Calculer la coordonnée sur cet axe d'un individu centré de coordonnées \((2,0)\).""",
   r"""(a) On a \(\det(\textbf{V}-\lambda\textbf{I})=(3-\lambda)^2-1\). Il s'annule quand \(3-\lambda=1\) ou \(3-\lambda=-1\), soit \(\lambda_1=4\) et \(\lambda_2=2\). On vérifie que leur somme, 6, est la trace de \(\textbf{V}\), l'inertie totale.

(b) On résout \((\textbf{V}-4\textbf{I})\textbf{w}=\textbf{0}\) : la première ligne donne \(-w_1+w_2=0\), soit \(w_1=w_2\). Un vecteur unitaire vaut \(\textbf{w}_1=(1/\sqrt{2},1/\sqrt{2})\). Le premier axe est la diagonale : les deux variables, positivement corrélées, varient ensemble.

(c) Le premier axe explique \(4/6\approx 66{,}7\) % de l'inertie. La coordonnée de l'individu est le produit scalaire avec \(\textbf{w}_1\) : \(2\times 1/\sqrt{2}+0\times 1/\sqrt{2}=2/\sqrt{2}=\sqrt{2}\approx 1{,}414\).""",
   'first axis of a PCA with two variables',
   r"""Two centred variables have the variance matrix:
\[\textbf{V}=\begin{pmatrix}3&1\\1&3\end{pmatrix}\]

(a) Compute the eigenvalues of \(\textbf{V}\), roots of \(\det(\textbf{V}-\lambda\textbf{I})=0\).

(b) Find a unit eigenvector associated with the largest eigenvalue: it is the first principal axis.

(c) What share of the inertia does the first axis explain? Compute the coordinate on this axis of a centred individual with coordinates \((2,0)\).""",
   r"""(a) We have \(\det(\textbf{V}-\lambda\textbf{I})=(3-\lambda)^2-1\). It vanishes when \(3-\lambda=1\) or \(3-\lambda=-1\), that is \(\lambda_1=4\) and \(\lambda_2=2\). One checks that their sum, 6, is the trace of \(\textbf{V}\), the total inertia.

(b) We solve \((\textbf{V}-4\textbf{I})\textbf{w}=\textbf{0}\): the first row gives \(-w_1+w_2=0\), that is \(w_1=w_2\). A unit vector is \(\textbf{w}_1=(1/\sqrt{2},1/\sqrt{2})\). The first axis is the diagonal: the two variables, positively correlated, vary together.

(c) The first axis explains \(4/6\approx 66{,}7\)% of the inertia. The coordinate of the individual is the dot product with \(\textbf{w}_1\): \(2\times 1/\sqrt{2}+0\times 1/\sqrt{2}=2/\sqrt{2}=\sqrt{2}\approx 1{,}414\).""")

ex('B.4.2p2', 'les deux axes d’une ACP',
   r"""Deux variables centrées ont pour matrice de variance :
\[\textbf{V}=\begin{pmatrix}5&2\\2&2\end{pmatrix}\]

(a) Calculer les deux valeurs propres, à partir de la trace et du déterminant de \(\textbf{V}\).

(b) Trouver les deux axes principaux et vérifier qu'ils sont orthogonaux.

(c) Calculer la part d'inertie expliquée par chaque axe. Pourquoi le premier plan factoriel explique-t-il ici toute l'inertie ?""",
   r"""(a) Les valeurs propres ont pour somme la trace, \(5+2=7\), et pour produit le déterminant, \(5\times 2-2\times 2=6\). Ce sont les racines de \(\lambda^2-7\lambda+6=0\), soit \(\lambda_1=6\) et \(\lambda_2=1\).

(b) Pour \(\lambda_1=6\), la première ligne de \((\textbf{V}-6\textbf{I})\textbf{w}=\textbf{0}\) donne \(-w_1+2w_2=0\), soit \(w_1=2w_2\) : \(\textbf{w}_1=(2,1)/\sqrt{5}\). Pour \(\lambda_2=1\), elle donne \(4w_1+2w_2=0\), soit \(w_2=-2w_1\) : \(\textbf{w}_2=(1,-2)/\sqrt{5}\). Leur produit scalaire vaut \((2\times 1+1\times(-2))/5=0\) : ils sont orthogonaux, comme les vecteurs propres de toute matrice symétrique.

(c) Le premier axe explique \(6/7\approx 85{,}7\) % de l'inertie, le second \(1/7\approx 14{,}3\) %. Avec deux variables, il n'y a que deux axes : le plan qu'ils forment est l'espace tout entier et explique 100 % de l'inertie. L'ACP est utile quand le nombre de variables est grand et que quelques axes suffisent à résumer le nuage.""",
   'the two axes of a PCA',
   r"""Two centred variables have the variance matrix:
\[\textbf{V}=\begin{pmatrix}5&2\\2&2\end{pmatrix}\]

(a) Compute the two eigenvalues, from the trace and the determinant of \(\textbf{V}\).

(b) Find the two principal axes and check that they are orthogonal.

(c) Compute the share of inertia explained by each axis. Why does the first factorial plane explain all the inertia here?""",
   r"""(a) The eigenvalues have the trace, \(5+2=7\), as sum and the determinant, \(5\times 2-2\times 2=6\), as product. They are the roots of \(\lambda^2-7\lambda+6=0\), that is \(\lambda_1=6\) and \(\lambda_2=1\).

(b) For \(\lambda_1=6\), the first row of \((\textbf{V}-6\textbf{I})\textbf{w}=\textbf{0}\) gives \(-w_1+2w_2=0\), that is \(w_1=2w_2\): \(\textbf{w}_1=(2,1)/\sqrt{5}\). For \(\lambda_2=1\), it gives \(4w_1+2w_2=0\), that is \(w_2=-2w_1\): \(\textbf{w}_2=(1,-2)/\sqrt{5}\). Their dot product is \((2\times 1+1\times(-2))/5=0\): they are orthogonal, like the eigenvectors of any symmetric matrix.

(c) The first axis explains \(6/7\approx 85{,}7\)% of the inertia, the second \(1/7\approx 14{,}3\)%. With two variables, there are only two axes: the plane they form is the whole space and explains 100% of the inertia. PCA is useful when the number of variables is large and a few axes suffice to summarise the cloud.""")

ex('B.4.3p2', 'qualité de représentation d’une variable',
   r"""Une ACP normée porte sur trois variables. Les valeurs propres valent 1,8, 0,9 et 0,3. La variable \(X_1\) a pour coordonnées 0,9 sur le premier axe et 0,3 sur le deuxième.

(a) Pourquoi la somme des valeurs propres vaut-elle 3 ?

(b) Calculer la qualité de représentation de \(X_1\) dans le premier plan factoriel.

(c) En déduire la valeur absolue de la coordonnée de \(X_1\) sur le troisième axe.""",
   r"""(a) En ACP normée, chaque variable est réduite : sa variance vaut 1. L'inertie totale est la somme des variances, soit 3 pour trois variables, et elle est égale à la somme des valeurs propres : \(1{,}8+0{,}9+0{,}3=3\).

(b) La coordonnée d'une variable sur un axe est sa corrélation avec la composante principale. Sa qualité de représentation dans le plan est la somme des carrés de ses deux coordonnées : \(0{,}9^2+0{,}3^2=0{,}81+0{,}09=0{,}90\). La variable est très bien représentée : son point est proche du cercle des corrélations.

(c) La somme des carrés des coordonnées d'une variable sur tous les axes vaut 1. La coordonnée sur le troisième axe vérifie donc \(c_3^2=1-0{,}90=0{,}10\), soit \(|c_3|=\sqrt{0{,}10}\approx 0{,}32\).""",
   'quality of representation of a variable',
   r"""A normed PCA is carried out on three variables. The eigenvalues are 1.8, 0.9 and 0.3. The variable \(X_1\) has coordinates 0.9 on the first axis and 0.3 on the second.

(a) Why do the eigenvalues sum to 3?

(b) Compute the quality of representation of \(X_1\) in the first factorial plane.

(c) Deduce the absolute value of the coordinate of \(X_1\) on the third axis.""",
   r"""(a) In normed PCA, each variable is standardised: its variance is 1. The total inertia is the sum of the variances, that is 3 for three variables, and it equals the sum of the eigenvalues: \(1{,}8+0{,}9+0{,}3=3\).

(b) The coordinate of a variable on an axis is its correlation with the principal component. Its quality of representation in the plane is the sum of the squares of its two coordinates: \(0{,}9^2+0{,}3^2=0{,}81+0{,}09=0{,}90\). The variable is very well represented: its point is close to the correlation circle.

(c) The sum of the squared coordinates of a variable on all the axes equals 1. The coordinate on the third axis therefore satisfies \(c_3^2=1-0{,}90=0{,}10\), that is \(|c_3|=\sqrt{0{,}10}\approx 0{,}32\).""")

ex('B.4.3p3', 'lire un cercle des corrélations',
   r"""Dans le premier plan d'une ACP normée, quatre variables ont pour coordonnées : \(A=(0{,}9\,;\,0{,}1)\), \(B=(0{,}85\,;\,0{,}2)\), \(C=(-0{,}8\,;\,0{,}1)\) et \(D=(0{,}1\,;\,0{,}3)\).

(a) Calculer la qualité de représentation de chaque variable dans le plan. Lesquelles peut-on interpréter ?

(b) Pour deux variables bien représentées, leur corrélation est approximativement le produit scalaire de leurs coordonnées. Estimer la corrélation de \(A\) et \(B\), puis celle de \(A\) et \(C\).

(c) Un individu a une coordonnée très élevée sur le premier axe. Que peut-on dire de ses valeurs de \(A\), \(B\) et \(C\) ?""",
   r"""(a) Qualités : \(A\), \(0{,}81+0{,}01=0{,}82\) ; \(B\), \(0{,}7225+0{,}04\approx 0{,}76\) ; \(C\), \(0{,}64+0{,}01=0{,}65\) ; \(D\), \(0{,}01+0{,}09=0{,}10\). Les variables \(A\), \(B\) et \(C\) sont bien représentées ; \(D\), proche du centre, ne l'est pas : on ne peut rien dire de ses liaisons à partir de ce plan.

(b) Pour \(A\) et \(B\) : \(0{,}9\times 0{,}85+0{,}1\times 0{,}2=0{,}765+0{,}02\approx 0{,}79\), une forte corrélation positive. Pour \(A\) et \(C\) : \(0{,}9\times(-0{,}8)+0{,}1\times 0{,}1=-0{,}72+0{,}01\approx-0{,}71\), une forte corrélation négative. Les points proches sur le cercle correspondent à des variables corrélées positivement, les points opposés à des variables corrélées négativement.

(c) Le premier axe oppose \(A\) et \(B\), du côté positif, à \(C\), du côté négatif. Un individu de coordonnée très élevée sur cet axe a en général des valeurs élevées de \(A\) et \(B\) et une valeur faible de \(C\).""",
   'reading a correlation circle',
   r"""In the first plane of a normed PCA, four variables have coordinates: \(A=(0{,}9\,;\,0{,}1)\), \(B=(0{,}85\,;\,0{,}2)\), \(C=(-0{,}8\,;\,0{,}1)\) and \(D=(0{,}1\,;\,0{,}3)\).

(a) Compute the quality of representation of each variable in the plane. Which ones can be interpreted?

(b) For two well-represented variables, their correlation is approximately the dot product of their coordinates. Estimate the correlation of \(A\) and \(B\), then that of \(A\) and \(C\).

(c) An individual has a very high coordinate on the first axis. What can be said about its values of \(A\), \(B\) and \(C\)?""",
   r"""(a) Qualities: \(A\), \(0{,}81+0{,}01=0{,}82\); \(B\), \(0{,}7225+0{,}04\approx 0{,}76\); \(C\), \(0{,}64+0{,}01=0{,}65\); \(D\), \(0{,}01+0{,}09=0{,}10\). The variables \(A\), \(B\) and \(C\) are well represented; \(D\), close to the centre, is not: nothing can be said about its associations from this plane.

(b) For \(A\) and \(B\): \(0{,}9\times 0{,}85+0{,}1\times 0{,}2=0{,}765+0{,}02\approx 0{,}79\), a strong positive correlation. For \(A\) and \(C\): \(0{,}9\times(-0{,}8)+0{,}1\times 0{,}1=-0{,}72+0{,}01\approx-0{,}71\), a strong negative correlation. Points close on the circle correspond to positively correlated variables, opposite points to negatively correlated variables.

(c) The first axis sets \(A\) and \(B\), on the positive side, against \(C\), on the negative side. An individual with a very high coordinate on this axis generally has high values of \(A\) and \(B\) and a low value of \(C\).""")

# --- AFC : un même tableau sert aux exercices des pages 5.1.1 à 5.4.2
_TAB = r"""On interroge 150 personnes sur leur mode de transport principal (A, B ou C). Le tableau croise le sexe et le mode :
- Hommes : 30 pour A, 20 pour B, 10 pour C.
- Femmes : 20 pour A, 30 pour B, 40 pour C."""
_TAB_EN = r"""150 people are asked about their main mode of transport (A, B or C). The table crosses sex and mode:
- Men: 30 for A, 20 for B, 10 for C.
- Women: 20 for A, 30 for B, 40 for C."""

ex('B.5.1p1', 'tableau de contingence et marges',
   _TAB + r"""

(a) Calculer les marges en ligne et en colonne.

(b) Calculer les fréquences relatives \(f_{i,j}=n_{i,j}/n\) des six cases et les fréquences marginales.

(c) Calculer la répartition des hommes entre les trois modes, puis celle des femmes. Que suggère la comparaison ?""",
   r"""(a) Marges en ligne : \(30+20+10=60\) hommes et \(20+30+40=90\) femmes. Marges en colonne : \(30+20=50\) pour A, \(20+30=50\) pour B, \(10+40=50\) pour C. On vérifie que les deux totaux valent \(n=150\).

(b) On divise chaque effectif par 150 : pour les hommes, \(30/150=0{,}2\), \(20/150\approx 0{,}133\), \(10/150\approx 0{,}067\) ; pour les femmes, \(20/150\approx 0{,}133\), \(30/150=0{,}2\), \(40/150\approx 0{,}267\). Les fréquences marginales valent \(60/150=0{,}4\) et \(90/150=0{,}6\) en ligne, \(50/150=1/3\) pour chaque mode. Les six fréquences ont pour somme 1.

(c) On divise chaque ligne par son total : les hommes se répartissent en \(30/60=50\) %, \(20/60\approx 33\) % et \(10/60\approx 17\) % ; les femmes en \(20/90\approx 22\) %, \(30/90\approx 33\) % et \(40/90\approx 44\) %. Les hommes utilisent davantage le mode A, les femmes le mode C : le mode de transport semble lié au sexe, ce que le test du \(\chi^2\) permet de vérifier.""",
   'contingency table and margins',
   _TAB_EN + r"""

(a) Compute the row and column margins.

(b) Compute the relative frequencies \(f_{i,j}=n_{i,j}/n\) of the six cells and the marginal frequencies.

(c) Compute the distribution of men across the three modes, then that of women. What does the comparison suggest?""",
   r"""(a) Row margins: \(30+20+10=60\) men and \(20+30+40=90\) women. Column margins: \(30+20=50\) for A, \(20+30=50\) for B, \(10+40=50\) for C. One checks that both totals equal \(n=150\).

(b) Each count is divided by 150: for men, \(30/150=0{,}2\), \(20/150\approx 0{,}133\), \(10/150\approx 0{,}067\); for women, \(20/150\approx 0{,}133\), \(30/150=0{,}2\), \(40/150\approx 0{,}267\). The marginal frequencies are \(60/150=0{,}4\) and \(90/150=0{,}6\) for the rows, \(50/150=1/3\) for each mode. The six frequencies sum to 1.

(c) Each row is divided by its total: men split into \(30/60=50\)%, \(20/60\approx 33\)% and \(10/60\approx 17\)%; women into \(20/90\approx 22\)%, \(30/90\approx 33\)% and \(40/90\approx 44\)%. Men use mode A more, women mode C: the mode of transport seems related to sex, which the \(\chi^2\) test makes it possible to check.""")

ex('B.5.1p3', 'test du khi-deux et V de Cramér',
   _TAB + r"""

(a) Calculer les effectifs attendus sous l'hypothèse d'indépendance, puis la statistique du \(\chi^2\).

(b) Conclure au niveau de 5 % (le quantile d'ordre 0,95 de la loi du \(\chi^2\) à 2 degrés de liberté vaut 5,99), puis calculer le V de Cramér.

(c) Que deviendraient la statistique du \(\chi^2\) et le V de Cramér si tous les effectifs étaient multipliés par 10 ?""",
   r"""(a) L'effectif attendu d'une case vaut \(n_{i,\bullet}n_{\bullet,j}/n\). Pour les hommes : \(60\times 50/150=20\) dans chaque colonne ; pour les femmes : \(90\times 50/150=30\). On somme les \((n_{i,j}-n^\star_{i,j})^2/n^\star_{i,j}\) :
\[\begin{aligned}\chi^2&=\dfrac{(30-20)^2}{20}+\dfrac{(20-20)^2}{20}+\dfrac{(10-20)^2}{20}\\&\quad+\dfrac{(20-30)^2}{30}+\dfrac{(30-30)^2}{30}+\dfrac{(40-30)^2}{30}\end{aligned}\]
soit \(5+0+5+3{,}33+0+3{,}33\approx 16{,}67\).

(b) Le nombre de degrés de liberté vaut \((2-1)(3-1)=2\). Comme \(16{,}67>5{,}99\), on rejette l'indépendance au niveau de 5 %. Le V de Cramér vaut \(\sqrt{\chi^2/(n\,(\min(p,q)-1))}=\sqrt{16{,}67/(150\times 1)}=\sqrt{0{,}111}\approx 0{,}33\) : une liaison d'intensité modérée.

(c) Chaque terme \((n_{i,j}-n^\star_{i,j})^2/n^\star_{i,j}\) serait multiplié par \(10^2/10=10\) : la statistique deviendrait 166,7, encore plus significative. Le V de Cramér resterait égal à \(\sqrt{166{,}7/1\,500}\approx 0{,}33\) : il mesure l'intensité de la liaison, indépendamment de la taille de l'échantillon, alors que la statistique du \(\chi^2\) mesure la force de la preuve contre l'indépendance.""",
   'chi-squared test and Cramér’s V',
   _TAB_EN + r"""

(a) Compute the expected counts under the independence hypothesis, then the \(\chi^2\) statistic.

(b) Conclude at the 5% level (the 0.95 quantile of the \(\chi^2\) distribution with 2 degrees of freedom is 5.99), then compute Cramér's V.

(c) What would the \(\chi^2\) statistic and Cramér's V become if all counts were multiplied by 10?""",
   r"""(a) The expected count of a cell is \(n_{i,\bullet}n_{\bullet,j}/n\). For men: \(60\times 50/150=20\) in each column; for women: \(90\times 50/150=30\). The terms \((n_{i,j}-n^\star_{i,j})^2/n^\star_{i,j}\) are summed:
\[\begin{aligned}\chi^2&=\dfrac{(30-20)^2}{20}+\dfrac{(20-20)^2}{20}+\dfrac{(10-20)^2}{20}\\&\quad+\dfrac{(20-30)^2}{30}+\dfrac{(30-30)^2}{30}+\dfrac{(40-30)^2}{30}\end{aligned}\]
that is \(5+0+5+3{,}33+0+3{,}33\approx 16{,}67\).

(b) The number of degrees of freedom is \((2-1)(3-1)=2\). Since \(16{,}67>5{,}99\), independence is rejected at the 5% level. Cramér's V equals \(\sqrt{\chi^2/(n\,(\min(p,q)-1))}=\sqrt{16{,}67/(150\times 1)}=\sqrt{0{,}111}\approx 0{,}33\): an association of moderate strength.

(c) Each term \((n_{i,j}-n^\star_{i,j})^2/n^\star_{i,j}\) would be multiplied by \(10^2/10=10\): the statistic would become 166.7, even more significant. Cramér's V would remain equal to \(\sqrt{166{,}7/1\,500}\approx 0{,}33\): it measures the strength of the association, independently of the sample size, whereas the \(\chi^2\) statistic measures the strength of the evidence against independence.""")

ex('B.5.2p1', 'profils-lignes et profils-colonnes',
   _TAB + r"""

(a) Calculer les deux profils-lignes et le profil-ligne moyen.

(b) Calculer les trois profils-colonnes et le profil-colonne moyen.

(c) Comparer chaque profil-colonne au profil moyen et interpréter.""",
   r"""(a) On divise chaque ligne par son total : hommes \((30/60,\,20/60,\,10/60)=(0{,}5\,;\,0{,}333\,;\,0{,}167)\), femmes \((20/90,\,30/90,\,40/90)=(0{,}222\,;\,0{,}333\,;\,0{,}444)\). Le profil moyen est la marge des colonnes divisée par \(n\) : \((50/150,\,50/150,\,50/150)=(1/3\,;\,1/3\,;\,1/3)\).

(b) On divise chaque colonne par son total, 50 : A \((30/50,\,20/50)=(0{,}6\,;\,0{,}4)\), B \((0{,}4\,;\,0{,}6)\), C \((0{,}2\,;\,0{,}8)\). Le profil-colonne moyen est la marge des lignes divisée par \(n\) : \((60/150,\,90/150)=(0{,}4\,;\,0{,}6)\).

(c) Le mode B a exactement le profil moyen : il est utilisé par les deux sexes dans les mêmes proportions que l'ensemble de l'échantillon. Le mode A compte 60 % d'hommes, contre 40 % en moyenne : les hommes y sont surreprésentés. Le mode C compte 80 % de femmes, contre 60 % en moyenne : les femmes y sont surreprésentées. Si les variables étaient indépendantes, les trois profils-colonnes seraient égaux au profil moyen.""",
   'row profiles and column profiles',
   _TAB_EN + r"""

(a) Compute the two row profiles and the average row profile.

(b) Compute the three column profiles and the average column profile.

(c) Compare each column profile with the average profile and interpret.""",
   r"""(a) Each row is divided by its total: men \((30/60,\,20/60,\,10/60)=(0{,}5\,;\,0{,}333\,;\,0{,}167)\), women \((20/90,\,30/90,\,40/90)=(0{,}222\,;\,0{,}333\,;\,0{,}444)\). The average profile is the column margin divided by \(n\): \((50/150,\,50/150,\,50/150)=(1/3\,;\,1/3\,;\,1/3)\).

(b) Each column is divided by its total, 50: A \((30/50,\,20/50)=(0{,}6\,;\,0{,}4)\), B \((0{,}4\,;\,0{,}6)\), C \((0{,}2\,;\,0{,}8)\). The average column profile is the row margin divided by \(n\): \((60/150,\,90/150)=(0{,}4\,;\,0{,}6)\).

(c) Mode B has exactly the average profile: it is used by both sexes in the same proportions as the whole sample. Mode A has 60% men, against 40% on average: men are over-represented. Mode C has 80% women, against 60% on average: women are over-represented. If the variables were independent, the three column profiles would equal the average profile.""")

ex('B.5.2p2', 'distance du khi-deux et inertie',
   _TAB + r"""

Les profils-lignes valent \((0{,}5\,;\,1/3\,;\,1/6)\) pour les hommes et \((2/9\,;\,1/3\,;\,4/9)\) pour les femmes ; chaque colonne a le poids \(1/3\).

(a) Calculer la distance du \(\chi^2\) au carré entre les deux profils-lignes.

(b) Calculer la distance du \(\chi^2\) au carré de chaque profil au profil moyen \((1/3\,;\,1/3\,;\,1/3)\).

(c) Calculer l'inertie du nuage des profils-lignes, pondérés par 0,4 et 0,6, et vérifier qu'elle vaut \(\chi^2/n\), sachant que \(\chi^2\approx 16{,}67\).""",
   r"""(a) On divise chaque écart au carré par le poids de la colonne, \(1/3\), ce qui revient à le multiplier par 3. Les écarts valent \(0{,}5-2/9=5/18\), 0 et \(1/6-4/9=-5/18\). On a \((5/18)^2=25/324\approx 0{,}0772\), d'où \(d^2=3\times(0{,}0772+0+0{,}0772)\approx 0{,}463\).

(b) Hommes : écarts \(1/6\), 0, \(-1/6\), d'où \(d^2=3\times(1/36+0+1/36)=6/36=1/6\approx 0{,}167\). Femmes : écarts \(2/9-1/3=-1/9\), 0, \(4/9-1/3=1/9\), d'où \(d^2=3\times(1/81+0+1/81)=6/81\approx 0{,}074\).

(c) L'inertie est la moyenne des distances au carré, pondérée par les poids des lignes : \(0{,}4\times 1/6+0{,}6\times 6/81\approx 0{,}0667+0{,}0444=0{,}1111\). On a bien \(\chi^2/n=16{,}67/150\approx 0{,}1111\) : l'inertie du nuage des profils mesure, comme le \(\chi^2\), l'écart à l'indépendance.""",
   'chi-squared distance and inertia',
   _TAB_EN + r"""

The row profiles are \((0{,}5\,;\,1/3\,;\,1/6)\) for men and \((2/9\,;\,1/3\,;\,4/9)\) for women; each column has weight \(1/3\).

(a) Compute the squared \(\chi^2\) distance between the two row profiles.

(b) Compute the squared \(\chi^2\) distance of each profile to the average profile \((1/3\,;\,1/3\,;\,1/3)\).

(c) Compute the inertia of the cloud of row profiles, weighted by 0.4 and 0.6, and check that it equals \(\chi^2/n\), knowing that \(\chi^2\approx 16{,}67\).""",
   r"""(a) Each squared gap is divided by the weight of the column, \(1/3\), which amounts to multiplying it by 3. The gaps are \(0{,}5-2/9=5/18\), 0 and \(1/6-4/9=-5/18\). We have \((5/18)^2=25/324\approx 0{,}0772\), hence \(d^2=3\times(0{,}0772+0+0{,}0772)\approx 0{,}463\).

(b) Men: gaps \(1/6\), 0, \(-1/6\), hence \(d^2=3\times(1/36+0+1/36)=6/36=1/6\approx 0{,}167\). Women: gaps \(2/9-1/3=-1/9\), 0, \(4/9-1/3=1/9\), hence \(d^2=3\times(1/81+0+1/81)=6/81\approx 0{,}074\).

(c) The inertia is the mean of the squared distances, weighted by the row weights: \(0{,}4\times 1/6+0{,}6\times 6/81\approx 0{,}0667+0{,}0444=0{,}1111\). We indeed have \(\chi^2/n=16{,}67/150\approx 0{,}1111\): the inertia of the cloud of profiles measures, like the \(\chi^2\), the departure from independence.""")

ex('B.5.2p3', 'vérifier l’équivalence distributionnelle',
   r"""Un tableau de contingence croise deux lignes, R1 et R2, et trois colonnes : R1 vaut 10, 5 et 30 ; R2 vaut 20, 10 et 10. L'effectif total vaut 85.

(a) Vérifier que les colonnes A et B ont le même profil.

(b) Calculer la distance du \(\chi^2\) au carré entre les profils-lignes de R1 et R2, les poids des colonnes valant \(30/85\), \(15/85\) et \(40/85\).

(c) On fusionne A et B en une colonne AB. Recalculer la distance et conclure.""",
   r"""(a) La colonne A vaut \((10,20)\), de total 30, et a pour profil \((1/3,2/3)\). La colonne B vaut \((5,10)\), de total 15, et a pour profil \((1/3,2/3)\). Les deux profils sont égaux.

(b) R1 a pour total 45 et pour profil \((10/45,\,5/45,\,30/45)\approx(0{,}222\,;\,0{,}111\,;\,0{,}667)\) ; R2 a pour total 40 et pour profil \((0{,}5\,;\,0{,}25\,;\,0{,}25)\). On divise chaque écart au carré par le poids de sa colonne :
\[d^2=\dfrac{(0{,}2778)^2}{30/85}+\dfrac{(0{,}1389)^2}{15/85}+\dfrac{(0{,}4167)^2}{40/85}\approx 0{,}2186+0{,}1093+0{,}3689\approx 0{,}697\]

(c) La colonne AB vaut \((15,30)\), de poids \(45/85\). Les profils deviennent \((15/45,\,30/45)=(0{,}333\,;\,0{,}667)\) pour R1 et \((30/40,\,10/40)=(0{,}75\,;\,0{,}25)\) pour R2. On obtient :
\[\begin{aligned}d^2&=(0{,}4167)^2/(45/85)+(0{,}4167)^2/(40/85)\\&\approx 0{,}3279+0{,}3689\approx 0{,}697\end{aligned}\]
La distance n'a pas changé : fusionner deux colonnes de mêmes profils ne modifie pas les distances entre lignes. C'est le principe d'équivalence distributionnelle, qui rend l'AFC stable quand on regroupe des modalités semblables.""",
   'checking distributional equivalence',
   r"""A contingency table crosses two rows, R1 and R2, and three columns: R1 is 10, 5 and 30; R2 is 20, 10 and 10. The total count is 85.

(a) Check that columns A and B have the same profile.

(b) Compute the squared \(\chi^2\) distance between the row profiles of R1 and R2, the column weights being \(30/85\), \(15/85\) and \(40/85\).

(c) A and B are merged into a column AB. Recompute the distance and conclude.""",
   r"""(a) Column A is \((10,20)\), with total 30, and has profile \((1/3,2/3)\). Column B is \((5,10)\), with total 15, and has profile \((1/3,2/3)\). The two profiles are equal.

(b) R1 has total 45 and profile \((10/45,\,5/45,\,30/45)\approx(0{,}222\,;\,0{,}111\,;\,0{,}667)\); R2 has total 40 and profile \((0{,}5\,;\,0{,}25\,;\,0{,}25)\). Each squared gap is divided by the weight of its column:
\[d^2=\dfrac{(0{,}2778)^2}{30/85}+\dfrac{(0{,}1389)^2}{15/85}+\dfrac{(0{,}4167)^2}{40/85}\approx 0{,}2186+0{,}1093+0{,}3689\approx 0{,}697\]

(c) Column AB is \((15,30)\), with weight \(45/85\). The profiles become \((15/45,\,30/45)=(0{,}333\,;\,0{,}667)\) for R1 and \((30/40,\,10/40)=(0{,}75\,;\,0{,}25)\) for R2. We get:
\[\begin{aligned}d^2&=(0{,}4167)^2/(45/85)+(0{,}4167)^2/(40/85)\\&\approx 0{,}3279+0{,}3689\approx 0{,}697\end{aligned}\]
The distance has not changed: merging two columns with the same profiles does not alter the distances between rows. This is the principle of distributional equivalence, which makes CA stable when similar categories are grouped.""")

ex('B.5.3p1', 'une AFC à une seule dimension',
   _TAB + r"""

L'inertie totale vaut \(\chi^2/n=1/9\), et les distances au carré des profils-lignes au profil moyen valent \(1/6\) pour les hommes et \(2/27\) pour les femmes.

(a) Combien d'axes non triviaux l'AFC de ce tableau a-t-elle ? Que vaut la valeur propre du premier axe ?

(b) En déduire les coordonnées des deux profils-lignes sur cet axe, sachant que les hommes sont du côté positif.

(c) Vérifier que la moyenne pondérée des coordonnées est nulle et que leur variance pondérée est égale à la valeur propre.""",
   r"""(a) Le nombre d'axes non triviaux vaut \(\min(p,q)-1=\min(2,3)-1=1\). Il n'y a qu'un axe, qui porte toute l'inertie : \(\lambda_1=1/9\approx 0{,}111\).

(b) Avec un seul axe, la distance d'un profil au profil moyen est la valeur absolue de sa coordonnée. Hommes : \(F_H=+\sqrt{1/6}\approx 0{,}408\). Femmes : \(F_F=-\sqrt{2/27}\approx-0{,}272\).

(c) Avec les poids 0,4 et 0,6 : \(0{,}4\times 0{,}408+0{,}6\times(-0{,}272)\approx 0{,}163-0{,}163=0\), le nuage est centré sur le profil moyen. La variance pondérée vaut \(0{,}4\times 1/6+0{,}6\times 2/27\approx 0{,}0667+0{,}0444=0{,}111\), égale à \(\lambda_1\) : la valeur propre est l'inertie projetée sur l'axe.""",
   'a one-dimensional CA',
   _TAB_EN + r"""

The total inertia is \(\chi^2/n=1/9\), and the squared distances of the row profiles to the average profile are \(1/6\) for men and \(2/27\) for women.

(a) How many non-trivial axes does the CA of this table have? What is the eigenvalue of the first axis?

(b) Deduce the coordinates of the two row profiles on this axis, knowing that men are on the positive side.

(c) Check that the weighted mean of the coordinates is zero and that their weighted variance equals the eigenvalue.""",
   r"""(a) The number of non-trivial axes is \(\min(p,q)-1=\min(2,3)-1=1\). There is only one axis, which carries all the inertia: \(\lambda_1=1/9\approx 0{,}111\).

(b) With a single axis, the distance of a profile to the average profile is the absolute value of its coordinate. Men: \(F_H=+\sqrt{1/6}\approx 0{,}408\). Women: \(F_F=-\sqrt{2/27}\approx-0{,}272\).

(c) With the weights 0.4 and 0.6: \(0{,}4\times 0{,}408+0{,}6\times(-0{,}272)\approx 0{,}163-0{,}163=0\), the cloud is centred on the average profile. The weighted variance is \(0{,}4\times 1/6+0{,}6\times 2/27\approx 0{,}0667+0{,}0444=0{,}111\), equal to \(\lambda_1\): the eigenvalue is the inertia projected on the axis.""")

ex('B.5.3p2', 'relations de transition à la main',
   _TAB + r"""

L'AFC n'a qu'un axe, de valeur propre \(\lambda=1/9\), sur lequel les hommes ont la coordonnée \(F_H\approx 0{,}408\) et les femmes \(F_F\approx-0{,}272\). Les profils-colonnes valent \((0{,}6\,;\,0{,}4)\) pour A, \((0{,}4\,;\,0{,}6)\) pour B et \((0{,}2\,;\,0{,}8)\) pour C.

(a) Calculer la coordonnée de chaque mode par la relation de transition \(G_j=\dfrac{1}{\sqrt{\lambda}}\sum_i\dfrac{n_{i,j}}{n_{\bullet,j}}F_i\).

(b) Vérifier que ces coordonnées sont centrées et que leur variance pondérée est égale à \(\lambda\).

(c) Interpréter la position des modes et des deux sexes sur l'axe.""",
   r"""(a) On a \(\sqrt{\lambda}=1/3\), donc \(1/\sqrt{\lambda}=3\). Mode A : \(3\times(0{,}6\times 0{,}408+0{,}4\times(-0{,}272))=3\times(0{,}245-0{,}109)=3\times 0{,}136\approx 0{,}408\). Mode B : \(3\times(0{,}4\times 0{,}408+0{,}6\times(-0{,}272))=3\times(0{,}163-0{,}163)=0\). Mode C : \(3\times(0{,}2\times 0{,}408+0{,}8\times(-0{,}272))=3\times(0{,}082-0{,}218)\approx-0{,}408\).

(b) Chaque mode a le poids \(1/3\) : la moyenne vaut \((0{,}408+0-0{,}408)/3=0\). La variance pondérée vaut \((0{,}408^2+0+0{,}408^2)/3\approx(0{,}1667+0{,}1667)/3\approx 0{,}111\), égale à \(\lambda\).

(c) L'axe oppose le mode A et les hommes, du côté positif, au mode C et aux femmes, du côté négatif ; le mode B, de profil moyen, est au centre. Chaque mode est placé, au facteur 3 près, au barycentre des deux sexes pondérés par son profil : c'est ce qui permet de lire ensemble les modes et les sexes sur le même graphique.""",
   'transition formulas by hand',
   _TAB_EN + r"""

The CA has a single axis, with eigenvalue \(\lambda=1/9\), on which men have the coordinate \(F_H\approx 0{,}408\) and women \(F_F\approx-0{,}272\). The column profiles are \((0{,}6\,;\,0{,}4)\) for A, \((0{,}4\,;\,0{,}6)\) for B and \((0{,}2\,;\,0{,}8)\) for C.

(a) Compute the coordinate of each mode with the transition formula \(G_j=\dfrac{1}{\sqrt{\lambda}}\sum_i\dfrac{n_{i,j}}{n_{\bullet,j}}F_i\).

(b) Check that these coordinates are centred and that their weighted variance equals \(\lambda\).

(c) Interpret the position of the modes and of the two sexes on the axis.""",
   r"""(a) We have \(\sqrt{\lambda}=1/3\), hence \(1/\sqrt{\lambda}=3\). Mode A: \(3\times(0{,}6\times 0{,}408+0{,}4\times(-0{,}272))=3\times(0{,}245-0{,}109)=3\times 0{,}136\approx 0{,}408\). Mode B: \(3\times(0{,}4\times 0{,}408+0{,}6\times(-0{,}272))=3\times(0{,}163-0{,}163)=0\). Mode C: \(3\times(0{,}2\times 0{,}408+0{,}8\times(-0{,}272))=3\times(0{,}082-0{,}218)\approx-0{,}408\).

(b) Each mode has weight \(1/3\): the mean is \((0{,}408+0-0{,}408)/3=0\). The weighted variance is \((0{,}408^2+0+0{,}408^2)/3\approx(0{,}1667+0{,}1667)/3\approx 0{,}111\), equal to \(\lambda\).

(c) The axis sets mode A and men, on the positive side, against mode C and women, on the negative side; mode B, with the average profile, is at the centre. Each mode is placed, up to the factor 3, at the barycentre of the two sexes weighted by its profile: this is what makes it possible to read the modes and the sexes together on the same graph.""")

ex('B.5.4p2', 'projeter une modalité supplémentaire',
   _TAB + r"""

Sur l'unique axe de l'AFC, de valeur propre \(\lambda=1/9\), les modes ont pour coordonnées \(G_A\approx 0{,}408\), \(G_B=0\) et \(G_C\approx-0{,}408\). On interroge en outre 10 adolescents, que l'on n'utilise pas pour construire l'axe : 6 utilisent le mode A, 3 le mode B et 1 le mode C.

(a) Calculer le profil des adolescents.

(b) Placer les adolescents sur l'axe comme modalité supplémentaire, par la relation de transition \(F_s=\dfrac{1}{\sqrt{\lambda}}\sum_j f_{s,j}G_j\).

(c) Peut-on dire que les adolescents sont « proches du mode A » en mesurant la distance entre leur point et celui de A sur le graphique ?""",
   r"""(a) On divise par le total, 10 : le profil vaut \((0{,}6\,;\,0{,}3\,;\,0{,}1)\).

(b) On a \(1/\sqrt{\lambda}=3\), d'où :
\[\begin{aligned}F_s&=3\times(0{,}6\times 0{,}408+0{,}3\times 0+0{,}1\times(-0{,}408))\\&=3\times(0{,}245-0{,}041)=3\times 0{,}204\approx 0{,}61\end{aligned}\]
Les adolescents se placent du côté positif, plus loin que les hommes (0,408) : leur profil est encore plus tourné vers le mode A. Comme ils sont supplémentaires, l'axe et les coordonnées des autres points ne changent pas.

(c) Non. La distance entre un point-ligne et un point-colonne n'a pas de sens direct en AFC. On interprète la position des adolescents par rapport à l'axe, c'est-à-dire par rapport à l'opposition entre les modes A et C, ou par rapport aux autres points-lignes, hommes et femmes.""",
   'projecting a supplementary category',
   _TAB_EN + r"""

On the single axis of the CA, with eigenvalue \(\lambda=1/9\), the modes have coordinates \(G_A\approx 0{,}408\), \(G_B=0\) and \(G_C\approx-0{,}408\). 10 teenagers are also surveyed, who are not used to build the axis: 6 use mode A, 3 mode B and 1 mode C.

(a) Compute the profile of the teenagers.

(b) Place the teenagers on the axis as a supplementary category, with the transition formula \(F_s=\dfrac{1}{\sqrt{\lambda}}\sum_j f_{s,j}G_j\).

(c) Can it be said that the teenagers are “close to mode A” by measuring the distance between their point and that of A on the graph?""",
   r"""(a) Dividing by the total, 10: the profile is \((0{,}6\,;\,0{,}3\,;\,0{,}1)\).

(b) We have \(1/\sqrt{\lambda}=3\), hence:
\[\begin{aligned}F_s&=3\times(0{,}6\times 0{,}408+0{,}3\times 0+0{,}1\times(-0{,}408))\\&=3\times(0{,}245-0{,}041)=3\times 0{,}204\approx 0{,}61\end{aligned}\]
The teenagers lie on the positive side, further than men (0.408): their profile is even more oriented towards mode A. Since they are supplementary, the axis and the coordinates of the other points do not change.

(c) No. The distance between a row point and a column point has no direct meaning in CA. The position of the teenagers is interpreted with respect to the axis, that is, with respect to the opposition between modes A and C, or with respect to the other row points, men and women.""")

ex('B.5.4p3', 'contributions et cosinus carrés',
   r"""Sur le premier axe d'une AFC, trois modalités-lignes ont les poids 0,3, 0,5 et 0,2 et les coordonnées 0,5, \(-0{,}1\) et \(-0{,}5\). Leurs distances au carré au profil moyen valent respectivement 0,30, 0,05 et 0,40.

(a) Vérifier que la moyenne pondérée des coordonnées est nulle, puis calculer la valeur propre de l'axe, variance pondérée des coordonnées.

(b) Calculer la contribution de chaque modalité à l'axe, \(p_iF_i^2/\lambda\).

(c) Calculer le cosinus carré de chaque modalité, \(F_i^2/d_i^2\). Quelles modalités sert-on à interpréter l'axe, et lesquelles peut-on lire sur le graphique ?""",
   r"""(a) On a \(0{,}3\times 0{,}5+0{,}5\times(-0{,}1)+0{,}2\times(-0{,}5)=0{,}15-0{,}05-0{,}10=0\). La valeur propre vaut \(0{,}3\times 0{,}25+0{,}5\times 0{,}01+0{,}2\times 0{,}25=0{,}075+0{,}005+0{,}05=0{,}13\).

(b) Contributions : \(0{,}075/0{,}13\approx 57{,}7\) %, \(0{,}005/0{,}13\approx 3{,}8\) % et \(0{,}05/0{,}13\approx 38{,}5\) %. Leur somme vaut 100 %.

(c) Cosinus carrés : \(0{,}25/0{,}30\approx 0{,}83\), \(0{,}01/0{,}05=0{,}20\) et \(0{,}25/0{,}40=0{,}625\). L'axe s'interprète par les modalités qui y contribuent le plus : il oppose la première, du côté positif, à la troisième, du côté négatif. Ces deux modalités sont aussi bien représentées sur l'axe. La deuxième, de faible contribution et de cosinus carré 0,20, est mal représentée : sa position sur l'axe ne doit pas être interprétée.""",
   'contributions and squared cosines',
   r"""On the first axis of a CA, three row categories have weights 0.3, 0.5 and 0.2 and coordinates 0.5, \(-0{,}1\) and \(-0{,}5\). Their squared distances to the average profile are 0.30, 0.05 and 0.40 respectively.

(a) Check that the weighted mean of the coordinates is zero, then compute the eigenvalue of the axis, the weighted variance of the coordinates.

(b) Compute the contribution of each category to the axis, \(p_iF_i^2/\lambda\).

(c) Compute the squared cosine of each category, \(F_i^2/d_i^2\). Which categories are used to interpret the axis, and which can be read on the graph?""",
   r"""(a) We have \(0{,}3\times 0{,}5+0{,}5\times(-0{,}1)+0{,}2\times(-0{,}5)=0{,}15-0{,}05-0{,}10=0\). The eigenvalue is \(0{,}3\times 0{,}25+0{,}5\times 0{,}01+0{,}2\times 0{,}25=0{,}075+0{,}005+0{,}05=0{,}13\).

(b) Contributions: \(0{,}075/0{,}13\approx 57{,}7\)%, \(0{,}005/0{,}13\approx 3{,}8\)% and \(0{,}05/0{,}13\approx 38{,}5\)%. They sum to 100%.

(c) Squared cosines: \(0{,}25/0{,}30\approx 0{,}83\), \(0{,}01/0{,}05=0{,}20\) and \(0{,}25/0{,}40=0{,}625\). The axis is interpreted through the categories that contribute most to it: it sets the first, on the positive side, against the third, on the negative side. These two categories are also well represented on the axis. The second, with a small contribution and a squared cosine of 0.20, is poorly represented: its position on the axis must not be interpreted.""")

ex('B.6.1p1', 'construire un tableau disjonctif complet',
   r"""Quatre individus sont décrits par deux variables : le sexe (H ou F) et le statut (étudiant E, salarié S ou retraité R). L'individu 1 est (H, E), l'individu 2 (F, S), l'individu 3 (F, E) et l'individu 4 (H, R).

(a) Écrire le tableau disjonctif complet, avec les colonnes H, F, E, S et R.

(b) Calculer les sommes en ligne, les sommes en colonne et le total. Que valent-ils en général ?

(c) Le tableau de Burt est le produit \(\textbf{Z}^T\textbf{Z}\) du tableau disjonctif par lui-même. Calculer son bloc qui croise le sexe et le statut, et l'interpréter.""",
   r"""(a) Chaque ligne contient un 1 dans la colonne de chaque modalité de l'individu. Individu 1 : \((1,0,1,0,0)\). Individu 2 : \((0,1,0,1,0)\). Individu 3 : \((0,1,1,0,0)\). Individu 4 : \((1,0,0,0,1)\).

(b) Chaque ligne a pour somme 2, le nombre de variables. Les sommes en colonne sont les effectifs des modalités : 2 hommes, 2 femmes, 2 étudiants, 1 salarié et 1 retraité. Le total vaut \(4\times 2=8\) : le nombre d'individus multiplié par le nombre de variables.

(c) Le terme de \(\textbf{Z}^T\textbf{Z}\) à l'intersection d'une modalité de sexe et d'une modalité de statut compte les individus qui possèdent les deux. Pour H : 1 étudiant, 0 salarié, 1 retraité ; pour F : 1 étudiant, 1 salarié, 0 retraité. Ce bloc est le tableau de contingence du sexe et du statut : le tableau de Burt réunit tous les tableaux de contingence des variables prises deux à deux.""",
   'building a complete disjunctive table',
   r"""Four individuals are described by two variables: sex (H or F) and status (student E, employee S or retired R). Individual 1 is (H, E), individual 2 (F, S), individual 3 (F, E) and individual 4 (H, R).

(a) Write the complete disjunctive table, with the columns H, F, E, S and R.

(b) Compute the row sums, the column sums and the total. What do they equal in general?

(c) The Burt table is the product \(\textbf{Z}^T\textbf{Z}\) of the disjunctive table with itself. Compute its block that crosses sex and status, and interpret it.""",
   r"""(a) Each row contains a 1 in the column of each category of the individual. Individual 1: \((1,0,1,0,0)\). Individual 2: \((0,1,0,1,0)\). Individual 3: \((0,1,1,0,0)\). Individual 4: \((1,0,0,0,1)\).

(b) Each row sums to 2, the number of variables. The column sums are the counts of the categories: 2 men, 2 women, 2 students, 1 employee and 1 retired person. The total is \(4\times 2=8\): the number of individuals multiplied by the number of variables.

(c) The entry of \(\textbf{Z}^T\textbf{Z}\) at the intersection of a sex category and a status category counts the individuals who have both. For H: 1 student, 0 employee, 1 retired; for F: 1 student, 1 employee, 0 retired. This block is the contingency table of sex and status: the Burt table gathers all the contingency tables of the variables taken two by two.""")

# ============================================================================ économétrie appliquée
ex('A.5.1p2', 'grouper et résumer une table',
   r"""Une table de ventes compte six lignes, avec les colonnes ville et montant : (Lyon, 120), (Paris, 200), (Lyon, 80), (Paris, 150), (Nice, 60), (Nice, 90). Elle est chargée sous le nom ventes.

(a) Écrire, en R avec dplyr puis en Python avec pandas, le code qui calcule le montant total et le montant moyen par ville.

(b) Donner le résultat.

(c) Écrire le code qui ne garde que les ventes supérieures à 100 euros, et donner le nombre de lignes obtenues.""",
   r"""(a) En R :
```
library(dplyr)
ventes %>% group_by(ville) %>% summarize(total = sum(montant), moyenne = mean(montant))
```
En Python :
```
ventes.groupby("ville")["montant"].agg(["sum", "mean"])
```

(b) On regroupe les lignes par ville, puis l'on résume chaque groupe. Lyon : \(120+80=200\) au total, soit \(200/2=100\) en moyenne. Paris : \(200+150=350\), soit 175 en moyenne. Nice : \(60+90=150\), soit 75 en moyenne.

(c) En R : ventes %>% filter(montant > 100) ; en Python : ventes[ventes["montant"] > 100]. On garde (Lyon, 120), (Paris, 200) et (Paris, 150) : 3 lignes. La vente de 100 euros exactement serait exclue, puisque la condition est stricte.""",
   'grouping and summarising a table',
   r"""A sales table has six rows, with the columns city and amount: (Lyon, 120), (Paris, 200), (Lyon, 80), (Paris, 150), (Nice, 60), (Nice, 90). It is loaded under the name ventes.

(a) Write, in R with dplyr then in Python with pandas, the code that computes the total amount and the mean amount per city.

(b) Give the result.

(c) Write the code that keeps only the sales above 100 euros, and give the number of rows obtained.""",
   r"""(a) In R:
```
library(dplyr)
ventes %>% group_by(ville) %>% summarize(total = sum(montant), moyenne = mean(montant))
```
In Python:
```
ventes.groupby("ville")["montant"].agg(["sum", "mean"])
```

(b) The rows are grouped by city, then each group is summarised. Lyon: \(120+80=200\) in total, that is \(200/2=100\) on average. Paris: \(200+150=350\), that is 175 on average. Nice: \(60+90=150\), that is 75 on average.

(c) In R: ventes %>% filter(montant > 100); in Python: ventes[ventes["montant"] > 100]. We keep (Lyon, 120), (Paris, 200) and (Paris, 150): 3 rows. A sale of exactly 100 euros would be excluded, since the condition is strict.""")

ex('A.5.1p3', 'moyenne, médiane et valeur extrême',
   r"""Une série compte cinq valeurs : 3, 5, 7, 8 et 12.

(a) Calculer la moyenne, la médiane, la variance avec le dénominateur \(n-1\) (celle de var en R et de la méthode var de pandas) et l'écart-type.

(b) On remplace 12 par 52 à la suite d'une erreur de saisie. Recalculer la moyenne et la médiane.

(c) Quel indicateur de position préférer pour décrire une série qui contient des valeurs extrêmes ?""",
   r"""(a) La moyenne vaut \((3+5+7+8+12)/5=35/5=7\). Les valeurs étant rangées dans l'ordre croissant, la médiane est la troisième, 7. Les écarts à la moyenne valent \(-4,-2,0,1,5\), leurs carrés \(16,4,0,1,25\), de somme 46. La variance vaut \(46/(5-1)=11{,}5\) et l'écart-type \(\sqrt{11{,}5}\approx 3{,}39\).

(b) La somme devient \(35-12+52=75\) et la moyenne \(75/5=15\) : elle a plus que doublé à cause d'une seule valeur. La médiane reste la troisième valeur, 7.

(c) La médiane, qui ne dépend que du rang des valeurs, résiste aux valeurs extrêmes ; la moyenne et l'écart-type y sont très sensibles. On décrit une série dissymétrique ou qui contient des valeurs extrêmes par sa médiane et ses quartiles, et l'on examine les valeurs extrêmes avant de les garder ou de les corriger.""",
   'mean, median and extreme value',
   r"""A series has five values: 3, 5, 7, 8 and 12.

(a) Compute the mean, the median, the variance with denominator \(n-1\) (that of var in R and of the pandas var method) and the standard deviation.

(b) 12 is replaced by 52 after a typing error. Recompute the mean and the median.

(c) Which location indicator should be preferred to describe a series that contains extreme values?""",
   r"""(a) The mean is \((3+5+7+8+12)/5=35/5=7\). The values being sorted in increasing order, the median is the third, 7. The deviations from the mean are \(-4,-2,0,1,5\), their squares \(16,4,0,1,25\), with sum 46. The variance is \(46/(5-1)=11{,}5\) and the standard deviation \(\sqrt{11{,}5}\approx 3{,}39\).

(b) The sum becomes \(35-12+52=75\) and the mean \(75/5=15\): it more than doubled because of a single value. The median remains the third value, 7.

(c) The median, which only depends on the rank of the values, resists extreme values; the mean and the standard deviation are very sensitive to them. An asymmetric series or one containing extreme values is described by its median and quartiles, and extreme values are examined before being kept or corrected.""")

ex('A.5.2p1', 'propension à consommer et linéarisation',
   r"""On observe le revenu \(X\) et la consommation \(Y\), en milliers d'euros, de quatre ménages : \((10,12)\), \((20,20)\), \((30,26)\) et \((40,34)\).

(a) Calculer à la main les estimateurs des MCO de la droite \(Y_i=a+bX_i+u_i\).

(b) Interpréter la pente.

(c) Un taux d'équipement \(\tau_t\) suit le modèle logistique \(\tau_t=1/\left(1+\mathrm{e}^{-(a+bt)}\right)\). Montrer que \(\ln\left(\tau_t/(1-\tau_t)\right)=a+bt\), puis calculer le membre de gauche pour \(\tau_t=0{,}2\).""",
   r"""(a) Les moyennes valent \(\overline{\textbf{X}}=100/4=25\) et \(\overline{\textbf{Y}}=92/4=23\). Les écarts valent \(-15,-5,5,15\) pour \(X\) et \(-11,-3,3,11\) pour \(Y\). La somme des produits vaut \(165+15+15+165=360\) et la somme des carrés des écarts de \(X\) vaut \(225+25+25+225=500\). D'où \(\widehat{b}=360/500=0{,}72\) et \(\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}=23-0{,}72\times 25=23-18=5\).

(b) La pente est la propension marginale à consommer : 1 000 euros de revenu supplémentaire vont de pair avec 720 euros de consommation supplémentaire.

(c) On a \(1-\tau_t=\mathrm{e}^{-(a+bt)}/\left(1+\mathrm{e}^{-(a+bt)}\right)\), donc \(\tau_t/(1-\tau_t)=1/\mathrm{e}^{-(a+bt)}=\mathrm{e}^{a+bt}\). En prenant le logarithme, \(\ln\left(\tau_t/(1-\tau_t)\right)=a+bt\) : la transformée est linéaire en \(t\), et l'on peut estimer \(a\) et \(b\) par les MCO. Pour \(\tau_t=0{,}2\) : \(\ln(0{,}2/0{,}8)=\ln(0{,}25)\approx-1{,}386\).""",
   'propensity to consume and linearisation',
   r"""The income \(X\) and consumption \(Y\), in thousands of euros, of four households are observed: \((10,12)\), \((20,20)\), \((30,26)\) and \((40,34)\).

(a) Compute by hand the OLS estimators of the line \(Y_i=a+bX_i+u_i\).

(b) Interpret the slope.

(c) An ownership rate \(\tau_t\) follows the logistic model \(\tau_t=1/\left(1+\mathrm{e}^{-(a+bt)}\right)\). Show that \(\ln\left(\tau_t/(1-\tau_t)\right)=a+bt\), then compute the left-hand side for \(\tau_t=0{,}2\).""",
   r"""(a) The means are \(\overline{\textbf{X}}=100/4=25\) and \(\overline{\textbf{Y}}=92/4=23\). The deviations are \(-15,-5,5,15\) for \(X\) and \(-11,-3,3,11\) for \(Y\). The sum of products is \(165+15+15+165=360\) and the sum of squared deviations of \(X\) is \(225+25+25+225=500\). Hence \(\widehat{b}=360/500=0{,}72\) and \(\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}=23-0{,}72\times 25=23-18=5\).

(b) The slope is the marginal propensity to consume: 1,000 euros of extra income go together with 720 euros of extra consumption.

(c) We have \(1-\tau_t=\mathrm{e}^{-(a+bt)}/\left(1+\mathrm{e}^{-(a+bt)}\right)\), hence \(\tau_t/(1-\tau_t)=1/\mathrm{e}^{-(a+bt)}=\mathrm{e}^{a+bt}\). Taking the logarithm, \(\ln\left(\tau_t/(1-\tau_t)\right)=a+bt\): the transform is linear in \(t\), and \(a\) and \(b\) can be estimated by OLS. For \(\tau_t=0{,}2\): \(\ln(0{,}2/0{,}8)=\ln(0{,}25)\approx-1{,}386\).""")

ex('A.5.2p3', 'autocorrélations et choix d’un modèle ARMA',
   r"""On considère deux processus stationnaires, où \(v_t\) est un bruit blanc de variance 1 : un AR(1), \(X_t=0{,}5\,X_{t-1}+v_t\), et un MA(1), \(W_t=v_t+0{,}4\,v_{t-1}\).

(a) Calculer les autocorrélations d'ordre 1, 2 et 3 de l'AR(1), sachant qu'elles valent \(0{,}5^h\), et son autocorrélation partielle d'ordre 2.

(b) Calculer l'autocorrélation d'ordre 1 du MA(1), puis celles d'ordre 2 et plus.

(c) Trois modèles ont été estimés sur une même série : un AR(1) de log-vraisemblance \(-520\) avec 2 paramètres, un ARMA(1,1) de log-vraisemblance \(-518\) avec 3 paramètres, un AR(2) de log-vraisemblance \(-519{,}5\) avec 3 paramètres. Calculer leurs critères d'Akaike, \(\text{AIC}=2k-2\ln L\), et choisir.""",
   r"""(a) On a \(\rho(1)=0{,}5\), \(\rho(2)=0{,}25\) et \(\rho(3)=0{,}125\) : l'ACF décroît géométriquement. L'autocorrélation partielle d'ordre 2 est nulle : une fois \(X_{t-1}\) connu, \(X_{t-2}\) n'apporte plus d'information sur \(X_t\). Une PACF qui s'annule après l'ordre \(p\) signale un AR(\(p\)).

(b) On a \(\text{\textbf{Var}}(W_t)=1+0{,}4^2=1{,}16\) et \(\text{\textbf{Cov}}(W_t,W_{t-1})=\text{\textbf{Cov}}(v_t+0{,}4v_{t-1},\,v_{t-1}+0{,}4v_{t-2})=0{,}4\), seul le terme \(v_{t-1}\) étant commun. D'où \(\rho(1)=0{,}4/1{,}16\approx 0{,}345\). Pour un écart d'au moins 2, les deux variables n'ont aucun choc en commun : \(\rho(h)=0\). Une ACF qui s'annule après l'ordre \(q\) signale un MA(\(q\)).

(c) AR(1) : \(2\times 2+1\,040=1\,044\). ARMA(1,1) : \(2\times 3+1\,036=1\,042\). AR(2) : \(2\times 3+1\,039=1\,045\). On retient le modèle de plus petit critère, l'ARMA(1,1) : il gagne 2 points de log-vraisemblance pour un paramètre de plus, ce qui compense la pénalité.""",
   'autocorrelations and choice of an ARMA model',
   r"""Consider two stationary processes, where \(v_t\) is a white noise with variance 1: an AR(1), \(X_t=0{,}5\,X_{t-1}+v_t\), and an MA(1), \(W_t=v_t+0{,}4\,v_{t-1}\).

(a) Compute the autocorrelations of order 1, 2 and 3 of the AR(1), knowing that they equal \(0{,}5^h\), and its partial autocorrelation of order 2.

(b) Compute the order-1 autocorrelation of the MA(1), then those of order 2 and above.

(c) Three models were estimated on the same series: an AR(1) with log-likelihood \(-520\) and 2 parameters, an ARMA(1,1) with log-likelihood \(-518\) and 3 parameters, an AR(2) with log-likelihood \(-519{,}5\) and 3 parameters. Compute their Akaike criteria, \(\text{AIC}=2k-2\ln L\), and choose.""",
   r"""(a) We have \(\rho(1)=0{,}5\), \(\rho(2)=0{,}25\) and \(\rho(3)=0{,}125\): the ACF decreases geometrically. The order-2 partial autocorrelation is zero: once \(X_{t-1}\) is known, \(X_{t-2}\) brings no further information on \(X_t\). A PACF that vanishes after order \(p\) signals an AR(\(p\)).

(b) We have \(\text{\textbf{Var}}(W_t)=1+0{,}4^2=1{,}16\) and \(\text{\textbf{Cov}}(W_t,W_{t-1})=\text{\textbf{Cov}}(v_t+0{,}4v_{t-1},\,v_{t-1}+0{,}4v_{t-2})=0{,}4\), only the term \(v_{t-1}\) being shared. Hence \(\rho(1)=0{,}4/1{,}16\approx 0{,}345\). For a gap of at least 2, the two variables have no shock in common: \(\rho(h)=0\). An ACF that vanishes after order \(q\) signals an MA(\(q\)).

(c) AR(1): \(2\times 2+1\,040=1\,044\). ARMA(1,1): \(2\times 3+1\,036=1\,042\). AR(2): \(2\times 3+1\,039=1\,045\). The model with the smallest criterion is retained, the ARMA(1,1): it gains 2 points of log-likelihood for one more parameter, which offsets the penalty.""")

ex('A.5.3p2', 'R² ajusté et significativité',
   r"""On explique le nombre de médailles de \(n=80\) pays par \(k=3\) variables. Le modèle 1 a un \(R^2\) de 0,60. Le modèle 2 ajoute deux variables et a un \(R^2\) de 0,605.

(a) Calculer le \(R^2\) ajusté de chaque modèle, \(\overline{R}^2=1-(1-R^2)\dfrac{n-1}{n-k-1}\). Quel modèle retenir ?

(b) Calculer la statistique de Fisher de significativité globale du modèle 1 et conclure (le quantile d'ordre 0,95 de la loi \(\mathcal{F}(3,76)\) vaut environ 2,72).

(c) Dans le modèle 1, le coefficient du PIB par habitant vaut 0,8, avec un écart-type de 0,3. Est-il significatif au niveau de 5 % (le quantile de Student \(t_{0{,}025}(76)\) vaut environ 1,99) ?""",
   r"""(a) Modèle 1 : \(n-1=79\) et \(n-k-1=80-3-1=76\), d'où \(\overline{R}^2=1-0{,}40\times 79/76\approx 1-0{,}40\times 1{,}0395\approx 1-0{,}416=0{,}584\). Modèle 2, avec \(k=5\) et \(n-k-1=74\) : \(\overline{R}^2=1-0{,}395\times 79/74\approx 1-0{,}395\times 1{,}0676\approx 1-0{,}422=0{,}578\). Les deux variables ajoutées font gagner un demi-point de \(R^2\), mais coûtent deux degrés de liberté : le \(R^2\) ajusté baisse, et l'on retient le modèle 1, plus simple. Le \(R^2\) augmente toujours quand on ajoute une variable ; le \(R^2\) ajusté pénalise ce gain mécanique.

(b) On a \(F=\dfrac{R^2/k}{(1-R^2)/(n-k-1)}=\dfrac{0{,}60/3}{0{,}40/76}=\dfrac{0{,}2}{0{,}00526}\approx 38\). Comme \(38>2{,}72\), on rejette la nullité simultanée des trois pentes : le modèle explique significativement le nombre de médailles.

(c) La statistique de Student vaut \(0{,}8/0{,}3\approx 2{,}67\). Comme \(2{,}67>1{,}99\), le coefficient est significativement différent de 0 au niveau de 5 %.""",
   'adjusted R² and significance',
   r"""The number of medals of \(n=80\) countries is explained by \(k=3\) variables. Model 1 has an \(R^2\) of 0.60. Model 2 adds two variables and has an \(R^2\) of 0.605.

(a) Compute the adjusted \(R^2\) of each model, \(\overline{R}^2=1-(1-R^2)\dfrac{n-1}{n-k-1}\). Which model should be retained?

(b) Compute the Fisher statistic of overall significance of model 1 and conclude (the 0.95 quantile of the \(\mathcal{F}(3,76)\) distribution is about 2.72).

(c) In model 1, the coefficient of GDP per capita is 0.8, with a standard error of 0.3. Is it significant at the 5% level (the Student quantile \(t_{0{,}025}(76)\) is about 1.99)?""",
   r"""(a) Model 1: \(n-1=79\) and \(n-k-1=80-3-1=76\), hence \(\overline{R}^2=1-0{,}40\times 79/76\approx 1-0{,}40\times 1{,}0395\approx 1-0{,}416=0{,}584\). Model 2, with \(k=5\) and \(n-k-1=74\): \(\overline{R}^2=1-0{,}395\times 79/74\approx 1-0{,}395\times 1{,}0676\approx 1-0{,}422=0{,}578\). The two added variables gain half a point of \(R^2\), but cost two degrees of freedom: the adjusted \(R^2\) falls, and model 1, simpler, is retained. The \(R^2\) always rises when a variable is added; the adjusted \(R^2\) penalises this mechanical gain.

(b) We have \(F=\dfrac{R^2/k}{(1-R^2)/(n-k-1)}=\dfrac{0{,}60/3}{0{,}40/76}=\dfrac{0{,}2}{0{,}00526}\approx 38\). Since \(38>2{,}72\), the joint nullity of the three slopes is rejected: the model significantly explains the number of medals.

(c) The Student statistic is \(0{,}8/0{,}3\approx 2{,}67\). Since \(2{,}67>1{,}99\), the coefficient is significantly different from 0 at the 5% level.""")

ex('A.5.3p3', 'indicatrice d’un pays atypique et VIF',
   r"""Dans le modèle des médailles olympiques, on ajoute une indicatrice qui vaut 1 pour la Chine et 0 sinon. Son coefficient estimé vaut 40, avec un écart-type de 8.

(a) Interpréter ce coefficient.

(b) Tester sa nullité au niveau de 5 %, avec le quantile 1,99.

(c) La régression de la population sur les autres variables explicatives a un \(R^2\) de 0,9. Calculer le facteur d'inflation de la variance (VIF) de la population, \(1/(1-R^2_j)\), et commenter.""",
   r"""(a) À valeurs égales des autres variables, la Chine obtient en moyenne 40 médailles de plus que ce que prévoit le modèle pour un pays qui lui ressemblerait. L'indicatrice absorbe la particularité de ce pays : son observation ne pèse plus sur l'estimation des autres coefficients.

(b) La statistique de Student vaut \(40/8=5>1{,}99\) : le coefficient est significatif. La Chine se distingue réellement des autres pays, ce qui justifie de lui consacrer une indicatrice plutôt que de supprimer l'observation.

(c) On a \(\text{VIF}=1/(1-0{,}9)=1/0{,}1=10\) : la variance du coefficient de la population est dix fois plus grande que si cette variable n'était pas corrélée aux autres. Un VIF de 10 est le seuil usuel d'alerte : le coefficient de la population est estimé avec peu de précision, et il faut se demander si l'une des variables très corrélées peut être retirée ou combinée avec une autre.""",
   'dummy for an atypical country and VIF',
   r"""In the Olympic medals model, a dummy equal to 1 for China and 0 otherwise is added. Its estimated coefficient is 40, with a standard error of 8.

(a) Interpret this coefficient.

(b) Test its nullity at the 5% level, with the quantile 1.99.

(c) The regression of population on the other explanatory variables has an \(R^2\) of 0.9. Compute the variance inflation factor (VIF) of population, \(1/(1-R^2_j)\), and comment.""",
   r"""(a) For equal values of the other variables, China wins on average 40 more medals than the model predicts for a country that would resemble it. The dummy absorbs the specificity of this country: its observation no longer weighs on the estimation of the other coefficients.

(b) The Student statistic is \(40/8=5>1{,}99\): the coefficient is significant. China really stands out from the other countries, which justifies giving it a dummy rather than deleting the observation.

(c) We have \(\text{VIF}=1/(1-0{,}9)=1/0{,}1=10\): the variance of the population coefficient is ten times larger than if this variable were uncorrelated with the others. A VIF of 10 is the usual alert threshold: the population coefficient is estimated with little precision, and one should ask whether one of the highly correlated variables can be removed or combined with another.""")

ex('B.9.1p2', 'MACD, ligne de signal et croisement',
   r"""Sur trois jours, les moyennes mobiles exponentielles à 12 et à 26 jours d'un cours valent \((101{,}0\,;\,100{,}0)\), \((101{,}5\,;\,100{,}4)\) et \((101{,}2\,;\,100{,}6)\). La ligne de signal est la moyenne mobile exponentielle à 9 jours du MACD, de coefficient de lissage \(\alpha=2/(9+1)=0{,}2\) ; elle vaut 0,9 le premier jour.

(a) Calculer le MACD de chaque jour.

(b) Calculer la ligne de signal les deuxième et troisième jours, par \(S_t=\alpha\,\text{MACD}_t+(1-\alpha)S_{t-1}\).

(c) Y a-t-il un croisement entre le deuxième et le troisième jour ? Quel signal donne-t-il ?""",
   r"""(a) Le MACD est l'écart entre les deux moyennes : \(101{,}0-100{,}0=1{,}0\) le premier jour, \(101{,}5-100{,}4=1{,}1\) le deuxième, \(101{,}2-100{,}6=0{,}6\) le troisième.

(b) Deuxième jour : \(S_2=0{,}2\times 1{,}1+0{,}8\times 0{,}9=0{,}22+0{,}72=0{,}94\). Troisième jour : \(S_3=0{,}2\times 0{,}6+0{,}8\times 0{,}94=0{,}12+0{,}752=0{,}872\). La ligne de signal réagit lentement : elle ne prend que 20 % de la nouvelle valeur du MACD.

(c) Le deuxième jour, le MACD (1,1) est au-dessus de sa ligne de signal (0,94) ; le troisième, il passe au-dessous (0,6 contre 0,872). Le MACD croise sa ligne de signal par le haut : c'est un signal de vente, qui indique que la hausse s'essouffle. Le MACD reste positif : la tendance de fond n'est pas encore retournée.""",
   'MACD, signal line and crossing',
   r"""Over three days, the 12-day and 26-day exponential moving averages of a price are \((101{,}0\,;\,100{,}0)\), \((101{,}5\,;\,100{,}4)\) and \((101{,}2\,;\,100{,}6)\). The signal line is the 9-day exponential moving average of the MACD, with smoothing coefficient \(\alpha=2/(9+1)=0{,}2\); it equals 0.9 on the first day.

(a) Compute the MACD of each day.

(b) Compute the signal line on the second and third days, with \(S_t=\alpha\,\text{MACD}_t+(1-\alpha)S_{t-1}\).

(c) Is there a crossing between the second and third days? What signal does it give?""",
   r"""(a) The MACD is the gap between the two averages: \(101{,}0-100{,}0=1{,}0\) on the first day, \(101{,}5-100{,}4=1{,}1\) on the second, \(101{,}2-100{,}6=0{,}6\) on the third.

(b) Second day: \(S_2=0{,}2\times 1{,}1+0{,}8\times 0{,}9=0{,}22+0{,}72=0{,}94\). Third day: \(S_3=0{,}2\times 0{,}6+0{,}8\times 0{,}94=0{,}12+0{,}752=0{,}872\). The signal line reacts slowly: it only takes 20% of the new value of the MACD.

(c) On the second day, the MACD (1.1) is above its signal line (0.94); on the third, it falls below (0.6 against 0.872). The MACD crosses its signal line from above: this is a sell signal, indicating that the rise is running out of steam. The MACD remains positive: the underlying trend has not yet reversed.""")

ex('B.9.1p3', 'calculer un RSI',
   r"""Le RSI d'ordre \(T\) vaut \(100-\dfrac{100}{1+H_T/B_T}\), où \(H_T\) et \(B_T\) sont les moyennes mobiles exponentielles des hausses et des baisses du cours.

(a) Calculer le RSI lorsque \(H_T=1{,}2\) et \(B_T=0{,}4\).

(b) Calculer le RSI lorsque \(H_T=0{,}5\) et \(B_T=1{,}5\).

(c) Quel rapport \(H_T/B_T\) correspond à un RSI de 70 ? Interpréter.""",
   r"""(a) Le rapport vaut \(1{,}2/0{,}4=3\), d'où \(\text{RSI}=100-100/(1+3)=100-25=75\). Les hausses récentes sont trois fois plus fortes que les baisses : le marché est proche de la zone de surachat.

(b) Le rapport vaut \(0{,}5/1{,}5=1/3\), d'où \(\text{RSI}=100-100/(1+1/3)=100-100/(4/3)=100-75=25\) : le marché est proche de la zone de survente.

(c) On résout \(100-100/(1+r)=70\), soit \(100/(1+r)=30\), \(1+r=100/30\approx 3{,}33\) et \(r\approx 2{,}33\). Un RSI de 70 correspond à des hausses moyennes 2,33 fois plus fortes que les baisses moyennes. Le RSI ne dépend que de ce rapport : il mesure la vitesse de la hausse ou de la baisse, non le niveau du cours.""",
   'computing an RSI',
   r"""The RSI of order \(T\) equals \(100-\dfrac{100}{1+H_T/B_T}\), where \(H_T\) and \(B_T\) are the exponential moving averages of the rises and falls of the price.

(a) Compute the RSI when \(H_T=1{,}2\) and \(B_T=0{,}4\).

(b) Compute the RSI when \(H_T=0{,}5\) and \(B_T=1{,}5\).

(c) Which ratio \(H_T/B_T\) corresponds to an RSI of 70? Interpret.""",
   r"""(a) The ratio is \(1{,}2/0{,}4=3\), hence \(\text{RSI}=100-100/(1+3)=100-25=75\). Recent rises are three times stronger than falls: the market is close to the overbought zone.

(b) The ratio is \(0{,}5/1{,}5=1/3\), hence \(\text{RSI}=100-100/(1+1/3)=100-100/(4/3)=100-75=25\): the market is close to the oversold zone.

(c) We solve \(100-100/(1+r)=70\), that is \(100/(1+r)=30\), \(1+r=100/30\approx 3{,}33\) and \(r\approx 2{,}33\). An RSI of 70 corresponds to average rises 2.33 times stronger than average falls. The RSI only depends on this ratio: it measures the speed of the rise or fall, not the level of the price.""")

ex('B.9.2p1', 'combiner des signaux',
   r"""Sur des données horaires, trois signaux se déclenchent en moyenne pendant 10 %, 20 % et 5 % des heures. On les suppose indépendants. Une année compte 8 760 heures.

(a) Combien de fois par an, en moyenne, les trois signaux se déclenchent-ils en même temps ?

(b) Même question pour les deux premiers signaux seulement.

(c) Commenter : que se passe-t-il si l'on exige la réunion de cinq ou six signaux, et que vaut l'hypothèse d'indépendance ?""",
   r"""(a) Pour des signaux indépendants, la probabilité qu'ils se déclenchent ensemble est le produit des probabilités : \(0{,}10\times 0{,}20\times 0{,}05=0{,}001\). Sur une année : \(0{,}001\times 8\,760\approx 8{,}8\) déclenchements.

(b) On a \(0{,}10\times 0{,}20=0{,}02\), soit \(0{,}02\times 8\,760\approx 175\) déclenchements par an.

(c) Chaque condition ajoutée multiplie la fréquence des signaux par un nombre inférieur à 1 : avec cinq ou six conditions, la stratégie ne prendrait presque jamais position, et un backtest sur quelques années ne contiendrait que quelques positions, trop peu pour juger la stratégie. En pratique, les indicateurs techniques sont calculés à partir des mêmes prix et sont corrélés : ils se déclenchent plus souvent ensemble que ne le prévoit l'hypothèse d'indépendance, et leur combinaison apporte aussi moins d'information nouvelle.""",
   'combining signals',
   r"""On hourly data, three signals are triggered on average during 10%, 20% and 5% of the hours. They are assumed to be independent. A year has 8,760 hours.

(a) How many times a year, on average, are the three signals triggered at the same time?

(b) Same question for the first two signals only.

(c) Comment: what happens if five or six signals are required together, and what is the independence assumption worth?""",
   r"""(a) For independent signals, the probability that they are triggered together is the product of the probabilities: \(0{,}10\times 0{,}20\times 0{,}05=0{,}001\). Over a year: \(0{,}001\times 8\,760\approx 8{,}8\) triggers.

(b) We have \(0{,}10\times 0{,}20=0{,}02\), that is \(0{,}02\times 8\,760\approx 175\) triggers a year.

(c) Each added condition multiplies the frequency of signals by a number below 1: with five or six conditions, the strategy would almost never take a position, and a backtest over a few years would contain only a few positions, too few to judge the strategy. In practice, technical indicators are computed from the same prices and are correlated: they are triggered together more often than the independence assumption predicts, and their combination also brings less new information.""")

ex('B.9.2p3', 'dérouler une stratégie à la main',
   r"""On applique la stratégie des « trois soldats » : après trois bougies vertes consécutives, on achète à l'ouverture de la bougie suivante, et l'on revend à la clôture de la première bougie rouge. Dix bougies horaires ont pour cours d'ouverture et de clôture : (100, 101), (101, 103), (103, 104), (104, 106), (106, 105), (105, 107), (107, 108), (108, 110), (110, 109), (109, 108). Une bougie est verte si la clôture dépasse l'ouverture.

(a) Repérer les positions prises : dates et prix d'entrée et de sortie.

(b) Calculer le rendement de chaque position, puis le rendement total, avant frais.

(c) Les frais valent 0,1 % du montant à chaque achat et à chaque vente. Recalculer le résultat. Pourquoi ne pourrait-on pas acheter à l'ouverture de la troisième bougie verte ?""",
   r"""(a) Les bougies 1 à 4 sont vertes et la bougie 5 rouge. Après les bougies 1, 2 et 3, on achète à l'ouverture de la bougie 4, à 104 ; on revend à la clôture de la bougie 5, première rouge, à 105. Les bougies 6, 7 et 8 sont vertes : on achète à l'ouverture de la bougie 9, à 110 ; la bougie 9 est rouge, et l'on revend à sa clôture, à 109.

(b) Première position : \((105-104)/104\approx+0{,}96\) %. Seconde : \((109-110)/110\approx-0{,}91\) %. Le rendement total, en additionnant les deux, vaut environ \(+0{,}05\) %.

(c) Chaque position paie 0,1 % à l'achat et 0,1 % à la vente, soit environ 0,2 % : \(0{,}96-0{,}2=0{,}76\) % et \(-0{,}91-0{,}2=-1{,}11\) %, pour un total d'environ \(-0{,}35\) %. Les frais rendent la stratégie perdante. On ne peut pas acheter à l'ouverture de la troisième bougie, car on ne sait qu'elle est verte qu'à sa clôture : utiliser cette information serait regarder l'avenir, et le backtest serait faussé.""",
   'running a strategy by hand',
   r"""The “three soldiers” strategy is applied: after three consecutive green candles, one buys at the opening of the next candle, and sells at the close of the first red candle. Ten hourly candles have opening and closing prices: (100, 101), (101, 103), (103, 104), (104, 106), (106, 105), (105, 107), (107, 108), (108, 110), (110, 109), (109, 108). A candle is green if the close exceeds the opening.

(a) Identify the positions taken: entry and exit dates and prices.

(b) Compute the return of each position, then the total return, before fees.

(c) Fees are 0.1% of the amount at each purchase and each sale. Recompute the result. Why could one not buy at the opening of the third green candle?""",
   r"""(a) Candles 1 to 4 are green and candle 5 red. After candles 1, 2 and 3, one buys at the opening of candle 4, at 104; one sells at the close of candle 5, the first red one, at 105. Candles 6, 7 and 8 are green: one buys at the opening of candle 9, at 110; candle 9 is red, and one sells at its close, at 109.

(b) First position: \((105-104)/104\approx+0{,}96\)%. Second: \((109-110)/110\approx-0{,}91\)%. The total return, adding the two, is about \(+0{,}05\)%.

(c) Each position pays 0.1% on purchase and 0.1% on sale, that is about 0.2%: \(0{,}96-0{,}2=0{,}76\)% and \(-0{,}91-0{,}2=-1{,}11\)%, for a total of about \(-0{,}35\)%. Fees make the strategy a losing one. One cannot buy at the opening of the third candle, because it is only known to be green at its close: using this information would be looking into the future, and the backtest would be distorted.""")

ex('B.9.3p1', 'VaR historique, expected shortfall et drawdown',
   r"""Sur 100 jours, les cinq plus fortes pertes journalières d'une stratégie valent 1 500, 1 300, 1 200, 1 100 et 1 000 dollars ; la sixième vaut 900 dollars.

(a) On retient comme VaR historique à 95 % la plus petite des cinq plus fortes pertes. La donner et l'interpréter.

(b) Calculer l'expected shortfall à 95 %, moyenne des pertes de ces cinq jours.

(c) La valeur du portefeuille vaut successivement 100, 110, 105, 120, 96, 102 et 130. Calculer le drawdown de chaque date, écart relatif au plus haut atteint jusque-là, et le drawdown maximal.""",
   r"""(a) La VaR à 95 % vaut 1 000 dollars : au vu de l'historique, la perte journalière n'a dépassé 1 000 dollars que pendant environ 5 % des jours. Elle ne dit rien de l'ampleur des pertes au-delà de ce seuil.

(b) L'expected shortfall vaut \((1\,500+1\,300+1\,200+1\,100+1\,000)/5=6\,100/5=1\,220\) dollars : les mauvais jours, la perte moyenne atteint 1 220 dollars. C'est l'information que la VaR ne donne pas.

(c) Le plus haut atteint vaut successivement 100, 110, 110, 120, 120, 120 et 130. Les drawdowns valent 0, 0, \((105-110)/110\approx-4{,}5\) %, 0, \((96-120)/120=-20\) %, \((102-120)/120=-15\) % et 0. Le drawdown maximal vaut \(-20\) % : au pire moment, le portefeuille avait perdu le cinquième de sa valeur la plus haute, même s'il finit la période à son plus haut.""",
   'historical VaR, expected shortfall and drawdown',
   r"""Over 100 days, the five largest daily losses of a strategy are 1,500, 1,300, 1,200, 1,100 and 1,000 dollars; the sixth is 900 dollars.

(a) The smallest of the five largest losses is taken as the historical 95% VaR. Give it and interpret it.

(b) Compute the 95% expected shortfall, the mean of the losses of these five days.

(c) The portfolio value is successively 100, 110, 105, 120, 96, 102 and 130. Compute the drawdown at each date, the relative gap from the highest value reached so far, and the maximum drawdown.""",
   r"""(a) The 95% VaR is 1,000 dollars: according to the history, the daily loss exceeded 1,000 dollars on only about 5% of days. It says nothing about the size of the losses beyond this threshold.

(b) The expected shortfall is \((1\,500+1\,300+1\,200+1\,100+1\,000)/5=6\,100/5=1\,220\) dollars: on bad days, the average loss reaches 1,220 dollars. This is the information the VaR does not give.

(c) The highest value reached is successively 100, 110, 110, 120, 120, 120 and 130. The drawdowns are 0, 0, \((105-110)/110\approx-4{,}5\)%, 0, \((96-120)/120=-20\)%, \((102-120)/120=-15\)% and 0. The maximum drawdown is \(-20\)%: at the worst moment, the portfolio had lost a fifth of its highest value, even though it ends the period at its peak.""")

ex('EA.3.1p3', 'lire la régression en différences',
   r"""Sur les données de mortalité routière, la régression des variations de 1982 à 1988 du taux de mortalité (décès pour 10 000 habitants) sur celles de la taxe sur la bière (dollars par caisse) donne une pente de \(-1{,}04\), avec un écart-type de 0,42. Le taux de mortalité moyen vaut 2,04.

(a) Calculer la statistique de Student de la pente. Est-elle significative au niveau de 5 % ?

(b) Quelle baisse de la mortalité associe-t-on à une hausse de la taxe de 0,5 dollar par caisse ? L'exprimer en pourcentage du taux moyen.

(c) La régression en coupe de 1988 donnait une pente de \(+0{,}44\). Expliquer le changement de signe.""",
   r"""(a) La statistique vaut \(-1{,}04/0{,}42\approx-2{,}48\). Sa valeur absolue dépasse 1,96 (ou 2,01, quantile de Student à 46 degrés de liberté) : la pente est significativement négative au niveau de 5 %.

(b) Une hausse de 0,5 dollar va de pair avec une variation de \(-1{,}04\times 0{,}5=-0{,}52\) décès pour 10 000 habitants, soit \(0{,}52/2{,}04\approx 25\) % du taux moyen : un effet considérable, qui invite à vérifier la robustesse du résultat.

(c) En coupe, on compare des États différents : ceux qui taxent beaucoup la bière peuvent avoir, pour des raisons durables (routes, densité, habitudes de conduite), une mortalité plus élevée, et la régression attribue cet écart à la taxe. La régression en différences compare chaque État à lui-même : les caractéristiques constantes dans le temps disparaissent, et la pente devient négative. Le changement de signe est la marque d'une hétérogénéité inobservée corrélée à la taxe.""",
   'reading the regression in differences',
   r"""On the road fatality data, the regression of the 1982-1988 changes in the fatality rate (deaths per 10,000 inhabitants) on those in the beer tax (dollars per case) gives a slope of \(-1{,}04\), with a standard error of 0.42. The average fatality rate is 2.04.

(a) Compute the Student statistic of the slope. Is it significant at the 5% level?

(b) What fall in fatalities is associated with a rise in the tax of 0.5 dollars per case? Express it as a percentage of the average rate.

(c) The 1988 cross-section regression gave a slope of \(+0{,}44\). Explain the change of sign.""",
   r"""(a) The statistic is \(-1{,}04/0{,}42\approx-2{,}48\). Its absolute value exceeds 1.96 (or 2.01, the Student quantile with 46 degrees of freedom): the slope is significantly negative at the 5% level.

(b) A rise of 0.5 dollars goes together with a change of \(-1{,}04\times 0{,}5=-0{,}52\) deaths per 10,000 inhabitants, that is \(0{,}52/2{,}04\approx 25\)% of the average rate: a considerable effect, which calls for checking the robustness of the result.

(c) In cross-section, different states are compared: those that tax beer heavily may have, for lasting reasons (roads, density, driving habits), higher fatalities, and the regression attributes this gap to the tax. The regression in differences compares each state with itself: the characteristics that are constant over time disappear, and the slope becomes negative. The change of sign is the mark of unobserved heterogeneity correlated with the tax.""")

ex('EA.3.4p1', 'double effet fixe et doubles différences',
   r"""Deux groupes d'États sont observés avant et après une réforme qui ne concerne que le premier. Le résultat moyen vaut 10 avant et 15 après dans le groupe traité, 8 avant et 11 après dans le groupe de contrôle.

(a) Calculer l'estimateur des doubles différences.

(b) On écrit le modèle à double effet fixe \(Y_{gt}=\alpha_g+\lambda_t+\delta D_{gt}\), où \(D_{gt}\) vaut 1 pour le groupe traité après la réforme. En posant \(\alpha_C=8\) et \(\lambda_{\text{avant}}=0\), retrouver \(\lambda_{\text{après}}\), \(\alpha_T\) et \(\delta\) à partir des quatre moyennes.

(c) L'étude ne compte que 8 États. Comment calculer les erreurs-types ?""",
   r"""(a) Évolution du groupe traité : \(15-10=5\). Évolution du groupe de contrôle : \(11-8=3\). Les doubles différences valent \(5-3=2\).

(b) Groupe de contrôle avant : \(\alpha_C+\lambda_{\text{avant}}=8\), ce qui est vérifié. Groupe de contrôle après : \(\alpha_C+\lambda_{\text{après}}=11\), d'où \(\lambda_{\text{après}}=3\), l'évolution commune. Groupe traité avant : \(\alpha_T+0=10\), d'où \(\alpha_T=10\) ; l'écart permanent entre groupes vaut \(\alpha_T-\alpha_C=2\). Groupe traité après : \(\alpha_T+\lambda_{\text{après}}+\delta=15\), soit \(10+3+\delta=15\), d'où \(\delta=2\). Le coefficient du modèle à double effet fixe est bien l'estimateur des doubles différences.

(c) Les erreurs-types doivent être groupées par État, car les perturbations d'un même État sont corrélées dans le temps. Mais avec 8 groupes seulement, les erreurs-types groupées sous-estiment encore l'incertitude : on recourt plutôt à un bootstrap par groupe, comme le wild cluster bootstrap, ou l'on agrège les données en une moyenne avant et une moyenne après la réforme pour chaque État.""",
   'two-way fixed effects and difference-in-differences',
   r"""Two groups of states are observed before and after a reform that only concerns the first one. The average outcome is 10 before and 15 after in the treated group, 8 before and 11 after in the control group.

(a) Compute the difference-in-differences estimator.

(b) The two-way fixed effects model is written \(Y_{gt}=\alpha_g+\lambda_t+\delta D_{gt}\), where \(D_{gt}\) equals 1 for the treated group after the reform. Setting \(\alpha_C=8\) and \(\lambda_{\text{avant}}=0\), recover \(\lambda_{\text{après}}\), \(\alpha_T\) and \(\delta\) from the four means.

(c) The study has only 8 states. How should the standard errors be computed?""",
   r"""(a) Change of the treated group: \(15-10=5\). Change of the control group: \(11-8=3\). Difference-in-differences equals \(5-3=2\).

(b) Control group before: \(\alpha_C+\lambda_{\text{avant}}=8\), which holds. Control group after: \(\alpha_C+\lambda_{\text{après}}=11\), hence \(\lambda_{\text{après}}=3\), the common change. Treated group before: \(\alpha_T+0=10\), hence \(\alpha_T=10\); the permanent gap between groups is \(\alpha_T-\alpha_C=2\). Treated group after: \(\alpha_T+\lambda_{\text{après}}+\delta=15\), that is \(10+3+\delta=15\), hence \(\delta=2\). The coefficient of the two-way fixed effects model is indeed the difference-in-differences estimator.

(c) Standard errors must be clustered by state, because the disturbances of the same state are correlated over time. But with only 8 clusters, clustered standard errors still underestimate uncertainty: one rather uses a cluster bootstrap, such as the wild cluster bootstrap, or aggregates the data into one mean before and one mean after the reform for each state.""")


# ============================================================================ pages découpées (décembre 2026)
ex('2.1.3', 'linéarité en les paramètres et erreur moyenne',
   r"""(a) Parmi les modèles suivants, lesquels sont des modèles linéaires simples au sens du cours ?
- Modèle 1 : \(\ln Y_i=a+b\ln X_i+u_i\).
- Modèle 2 : \(Y_i=a+bX_i^2+u_i\).
- Modèle 3 : \(Y_i=a+X_i^b+u_i\).

(b) Dans le modèle \(Y_i=a+bX_i+u_i\), on suppose que les perturbations ont toutes pour espérance 0,5. Montrer que l'on peut réécrire le modèle avec une nouvelle constante et des perturbations d'espérance nulle. Quel paramètre est alors mal estimé ?

(c) On suppose maintenant que \(\mathbb{E}[u_i]=0{,}2\,X_i\) pour tout \(i\). Que devient la pente estimée par les MCO, en moyenne ?""",
   r"""(a) Un modèle linéaire simple s'écrit \(g(Y_i)=a+bf(X_i)+u_i\) : il doit être linéaire en les paramètres \(a\) et \(b\), pas forcément en les variables. Le modèle 1 l'est, avec \(g=f=\ln\). Le modèle 2 aussi, avec \(g\) l'identité et \(f(x)=x^2\). Le modèle 3 ne l'est pas : le paramètre \(b\) figure en exposant, et aucune transformation de \(Y\) seule ne le rend linéaire en \(b\).

(b) On pose \(u'_i:=u_i-0{,}5\), d'espérance nulle, et \(a':=a+0{,}5\). Le modèle s'écrit alors \(Y_i=a'+bX_i+u'_i\), qui vérifie l'hypothèse d'absence d'erreur en moyenne. Les MCO estiment sans biais \(a'\) et \(b\) : la pente est bien estimée, mais la constante estimée vaut en moyenne \(a+0{,}5\) au lieu de \(a\). Une erreur moyenne constante n'est donc pas gênante pour la pente : elle est absorbée par la constante.

(c) On écrit \(u_i=0{,}2\,X_i+u''_i\), avec \(\mathbb{E}[u''_i]=0\). Le modèle devient \(Y_i=a+(b+0{,}2)X_i+u''_i\) : les MCO estiment sans biais la pente \(b+0{,}2\), et non \(b\). L'erreur moyenne qui dépend de \(X\) biaise la pente de 0,2. C'est pourquoi l'hypothèse doit valoir pour chaque observation, quelle que soit la valeur de \(X\) : c'est le cas typique d'une variable omise liée à \(X\).""",
   'linearity in the parameters and mean error',
   r"""(a) Among the following models, which are simple linear models in the sense of the course?
- Model 1: \(\ln Y_i=a+b\ln X_i+u_i\).
- Model 2: \(Y_i=a+bX_i^2+u_i\).
- Model 3: \(Y_i=a+X_i^b+u_i\).

(b) In the model \(Y_i=a+bX_i+u_i\), assume that all disturbances have expectation 0.5. Show that the model can be rewritten with a new constant and disturbances with zero expectation. Which parameter is then wrongly estimated?

(c) Now assume that \(\mathbb{E}[u_i]=0{,}2\,X_i\) for all \(i\). What does the OLS slope become, on average?""",
   r"""(a) A simple linear model reads \(g(Y_i)=a+bf(X_i)+u_i\): it must be linear in the parameters \(a\) and \(b\), not necessarily in the variables. Model 1 is, with \(g=f=\ln\). Model 2 is too, with \(g\) the identity and \(f(x)=x^2\). Model 3 is not: the parameter \(b\) appears as an exponent, and no transformation of \(Y\) alone makes it linear in \(b\).

(b) We set \(u'_i:=u_i-0{,}5\), with zero expectation, and \(a':=a+0{,}5\). The model then reads \(Y_i=a'+bX_i+u'_i\), which satisfies the no-error-on-average assumption. OLS estimate \(a'\) and \(b\) without bias: the slope is correctly estimated, but the estimated constant is on average \(a+0{,}5\) instead of \(a\). A constant average error is therefore harmless for the slope: it is absorbed by the constant.

(c) We write \(u_i=0{,}2\,X_i+u''_i\), with \(\mathbb{E}[u''_i]=0\). The model becomes \(Y_i=a+(b+0{,}2)X_i+u''_i\): OLS estimate the slope \(b+0{,}2\) without bias, and not \(b\). The average error that depends on \(X\) biases the slope by 0.2. This is why the assumption must hold for each observation, whatever the value of \(X\): it is the typical case of an omitted variable related to \(X\).""")

ex('2.1.3b', 'erreurs corrélées au sein d’une classe',
   r"""On étudie les notes de 20 élèves d'une même classe. La perturbation de l'élève \(i\) s'écrit \(u_i=c+e_i\), où \(c\) est un effet commun à la classe (l'enseignant, l'horaire du cours), de variance 1, et \(e_i\) une part individuelle de variance 3. Les variables \(c,e_1,\ldots,e_{20}\) sont indépendantes et d'espérance nulle.

(a) Calculer \(\text{\textbf{Var}}(u_i)\), puis \(\text{\textbf{Cov}}(u_i,u_j)\) pour deux élèves distincts, et leur corrélation.

(b) Calculer la variance de la moyenne \(\overline{u}\) des 20 perturbations. La comparer à ce qu'elle serait si les perturbations n'étaient pas corrélées.

(c) Quelle hypothèse de Gauss-Markov est violée ? Quelle conséquence pour les écarts-types usuels ?""",
   r"""(a) Comme \(c\) et \(e_i\) sont indépendantes, \(\text{\textbf{Var}}(u_i)=\text{\textbf{Var}}(c)+\text{\textbf{Var}}(e_i)=1+3=4\). Pour deux élèves distincts, seul l'effet de classe est commun : \(\text{\textbf{Cov}}(u_i,u_j)=\text{\textbf{Cov}}(c+e_i,c+e_j)=\text{\textbf{Var}}(c)=1\). La corrélation vaut \(1/\sqrt{4\times 4}=0{,}25\).

(b) La variance d'une somme est la somme des 20 variances et des \(20\times 19=380\) covariances entre élèves distincts :
\[\text{\textbf{Var}}\left(\sum_{i=1}^{20}u_i\right)=20\times 4+380\times 1=460\]
d'où \(\text{\textbf{Var}}(\overline{u})=460/20^2=1{,}15\). Sans corrélation, on aurait \(4/20=0{,}2\) : la variance est 5,75 fois plus forte. On retrouve le facteur \(1+(m-1)\rho=1+19\times 0{,}25=5{,}75\), où \(m=20\) est la taille de la classe et \(\rho=0{,}25\) la corrélation.

(c) L'hypothèse d'absence de corrélation entre les erreurs est violée. Les 20 élèves apportent moins d'information indépendante que 20 observations indépendantes : les écarts-types usuels, calculés comme si les erreurs n'étaient pas corrélées, sont trop faibles, et l'on conclut trop souvent à un effet significatif. On corrige avec des erreurs-types groupées par classe.""",
   'correlated errors within a class',
   r"""The marks of 20 pupils of the same class are studied. The disturbance of pupil \(i\) reads \(u_i=c+e_i\), where \(c\) is an effect common to the class (the teacher, the time of the lesson), with variance 1, and \(e_i\) an individual part with variance 3. The variables \(c,e_1,\ldots,e_{20}\) are independent with zero expectation.

(a) Compute \(\text{\textbf{Var}}(u_i)\), then \(\text{\textbf{Cov}}(u_i,u_j)\) for two distinct pupils, and their correlation.

(b) Compute the variance of the mean \(\overline{u}\) of the 20 disturbances. Compare it with what it would be if the disturbances were uncorrelated.

(c) Which Gauss-Markov assumption is violated? What is the consequence for the usual standard errors?""",
   r"""(a) Since \(c\) and \(e_i\) are independent, \(\text{\textbf{Var}}(u_i)=\text{\textbf{Var}}(c)+\text{\textbf{Var}}(e_i)=1+3=4\). For two distinct pupils, only the class effect is shared: \(\text{\textbf{Cov}}(u_i,u_j)=\text{\textbf{Cov}}(c+e_i,c+e_j)=\text{\textbf{Var}}(c)=1\). The correlation is \(1/\sqrt{4\times 4}=0{,}25\).

(b) The variance of a sum is the sum of the 20 variances and of the \(20\times 19=380\) covariances between distinct pupils:
\[\text{\textbf{Var}}\left(\sum_{i=1}^{20}u_i\right)=20\times 4+380\times 1=460\]
hence \(\text{\textbf{Var}}(\overline{u})=460/20^2=1{,}15\). Without correlation, we would have \(4/20=0{,}2\): the variance is 5.75 times larger. We recover the factor \(1+(m-1)\rho=1+19\times 0{,}25=5{,}75\), where \(m=20\) is the class size and \(\rho=0{,}25\) the correlation.

(c) The assumption of no correlation between the errors is violated. The 20 pupils bring less independent information than 20 independent observations: the usual standard errors, computed as if the errors were uncorrelated, are too small, and an effect is too often found significant. This is corrected with standard errors clustered by class.""")

ex('B.1.2c', 'détecter une émotion n’est pas la ressentir',
   r"""(a) Parmi les tâches suivantes, lesquelles relèvent de l'informatique affective telle que la décrit le cours, et laquelle supposerait une intelligence artificielle forte ?
- Reconnaître un sourire sur une vidéo.
- Adapter le ton d'un assistant vocal à la colère détectée chez l'utilisateur.
- Éprouver de la tristesse lorsque l'utilisateur met fin à la conversation.

(b) Une micro-expression dure environ un quart de seconde. Combien d'images couvre-t-elle dans une vidéo à 25 images par seconde ? et à 100 images par seconde ? Qu'en déduire pour un système qui cherche à les détecter ?

(c) Un classifieur doit reconnaître les sept émotions de base. Quel taux de bonnes réponses obtiendrait-on en répondant au hasard, si les sept émotions sont également fréquentes ? Un taux de 60 % prouve-t-il que la machine comprend les émotions ?""",
   r"""(a) Reconnaître un sourire et adapter le ton de l'assistant relèvent de l'informatique affective : la machine détecte des signaux émotionnels et y ajuste sa réponse. Éprouver de la tristesse supposerait une conscience phénoménale, c'est-à-dire une expérience vécue : c'est le domaine de l'intelligence artificielle forte, qu'aucune machine n'atteint aujourd'hui.

(b) À 25 images par seconde, un quart de seconde représente \(25\times 0{,}25\approx 6\) images ; à 100 images par seconde, \(100\times 0{,}25=25\) images. Un système de détection doit donc analyser chaque image d'une vidéo rapide : à faible fréquence, la micro-expression risque de n'apparaître que sur une ou deux images, voire de passer inaperçue.

(c) Au hasard, on obtiendrait une bonne réponse une fois sur sept, soit environ 14,3 %. Un taux de 60 % montre que le classifieur exploite des régularités des visages, bien au-delà du hasard. Il ne prouve pas pour autant qu'il comprend les émotions : il associe des configurations de pixels à des étiquettes, par mimétisme statistique, sans rien ressentir. C'est la différence entre intelligence artificielle faible et forte.""",
   'detecting an emotion is not feeling it',
   r"""(a) Among the following tasks, which ones fall within affective computing as described in the course, and which one would require strong artificial intelligence?
- Recognising a smile in a video.
- Adapting the tone of a voice assistant to the anger detected in the user.
- Feeling sad when the user ends the conversation.

(b) A micro-expression lasts about a quarter of a second. How many frames does it cover in a video at 25 frames per second? And at 100 frames per second? What can be deduced for a system that tries to detect them?

(c) A classifier must recognise the seven basic emotions. What share of correct answers would be obtained by answering at random, if the seven emotions are equally frequent? Does a rate of 60% prove that the machine understands emotions?""",
   r"""(a) Recognising a smile and adapting the assistant's tone fall within affective computing: the machine detects emotional signals and adjusts its response to them. Feeling sad would require phenomenal consciousness, that is, a lived experience: this is the domain of strong artificial intelligence, which no machine reaches today.

(b) At 25 frames per second, a quarter of a second represents \(25\times 0{,}25\approx 6\) frames; at 100 frames per second, \(100\times 0{,}25=25\) frames. A detection system must therefore analyse every frame of a fast video: at a low frame rate, the micro-expression may appear on only one or two frames, or even go unnoticed.

(c) At random, one would answer correctly once in seven, that is about 14.3%. A rate of 60% shows that the classifier exploits regularities of faces, well beyond chance. It does not prove, however, that it understands emotions: it associates pixel configurations with labels, by statistical mimicry, without feeling anything. This is the difference between weak and strong artificial intelligence.""")

ex('IA2.1.2b', 'combien de tokens pour une image',
   r"""Dans un modèle simplifié de Vision Transformer, une image est découpée en carrés de \(16\times 16\) pixels, et chaque carré devient un token.

(a) Combien de tokens produit une image de \(224\times 224\) pixels ? Chaque pixel ayant trois valeurs de couleur, combien de nombres contient chaque carré avant sa projection ?

(b) Combien de tokens produit une image de \(1\,024\times 768\) pixels ? Combien de telles images tiennent dans une fenêtre de contexte de 128 000 tokens ?

(c) Les tokens d'entrée sont facturés 3 dollars le million. Quel est le coût d'analyse d'une image de \(1\,024\times 768\) pixels ? et de 10 000 images ?""",
   r"""(a) L'image compte \(224/16=14\) carrés par ligne et 14 par colonne, soit \(14\times 14=196\) tokens. Chaque carré contient \(16\times 16=256\) pixels de trois valeurs, soit \(256\times 3=768\) nombres, aplatis en un vecteur puis projetés dans l'espace des plongements.

(b) On a \(1\,024/16=64\) carrés en largeur et \(768/16=48\) en hauteur, soit \(64\times 48=3\,072\) tokens. Dans 128 000 tokens tiennent \(128\,000/3\,072\approx 41{,}7\) images, donc 41 images entières, à condition de ne laisser aucune place au texte de la consigne et à la réponse.

(c) Une image coûte \(3\,072\times 3/1\,000\,000\approx 0{,}0092\) dollar, soit moins d'un centime. Pour 10 000 images, on paie \(3\,072\times 10\,000=30\,720\,000\) tokens, soit \(30{,}72\times 3\approx 92\) dollars. En pratique, les fournisseurs redimensionnent souvent les images avant de les découper : réduire la résolution, quand la tâche le permet, divise le coût.""",
   'how many tokens for an image',
   r"""In a simplified Vision Transformer model, an image is split into squares of \(16\times 16\) pixels, and each square becomes a token.

(a) How many tokens does a \(224\times 224\) pixel image produce? Each pixel having three colour values, how many numbers does each square contain before its projection?

(b) How many tokens does a \(1\,024\times 768\) pixel image produce? How many such images fit in a context window of 128,000 tokens?

(c) Input tokens are charged 3 dollars per million. What is the cost of analysing a \(1\,024\times 768\) pixel image? And 10,000 images?""",
   r"""(a) The image has \(224/16=14\) squares per row and 14 per column, that is \(14\times 14=196\) tokens. Each square contains \(16\times 16=256\) pixels with three values, that is \(256\times 3=768\) numbers, flattened into a vector and then projected into the embedding space.

(b) We have \(1\,024/16=64\) squares across and \(768/16=48\) down, that is \(64\times 48=3\,072\) tokens. In 128,000 tokens fit \(128\,000/3\,072\approx 41{,}7\) images, hence 41 whole images, provided no room is left for the text of the prompt and the answer.

(c) One image costs \(3\,072\times 3/1\,000\,000\approx 0{,}0092\) dollar, less than one cent. For 10,000 images, one pays \(3\,072\times 10\,000=30\,720\,000\) tokens, that is \(30{,}72\times 3\approx 92\) dollars. In practice, providers often resize images before splitting them: lowering the resolution, when the task allows it, divides the cost.""")

ex('IA2.3.1', 'top-p ou top-k selon la certitude du modèle',
   r"""Pour le prochain token, un modèle propose cinq candidats, dans deux situations :
- Situation A : probabilités 0,85, 0,08, 0,04, 0,02 et 0,01.
- Situation B : probabilités 0,22, 0,21, 0,20, 0,19 et 0,18.

(a) Combien de candidats garde le top-k avec \(k=3\) dans chaque situation ? Combien en garde le top-p avec \(p=0{,}9\) ?

(b) Dans la situation A, avec le top-p à 0,9, calculer les probabilités des candidats retenus après renormalisation.

(c) Quelle température conseiller pour extraire les montants de factures ? pour proposer des slogans publicitaires ? Pourquoi ne pas régler à la fois une température élevée et un top-p élevé pour une tâche factuelle ?""",
   r"""(a) Le top-k garde toujours les trois candidats les plus probables, dans les deux situations. Le top-p cumule les probabilités dans l'ordre décroissant jusqu'à atteindre 0,9. Situation A : 0,85, puis \(0{,}85+0{,}08=0{,}93\geq 0{,}9\) : deux candidats. Situation B : 0,22, 0,43, 0,63, 0,82, puis 1 : il faut les cinq candidats pour atteindre 0,9. Le top-p s'adapte à la certitude du modèle : il garde peu de candidats quand le modèle est sûr de lui, beaucoup quand il hésite.

(b) On divise chaque probabilité retenue par leur somme, 0,93 : \(0{,}85/0{,}93\approx 0{,}914\) et \(0{,}08/0{,}93\approx 0{,}086\). La somme vaut bien 1.

(c) Pour extraire des montants, on veut des réponses constantes et fidèles au document : une température basse, voire nulle. Pour des slogans, on recherche la diversité : une température plus élevée, autour de 1. Pour une tâche factuelle, cumuler une température et un top-p élevés ajoute de l'aléa sans rien apporter : on n'ajuste en général qu'un paramètre de diversité à la fois, et on le garde bas.""",
   'top-p or top-k depending on the model’s certainty',
   r"""For the next token, a model offers five candidates, in two situations:
- Situation A: probabilities 0.85, 0.08, 0.04, 0.02 and 0.01.
- Situation B: probabilities 0.22, 0.21, 0.20, 0.19 and 0.18.

(a) How many candidates does top-k with \(k=3\) keep in each situation? How many does top-p with \(p=0{,}9\) keep?

(b) In situation A, with top-p at 0.9, compute the probabilities of the retained candidates after renormalisation.

(c) Which temperature would you advise for extracting invoice amounts? For suggesting advertising slogans? Why not set both a high temperature and a high top-p for a factual task?""",
   r"""(a) Top-k always keeps the three most likely candidates, in both situations. Top-p cumulates the probabilities in decreasing order until it reaches 0.9. Situation A: 0.85, then \(0{,}85+0{,}08=0{,}93\geq 0{,}9\): two candidates. Situation B: 0.22, 0.43, 0.63, 0.82, then 1: all five candidates are needed to reach 0.9. Top-p adapts to the model's certainty: it keeps few candidates when the model is confident, many when it hesitates.

(b) Each retained probability is divided by their sum, 0.93: \(0{,}85/0{,}93\approx 0{,}914\) and \(0{,}08/0{,}93\approx 0{,}086\). They do sum to 1.

(c) To extract amounts, one wants consistent answers faithful to the document: a low, even zero, temperature. For slogans, one seeks diversity: a higher temperature, around 1. For a factual task, combining a high temperature and a high top-p adds randomness without bringing anything: generally only one diversity parameter is adjusted at a time, and it is kept low.""")

ex('IA2.3.1c', 'longueur maximale et coût d’un traitement automatisé',
   r"""Un script envoie 2 000 requêtes par jour à un modèle. Les réponses comptent en moyenne 300 tokens, mais 1 % d'entre elles partent en boucle et produiraient 8 000 tokens sans limite. Les tokens de sortie sont facturés 15 dollars le million.

(a) Calculer le nombre de tokens de sortie par jour et le coût quotidien sans longueur maximale.

(b) Même question avec une longueur maximale de 800 tokens. Quelle économie relative obtient-on ?

(c) Le script doit produire des réponses identiques d'une exécution à l'autre, pour documenter un processus. Quels réglages retenir ? La reproductibilité est-elle alors garantie ?""",
   r"""(a) Les requêtes normales sont \(2\,000\times 0{,}99=1\,980\), les requêtes en boucle \(2\,000\times 0{,}01=20\). On obtient \(1\,980\times 300+20\times 8\,000=594\,000+160\,000=754\,000\) tokens par jour, soit \(0{,}754\times 15\approx 11{,}31\) dollars.

(b) Les réponses en boucle sont tronquées à 800 tokens : \(594\,000+20\times 800=610\,000\) tokens, soit \(0{,}61\times 15=9{,}15\) dollars. L'économie vaut \(11{,}31-9{,}15=2{,}16\) dollars par jour, soit environ 19 %. La longueur maximale doit rester au-dessus des réponses légitimes, ici 300 tokens en moyenne, sans quoi elle les tronquerait.

(c) On fixe la température à zéro, qui supprime l'essentiel de l'aléa, et une graine lorsque le fournisseur le permet. La reproductibilité n'est pas totalement garantie en ligne, car le fournisseur peut faire évoluer le modèle sans prévenir ; un modèle exécuté localement, fichier figé, offre une meilleure stabilité.""",
   'maximum length and cost of an automated process',
   r"""A script sends 2,000 requests a day to a model. Answers have 300 tokens on average, but 1% of them go into a loop and would produce 8,000 tokens without a limit. Output tokens are charged 15 dollars per million.

(a) Compute the number of output tokens per day and the daily cost without a maximum length.

(b) Same question with a maximum length of 800 tokens. What relative saving is obtained?

(c) The script must produce identical answers from one run to the next, to document a process. Which settings should be retained? Is reproducibility then guaranteed?""",
   r"""(a) Normal requests number \(2\,000\times 0{,}99=1\,980\), looping requests \(2\,000\times 0{,}01=20\). We get \(1\,980\times 300+20\times 8\,000=594\,000+160\,000=754\,000\) tokens a day, that is \(0{,}754\times 15\approx 11{,}31\) dollars.

(b) Looping answers are cut at 800 tokens: \(594\,000+20\times 800=610\,000\) tokens, that is \(0{,}61\times 15=9{,}15\) dollars. The saving is \(11{,}31-9{,}15=2{,}16\) dollars a day, about 19%. The maximum length must stay above legitimate answers, here 300 tokens on average, otherwise it would cut them.

(c) The temperature is set to zero, which removes most of the randomness, and a seed when the provider allows it. Reproducibility is not fully guaranteed online, because the provider may change the model without notice; a model run locally, a frozen file, offers better stability.""")

ex('A.5.2p4', 'racines caractéristiques et rendements logarithmiques',
   r"""(a) Pour un AR(1) \(X_t=\phi X_{t-1}+\varepsilon_t\), résoudre l'équation caractéristique \(\phi z=1\) et en déduire la condition de stationnarité. Que se passe-t-il pour \(\phi=1\) ?

(b) On considère l'AR(2) \(X_t=0{,}5\,X_{t-1}+0{,}3\,X_{t-2}+\varepsilon_t\). Résoudre l'équation caractéristique \(0{,}5\,z+0{,}3\,z^2=1\). Le processus est-il stationnaire ?

(c) Le test ADF appliqué au cours du Bitcoin donne une p-value de 0,62 ; appliqué à ses rendements logarithmiques \(r_t=\ln P_t-\ln P_{t-1}\), une p-value inférieure à 0,01. Conclure. Calculer le rendement logarithmique lorsque le cours passe de 40 000 à 40 800 dollars.""",
   r"""(a) L'équation \(\phi z=1\) a pour racine \(z=1/\phi\) (pour \(\phi\neq 0\)). L'AR(1) est stationnaire lorsque cette racine est de module strictement supérieur à 1, c'est-à-dire lorsque \(|\phi|<1\). Pour \(\phi=1\), la racine vaut 1 : c'est une racine unitaire, et le processus \(X_t=X_{t-1}+\varepsilon_t\) est une marche aléatoire, non stationnaire.

(b) L'équation s'écrit \(0{,}3\,z^2+0{,}5\,z-1=0\). Son discriminant vaut \(0{,}5^2+4\times 0{,}3=0{,}25+1{,}2=1{,}45\), de racine carrée environ \(1{,}204\). Les racines valent \(z=(-0{,}5\pm 1{,}204)/0{,}6\), soit \(z_1\approx 1{,}174\) et \(z_2\approx -2{,}840\). Toutes deux sont de module strictement supérieur à 1 : le processus est stationnaire, de justesse pour la première racine.

(c) Pour le cours, la p-value 0,62 ne permet pas de rejeter la présence d'une racine unitaire : on le considère comme non stationnaire. Pour les rendements, la p-value inférieure à 0,01 conduit à rejeter la racine unitaire : ils sont stationnaires, et c'est sur eux que l'on estime un modèle ARMA. Le rendement logarithmique vaut \(\ln(40\,800/40\,000)=\ln(1{,}02)\approx 0{,}0198\), soit environ 1,98 %, très proche de la variation relative de 2 %.""",
   'characteristic roots and log returns',
   r"""(a) For an AR(1) \(X_t=\phi X_{t-1}+\varepsilon_t\), solve the characteristic equation \(\phi z=1\) and deduce the stationarity condition. What happens for \(\phi=1\)?

(b) Consider the AR(2) \(X_t=0{,}5\,X_{t-1}+0{,}3\,X_{t-2}+\varepsilon_t\). Solve the characteristic equation \(0{,}5\,z+0{,}3\,z^2=1\). Is the process stationary?

(c) The ADF test applied to the Bitcoin price gives a p-value of 0.62; applied to its log returns \(r_t=\ln P_t-\ln P_{t-1}\), a p-value below 0.01. Conclude. Compute the log return when the price goes from 40,000 to 40,800 dollars.""",
   r"""(a) The equation \(\phi z=1\) has the root \(z=1/\phi\) (for \(\phi\neq 0\)). The AR(1) is stationary when this root has modulus strictly greater than 1, that is when \(|\phi|<1\). For \(\phi=1\), the root equals 1: it is a unit root, and the process \(X_t=X_{t-1}+\varepsilon_t\) is a random walk, which is not stationary.

(b) The equation reads \(0{,}3\,z^2+0{,}5\,z-1=0\). Its discriminant is \(0{,}5^2+4\times 0{,}3=0{,}25+1{,}2=1{,}45\), with square root about \(1{,}204\). The roots are \(z=(-0{,}5\pm 1{,}204)/0{,}6\), that is \(z_1\approx 1{,}174\) and \(z_2\approx -2{,}840\). Both have modulus strictly greater than 1: the process is stationary, narrowly for the first root.

(c) For the price, the p-value 0.62 does not allow rejecting the presence of a unit root: it is considered non-stationary. For the returns, the p-value below 0.01 leads to rejecting the unit root: they are stationary, and it is on them that an ARMA model is estimated. The log return is \(\ln(40\,800/40\,000)=\ln(1{,}02)\approx 0{,}0198\), about 1.98%, very close to the relative change of 2%.""")

# questions de compréhension ajoutées (pages qui n'en recevaient plus après le découpage)
QCM = {
    'A.5.2p3': [
        (r"Les autocorrélations partielles d’une série s’annulent après l’ordre 2, alors que ses autocorrélations décroissent progressivement. Quel modèle proposer ?",
         [r"Un AR(2)", r"Un MA(2)", r"Un ARMA(2,2)", r"Un bruit blanc"], 0,
         r"Une PACF qui s’annule après l’ordre \(p\) signale un AR(\(p\)) ; une ACF qui s’annule après l’ordre \(q\) signalerait un MA(\(q\))."),
        (r"Entre deux modèles ARMA estimés sur la même série, on retient celui dont le critère d’Akaike est :",
         [r"le plus petit", r"le plus grand", r"le plus proche de 1", r"égal au nombre de paramètres"], 0,
         r"Le critère \(\text{AIC}=2k-2\ln L\) récompense la vraisemblance et pénalise le nombre de paramètres : on retient la plus petite valeur."),
    ],
    'A.5.2p4': [
        (r"Le test ADF a pour hypothèse nulle :",
         [r"la série a une racine unitaire, donc n’est pas stationnaire", r"la série est stationnaire", r"les résidus suivent une loi normale", r"la série est un bruit blanc"], 0,
         r"Le test ADF teste la présence d’une racine unitaire : on ne conclut à la stationnarité que si l’on rejette cette hypothèse."),
        (r"Un AR(1) \(X_t=\phi X_{t-1}+\varepsilon_t\) est stationnaire lorsque :",
         [r"\(|\phi|<1\)", r"\(\phi=1\)", r"\(|\phi|>1\)", r"\(\phi>0\)"], 0,
         r"La racine de l’équation caractéristique \(\phi z=1\) vaut \(1/\phi\) ; elle doit être de module strictement supérieur à 1."),
    ],
}
QCM_EN = {
    'A.5.2p3': [
        (r"The partial autocorrelations of a series vanish after order 2, while its autocorrelations decrease gradually. Which model should be proposed?",
         [r"An AR(2)", r"An MA(2)", r"An ARMA(2,2)", r"A white noise"], 0,
         r"A PACF that vanishes after order \(p\) signals an AR(\(p\)); an ACF that vanishes after order \(q\) would signal an MA(\(q\))."),
        (r"Between two ARMA models estimated on the same series, the one retained is the one whose Akaike criterion is:",
         [r"the smallest", r"the largest", r"the closest to 1", r"equal to the number of parameters"], 0,
         r"The criterion \(\text{AIC}=2k-2\ln L\) rewards the likelihood and penalises the number of parameters: the smallest value is retained."),
    ],
    'A.5.2p4': [
        (r"The null hypothesis of the ADF test is:",
         [r"the series has a unit root, hence is not stationary", r"the series is stationary", r"the residuals follow a normal distribution", r"the series is a white noise"], 0,
         r"The ADF test tests for the presence of a unit root: stationarity is only concluded if this hypothesis is rejected."),
        (r"An AR(1) \(X_t=\phi X_{t-1}+\varepsilon_t\) is stationary when:",
         [r"\(|\phi|<1\)", r"\(\phi=1\)", r"\(|\phi|>1\)", r"\(\phi>0\)"], 0,
         r"The root of the characteristic equation \(\phi z=1\) is \(1/\phi\); it must have modulus strictly greater than 1."),
    ],
}


# exercices et questions ajoutés lors du second audit (décembre 2026)
import exos_pages_2 as _E2  # noqa: E402
import qcm_pages as _Q2  # noqa: E402
E.extend(_E2.E)
import exos_denses as _E3  # noqa: E402
E.extend(_E3.E)
for _p, _L in _Q2.QCM.items():
    QCM.setdefault(_p, []).extend(_L)
for _p, _L in _Q2.QCM_EN.items():
    QCM_EN.setdefault(_p, []).extend(_L)

# ---------------------------------------------------------------------------- structures
from audit_en import en as _en  # noqa: E402


FIN, FIN_EN, TITRES, TITRES_EN = {}, {}, {}, {}
for _e in E:
    FIN.setdefault(_e['page'], []).append((_e['enonce'], _e['corrige']))
    FIN_EN.setdefault(_e['page'], []).append((_en(_e['enonce_en']), _en(_e['corrige_en'])))
    TITRES.setdefault(_e['page'], []).append(_e['titre'])
    TITRES_EN.setdefault(_e['page'], []).append(_e['titre_en'])


def ajouter(EXC, ET, en=False, CP=None):
    """Ajoute les exercices (et les questions de QCM) aux pages, après l'éclatement (les identifiants sont ceux
    des pages obtenues)."""
    F, T = (FIN_EN, TITRES_EN) if en else (FIN, TITRES)
    for page, L in F.items():
        EXC.FIN.setdefault(page, []).extend(L)
        ET.TITRES.setdefault(page, []).extend(T[page])
    if CP is not None:
        for page, L in (QCM_EN if en else QCM).items():
            CP.P.setdefault(page, {}).setdefault('qcm', []).extend(_en_q(x) if en else x for x in L)


def _en_q(q):
    return (_en(q[0]), [_en(o) for o in q[1]], q[2], _en(q[3]))
