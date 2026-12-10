"""Exercices de synthèse des fiches de conclusion de chapitre (décembre 2026) : un sujet d'examen court par fiche,
qui mobilise plusieurs notions du chapitre. Même format que exos_pages.E ; niveau « S » (synthèse)."""
from exos_denses import ex as _ex

E = []


def ex(page, titre, enonce, corrige, titre_en, enonce_en, corrige_en):
    _ex(page, titre, enonce, corrige, titre_en, enonce_en, corrige_en, 'S')


# ============================================================================================ économétrie
ex('2.7', 'sujet de synthèse : heures de révision et réussite',
   r"""Six étudiants déclarent leur nombre d'heures de révision hebdomadaires \(X_i\) et obtiennent la note \(Y_i\), sur 20, à l'examen : \(\textbf{X}=(1,2,3,4,5,6)\) et \(\textbf{Y}=(5,5,7,9,8,14)\). On étudie le modèle \(Y_i=a+bX_i+u_i\) sous les hypothèses de Gauss-Markov.

(a) Calculer les estimateurs des moindres carrés \(\widehat{a}\) et \(\widehat{b}\), et interpréter \(\widehat{b}\).

(b) Calculer les résidus, la somme des carrés des résidus, le coefficient de détermination et l'estimateur sans biais de la variance des perturbations.

(c) Calculer l'erreur-type de \(\widehat{b}\) et tester sa nullité au niveau de 5 %, sachant que le quantile d'ordre \(97{,}5\) % de la loi de Student à 4 degrés de liberté vaut \(2{,}776\). Construire l'intervalle de confiance à 95 % de \(b\).

(d) Prévoir la note d'un étudiant qui révise 7 heures, avec un intervalle de prévision à 95 %. Peut-on conclure que réviser une heure de plus fait gagner \(\widehat{b}\) points ?""",
   r"""(a) On a \(\overline{\textbf{X}}=3{,}5\) et \(\overline{\textbf{Y}}=48/6=8\). Les écarts valent \((-2{,}5;-1{,}5;-0{,}5;0{,}5;1{,}5;2{,}5)\) pour \(\textbf{X}\) et \((-3;-3;-1;1;0;6)\) pour \(\textbf{Y}\). On obtient \(\sum_i(X_i-3{,}5)(Y_i-8)=7{,}5+4{,}5+0{,}5+0{,}5+0+15=28\) et \(\sum_i(X_i-3{,}5)^2=17{,}5\), d'où :
\[\widehat{b}=\dfrac{28}{17{,}5}=1{,}6\qquad\widehat{a}=8-1{,}6\times 3{,}5=2{,}4\]
Une heure de révision hebdomadaire de plus est associée à une note supérieure de \(1{,}6\) point en moyenne.

(b) Les valeurs ajustées valent \((4;\,5{,}6;\,7{,}2;\,8{,}8;\,10{,}4;\,12)\), et les résidus \((1;\,-0{,}6;\,-0{,}2;\,0{,}2;\,-2{,}4;\,2)\), de somme nulle. La somme de leurs carrés vaut \(1+0{,}36+0{,}04+0{,}04+5{,}76+4=11{,}2\). La somme des carrés totale vaut \(9+9+1+1+0+36=56\), d'où \(R^2=1-11{,}2/56=0{,}8\). Avec \(n-2=4\) degrés de liberté, \(\widehat{\sigma^2}=11{,}2/4=2{,}8\).

(c) On a \(\widehat{\sigma}_{\widehat{b}}=\sqrt{2{,}8/17{,}5}=\sqrt{0{,}16}=0{,}4\), et la statistique de Student vaut \(1{,}6/0{,}4=4\). Comme \(4>2{,}776\), on rejette la nullité de \(b\) au niveau de 5 %. L'intervalle de confiance vaut \(1{,}6\pm 2{,}776\times 0{,}4=1{,}6\pm 1{,}11\), soit \([0{,}49;\,2{,}71]\) : il est large, faute d'observations.

(d) La prévision vaut \(2{,}4+1{,}6\times 7=13{,}6\). La variance de l'erreur de prévision vaut :
\[\widehat{\sigma^2}\left(1+\dfrac{1}{n}+\dfrac{(7-3{,}5)^2}{17{,}5}\right)=2{,}8\times(1+0{,}167+0{,}7)\approx 5{,}23\]
soit une erreur-type de \(2{,}29\) et un intervalle \(13{,}6\pm 2{,}776\times 2{,}29\), c'est-à-dire \([7{,}3;\,19{,}9]\). On ne peut pas conclure à un effet causal : les étudiants qui révisent davantage peuvent être plus motivés ou plus à l'aise, et cette variable omise, corrélée aux heures de révision, se retrouve dans la perturbation. L'hypothèse \(\mathbb{E}[u_i]=0\) quelles que soient les heures de révision est alors douteuse.""",
   'synthesis problem: revision hours and success',
   r"""Six students report their weekly revision hours \(X_i\) and obtain the mark \(Y_i\), out of 20, in the exam: \(\textbf{X}=(1,2,3,4,5,6)\) and \(\textbf{Y}=(5,5,7,9,8,14)\). The model \(Y_i=a+bX_i+u_i\) is studied under the Gauss-Markov assumptions.

(a) Compute the least squares estimators \(\widehat{a}\) and \(\widehat{b}\), and interpret \(\widehat{b}\).

(b) Compute the residuals, the residual sum of squares, the coefficient of determination and the unbiased estimator of the variance of the disturbances.

(c) Compute the standard error of \(\widehat{b}\) and test its nullity at the 5 % level, given that the quantile of order \(97.5\) % of the Student distribution with 4 degrees of freedom is \(2.776\). Build the 95 % confidence interval of \(b\).

(d) Forecast the mark of a student who revises 7 hours, with a 95 % prediction interval. Can one conclude that revising one more hour earns \(\widehat{b}\) points?""",
   r"""(a) We have \(\overline{\textbf{X}}=3.5\) and \(\overline{\textbf{Y}}=48/6=8\). The deviations are \((-2.5;-1.5;-0.5;0.5;1.5;2.5)\) for \(\textbf{X}\) and \((-3;-3;-1;1;0;6)\) for \(\textbf{Y}\). This gives \(\sum_i(X_i-3.5)(Y_i-8)=7.5+4.5+0.5+0.5+0+15=28\) and \(\sum_i(X_i-3.5)^2=17.5\), hence:
\[\widehat{b}=\dfrac{28}{17.5}=1.6\qquad\widehat{a}=8-1.6\times 3.5=2.4\]
One more weekly hour of revision is associated with a mark higher by \(1.6\) points on average.

(b) The fitted values are \((4;\,5.6;\,7.2;\,8.8;\,10.4;\,12)\), and the residuals \((1;\,-0.6;\,-0.2;\,0.2;\,-2.4;\,2)\), with zero sum. The sum of their squares is \(1+0.36+0.04+0.04+5.76+4=11.2\). The total sum of squares is \(9+9+1+1+0+36=56\), hence \(R^2=1-11.2/56=0.8\). With \(n-2=4\) degrees of freedom, \(\widehat{\sigma^2}=11.2/4=2.8\).

(c) We have \(\widehat{\sigma}_{\widehat{b}}=\sqrt{2.8/17.5}=\sqrt{0.16}=0.4\), and the Student statistic is \(1.6/0.4=4\). Since \(4>2.776\), the nullity of \(b\) is rejected at the 5 % level. The confidence interval is \(1.6\pm 2.776\times 0.4=1.6\pm 1.11\), that is \([0.49;\,2.71]\): it is wide, for lack of observations.

(d) The forecast is \(2.4+1.6\times 7=13.6\). The variance of the forecast error is:
\[\widehat{\sigma^2}\left(1+\dfrac{1}{n}+\dfrac{(7-3.5)^2}{17.5}\right)=2.8\times(1+0.167+0.7)\approx 5.23\]
that is a standard error of \(2.29\) and an interval \(13.6\pm 2.776\times 2.29\), or \([7.3;\,19.9]\). A causal effect cannot be concluded: the students who revise more may be more motivated or more at ease, and this omitted variable, correlated with revision hours, ends up in the disturbance. The assumption \(\mathbb{E}[u_i]=0\) whatever the revision hours is then doubtful.""")

ex('3.6f', 'sujet de synthèse : deux régresseurs orthogonaux',
   r"""On observe cinq individus et l'on étudie le modèle \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) sous les hypothèses de Gauss-Markov, avec :
\[\textbf{X}_1=(-2,-1,0,1,2)^T\qquad\textbf{X}_2=(2,-1,-2,-1,2)^T\qquad\textbf{Y}=(1{,}5\,;\,3{,}5\,;\,4\,;\,5{,}5\,;\,10{,}5)^T\]

(a) Écrire la matrice \(\textbf{X}\) et calculer \(\textbf{X}^T\textbf{X}\). Pourquoi cette matrice est-elle diagonale ?

(b) En déduire les estimations des moindres carrés ordinaires, les valeurs ajustées et les résidus. Vérifier que les résidus sont orthogonaux aux trois colonnes de \(\textbf{X}\).

(c) Calculer l'estimateur sans biais de la variance des perturbations et les erreurs-types des trois coefficients. Quelles hypothèses ces calculs supposent-ils ?

(d) Calculer le coefficient de détermination et le coefficient de détermination ajusté. Interpréter \(\widehat{b}_1\). Montrer que retirer \(\textbf{X}_2\) du modèle ne changerait pas l'estimation de \(b_1\) ; pourquoi n'est-ce pas le cas en général ?""",
   r"""(a) La matrice \(\textbf{X}\) a pour colonnes la constante, \(\textbf{X}_1\) et \(\textbf{X}_2\). On trouve :
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}5&0&0\\0&10&0\\0&0&14\end{pmatrix}\]
Les deux régresseurs sont de somme nulle, et leur produit scalaire vaut \(-4+1+0-1+4=0\) : les trois colonnes de \(\textbf{X}\) sont orthogonales deux à deux, d'où une matrice diagonale, qui s'inverse terme à terme.

(b) On a \(\textbf{X}^T\textbf{Y}=(25,20,7)^T\), d'où \(\widehat{b}_0=25/5=5\), \(\widehat{b}_1=20/10=2\) et \(\widehat{b}_2=7/14=0{,}5\). Les valeurs ajustées \(5+2X_{1,i}+0{,}5X_{2,i}\) valent \(2\), \(2{,}5\), \(4\), \(6{,}5\) et \(10\), et les résidus \(-0{,}5\), \(1\), \(0\), \(-1\) et \(0{,}5\). Leur somme est nulle ; leurs produits scalaires avec \(\textbf{X}_1\) et \(\textbf{X}_2\) valent \(1-1+0-1+1=0\) et \(-1-1+0+1+1=0\) : on retrouve \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\).

(c) La somme des carrés des résidus vaut \(0{,}25+1+0+1+0{,}25=2{,}5\), avec \(n-K=5-3=2\) degrés de liberté, d'où \(\widehat{\sigma^2}=1{,}25\). Les variances estimées sont les termes diagonaux de \(\widehat{\sigma^2}\left(\textbf{X}^T\textbf{X}\right)^{-1}\), soit \(1{,}25/5=0{,}25\), \(1{,}25/10=0{,}125\) et \(1{,}25/14\approx 0{,}089\) : les erreurs-types valent \(0{,}5\), \(0{,}354\) et \(0{,}299\). Le calcul de \(\widehat{\textbf{b}}\) demande que \(\textbf{X}\) soit de rang 3 ; l'absence de biais demande en outre que les perturbations soient centrées, et la formule de la variance, comme l'absence de biais de \(\widehat{\sigma^2}\), que \(\text{\textbf{Var}}(\textbf{u})=\sigma^2\textbf{I}_n\).

(d) La moyenne de \(\textbf{Y}\) vaut 5 et la somme des carrés totale \(12{,}25+2{,}25+1+0{,}25+30{,}25=46\), d'où :
\[R^2=1-\dfrac{2{,}5}{46}\approx 0{,}946\qquad\overline{R^2}=1-\dfrac{(1-R^2)(n-1)}{n-K}=1-\dfrac{0{,}0543\times 4}{2}\approx 0{,}891\]
À valeur donnée de \(X_2\), une unité de \(X_1\) de plus est associée à une valeur de \(Y\) plus élevée de 2 en moyenne. Sans \(\textbf{X}_2\), la pente de la régression de \(\textbf{Y}\) sur la constante et \(\textbf{X}_1\), qui est centrée, vaut \(\sum_iX_{1,i}Y_i/\sum_iX_{1,i}^2=20/10=2\) : l'estimation ne change pas, parce que \(\textbf{X}_2\) est orthogonale à \(\textbf{X}_1\). En général, les régresseurs sont corrélés, et omettre \(\textbf{X}_2\) reporte une partie de son effet sur le coefficient de \(\textbf{X}_1\) : c'est le biais d'omission.""",
   'synthesis problem: two orthogonal regressors',
   r"""Five individuals are observed and the model \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) is studied under the Gauss-Markov assumptions, with:
\[\textbf{X}_1=(-2,-1,0,1,2)^T\qquad\textbf{X}_2=(2,-1,-2,-1,2)^T\qquad\textbf{Y}=(1.5,3.5,4,5.5,10.5)^T\]

(a) Write the matrix \(\textbf{X}\) and compute \(\textbf{X}^T\textbf{X}\). Why is this matrix diagonal?

(b) Deduce the ordinary least squares estimates, the fitted values and the residuals. Check that the residuals are orthogonal to the three columns of \(\textbf{X}\).

(c) Compute the unbiased estimator of the variance of the disturbances and the standard errors of the three coefficients. Which assumptions do these computations require?

(d) Compute the coefficient of determination and the adjusted coefficient of determination. Interpret \(\widehat{b}_1\). Show that removing \(\textbf{X}_2\) from the model would not change the estimate of \(b_1\); why is this not the case in general?""",
   r"""(a) The matrix \(\textbf{X}\) has as columns the constant, \(\textbf{X}_1\) and \(\textbf{X}_2\). We find:
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}5&0&0\\0&10&0\\0&0&14\end{pmatrix}\]
The two regressors sum to zero, and their scalar product is \(-4+1+0-1+4=0\): the three columns of \(\textbf{X}\) are pairwise orthogonal, hence a diagonal matrix, which is inverted term by term.

(b) We have \(\textbf{X}^T\textbf{Y}=(25,20,7)^T\), hence \(\widehat{b}_0=25/5=5\), \(\widehat{b}_1=20/10=2\) and \(\widehat{b}_2=7/14=0.5\). The fitted values \(5+2X_{1,i}+0.5X_{2,i}\) are \(2\), \(2.5\), \(4\), \(6.5\) and \(10\), and the residuals \(-0.5\), \(1\), \(0\), \(-1\) and \(0.5\). They sum to zero; their scalar products with \(\textbf{X}_1\) and \(\textbf{X}_2\) are \(1-1+0-1+1=0\) and \(-1-1+0+1+1=0\): we recover \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\).

(c) The residual sum of squares is \(0.25+1+0+1+0.25=2.5\), with \(n-K=5-3=2\) degrees of freedom, hence \(\widehat{\sigma^2}=1.25\). The estimated variances are the diagonal terms of \(\widehat{\sigma^2}\left(\textbf{X}^T\textbf{X}\right)^{-1}\), that is \(1.25/5=0.25\), \(1.25/10=0.125\) and \(1.25/14\approx 0.089\): the standard errors are \(0.5\), \(0.354\) and \(0.299\). Computing \(\widehat{\textbf{b}}\) requires \(\textbf{X}\) to have rank 3; unbiasedness also requires the disturbances to have zero mean, and the variance formula, like the unbiasedness of \(\widehat{\sigma^2}\), requires \(\text{\textbf{Var}}(\textbf{u})=\sigma^2\textbf{I}_n\).

(d) The mean of \(\textbf{Y}\) is 5 and the total sum of squares \(12.25+2.25+1+0.25+30.25=46\), hence:
\[R^2=1-\dfrac{2.5}{46}\approx 0.946\qquad\overline{R^2}=1-\dfrac{(1-R^2)(n-1)}{n-K}=1-\dfrac{0.0543\times 4}{2}\approx 0.891\]
For a given value of \(X_2\), one more unit of \(X_1\) is associated with a value of \(Y\) higher by 2 on average. Without \(\textbf{X}_2\), the slope of the regression of \(\textbf{Y}\) on the constant and \(\textbf{X}_1\), which is centred, is \(\sum_iX_{1,i}Y_i/\sum_iX_{1,i}^2=20/10=2\): the estimate does not change, because \(\textbf{X}_2\) is orthogonal to \(\textbf{X}_1\). In general, the regressors are correlated, and omitting \(\textbf{X}_2\) shifts part of its effect onto the coefficient of \(\textbf{X}_1\): this is omitted variable bias.""")

ex('3.10', 'sujet de synthèse : une équation de salaire',
   r"""Sur \(n=500\) salariés, on estime \(\ln(W_i)=b_0+b_1E_i+b_2X_i+b_3X_i^2+b_4F_i+u_i\), où \(W_i\) est le salaire horaire, \(E_i\) le nombre d'années d'études, \(X_i\) l'expérience en années et \(F_i\) une indicatrice valant 1 pour une femme. On obtient, erreurs-types entre parenthèses :
\[\widehat{\ln(W)}=\underset{(0{,}10)}{1{,}20}+\underset{(0{,}01)}{0{,}08}E+\underset{(0{,}008)}{0{,}04}X-\underset{(0{,}0002)}{0{,}0006}X^2-\underset{(0{,}04)}{0{,}15}F\qquad R^2=0{,}32\]

(a) Interpréter les coefficients de \(E\) et de \(F\), le second de manière exacte.

(b) Tester la significativité de chaque coefficient au niveau de 5 %.

(c) Calculer l'effet marginal d'une année d'expérience pour 10 ans d'expérience. Pour quelle expérience le salaire prédit est-il maximal ?

(d) Calculer la statistique de Fisher de significativité globale et le coefficient de détermination ajusté. Le coefficient des études mesure-t-il le rendement causal d'une année d'études ?""",
   r"""(a) Ici, le modèle est log-niveau : à expérience et sexe donnés, une année d'études de plus est associée à un salaire plus élevé d'environ 8 %. À études et expérience données, les femmes ont un salaire inférieur d'environ 15 % ; exactement, le rapport des salaires vaut \(e^{-0{,}15}\approx 0{,}861\), soit un écart de \(13{,}9\) %.

(b) Les statistiques \(t\) valent \(1{,}20/0{,}10=12\), \(0{,}08/0{,}01=8\), \(0{,}04/0{,}008=5\), \(-0{,}0006/0{,}0002=-3\) et \(-0{,}15/0{,}04=-3{,}75\). Avec 495 degrés de liberté, le seuil vaut environ \(1{,}96\) : tous les coefficients sont significatifs au niveau de 5 %.

(c) L'effet marginal de l'expérience est la dérivée \(0{,}04-2\times 0{,}0006X\). Pour \(X=10\), il vaut \(0{,}04-0{,}012=0{,}028\) : une année d'expérience de plus est alors associée à un salaire plus élevé d'environ \(2{,}8\) %. La dérivée s'annule pour \(X=0{,}04/0{,}0012\approx 33\) ans : le salaire prédit croît de moins en moins vite, et atteint son maximum après 33 ans d'expérience.

(d) Avec \(k=4\) régresseurs, on obtient :
\[F=\dfrac{R^2/k}{(1-R^2)/(n-k-1)}=\dfrac{0{,}32/4}{0{,}68/495}\approx 58{,}2\qquad\overline{R}^2=1-(1-0{,}32)\dfrac{499}{495}\approx 0{,}315\]
Le modèle est très significatif, même s'il n'explique qu'un tiers de la dispersion des salaires. Le coefficient des études ne mesure pas pour autant un rendement causal : les aptitudes et la motivation, omises, influencent à la fois les études et le salaire. Si elles sont corrélées positivement aux études, le coefficient surestime le rendement, par le biais d'omission vu au chapitre 3.""",
   'synthesis problem: a wage equation',
   r"""On \(n=500\) employees, the model \(\ln(W_i)=b_0+b_1E_i+b_2X_i+b_3X_i^2+b_4F_i+u_i\) is estimated, where \(W_i\) is the hourly wage, \(E_i\) the number of years of education, \(X_i\) experience in years and \(F_i\) a dummy equal to 1 for a woman. The results are, with standard errors in brackets:
\[\widehat{\ln(W)}=\underset{(0.10)}{1.20}+\underset{(0.01)}{0.08}E+\underset{(0.008)}{0.04}X-\underset{(0.0002)}{0.0006}X^2-\underset{(0.04)}{0.15}F\qquad R^2=0.32\]

(a) Interpret the coefficients of \(E\) and \(F\), the latter exactly.

(b) Test the significance of each coefficient at the 5 % level.

(c) Compute the marginal effect of a year of experience at 10 years of experience. For which experience is the predicted wage highest?

(d) Compute the Fisher statistic of overall significance and the adjusted coefficient of determination. Does the coefficient of education measure the causal return to a year of education?""",
   r"""(a) Here, the model is log-level: for given experience and sex, one more year of education is associated with a wage about 8 % higher. For given education and experience, women have a wage about 15 % lower; exactly, the ratio of wages is \(e^{-0.15}\approx 0.861\), a gap of \(13.9\) %.

(b) The \(t\) statistics are \(1.20/0.10=12\), \(0.08/0.01=8\), \(0.04/0.008=5\), \(-0.0006/0.0002=-3\) and \(-0.15/0.04=-3.75\). With 495 degrees of freedom, the threshold is about \(1.96\): all coefficients are significant at the 5 % level.

(c) The marginal effect of experience is the derivative \(0.04-2\times 0.0006X\). For \(X=10\), it is \(0.04-0.012=0.028\): one more year of experience is then associated with a wage about \(2.8\) % higher. The derivative vanishes for \(X=0.04/0.0012\approx 33\) years: the predicted wage grows more and more slowly, and reaches its maximum after 33 years of experience.

(d) With \(k=4\) regressors:
\[F=\dfrac{R^2/k}{(1-R^2)/(n-k-1)}=\dfrac{0.32/4}{0.68/495}\approx 58.2\qquad\overline{R}^2=1-(1-0.32)\dfrac{499}{495}\approx 0.315\]
The model is highly significant, even though it only explains a third of the dispersion of wages. The coefficient of education does not, however, measure a causal return: abilities and motivation, omitted, influence both education and the wage. If they are positively correlated with education, the coefficient overestimates the return, through the omitted variable bias seen in chapter 3.""")

ex('4.6', 'sujet de synthèse : de l’estimation au diagnostic',
   r"""On explique la consommation \(C_i\) de \(n=40\) ménages par leur revenu \(R_i\) et leur patrimoine \(P_i\) : \(\widehat{C}=b_0+0{,}70R+0{,}05P\), avec des erreurs-types de \(0{,}10\) et \(0{,}03\) pour les deux pentes. La somme des carrés des résidus vaut 360. Le quantile d'ordre \(97{,}5\) % de la loi de Student à 37 degrés de liberté vaut \(2{,}03\).

(a) Tester au niveau de 5 % la nullité de chaque pente, puis l'hypothèse que la propension marginale à consommer le revenu vaut \(0{,}8\).

(b) Sans le patrimoine, la somme des carrés des résidus vaut 387. Calculer la statistique de Fisher du test de nullité du coefficient du patrimoine, et la comparer au carré de sa statistique de Student.

(c) La statistique de Jarque-Bera des résidus vaut \(1{,}2\) ; le test de Breusch-Pagan, avec le revenu et le patrimoine dans la régression auxiliaire, donne \(nR^2=8{,}4\) ; la statistique de Durbin-Watson vaut \(1{,}9\). Le quantile d'ordre 95 % d'une loi \(\chi^2(2)\) vaut \(5{,}99\). Conclure sur chaque hypothèse.

(d) Quelles conséquences tirer de la question (c) pour les tests des questions (a) et (b) ?""",
   r"""(a) Pour le revenu, \(t=0{,}70/0{,}10=7>2{,}03\) : la pente est significative. Pour le patrimoine, \(t=0{,}05/0{,}03\approx 1{,}67<2{,}03\) : elle ne l'est pas au niveau de 5 %. Pour l'hypothèse \(b_1=0{,}8\), \(t=(0{,}70-0{,}80)/0{,}10=-1\) : comme \(|t|<2{,}03\), on ne la rejette pas.

(b) Avec une contrainte et \(n-k-1=37\) degrés de liberté :
\[F=\dfrac{(387-360)/1}{360/37}=\dfrac{27}{9{,}73}\approx 2{,}78\]
On retrouve le carré de la statistique de Student, \(1{,}67^2\approx 2{,}78\) : pour une seule contrainte, les tests de Fisher et de Student sont équivalents.

(c) La statistique de Jarque-Bera, \(1{,}2<5{,}99\), ne conduit pas à rejeter la normalité des perturbations. Celle de Breusch-Pagan, \(8{,}4>5{,}99\), conduit à rejeter l'homoscédasticité : la variance des perturbations dépend du revenu ou du patrimoine. Une statistique de Durbin-Watson proche de 2 ne signale pas d'autocorrélation, ce qui est attendu sur des données en coupe.

(d) Sous hétéroscédasticité, les moindres carrés restent sans biais, mais les erreurs-types usuelles sont fausses, et avec elles les tests de Student et de Fisher des questions (a) et (b). On refait les tests avec des erreurs-types robustes de White, ou l'on estime le modèle par les moindres carrés pondérés si l'on connaît la forme de l'hétéroscédasticité. Les conclusions sur le patrimoine, déjà fragiles, peuvent changer.""",
   'synthesis problem: from estimation to diagnosis',
   r"""The consumption \(C_i\) of \(n=40\) households is explained by their income \(R_i\) and their wealth \(P_i\): \(\widehat{C}=b_0+0.70R+0.05P\), with standard errors of \(0.10\) and \(0.03\) for the two slopes. The residual sum of squares is 360. The quantile of order \(97.5\) % of the Student distribution with 37 degrees of freedom is \(2.03\).

(a) Test at the 5 % level the nullity of each slope, then the hypothesis that the marginal propensity to consume income is \(0.8\).

(b) Without wealth, the residual sum of squares is 387. Compute the Fisher statistic of the test of nullity of the coefficient of wealth, and compare it with the square of its Student statistic.

(c) The Jarque-Bera statistic of the residuals is \(1.2\); the Breusch-Pagan test, with income and wealth in the auxiliary regression, gives \(nR^2=8.4\); the Durbin-Watson statistic is \(1.9\). The quantile of order 95 % of a \(\chi^2(2)\) distribution is \(5.99\). Conclude on each assumption.

(d) What consequences should be drawn from question (c) for the tests of questions (a) and (b)?""",
   r"""(a) For income, \(t=0.70/0.10=7>2.03\): the slope is significant. For wealth, \(t=0.05/0.03\approx 1.67<2.03\): it is not at the 5 % level. For the hypothesis \(b_1=0.8\), \(t=(0.70-0.80)/0.10=-1\): since \(|t|<2.03\), it is not rejected.

(b) With one constraint and \(n-k-1=37\) degrees of freedom:
\[F=\dfrac{(387-360)/1}{360/37}=\dfrac{27}{9.73}\approx 2.78\]
This is the square of the Student statistic, \(1.67^2\approx 2.78\): for a single constraint, the Fisher and Student tests are equivalent.

(c) The Jarque-Bera statistic, \(1.2<5.99\), does not lead to rejecting the normality of the disturbances. The Breusch-Pagan statistic, \(8.4>5.99\), leads to rejecting homoskedasticity: the variance of the disturbances depends on income or wealth. A Durbin-Watson statistic close to 2 signals no autocorrelation, which is expected on cross-section data.

(d) Under heteroskedasticity, least squares remain unbiased, but the usual standard errors are wrong, and with them the Student and Fisher tests of questions (a) and (b). The tests are redone with White robust standard errors, or the model is estimated by weighted least squares if the form of the heteroskedasticity is known. The conclusions about wealth, already fragile, may change.""")

ex('5.4', 'sujet de synthèse : un régresseur endogène',
   r"""On étudie le modèle \(Y_i=bX_i+u_i\), sur des données centrées et un grand échantillon. On dispose d'une variable \(Z_i\). Les moments empiriques valent \(\widetilde{\text{\textbf{Var}}}(\textbf{X})=2\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=4{,}5\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=0{,}8\) et \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})=1{,}6\).

(a) Calculer l'estimateur des moindres carrés ordinaires et l'estimateur des variables instrumentales qui utilise \(Z\).

(b) On suppose que \(\text{\textbf{Cov}}(X,u)=0{,}5\) dans la population et que \(\text{\textbf{Var}}(X)=2\). Vers quoi converge l'estimateur des moindres carrés ? Citer deux situations économiques qui créent une telle corrélation.

(c) À quelles conditions \(Z\) est-il un instrument valable ? Pourquoi l'estimateur des variables instrumentales est-il convergent, mais en général moins précis ?

(d) Les variances estimées des deux estimateurs valent \(0{,}01\) pour les moindres carrés et \(0{,}04\) pour les variables instrumentales. Calculer la statistique de Hausman et conclure, sachant que le quantile d'ordre 95 % d'une loi \(\chi^2(1)\) vaut \(3{,}84\).""",
   r"""(a) Les moindres carrés donnent \(4{,}5/2=2{,}25\). L'estimateur des variables instrumentales rapporte la covariance de l'instrument avec \(Y\) à sa covariance avec \(X\) : \(1{,}6/0{,}8=2\).

(b) On a \(\widehat{b}_{\text{MCO}}=b+\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{u})/\widetilde{\text{\textbf{Var}}}(\textbf{X})\), qui converge vers \(b+0{,}5/2=b+0{,}25\) par la loi des grands nombres : les moindres carrés ne sont pas convergents. Si \(b=2\), comme l'estimation par variables instrumentales le suggère, on retrouve exactement l'écart entre \(2{,}25\) et 2. Une telle corrélation naît d'une variable omise corrélée à \(X\), d'une erreur de mesure sur \(X\), ou de la simultanéité, lorsque \(Y\) influence aussi \(X\).

(c) L'instrument doit être corrélé à \(X\), ce qui se vérifie, et non corrélé à \(u\), ce qui ne se vérifie pas entièrement et repose sur un argument économique. Sous ces conditions, \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{u})\) tend vers 0 et l'estimateur converge vers \(b\). Il n'utilise toutefois que la part de la variabilité de \(X\) qui passe par \(Z\) : sa variance est d'autant plus grande que la corrélation entre \(Z\) et \(X\) est faible, et elle dépasse toujours celle des moindres carrés.

(d) La statistique compare les deux estimateurs, l'écart de leurs variances mesurant la précision de leur différence sous l'hypothèse d'exogénéité :
\[H=\dfrac{(2{,}25-2)^2}{0{,}04-0{,}01}=\dfrac{0{,}0625}{0{,}03}\approx 2{,}08\]
Comme \(2{,}08<3{,}84\), on ne rejette pas l'exogénéité de \(X\) : l'écart entre les deux estimations peut s'expliquer par le hasard. Le test manque toutefois de puissance quand l'instrument est peu précis ; si l'argument économique en faveur de l'endogénéité est fort, on peut préférer l'estimateur des variables instrumentales, convergent dans les deux cas.""",
   'synthesis problem: an endogenous regressor',
   r"""The model \(Y_i=bX_i+u_i\) is studied, on centred data and a large sample. A variable \(Z_i\) is available. The sample moments are \(\widetilde{\text{\textbf{Var}}}(\textbf{X})=2\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=4.5\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=0.8\) and \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})=1.6\).

(a) Compute the ordinary least squares estimator and the instrumental variables estimator that uses \(Z\).

(b) Assume that \(\text{\textbf{Cov}}(X,u)=0.5\) in the population and that \(\text{\textbf{Var}}(X)=2\). What does the least squares estimator converge to? Mention two economic situations that create such a correlation.

(c) Under which conditions is \(Z\) a valid instrument? Why is the instrumental variables estimator consistent, but generally less precise?

(d) The estimated variances of the two estimators are \(0.01\) for least squares and \(0.04\) for instrumental variables. Compute the Hausman statistic and conclude, given that the quantile of order 95 % of a \(\chi^2(1)\) distribution is \(3.84\).""",
   r"""(a) Least squares give \(4.5/2=2.25\). The instrumental variables estimator divides the covariance of the instrument with \(Y\) by its covariance with \(X\): \(1.6/0.8=2\).

(b) We have \(\widehat{b}_{\text{MCO}}=b+\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{u})/\widetilde{\text{\textbf{Var}}}(\textbf{X})\), which converges to \(b+0.5/2=b+0.25\) by the law of large numbers: least squares are not consistent. If \(b=2\), as the instrumental variables estimate suggests, this is exactly the gap between \(2.25\) and 2. Such a correlation arises from an omitted variable correlated with \(X\), from a measurement error on \(X\), or from simultaneity, when \(Y\) also influences \(X\).

(c) The instrument must be correlated with \(X\), which can be checked, and uncorrelated with \(u\), which cannot be fully checked and rests on an economic argument. Under these conditions, \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{u})\) tends to 0 and the estimator converges to \(b\). It only uses, however, the part of the variability of \(X\) that goes through \(Z\): its variance is all the larger as the correlation between \(Z\) and \(X\) is weak, and it always exceeds that of least squares.

(d) The statistic compares the two estimators, the gap between their variances measuring the precision of their difference under the exogeneity hypothesis:
\[H=\dfrac{(2.25-2)^2}{0.04-0.01}=\dfrac{0.0625}{0.03}\approx 2.08\]
Since \(2.08<3.84\), the exogeneity of \(X\) is not rejected: the gap between the two estimates can be explained by chance. The test, however, lacks power when the instrument is imprecise; if the economic argument for endogeneity is strong, the instrumental variables estimator, consistent in both cases, may be preferred.""")

ex('6.6', 'sujet de synthèse : identifier, estimer et prévoir',
   r"""On étudie un indice mensuel \(Y_t\), observé sur 120 mois.

(a) Les autocorrélations de \(Y_t\) décroissent très lentement, et la statistique du test de Dickey-Fuller augmenté vaut \(-1{,}2\), pour une valeur critique de \(-2{,}89\) au niveau de 5 %. Conclure et dire comment poursuivre.

(b) La série différenciée \(\Delta Y_t\) a une autocorrélation d'ordre 1 de \(-0{,}4\), et des autocorrélations nulles au-delà ; ses autocorrélations partielles décroissent progressivement. Quel modèle proposer pour \(\Delta Y_t\) ? Pour \(Y_t\) ?

(c) Pour un MA(1) \(\Delta Y_t=v_t+\theta v_{t-1}\), l'autocorrélation d'ordre 1 vaut \(\theta/(1+\theta^2)\). En déduire \(\theta\), en retenant la solution inversible.

(d) Au dernier mois, \(Y_T=100\) et le dernier choc estimé vaut \(\widehat{v}_T=2\). Calculer les prévisions de \(Y_{T+1}\) et de \(Y_{T+2}\). Comment vérifier que le modèle est adéquat ?""",
   r"""(a) Comme \(-1{,}2>-2{,}89\), on ne rejette pas l'hypothèse nulle de racine unitaire : la série n'est pas stationnaire, ce que confirme la décroissance très lente des autocorrélations. On la différencie, puis l'on refait le test sur \(\Delta Y_t\).

(b) Une autocorrélation non nulle à l'ordre 1 seulement, avec des autocorrélations partielles qui décroissent, est la signature d'un MA(1). On propose donc un MA(1) pour \(\Delta Y_t\), c'est-à-dire un ARIMA(0,1,1) pour \(Y_t\).

(c) On résout \(\theta/(1+\theta^2)=-0{,}4\), soit \(0{,}4\theta^2+\theta+0{,}4=0\). Le discriminant vaut \(1-0{,}64=0{,}36\), d'où \(\theta=(-1\pm 0{,}6)/0{,}8\), c'est-à-dire \(-0{,}5\) ou \(-2\). On retient \(\theta=-0{,}5\), de module inférieur à 1, qui rend le processus inversible : le choc \(v_t\) peut alors s'écrire en fonction des valeurs passées de la série.

(d) Le modèle s'écrit \(Y_{T+1}=Y_T+v_{T+1}-0{,}5v_T\). Le choc futur ayant une espérance nulle, la prévision vaut \(100-0{,}5\times 2=99\). Pour \(T+2\), \(\Delta Y_{T+2}=v_{T+2}-0{,}5v_{T+1}\) a une espérance nulle : la prévision reste 99, comme pour tous les horizons suivants, mais l'intervalle de prévision s'élargit, puisque les chocs s'accumulent dans une série intégrée. On vérifie le modèle en testant l'absence d'autocorrélation des résidus, par le test de Ljung-Box, et en comparant les critères d'information de modèles voisins.""",
   'synthesis problem: identify, estimate and forecast',
   r"""A monthly index \(Y_t\), observed over 120 months, is studied.

(a) The autocorrelations of \(Y_t\) decrease very slowly, and the augmented Dickey-Fuller test statistic is \(-1.2\), for a critical value of \(-2.89\) at the 5 % level. Conclude and say how to proceed.

(b) The differenced series \(\Delta Y_t\) has a first-order autocorrelation of \(-0.4\), and zero autocorrelations beyond; its partial autocorrelations decrease gradually. Which model should be proposed for \(\Delta Y_t\)? For \(Y_t\)?

(c) For an MA(1) \(\Delta Y_t=v_t+\theta v_{t-1}\), the first-order autocorrelation is \(\theta/(1+\theta^2)\). Deduce \(\theta\), keeping the invertible solution.

(d) In the last month, \(Y_T=100\) and the last estimated shock is \(\widehat{v}_T=2\). Compute the forecasts of \(Y_{T+1}\) and \(Y_{T+2}\). How can one check that the model is adequate?""",
   r"""(a) Since \(-1.2>-2.89\), the null hypothesis of a unit root is not rejected: the series is not stationary, which the very slow decrease of the autocorrelations confirms. It is differenced, then the test is redone on \(\Delta Y_t\).

(b) A non-zero autocorrelation at order 1 only, with partial autocorrelations that decrease, is the signature of an MA(1). An MA(1) is therefore proposed for \(\Delta Y_t\), that is an ARIMA(0,1,1) for \(Y_t\).

(c) We solve \(\theta/(1+\theta^2)=-0.4\), that is \(0.4\theta^2+\theta+0.4=0\). The discriminant is \(1-0.64=0.36\), hence \(\theta=(-1\pm 0.6)/0.8\), that is \(-0.5\) or \(-2\). The value \(\theta=-0.5\), with modulus below 1, is kept, as it makes the process invertible: the shock \(v_t\) can then be written as a function of the past values of the series.

(d) The model is \(Y_{T+1}=Y_T+v_{T+1}-0.5v_T\). The future shock having zero expectation, the forecast is \(100-0.5\times 2=99\). For \(T+2\), \(\Delta Y_{T+2}=v_{T+2}-0.5v_{T+1}\) has zero expectation: the forecast remains 99, as for all subsequent horizons, but the prediction interval widens, since shocks accumulate in an integrated series. The model is checked by testing the absence of autocorrelation of the residuals, with the Ljung-Box test, and by comparing the information criteria of neighbouring models.""")

ex('7.5', 'sujet de synthèse : choisir et lire un modèle de compléments',
   r"""(a) Pour chacune des variables suivantes, proposer un modèle : le nombre de visites chez le médecin dans l'année ; le nombre d'heures travaillées, nul pour une partie de l'échantillon ; le salaire, observé seulement pour les personnes qui travaillent ; le mode de transport, parmi quatre ; la durée du chômage, dont une partie n'est pas terminée à la fin de l'enquête ; le nombre mensuel de nuitées touristiques, fortement saisonnier.

(b) Une régression de Poisson donne \(\lambda=\exp(0{,}5+0{,}2X)\), où \(X\) est le nombre de maladies chroniques. Calculer le nombre moyen de visites prédit pour \(X=0\) et \(X=1\), l'effet relatif d'une maladie supplémentaire et la probabilité de n'avoir aucune visite pour \(X=0\).

(c) Six chômeurs sont suivis : leurs durées de chômage valent 2, 3, 4, 4, 6 et 8 mois, mais les durées 3 et 6 sont censurées, ces personnes ayant quitté l'enquête encore au chômage. Calculer l'estimateur de Kaplan-Meier de la fonction de survie.

(d) Pourquoi ne pas estimer la durée moyenne de chômage par la moyenne des six durées ?""",
   r"""(a) Le nombre de visites est un comptage : régression de Poisson, ou binomiale négative en cas de surdispersion. Les heures travaillées, nulles pour une partie de l'échantillon : modèle Tobit. Le salaire observé seulement pour les actifs : modèle de sélection de Heckman. Le mode de transport : logit multinomial. La durée de chômage censurée : estimateur de Kaplan-Meier, puis modèle de Cox pour les déterminants. Les nuitées mensuelles : un modèle saisonnier, lissage de Holt-Winters ou SARIMA.

(b) Pour \(X=0\), \(\lambda=e^{0{,}5}\approx 1{,}65\) visite ; pour \(X=1\), \(e^{0{,}7}\approx 2{,}01\). Une maladie supplémentaire multiplie le nombre moyen de visites par \(e^{0{,}2}\approx 1{,}22\), soit une hausse de 22 %. La probabilité de n'avoir aucune visite vaut \(e^{-\lambda}=e^{-1{,}65}\approx 0{,}19\).

(c) On ne calcule la survie qu'aux durées où une sortie du chômage est observée. À 2 mois, 6 personnes sont exposées et une sort : \(\widehat{S}(2)=5/6\approx 0{,}833\). La durée censurée 3 retire une personne sans sortie observée. À 4 mois, 4 personnes sont exposées et deux sortent : \(\widehat{S}(4)=0{,}833\times(1-2/4)\approx 0{,}417\). La durée censurée 6 retire une personne. À 8 mois, une seule personne est exposée et elle sort : \(\widehat{S}(8)=0\).

(d) Les deux durées censurées ne sont pas des durées de chômage, mais des minorants : ces personnes sont restées au chômage au moins 3 et 6 mois. Les compter comme des durées achevées sous-estimerait la durée moyenne ; les retirer biaiserait aussi l'estimation, car les longues durées sont plus souvent censurées. L'estimateur de Kaplan-Meier utilise chaque personne tant qu'elle est observée, sans faire d'hypothèse sur ce qui suit.""",
   'synthesis problem: choosing and reading a model from the complements',
   r"""(a) For each of the following variables, suggest a model: the number of doctor visits in the year; the number of hours worked, zero for part of the sample; the wage, only observed for people in work; the mode of transport, among four; the duration of unemployment, part of which has not ended at the end of the survey; the monthly number of tourist nights, strongly seasonal.

(b) A Poisson regression gives \(\lambda=\exp(0.5+0.2X)\), where \(X\) is the number of chronic illnesses. Compute the predicted average number of visits for \(X=0\) and \(X=1\), the relative effect of an additional illness and the probability of having no visit for \(X=0\).

(c) Six unemployed people are followed: their unemployment durations are 2, 3, 4, 4, 6 and 8 months, but the durations 3 and 6 are censored, these people having left the survey while still unemployed. Compute the Kaplan-Meier estimator of the survival function.

(d) Why not estimate the average duration of unemployment by the mean of the six durations?""",
   r"""(a) The number of visits is a count: Poisson regression, or negative binomial in case of overdispersion. Hours worked, zero for part of the sample: Tobit model. The wage only observed for those in work: Heckman selection model. The mode of transport: multinomial logit. The censored unemployment duration: Kaplan-Meier estimator, then Cox model for the determinants. Monthly nights: a seasonal model, Holt-Winters smoothing or SARIMA.

(b) For \(X=0\), \(\lambda=e^{0.5}\approx 1.65\) visits; for \(X=1\), \(e^{0.7}\approx 2.01\). An additional illness multiplies the average number of visits by \(e^{0.2}\approx 1.22\), a rise of 22 %. The probability of having no visit is \(e^{-\lambda}=e^{-1.65}\approx 0.19\).

(c) Survival is only computed at the durations where an exit from unemployment is observed. At 2 months, 6 people are at risk and one exits: \(\widehat{S}(2)=5/6\approx 0.833\). The censored duration 3 removes one person with no observed exit. At 4 months, 4 people are at risk and two exit: \(\widehat{S}(4)=0.833\times(1-2/4)\approx 0.417\). The censored duration 6 removes one person. At 8 months, a single person is at risk and exits: \(\widehat{S}(8)=0\).

(d) The two censored durations are not unemployment durations, but lower bounds: these people remained unemployed for at least 3 and 6 months. Counting them as completed durations would underestimate the average duration; removing them would also bias the estimate, because long durations are more often censored. The Kaplan-Meier estimator uses each person as long as they are observed, without making any assumption about what follows.""")

# ============================================================================================ intelligence artificielle
ex('B.1.4', 'sujet de synthèse : situer un système d’intelligence artificielle',
   r"""(a) Pour chacun des systèmes suivants, dire s'il relève du paradigme symbolique, de l'apprentissage automatique classique, de l'apprentissage profond ou de l'IA générative : un correcteur fondé sur des règles de grammaire écrites par des linguistes ; un modèle de score de crédit par régression logistique ; un réseau de neurones qui reconnaît des visages ; un assistant qui rédige des courriels.

(b) Un agent conversationnel passe le test de Turing auprès de la plupart des juges. Peut-on en conclure qu'il comprend ce qu'il dit ? Mobiliser la distinction entre intelligence artificielle faible et forte.

(c) Un système détecte la colère dans les messages d'un service client : il repère 80 % des messages en colère et signale à tort 5 % des autres. Sur 1 000 messages, dont 50 en colère, combien de messages signale-t-il, et quelle part de ces signalements est justifiée ?

(d) Que montre la question (c) sur l'écart entre détecter une émotion et la ressentir, et sur l'usage d'un tel système ?""",
   r"""(a) Le correcteur à règles relève du paradigme symbolique : des humains ont écrit les connaissances. Le score de crédit relève de l'apprentissage automatique classique : le modèle apprend ses coefficients sur des exemples. La reconnaissance de visages relève de l'apprentissage profond, avec un réseau à nombreuses couches. L'assistant qui rédige relève de l'IA générative : il produit un contenu nouveau, en prédisant le texte le plus vraisemblable.

(b) Non. Le test de Turing ne mesure qu'une apparence de comportement intelligent dans une conversation. Un système peut manipuler des symboles de façon convaincante sans en saisir le sens, comme le soutient l'argument de la chambre chinoise. Passer le test relève de l'intelligence artificielle faible, qui simule ; la compréhension et la conscience relèveraient de l'intelligence artificielle forte, que rien ne permet d'attribuer aux systèmes actuels.

(c) Parmi les 50 messages en colère, le système en repère \(0{,}8\times 50=40\). Parmi les 950 autres, il en signale à tort \(0{,}05\times 950=47{,}5\), soit environ 48. Il signale donc environ 88 messages, dont 40 seulement sont réellement en colère : moins de la moitié des signalements, environ 46 %, sont justifiés.

(d) Le système classe des messages d'après des régularités statistiques du texte ; il ne ressent rien, et il se trompe souvent lorsque l'émotion est rare. Ses signalements doivent donc être vérifiés par un humain avant toute décision, et l'on doit en connaître les taux d'erreur. Présenter un tel outil comme « empathique » entretiendrait une confusion entre détection et expérience.""",
   'synthesis problem: placing an artificial intelligence system',
   r"""(a) For each of the following systems, say whether it falls under the symbolic paradigm, classical machine learning, deep learning or generative AI: a checker based on grammar rules written by linguists; a credit scoring model by logistic regression; a neural network that recognises faces; an assistant that writes e-mails.

(b) A conversational agent passes the Turing test with most judges. Can one conclude that it understands what it says? Use the distinction between weak and strong artificial intelligence.

(c) A system detects anger in the messages of a customer service: it spots 80 % of angry messages and wrongly flags 5 % of the others. Out of 1,000 messages, 50 of which are angry, how many messages does it flag, and what share of these flags is justified?

(d) What does question (c) show about the gap between detecting an emotion and feeling it, and about the use of such a system?""",
   r"""(a) The rule-based checker falls under the symbolic paradigm: humans wrote the knowledge. Credit scoring falls under classical machine learning: the model learns its coefficients from examples. Face recognition falls under deep learning, with a many-layered network. The writing assistant falls under generative AI: it produces new content, by predicting the most plausible text.

(b) No. The Turing test only measures an appearance of intelligent behaviour in a conversation. A system can manipulate symbols convincingly without grasping their meaning, as the Chinese room argument maintains. Passing the test falls under weak artificial intelligence, which simulates; understanding and consciousness would fall under strong artificial intelligence, which nothing allows to attribute to current systems.

(c) Among the 50 angry messages, the system spots \(0.8\times 50=40\). Among the 950 others, it wrongly flags \(0.05\times 950=47.5\), that is about 48. It therefore flags about 88 messages, only 40 of which are really angry: less than half of the flags, about 46 %, are justified.

(d) The system classifies messages according to statistical regularities of the text; it feels nothing, and it is often wrong when the emotion is rare. Its flags must therefore be checked by a human before any decision, and its error rates must be known. Presenting such a tool as “empathetic” would maintain a confusion between detection and experience.""")

ex('IAF.4', 'sujet de synthèse : du texte à la prédiction du mot suivant',
   r"""(a) Un rapport compte 6 000 mots. Avec la règle approximative d'un token pour \(0{,}75\) mot, combien de tokens représente-t-il ? Tient-il dans une fenêtre de contexte de 8 000 tokens, sachant qu'il faut aussi la place de la consigne et de la réponse ?

(b) Deux mots ont pour plongements \((1,2,2)\) et \((2,1,2)\). Calculer leur similarité cosinus et l'interpréter.

(c) Dans une tête d'attention, une requête a des scores de compatibilité de 2, 1 et 0 avec trois clefs. Calculer les poids d'attention par la fonction softmax, sachant que \(e\approx 2{,}718\) et \(e^2\approx 7{,}389\). Que calcule ensuite la tête d'attention ?

(d) Expliquer le rôle respectif du pré-entraînement et de l'alignement dans la fabrication d'un assistant conversationnel.""",
   r"""(a) Le rapport représente \(6~000/0{,}75=8~000\) tokens. Il remplirait à lui seul toute la fenêtre de contexte : il ne tient pas, puisque la consigne et la réponse doivent y trouver place. On le découpe en morceaux, que l'on traite séparément, ou l'on utilise un modèle à fenêtre plus large.

(b) Le produit scalaire vaut \(2+2+4=8\), et les deux vecteurs ont pour norme \(\sqrt{1+4+4}=3\). La similarité cosinus vaut \(8/9\approx 0{,}89\) : les deux vecteurs pointent presque dans la même direction, et les deux mots apparaissent dans des contextes semblables, ce qui suggère des sens voisins.

(c) Les exponentielles valent \(7{,}389\), \(2{,}718\) et 1, de somme \(11{,}107\). Les poids valent \(7{,}389/11{,}107\approx 0{,}665\), \(2{,}718/11{,}107\approx 0{,}245\) et \(1/11{,}107\approx 0{,}090\), de somme 1. La tête d'attention calcule ensuite la moyenne des vecteurs de valeur associés aux trois clefs, pondérée par ces poids : le mot considéré puise surtout son information dans le premier mot, le plus compatible.

(d) Le pré-entraînement apprend au modèle, sur d'immenses corpus, à prédire le token suivant : il acquiert la langue, des connaissances et des régularités de raisonnement, mais il ne sait que continuer un texte. L'alignement, par un ajustement sur des exemples de dialogues puis par l'apprentissage à partir de préférences humaines, lui apprend à suivre des consignes, à répondre utilement et à refuser certaines demandes. Ni l'un ni l'autre ne garantit l'exactitude : le modèle produit le plus vraisemblable, qui peut être faux.""",
   'synthesis problem: from text to next-word prediction',
   r"""(a) A report has 6,000 words. With the approximate rule of one token for \(0.75\) word, how many tokens does it represent? Does it fit in a context window of 8,000 tokens, given that room is also needed for the instruction and the answer?

(b) Two words have the embeddings \((1,2,2)\) and \((2,1,2)\). Compute their cosine similarity and interpret it.

(c) In an attention head, a query has compatibility scores of 2, 1 and 0 with three keys. Compute the attention weights by the softmax function, given that \(e\approx 2.718\) and \(e^2\approx 7.389\). What does the attention head then compute?

(d) Explain the respective roles of pre-training and alignment in building a conversational assistant.""",
   r"""(a) The report represents \(6~000/0.75=8~000\) tokens. It would fill the whole context window on its own: it does not fit, since the instruction and the answer must find room in it. It is split into chunks, processed separately, or a model with a larger window is used.

(b) The scalar product is \(2+2+4=8\), and both vectors have norm \(\sqrt{1+4+4}=3\). The cosine similarity is \(8/9\approx 0.89\): the two vectors point almost in the same direction, and the two words appear in similar contexts, which suggests close meanings.

(c) The exponentials are \(7.389\), \(2.718\) and 1, with sum \(11.107\). The weights are \(7.389/11.107\approx 0.665\), \(2.718/11.107\approx 0.245\) and \(1/11.107\approx 0.090\), with sum 1. The attention head then computes the mean of the value vectors associated with the three keys, weighted by these weights: the word considered draws its information mostly from the first word, the most compatible.

(d) Pre-training teaches the model, on huge corpora, to predict the next token: it acquires language, knowledge and regularities of reasoning, but it can only continue a text. Alignment, through fine-tuning on examples of dialogues then learning from human preferences, teaches it to follow instructions, to answer usefully and to refuse some requests. Neither guarantees accuracy: the model produces the most plausible output, which may be false.""")

ex('IA2.4', 'sujet de synthèse : dimensionner un assistant d’entreprise',
   r"""Une entreprise veut déployer un assistant qui répond aux questions de ses salariés. On prévoit 2 000 requêtes par jour, de 1 500 tokens d'entrée et 300 tokens de sortie chacune, pendant 30 jours.

(a) Un grand modèle coûte 3 dollars par million de tokens d'entrée et 15 dollars par million de tokens de sortie ; un petit modèle, \(0{,}25\) et \(1{,}25\) dollar. Calculer le coût mensuel de chaque solution.

(b) Avec des logits \(2\), \(1\) et \(0\) pour trois tokens candidats, calculer les probabilités de tirage à la température \(T=0{,}5\), sachant que \(e^4\approx 54{,}6\) et \(e^2\approx 7{,}39\). Quelle température choisir pour un assistant qui doit répondre de façon stable ?

(c) Quelle démarche suivre pour choisir entre les deux modèles ?

(d) Les questions des salariés contiennent parfois des données personnelles. Quelles précautions prendre sur le compte et le contrat utilisés ?""",
   r"""(a) Pour le grand modèle, une requête coûte \((1~500\times 3+300\times 15)/10^6=(4~500+4~500)/10^6=0{,}009\) dollar. Le mois compte \(2~000\times 30=60~000\) requêtes, d'où 540 dollars. Pour le petit modèle, une requête coûte \((1~500\times 0{,}25+300\times 1{,}25)/10^6=750/10^6=0{,}00075\) dollar, soit 45 dollars par mois, douze fois moins.

(b) À la température \(T=0{,}5\), on divise les logits par \(T\) : \(4\), \(2\) et 0. Les exponentielles valent \(54{,}6\), \(7{,}39\) et 1, de somme \(62{,}99\), d'où des probabilités de \(0{,}867\), \(0{,}117\) et \(0{,}016\). Une température basse concentre la probabilité sur le token le plus probable : pour des réponses stables, on prend une température basse, voire nulle.

(c) On applique le principe du modèle le moins puissant qui suffit. On constitue un jeu de questions réelles, avec les réponses attendues, et l'on compare la qualité des deux modèles ; si le petit modèle répond correctement à la grande majorité, on le retient, éventuellement avec un routage qui envoie au grand modèle les questions difficiles. On choisit une version précise et datée du modèle, pour que les résultats restent stables.

(d) On n'utilise pas un compte grand public, dont les conversations peuvent servir à entraîner les modèles. On choisit une offre d'entreprise ou l'accès par API avec un contrat de traitement des données conforme au règlement général sur la protection des données, en vérifiant la localisation et la durée de conservation. On peut aussi pseudonymiser les données avant l'envoi, ou recourir à un modèle local pour les données les plus sensibles.""",
   'synthesis problem: sizing a company assistant',
   r"""A company wants to deploy an assistant that answers the questions of its employees. It plans 2,000 requests a day, with 1,500 input tokens and 300 output tokens each, for 30 days.

(a) A large model costs 3 dollars per million input tokens and 15 dollars per million output tokens; a small model, \(0.25\) and \(1.25\) dollars. Compute the monthly cost of each solution.

(b) With logits \(2\), \(1\) and \(0\) for three candidate tokens, compute the sampling probabilities at temperature \(T=0.5\), given that \(e^4\approx 54.6\) and \(e^2\approx 7.39\). Which temperature should be chosen for an assistant that must answer consistently?

(c) Which approach should be followed to choose between the two models?

(d) The employees' questions sometimes contain personal data. What precautions should be taken regarding the account and the contract used?""",
   r"""(a) For the large model, a request costs \((1~500\times 3+300\times 15)/10^6=(4~500+4~500)/10^6=0.009\) dollar. The month has \(2~000\times 30=60~000\) requests, hence 540 dollars. For the small model, a request costs \((1~500\times 0.25+300\times 1.25)/10^6=750/10^6=0.00075\) dollar, that is 45 dollars a month, twelve times less.

(b) At temperature \(T=0.5\), the logits are divided by \(T\): \(4\), \(2\) and 0. The exponentials are \(54.6\), \(7.39\) and 1, with sum \(62.99\), hence probabilities of \(0.867\), \(0.117\) and \(0.016\). A low temperature concentrates the probability on the most probable token: for consistent answers, a low, even zero, temperature is taken.

(c) The principle of the least powerful sufficient model is applied. A set of real questions is built, with the expected answers, and the quality of the two models is compared; if the small model answers the vast majority correctly, it is kept, possibly with routing that sends difficult questions to the large model. A precise, dated version of the model is chosen, so that results remain stable.

(d) A consumer account, whose conversations may be used to train models, is not used. An enterprise offer or API access is chosen, with a data processing agreement compliant with the General Data Protection Regulation, checking the location and the retention period. The data can also be pseudonymised before sending, or a local model can be used for the most sensitive data.""")

ex('IA3.4', 'sujet de synthèse : faire tourner un modèle en local',
   r"""Un cabinet souhaite utiliser un modèle de langage sur ses propres machines, pour traiter des documents confidentiels.

(a) Calculer la mémoire nécessaire pour charger les poids d'un modèle de 8 milliards de paramètres en 16 bits, puis en 4 bits. Même question pour un modèle de 70 milliards de paramètres en 4 bits. Lesquels tiennent sur une carte graphique de 24 Go, en comptant 20 % de mémoire supplémentaire pour le contexte et le fonctionnement ?

(b) Sur la machine retenue, le modèle génère 25 tokens par seconde. Combien de temps faut-il pour une réponse de 500 tokens ? Pour 200 réponses de ce type par jour ?

(c) Le cabinet veut que le modèle réponde à partir de ses 3 000 documents internes, mis à jour chaque semaine. Faut-il un ajustement fin ou une génération augmentée par récupération ? Justifier.

(d) Quelles mesures de sécurité et de supervision prévoir ?""",
   r"""(a) En 16 bits, chaque paramètre occupe 2 octets : \(8\times 10^9\times 2=16\) Go, soit environ \(19{,}2\) Go avec la marge de 20 %. En 4 bits, il occupe un demi-octet : 4 Go, soit \(4{,}8\) Go avec la marge. Le modèle de 70 milliards en 4 bits occupe 35 Go, soit 42 Go avec la marge. Les deux versions du modèle de 8 milliards tiennent sur 24 Go ; le modèle de 70 milliards ne tient pas, même quantifié.

(b) Une réponse de 500 tokens demande \(500/25=20\) secondes. Pour 200 réponses, il faut \(4~000\) secondes, soit un peu plus d'une heure de calcul par jour, ce que la machine absorbe sans difficulté si les requêtes sont étalées ; des requêtes simultanées s'attendraient les unes les autres.

(c) Une génération augmentée par récupération convient mieux. Les documents changent chaque semaine : un ajustement fin devrait être refait à chaque mise à jour, ce qui coûte cher, et il n'empêcherait pas le modèle d'inventer. La récupération indexe les documents, retrouve à chaque question les passages pertinents et les donne au modèle, qui répond en s'appuyant sur eux et peut citer ses sources ; la mise à jour se limite à réindexer les documents modifiés.

(d) On contrôle l'accès au service, avec une authentification et des droits par utilisateur, pour que chacun ne retrouve que les documents qu'il a le droit de lire. On journalise les requêtes, en respectant la confidentialité, on teste les réponses sur un jeu de questions de référence, et l'on surveille les mises à jour du modèle et des outils. Le traitement local évite d'envoyer les documents à un tiers, mais il ne dispense pas des obligations du règlement général sur la protection des données.""",
   'synthesis problem: running a model locally',
   r"""A firm wishes to use a language model on its own machines, to process confidential documents.

(a) Compute the memory needed to load the weights of a model with 8 billion parameters in 16 bits, then in 4 bits. Same question for a model with 70 billion parameters in 4 bits. Which fit on a 24 GB graphics card, counting 20 % extra memory for the context and operation?

(b) On the chosen machine, the model generates 25 tokens per second. How long does a 500-token answer take? And 200 such answers a day?

(c) The firm wants the model to answer from its 3,000 internal documents, updated every week. Is fine-tuning or retrieval-augmented generation needed? Justify.

(d) Which security and supervision measures should be planned?""",
   r"""(a) In 16 bits, each parameter takes 2 bytes: \(8\times 10^9\times 2=16\) GB, about \(19.2\) GB with the 20 % margin. In 4 bits, it takes half a byte: 4 GB, that is \(4.8\) GB with the margin. The 70-billion model in 4 bits takes 35 GB, that is 42 GB with the margin. Both versions of the 8-billion model fit in 24 GB; the 70-billion model does not, even quantised.

(b) A 500-token answer takes \(500/25=20\) seconds. For 200 answers, \(4~000\) seconds are needed, a little over an hour of computation a day, which the machine absorbs easily if requests are spread out; simultaneous requests would wait for one another.

(c) Retrieval-augmented generation is more suitable. The documents change every week: fine-tuning would have to be redone at each update, which is costly, and it would not prevent the model from making things up. Retrieval indexes the documents, finds the relevant passages for each question and gives them to the model, which answers based on them and can cite its sources; updating is limited to reindexing the modified documents.

(d) Access to the service is controlled, with authentication and per-user rights, so that each person only retrieves the documents they are allowed to read. Requests are logged, respecting confidentiality, answers are tested on a reference set of questions, and updates of the model and tools are monitored. Local processing avoids sending the documents to a third party, but it does not exempt from the obligations of the General Data Protection Regulation.""")

ex('IA4.4', 'sujet de synthèse : de l’invite à l’agent',
   r"""Un étudiant construit une application qui répond à des questions sur un manuel de 200 pages, puis l'étend en un agent capable d'appeler des outils.

(a) Proposer une structure d'invite pour la question « Résume ce chapitre pour un public de lycéens », en précisant ses éléments.

(b) Le manuel compte environ 100 000 tokens. On le découpe en morceaux de 500 tokens qui se chevauchent de 50 tokens. Combien de morceaux obtient-on environ ? Si l'on fournit au modèle les 4 morceaux les plus proches de la question, combien de tokens de contexte cela représente-t-il ?

(c) L'agent fait cinq tours de boucle ; à chaque tour, il renvoie tout l'historique, qui compte 1 000 tokens au premier tour et s'allonge de 500 tokens à chaque tour. Combien de tokens d'entrée consomme-t-il en tout ? Qu'en conclure ?

(d) Le code de l'application contient la clef d'API. Où la placer pour la publier sans risque ?""",
   r"""(a) Une invite structurée précise le rôle (« Tu es un enseignant de sciences économiques »), le contexte (le texte du chapitre, délimité), la tâche (« Résume ce chapitre »), le public et le ton (« pour des lycéens, avec un vocabulaire simple »), et le format de sortie (« en cinq points d'une phrase, puis une définition des trois termes clefs »). Un exemple de résumé attendu améliore encore la constance des réponses.

(b) Chaque nouveau morceau avance de \(500-50=450\) tokens : on obtient environ \(100~000/450\approx 223\) morceaux. Les 4 morceaux retenus représentent \(4\times 500=2~000\) tokens de contexte, auxquels s'ajoutent la consigne et la question : bien moins que le manuel entier, que l'on n'enverrait pas à chaque question.

(c) Les historiques successifs comptent 1 000, 1 500, 2 000, 2 500 et 3 000 tokens, soit \(10~000\) tokens d'entrée en tout, dix fois le premier appel. Le coût d'un agent croît plus vite que le nombre de tours, puisque chaque tour renvoie tout ce qui précède. On limite donc le nombre de tours, on résume l'historique ou l'on n'en garde que l'essentiel, et l'on fixe un budget par tâche.

(d) La clef ne doit jamais figurer dans le code publié. On la place dans une variable d'environnement, lue par le programme, et dans un fichier local exclu du dépôt par le fichier \texttt{.gitignore} ; en production, on la confie au gestionnaire de secrets de l'hébergeur. Si la clef a déjà été publiée, on la révoque et l'on en crée une nouvelle, car l'historique du dépôt la conserve.""",
   'synthesis problem: from the prompt to the agent',
   r"""A student builds an application that answers questions about a 200-page textbook, then extends it into an agent able to call tools.

(a) Suggest a prompt structure for the question “Summarise this chapter for secondary school pupils”, specifying its elements.

(b) The textbook has about 100,000 tokens. It is split into chunks of 500 tokens that overlap by 50 tokens. About how many chunks are obtained? If the model is given the 4 chunks closest to the question, how many context tokens does this represent?

(c) The agent goes through five iterations of its loop; at each iteration, it resends the whole history, which has 1,000 tokens at the first iteration and grows by 500 tokens at each iteration. How many input tokens does it consume in total? What can be concluded?

(d) The code of the application contains the API key. Where should it be placed to publish the code safely?""",
   r"""(a) A structured prompt specifies the role (“You are an economics teacher”), the context (the text of the chapter, delimited), the task (“Summarise this chapter”), the audience and the tone (“for secondary school pupils, with simple vocabulary”), and the output format (“in five one-sentence points, then a definition of the three key terms”). An example of the expected summary further improves the consistency of the answers.

(b) Each new chunk moves forward by \(500-50=450\) tokens: about \(100~000/450\approx 223\) chunks are obtained. The 4 chunks kept represent \(4\times 500=2~000\) context tokens, to which the instruction and the question are added: far less than the whole textbook, which would not be sent with each question.

(c) The successive histories have 1,000, 1,500, 2,000, 2,500 and 3,000 tokens, that is \(10~000\) input tokens in total, ten times the first call. The cost of an agent grows faster than the number of iterations, since each iteration resends everything before it. The number of iterations is therefore limited, the history is summarised or only its essentials are kept, and a budget is set per task.

(d) The key must never appear in the published code. It is placed in an environment variable, read by the program, and in a local file excluded from the repository by the \texttt{.gitignore} file; in production, it is entrusted to the host's secrets manager. If the key has already been published, it is revoked and a new one is created, because the history of the repository keeps it.""")

ex('IA5.5', 'sujet de synthèse : déployer et faire vivre un site',
   r"""Une association veut publier un site qui affiche chaque lundi matin un résumé, rédigé par un modèle de langage, des actualités de la semaine. Le code est sur GitHub, une GitHub Action produit le résumé et l'hébergement est assuré par Render.

(a) Remettre dans l'ordre les étapes suivantes : créer le service sur Render ; écrire le workflow de l'action ; publier le code sur GitHub ; tester l'application en local ; enregistrer la clef d'API dans les secrets du dépôt.

(b) Le workflow est déclenché par l'expression \texttt{0 6 * * 1}. Quand s'exécute-t-il ? S'il dure 3 minutes, combien de minutes consomme-t-il par mois, et cela tient-il dans un forfait gratuit de 2 000 minutes ?

(c) Un lundi, le résumé n'est pas mis à jour. Décrire la démarche de diagnostic.

(d) Le service gratuit se met en veille après quelques minutes d'inactivité. Quelle conséquence pour les visiteurs, et comment y répondre ?""",
   r"""(a) On teste d'abord l'application en local, puis on publie le code sur GitHub. On enregistre la clef d'API dans les secrets du dépôt avant d'écrire le workflow, qui l'utilisera sans qu'elle figure dans le code. On crée enfin le service sur Render, relié au dépôt, qui se redéploie à chaque modification.

(b) Les champs désignent la minute, l'heure, le jour du mois, le mois et le jour de la semaine : l'action s'exécute à la minute 0 de 6 heures, temps universel, chaque lundi. Avec quatre ou cinq lundis par mois, elle consomme au plus \(5\times 3=15\) minutes, très loin des 2 000 minutes du forfait gratuit.

(c) On ouvre l'onglet des actions du dépôt pour voir si le workflow s'est exécuté et, s'il a échoué, à quelle étape. Une erreur d'authentification oriente vers la clef d'API, expirée ou mal nommée ; une erreur du modèle, vers un dépassement de quota ou un changement de version ; si le workflow a réussi, on vérifie que le fichier produit a bien été enregistré dans le dépôt, puis le journal du déploiement sur Render. On corrige, puis l'on relance le workflow à la main.

(d) Le premier visiteur après une période d'inactivité attend le réveil du service, parfois plusieurs dizaines de secondes. Pour un site consulté surtout le lundi, c'est acceptable ; sinon, on peut publier le site sous forme de pages statiques, qui n'ont pas besoin de serveur actif, ou passer à une offre payante. Les limites de la gratuité, en temps de calcul comme en disponibilité, font partie du choix de l'architecture.""",
   'synthesis problem: deploying and maintaining a site',
   r"""An association wants to publish a site that displays every Monday morning a summary, written by a language model, of the week's news. The code is on GitHub, a GitHub Action produces the summary and hosting is provided by Render.

(a) Put the following steps in order: create the service on Render; write the workflow of the action; publish the code on GitHub; test the application locally; store the API key in the secrets of the repository.

(b) The workflow is triggered by the expression \texttt{0 6 * * 1}. When does it run? If it lasts 3 minutes, how many minutes does it use per month, and does this fit in a free plan of 2,000 minutes?

(c) One Monday, the summary is not updated. Describe the diagnosis procedure.

(d) The free service goes to sleep after a few minutes of inactivity. What is the consequence for visitors, and how can it be addressed?""",
   r"""(a) The application is first tested locally, then the code is published on GitHub. The API key is stored in the secrets of the repository before writing the workflow, which will use it without it appearing in the code. Finally, the service is created on Render, linked to the repository, which redeploys at each change.

(b) The fields denote the minute, the hour, the day of the month, the month and the day of the week: the action runs at minute 0 of 6 o'clock, universal time, every Monday. With four or five Mondays a month, it uses at most \(5\times 3=15\) minutes, very far from the 2,000 minutes of the free plan.

(c) The actions tab of the repository is opened to see whether the workflow ran and, if it failed, at which step. An authentication error points to the API key, expired or wrongly named; a model error, to an exceeded quota or a version change; if the workflow succeeded, one checks that the file produced was indeed saved in the repository, then the deployment log on Render. The problem is fixed, then the workflow is rerun by hand.

(d) The first visitor after a period of inactivity waits for the service to wake up, sometimes several tens of seconds. For a site visited mostly on Mondays, this is acceptable; otherwise, the site can be published as static pages, which need no active server, or a paid plan can be chosen. The limits of free plans, in computing time as in availability, are part of the choice of architecture.""")

# ============================================================================================ data mining
ex('B.2.1c', 'sujet de synthèse : préparer, évaluer et régulariser un classifieur',
   r"""On construit un modèle qui prédit le départ d'un client (classe 1) à partir de ses caractéristiques.

(a) La variable « type de contrat » a quatre modalités. Comment l'encoder pour une régression logistique ? Comment traiter un revenu manquant pour 3 % des clients, et un âge de 340 ans ?

(b) Sur un jeu de test de 200 clients, le modèle donne 40 vrais positifs, 10 faux négatifs, 20 faux positifs et 130 vrais négatifs. Calculer l'accuracy, la sensibilité, la spécificité et la précision. Quel indicateur suivre si l'on veut surtout ne manquer aucun départ ?

(c) Une validation croisée à 5 plis donne des taux d'erreur de \(0{,}12\), \(0{,}15\), \(0{,}10\), \(0{,}14\) et \(0{,}13\). Calculer l'erreur estimée. À quoi sert la validation croisée, et pourquoi ne pas utiliser le jeu de test pour choisir les hyperparamètres ?

(d) Plusieurs variables explicatives sont très corrélées entre elles. Comparer l'effet d'une pénalité ridge et d'une pénalité lasso. Un premier classifieur faible d'AdaBoost a une erreur pondérée de \(0{,}2\) : quel poids \(\alpha=\frac{1}{2}\ln\frac{1-\varepsilon}{\varepsilon}\) reçoit-il ?""",
   r"""(a) On crée une indicatrice par modalité et l'on en retire une, qui sert de référence : trois indicatrices, pour éviter la colinéarité parfaite avec la constante. Le revenu manquant, rare, peut être remplacé par la médiane, éventuellement par groupe, en ajoutant une indicatrice de valeur manquante si l'absence est informative. Un âge de 340 ans est une erreur de saisie : on le traite comme une valeur manquante, plutôt que de le garder ou de supprimer tout le client.

(b) L'accuracy vaut \((40+130)/200=85\) %. La sensibilité vaut \(40/(40+10)=80\) %, la spécificité \(130/(130+20)\approx 86{,}7\) % et la précision \(40/(40+20)\approx 66{,}7\) %. Pour ne manquer aucun départ, on suit la sensibilité, quitte à abaisser le seuil de classement et à accepter davantage de fausses alertes.

(c) L'erreur estimée est la moyenne des cinq erreurs : \(0{,}64/5=0{,}128\). La validation croisée estime l'erreur de généralisation en n'utilisant que le jeu d'entraînement, chaque pli servant tour à tour de validation : elle permet de choisir les hyperparamètres. Si l'on utilisait le jeu de test pour ce choix, il ne serait plus indépendant du modèle retenu, et l'erreur mesurée sur lui serait optimiste.

(d) La pénalité ridge réduit tous les coefficients et répartit l'effet entre les variables corrélées, sans en annuler aucun ; la pénalité lasso tend à en garder une et à annuler les autres, ce qui sélectionne les variables mais de façon instable lorsque les corrélations sont fortes. L'elastic net combine les deux. Le classifieur faible reçoit le poids \(\frac{1}{2}\ln(0{,}8/0{,}2)=\frac{1}{2}\ln 4\approx 0{,}69\) : plus son erreur est faible, plus il pèse dans le vote final.""",
   'synthesis problem: preparing, evaluating and regularising a classifier',
   r"""A model is built that predicts the departure of a customer (class 1) from their characteristics.

(a) The variable “type of contract” has four categories. How should it be encoded for a logistic regression? How should an income missing for 3 % of customers, and an age of 340 years, be handled?

(b) On a test set of 200 customers, the model gives 40 true positives, 10 false negatives, 20 false positives and 130 true negatives. Compute the accuracy, the sensitivity, the specificity and the precision. Which indicator should be followed if one mainly wants to miss no departure?

(c) A 5-fold cross-validation gives error rates of \(0.12\), \(0.15\), \(0.10\), \(0.14\) and \(0.13\). Compute the estimated error. What is cross-validation for, and why not use the test set to choose the hyperparameters?

(d) Several explanatory variables are highly correlated with one another. Compare the effect of a ridge penalty and of a lasso penalty. A first weak classifier of AdaBoost has a weighted error of \(0.2\): what weight \(\alpha=\frac{1}{2}\ln\frac{1-\varepsilon}{\varepsilon}\) does it receive?""",
   r"""(a) One dummy is created per category and one is removed, which serves as the reference: three dummies, to avoid perfect collinearity with the constant. The missing income, rare, can be replaced by the median, possibly by group, adding a missing-value dummy if the absence is informative. An age of 340 years is a data-entry error: it is treated as a missing value, rather than kept or the whole customer deleted.

(b) The accuracy is \((40+130)/200=85\) %. The sensitivity is \(40/(40+10)=80\) %, the specificity \(130/(130+20)\approx 86.7\) % and the precision \(40/(40+20)\approx 66.7\) %. To miss no departure, the sensitivity is followed, even if it means lowering the classification threshold and accepting more false alarms.

(c) The estimated error is the mean of the five errors: \(0.64/5=0.128\). Cross-validation estimates the generalisation error using only the training set, each fold serving in turn for validation: it makes it possible to choose the hyperparameters. If the test set were used for this choice, it would no longer be independent of the model kept, and the error measured on it would be optimistic.

(d) The ridge penalty shrinks all the coefficients and spreads the effect over the correlated variables, without cancelling any; the lasso penalty tends to keep one and cancel the others, which selects variables but unstably when the correlations are strong. The elastic net combines both. The weak classifier receives the weight \(\frac{1}{2}\ln(0.8/0.2)=\frac{1}{2}\ln 4\approx 0.69\): the lower its error, the more it weighs in the final vote.""")

ex('B.2.5', 'sujet de synthèse : quatre classifieurs sur un même problème',
   r"""On veut classer des courriels en « indésirable » ou « légitime ».

(a) Un courriel a pour plus proches voisins, du plus proche au plus lointain : indésirable, légitime, indésirable, légitime, légitime. Quelle classe prédit la méthode des \(k\) plus proches voisins avec \(k=3\) ? Avec \(k=5\) ? Quel est l'effet de \(k\) sur le compromis biais-variance ?

(b) 30 % des courriels sont indésirables. Le mot « gratuit » apparaît dans 40 % des indésirables et 5 % des légitimes. Calculer la probabilité qu'un courriel contenant ce mot soit indésirable. Quelle hypothèse le classifieur bayésien naïf fait-il lorsqu'il combine plusieurs mots ?

(c) Un nœud d'arbre contient 40 indésirables et 60 légitimes. Une coupure produit un nœud de 30 indésirables et 10 légitimes, et un nœud de 10 indésirables et 50 légitimes. Calculer la baisse de l'indice de Gini.

(d) Un séparateur linéaire a pour vecteur normal \(\textbf{w}=(3,4)\). Quelle est la largeur de sa marge, \(2/\lVert\textbf{w}\rVert\) ? Pourquoi une forêt aléatoire ou un réseau de neurones demandent-ils des outils d'interprétation, contrairement à un arbre seul ?""",
   r"""(a) Avec \(k=3\), les trois plus proches voisins comptent deux indésirables et un légitime : on prédit « indésirable ». Avec \(k=5\), on compte deux indésirables et trois légitimes : on prédit « légitime ». Un petit \(k\) suit de près les données, avec un faible biais mais une forte variance ; un grand \(k\) lisse la frontière, avec moins de variance mais plus de biais. On choisit \(k\) par validation croisée.

(b) Par la formule de Bayes :
\[P(\text{ind}\mid\text{gratuit})=\dfrac{0{,}3\times 0{,}4}{0{,}3\times 0{,}4+0{,}7\times 0{,}05}=\dfrac{0{,}12}{0{,}155}\approx 0{,}77\]
Le classifieur bayésien naïf suppose les mots indépendants les uns des autres, conditionnellement à la classe : il multiplie leurs probabilités. L'hypothèse est fausse en général, mais le classement reste souvent bon.

(c) Le nœud de départ a un indice de Gini \(1-0{,}4^2-0{,}6^2=0{,}48\). Le premier nœud fils, de proportions \(0{,}75\) et \(0{,}25\), a \(1-0{,}5625-0{,}0625=0{,}375\) ; le second, de proportions \(1/6\) et \(5/6\), a \(1-0{,}028-0{,}694\approx 0{,}278\). La moyenne pondérée par les effectifs, \(0{,}4\times 0{,}375+0{,}6\times 0{,}278\approx 0{,}317\), donne une baisse de \(0{,}48-0{,}317\approx 0{,}163\).

(d) On a \(\lVert\textbf{w}\rVert=\sqrt{9+16}=5\), d'où une marge de \(2/5=0{,}4\). Un arbre seul se lit comme une suite de règles. Une forêt agrège des centaines d'arbres, et un réseau combine des milliers de poids : aucun ne se lit directement. On recourt alors à l'importance des variables par permutation, aux courbes de dépendance partielle et aux valeurs de Shapley, qui décrivent ce que fait le modèle sans dire pourquoi la relation existe.""",
   'synthesis problem: four classifiers on the same problem',
   r"""E-mails are to be classified as “spam” or “legitimate”.

(a) An e-mail has as nearest neighbours, from the nearest to the furthest: spam, legitimate, spam, legitimate, legitimate. Which class does the \(k\) nearest neighbours method predict with \(k=3\)? With \(k=5\)? What is the effect of \(k\) on the bias-variance trade-off?

(b) 30 % of e-mails are spam. The word “free” appears in 40 % of spam and 5 % of legitimate e-mails. Compute the probability that an e-mail containing this word is spam. Which assumption does the naive Bayes classifier make when it combines several words?

(c) A tree node contains 40 spam and 60 legitimate e-mails. A split produces a node with 30 spam and 10 legitimate, and a node with 10 spam and 50 legitimate. Compute the decrease in the Gini index.

(d) A linear separator has normal vector \(\textbf{w}=(3,4)\). What is the width of its margin, \(2/\lVert\textbf{w}\rVert\)? Why do a random forest or a neural network require interpretation tools, unlike a single tree?""",
   r"""(a) With \(k=3\), the three nearest neighbours count two spam and one legitimate: “spam” is predicted. With \(k=5\), there are two spam and three legitimate: “legitimate” is predicted. A small \(k\) follows the data closely, with a low bias but a high variance; a large \(k\) smooths the boundary, with less variance but more bias. The value of \(k\) is chosen by cross-validation.

(b) By Bayes’ formula:
\[P(\text{spam}\mid\text{free})=\dfrac{0.3\times 0.4}{0.3\times 0.4+0.7\times 0.05}=\dfrac{0.12}{0.155}\approx 0.77\]
The naive Bayes classifier assumes the words independent of one another, conditionally on the class: it multiplies their probabilities. The assumption is false in general, but the classification often remains good.

(c) The starting node has a Gini index \(1-0.4^2-0.6^2=0.48\). The first child node, with proportions \(0.75\) and \(0.25\), has \(1-0.5625-0.0625=0.375\); the second, with proportions \(1/6\) and \(5/6\), has \(1-0.028-0.694\approx 0.278\). The mean weighted by the counts, \(0.4\times 0.375+0.6\times 0.278\approx 0.317\), gives a decrease of \(0.48-0.317\approx 0.163\).

(d) We have \(\lVert\textbf{w}\rVert=\sqrt{9+16}=5\), hence a margin of \(2/5=0.4\). A single tree reads as a sequence of rules. A forest aggregates hundreds of trees, and a network combines thousands of weights: neither can be read directly. One then resorts to permutation variable importance, partial dependence curves and Shapley values, which describe what the model does without saying why the relationship exists.""")

ex('B.3.3', 'sujet de synthèse : comparer quatre formations',
   r"""On compare la note obtenue à un test par des stagiaires de quatre formations, cinq stagiaires par formation. Les moyennes valent 12, 15, 15 et 20, la moyenne générale \(15{,}5\), et la somme des carrés intra-groupes 64. Le test de Levene ne rejette pas l'égalité des variances.

(a) Écrire le modèle de l'ANOVA à un facteur et rappeler ses hypothèses. Pourquoi avoir mené d'abord le test de Levene ?

(b) Calculer la somme des carrés inter-groupes, dresser le tableau d'ANOVA et conclure, sachant que le quantile d'ordre 95 % d'une loi \(\mathcal{F}(3,16)\) vaut \(3{,}24\). Calculer la part de variance expliquée.

(c) Comparer les formations deux à deux avec la correction de Bonferroni : il y a six comparaisons, et le quantile de Student correspondant, à 16 degrés de liberté, vaut \(3{,}01\). Quelles formations diffèrent ?

(d) On croise maintenant la formation avec le niveau initial des stagiaires (débutant ou confirmé). Que permettrait d'étudier une ANOVA à deux facteurs, et quelle question faudrait-il examiner en premier ?""",
   r"""(a) Le modèle s'écrit \(Y_{ij}=\mu+\alpha_i+u_{ij}\), avec \(\sum_i\alpha_i=0\), où \(\mu+\alpha_i\) est la note moyenne de la formation \(i\). Les perturbations sont supposées indépendantes, gaussiennes, centrées et de même variance dans toutes les formations. Le test de Fisher de l'ANOVA suppose cette égalité des variances : le test de Levene la vérifie au préalable.

(b) La somme des carrés inter-groupes vaut \(5\left[(-3{,}5)^2+(-0{,}5)^2+(-0{,}5)^2+4{,}5^2\right]=5\times 33=165\). Avec \(k=4\) groupes et \(n=20\) stagiaires :
\[\begin{array}{lcccc}\text{Source}&\text{SC}&\text{ddl}&\text{CM}&F\\\text{Inter}&165&3&55&13{,}75\\\text{Intra}&64&16&4&\\\text{Total}&229&19&&\end{array}\]
Comme \(13{,}75>3{,}24\), on rejette l'égalité des quatre moyennes. La formation explique \(165/229\approx 72\) % de la dispersion des notes.

(c) L'erreur-type d'une différence vaut \(\sqrt{4\times(1/5+1/5)}\approx 1{,}26\). Les écarts valent 8 entre les formations à 20 et à 12, soit \(t\approx 6{,}3\) ; 5 entre les formations à 20 et à 15, soit \(t\approx 3{,}95\) ; 3 entre les formations à 15 et à 12, soit \(t\approx 2{,}37\) ; 0 entre les deux formations à 15. Seuls les deux premiers types d'écarts dépassent \(3{,}01\) : la formation à 20 se distingue de toutes les autres, et les trois autres ne se distinguent pas significativement entre elles.

(d) L'ANOVA à deux facteurs permettrait de mesurer l'effet de la formation, l'effet du niveau initial et leur interaction, c'est-à-dire de savoir si une formation profite davantage aux débutants qu'aux confirmés. On examine d'abord l'interaction : si elle est significative, l'effet de la formation dépend du niveau initial, et l'on compare les formations séparément pour chaque niveau.""",
   'synthesis problem: comparing four training courses',
   r"""The test marks of trainees from four training courses are compared, five trainees per course. The means are 12, 15, 15 and 20, the overall mean \(15.5\), and the within-group sum of squares 64. The Levene test does not reject the equality of variances.

(a) Write the one-way ANOVA model and recall its assumptions. Why was the Levene test carried out first?

(b) Compute the between-group sum of squares, draw up the ANOVA table and conclude, given that the quantile of order 95 % of an \(\mathcal{F}(3,16)\) distribution is \(3.24\). Compute the share of variance explained.

(c) Compare the courses pairwise with the Bonferroni correction: there are six comparisons, and the corresponding Student quantile, with 16 degrees of freedom, is \(3.01\). Which courses differ?

(d) The course is now crossed with the initial level of the trainees (beginner or experienced). What would a two-way ANOVA make it possible to study, and which question should be examined first?""",
   r"""(a) The model is \(Y_{ij}=\mu+\alpha_i+u_{ij}\), with \(\sum_i\alpha_i=0\), where \(\mu+\alpha_i\) is the mean mark of course \(i\). The disturbances are assumed independent, Gaussian, centred and with the same variance in all courses. The Fisher test of the ANOVA assumes this equality of variances: the Levene test checks it beforehand.

(b) The between-group sum of squares is \(5\left[(-3.5)^2+(-0.5)^2+(-0.5)^2+4.5^2\right]=5\times 33=165\). With \(k=4\) groups and \(n=20\) trainees:
\[\begin{array}{lcccc}\text{Source}&\text{SS}&\text{df}&\text{MS}&F\\\text{Between}&165&3&55&13.75\\\text{Within}&64&16&4&\\\text{Total}&229&19&&\end{array}\]
Since \(13.75>3.24\), the equality of the four means is rejected. The course explains \(165/229\approx 72\) % of the dispersion of marks.

(c) The standard error of a difference is \(\sqrt{4\times(1/5+1/5)}\approx 1.26\). The gaps are 8 between the courses at 20 and at 12, that is \(t\approx 6.3\); 5 between the courses at 20 and at 15, that is \(t\approx 3.95\); 3 between the courses at 15 and at 12, that is \(t\approx 2.37\); 0 between the two courses at 15. Only the first two types of gaps exceed \(3.01\): the course at 20 stands out from all the others, and the other three do not differ significantly from one another.

(d) The two-way ANOVA would make it possible to measure the effect of the course, the effect of the initial level and their interaction, that is to know whether a course benefits beginners more than experienced trainees. The interaction is examined first: if it is significant, the effect of the course depends on the initial level, and the courses are compared separately for each level.""")

ex('B.4.5', 'sujet de synthèse : l’ACP de quatre notes',
   r"""On réalise une ACP normée sur les notes de 200 élèves en mathématiques, physique, français et histoire. Les corrélations valent \(0{,}8\) entre les mathématiques et la physique, \(0{,}6\) entre le français et l'histoire, et \(0{,}2\) entre une matière scientifique et une matière littéraire. Les valeurs propres valent \(2{,}11\), \(1{,}29\), \(0{,}4\) et \(0{,}2\).

(a) Pourquoi réaliser une ACP normée ? Vérifier la somme des valeurs propres et calculer les parts d'inertie. Combien d'axes retenir ?

(b) Les vecteurs propres des deux premiers axes valent \((0{,}557;\,0{,}557;\,0{,}435;\,0{,}435)\) et \((0{,}435;\,0{,}435;\,-0{,}557;\,-0{,}557)\). Calculer les corrélations des mathématiques et du français avec les deux premières composantes.

(c) Interpréter les deux premiers axes.

(d) Un élève a une forte coordonnée positive sur le premier axe et une forte coordonnée négative sur le deuxième. Le décrire. Comment ajouter la filière de l'élève à l'analyse sans modifier les axes ?""",
   r"""(a) Les notes ont des dispersions différentes selon les matières ; l'ACP normée donne à chacune le même poids, en travaillant sur la matrice des corrélations. La somme des valeurs propres vaut \(2{,}11+1{,}29+0{,}4+0{,}2=4\), le nombre de variables. Les parts valent \(52{,}8\) %, \(32{,}2\) %, 10 % et 5 % ; deux valeurs propres dépassent 1, et le premier plan explique 85 % de l'inertie : on retient deux axes.

(b) La corrélation d'une variable avec une composante vaut \(\sqrt{\lambda_k}\,u_{k,j}\). Pour les mathématiques, \(\sqrt{2{,}11}\times 0{,}557\approx 1{,}453\times 0{,}557\approx 0{,}81\) sur le premier axe et \(\sqrt{1{,}29}\times 0{,}435\approx 1{,}135\times 0{,}435\approx 0{,}49\) sur le deuxième. Pour le français, \(1{,}453\times 0{,}435\approx 0{,}63\) et \(1{,}135\times(-0{,}557)\approx -0{,}63\).

(c) Toutes les matières sont corrélées positivement au premier axe : c'est un axe de niveau général, qui oppose les bons élèves dans toutes les matières aux élèves en difficulté partout. Le deuxième axe oppose les matières scientifiques, du côté positif, aux matières littéraires, du côté négatif : c'est un axe de profil, indépendant du niveau.

(d) L'élève a un bon niveau général et un profil plutôt littéraire : ses notes sont au-dessus de la moyenne, surtout en français et en histoire. On ajoute la filière comme variable qualitative supplémentaire : elle ne participe pas au calcul des axes, mais l'on place sur le plan factoriel le barycentre des élèves de chaque filière, ce qui montre si les filières se distinguent sur le deuxième axe.""",
   'synthesis problem: the PCA of four marks',
   r"""A normed PCA is carried out on the marks of 200 pupils in mathematics, physics, French and history. The correlations are \(0.8\) between mathematics and physics, \(0.6\) between French and history, and \(0.2\) between a science subject and a literary subject. The eigenvalues are \(2.11\), \(1.29\), \(0.4\) and \(0.2\).

(a) Why carry out a normed PCA? Check the sum of the eigenvalues and compute the shares of inertia. How many axes should be kept?

(b) The eigenvectors of the first two axes are \((0.557;\,0.557;\,0.435;\,0.435)\) and \((0.435;\,0.435;\,-0.557;\,-0.557)\). Compute the correlations of mathematics and French with the first two components.

(c) Interpret the first two axes.

(d) A pupil has a large positive coordinate on the first axis and a large negative coordinate on the second. Describe this pupil. How can the pupil's track be added to the analysis without changing the axes?""",
   r"""(a) The marks have different dispersions across subjects; the normed PCA gives each the same weight, by working on the correlation matrix. The sum of the eigenvalues is \(2.11+1.29+0.4+0.2=4\), the number of variables. The shares are \(52.8\) %, \(32.2\) %, 10 % and 5 %; two eigenvalues exceed 1, and the first plane explains 85 % of the inertia: two axes are kept.

(b) The correlation of a variable with a component is \(\sqrt{\lambda_k}\,u_{k,j}\). For mathematics, \(\sqrt{2.11}\times 0.557\approx 1.453\times 0.557\approx 0.81\) on the first axis and \(\sqrt{1.29}\times 0.435\approx 1.135\times 0.435\approx 0.49\) on the second. For French, \(1.453\times 0.435\approx 0.63\) and \(1.135\times(-0.557)\approx -0.63\).

(c) All subjects are positively correlated with the first axis: it is an axis of general level, which contrasts pupils who are good in all subjects with pupils in difficulty everywhere. The second axis contrasts the science subjects, on the positive side, with the literary subjects, on the negative side: it is an axis of profile, independent of the level.

(d) The pupil has a good general level and a rather literary profile: the marks are above average, especially in French and history. The track is added as a supplementary qualitative variable: it does not take part in the computation of the axes, but the barycentre of the pupils of each track is placed on the factor plane, which shows whether the tracks differ on the second axis.""")

ex('B.5.5', 'sujet de synthèse : lieu de résidence et mode de transport',
   r"""Une enquête croise le lieu de résidence de 200 actifs et leur mode de transport principal. En centre-ville : 40 à pied ou à vélo, 20 en transports en commun, 10 en voiture. En périphérie : 20, 30 et 20. En zone rurale : 10, 20 et 30.

(a) Calculer les effectifs théoriques sous l'indépendance, la statistique du \(\chi^2\) et conclure, sachant que le quantile d'ordre 95 % d'une loi \(\chi^2(4)\) vaut \(9{,}49\).

(b) Calculer l'inertie totale. Combien d'axes non triviaux l'AFC comporte-t-elle ? Les valeurs propres valent \(0{,}148\) et \(0{,}013\) : quelles parts d'inertie représentent-elles ?

(c) Sur le premier axe, les lieux de résidence ont pour coordonnées \(-0{,}48\), \(0{,}08\) et \(0{,}47\), et pour contributions 54 %, 2 % et 44 %. Interpréter l'axe. La périphérie, avec une qualité de représentation de \(0{,}21\) sur cet axe, est-elle bien décrite par lui ?

(d) Où se placeront, sur cet axe, les modes de transport ? Que conclure ?""",
   r"""(a) Les marges en ligne valent 70, 70 et 60 ; les marges en colonne, 70, 70 et 60. Les effectifs théoriques valent \(70\times 70/200=24{,}5\) pour les quatre cases des deux premières lignes et colonnes, \(70\times 60/200=21\) pour les cases qui croisent une des deux premières modalités avec la troisième, et \(60\times 60/200=18\) pour la dernière case. La statistique vaut :
\[\chi^2=\sum_{i,j}\dfrac{(n_{ij}-t_{ij})^2}{t_{ij}}\approx 32{,}3\]
Comme \(32{,}3>9{,}49\), on rejette l'indépendance entre le lieu de résidence et le mode de transport.

(b) L'inertie totale vaut \(\chi^2/n\approx 32{,}3/200\approx 0{,}162\). L'AFC a au plus \(\min(3,3)-1=2\) axes non triviaux. Leurs valeurs propres représentent \(0{,}148/0{,}162\approx 92\) % et 8 % de l'inertie : le premier axe résume presque toute la liaison.

(c) Le premier axe oppose le centre-ville, d'un côté, à la zone rurale, de l'autre, qui le construisent à eux deux ; la périphérie, proche de l'origine, a un comportement proche de la moyenne. C'est un gradient d'urbanisation. Avec une qualité de \(0{,}21\), la périphérie est mal représentée sur cet axe : son écart au profil moyen, faible, porte surtout sur le deuxième axe, où elle se distingue par un usage plus fréquent des transports en commun.

(d) Par les relations de transition, la marche et le vélo se placeront du côté du centre-ville, la voiture du côté de la zone rurale, et les transports en commun près de l'origine. L'AFC montre ainsi que le mode de transport suit la densité urbaine : plus la résidence est éloignée du centre, plus la voiture domine.""",
   'synthesis problem: place of residence and mode of transport',
   r"""A survey crosses the place of residence of 200 workers and their main mode of transport. In the city centre: 40 on foot or by bike, 20 by public transport, 10 by car. In the suburbs: 20, 30 and 20. In rural areas: 10, 20 and 30.

(a) Compute the expected counts under independence, the \(\chi^2\) statistic and conclude, given that the quantile of order 95 % of a \(\chi^2(4)\) distribution is \(9.49\).

(b) Compute the total inertia. How many non-trivial axes does the CA have? The eigenvalues are \(0.148\) and \(0.013\): what shares of inertia do they represent?

(c) On the first axis, the places of residence have coordinates \(-0.48\), \(0.08\) and \(0.47\), and contributions 54 %, 2 % and 44 %. Interpret the axis. Are the suburbs, with a quality of representation of \(0.21\) on this axis, well described by it?

(d) Where will the modes of transport lie on this axis? What can be concluded?""",
   r"""(a) The row margins are 70, 70 and 60; the column margins, 70, 70 and 60. The expected counts are \(70\times 70/200=24.5\) for the four cells of the first two rows and columns, \(70\times 60/200=21\) for the cells that cross one of the first two categories with the third, and \(60\times 60/200=18\) for the last cell. The statistic is:
\[\chi^2=\sum_{i,j}\dfrac{(n_{ij}-t_{ij})^2}{t_{ij}}\approx 32.3\]
Since \(32.3>9.49\), independence between place of residence and mode of transport is rejected.

(b) The total inertia is \(\chi^2/n\approx 32.3/200\approx 0.162\). The CA has at most \(\min(3,3)-1=2\) non-trivial axes. Their eigenvalues represent \(0.148/0.162\approx 92\) % and 8 % of the inertia: the first axis sums up almost all the association.

(c) The first axis contrasts the city centre, on one side, with rural areas, on the other, which together build it; the suburbs, close to the origin, behave close to the average. It is a gradient of urbanisation. With a quality of \(0.21\), the suburbs are poorly represented on this axis: their gap to the average profile, small, mainly lies on the second axis, where they stand out by a more frequent use of public transport.

(d) Through the transition formulas, walking and cycling will lie on the side of the city centre, the car on the side of rural areas, and public transport close to the origin. CA thus shows that the mode of transport follows urban density: the further the residence from the centre, the more the car dominates.""")

ex('B.6.5', 'sujet de synthèse : l’ACM d’un court questionnaire',
   r"""Un questionnaire compte \(s=3\) questions, à 2, 3 et 3 modalités, posées à 500 personnes.

(a) Combien de colonnes compte le tableau disjonctif complet ? Combien de valeurs propres non triviales l'ACM a-t-elle, et que vaut l'inertie totale ?

(b) Une modalité n'est choisie que par 5 % des répondants. Calculer sa distance au carré au barycentre, \((1-f_k)/f_k\), et son inertie, \((1-f_k)/s\). Quel problème pose-t-elle, et que faire ?

(c) Les valeurs propres valent \(0{,}62\), \(0{,}45\), \(0{,}30\), \(0{,}18\) et \(0{,}117\). Vérifier leur somme. Calculer les parts d'inertie brutes des deux premiers axes, puis les parts corrigées de Benzécri des axes qui dépassent \(1/s\).

(d) Sur le premier plan, les modalités dessinent un arc. Que peut-on en déduire ? Quelle méthode appliquer ensuite pour construire une typologie des répondants ?""",
   r"""(a) Le tableau disjonctif complet compte une colonne par modalité : \(J=2+3+3=8\) colonnes. L'ACM a \(J-s=5\) valeurs propres non triviales, et l'inertie totale vaut \(J/s-1=8/3-1\approx 1{,}667\), qui ne dépend que du codage.

(b) La distance au carré vaut \(0{,}95/0{,}05=19\), et l'inertie \(0{,}95/3\approx 0{,}32\), près d'un cinquième de l'inertie totale pour 5 % des répondants. Une modalité rare est rejetée loin du centre et risque de construire à elle seule un axe sans intérêt. On la regroupe avec une modalité voisine, ou l'on la traite en modalité supplémentaire.

(c) La somme vaut \(0{,}62+0{,}45+0{,}30+0{,}18+0{,}117\approx 1{,}667\), l'inertie totale. Les parts brutes valent \(0{,}62/1{,}667\approx 37\) % et \(0{,}45/1{,}667\approx 27\) %. Deux valeurs propres dépassent \(1/3\). Avec \((s/(s-1))^2=2{,}25\), les valeurs corrigées valent \(2{,}25\times(0{,}62-0{,}333)^2\approx 0{,}185\) et \(2{,}25\times(0{,}45-0{,}333)^2\approx 0{,}031\), soit des parts de 86 % et 14 % : le premier axe résume l'essentiel de la liaison.

(d) Un arc sur le premier plan, ou effet Guttman, signale souvent une structure unidimensionnelle : le deuxième axe n'est que la courbure du premier, et les réponses s'ordonnent selon une seule dimension. Pour construire une typologie, on applique une classification ascendante hiérarchique, avec le critère de Ward, sur les coordonnées des répondants sur les premiers axes : l'analyse factorielle débruite les données, la classification les résume en groupes.""",
   'synthesis problem: the MCA of a short questionnaire',
   r"""A questionnaire has \(s=3\) questions, with 2, 3 and 3 categories, asked to 500 people.

(a) How many columns does the complete disjunctive table have? How many non-trivial eigenvalues does the MCA have, and what is the total inertia?

(b) A category is chosen by only 5 % of respondents. Compute its squared distance to the barycentre, \((1-f_k)/f_k\), and its inertia, \((1-f_k)/s\). What problem does it raise, and what should be done?

(c) The eigenvalues are \(0.62\), \(0.45\), \(0.30\), \(0.18\) and \(0.117\). Check their sum. Compute the raw shares of inertia of the first two axes, then Benzécri's corrected shares of the axes that exceed \(1/s\).

(d) On the first plane, the categories draw an arch. What can be deduced? Which method should then be applied to build a typology of the respondents?""",
   r"""(a) The complete disjunctive table has one column per category: \(J=2+3+3=8\) columns. The MCA has \(J-s=5\) non-trivial eigenvalues, and the total inertia is \(J/s-1=8/3-1\approx 1.667\), which only depends on the coding.

(b) The squared distance is \(0.95/0.05=19\), and the inertia \(0.95/3\approx 0.32\), almost a fifth of the total inertia for 5 % of the respondents. A rare category is pushed far from the centre and may build on its own an uninteresting axis. It is merged with a neighbouring category, or treated as a supplementary category.

(c) The sum is \(0.62+0.45+0.30+0.18+0.117\approx 1.667\), the total inertia. The raw shares are \(0.62/1.667\approx 37\) % and \(0.45/1.667\approx 27\) %. Two eigenvalues exceed \(1/3\). With \((s/(s-1))^2=2.25\), the corrected values are \(2.25\times(0.62-0.333)^2\approx 0.185\) and \(2.25\times(0.45-0.333)^2\approx 0.031\), that is shares of 86 % and 14 %: the first axis sums up most of the association.

(d) An arch on the first plane, or Guttman effect, often signals a one-dimensional structure: the second axis is only the curvature of the first, and the answers are ordered along a single dimension. To build a typology, an agglomerative hierarchical clustering, with Ward's criterion, is applied to the coordinates of the respondents on the first axes: factor analysis denoises the data, clustering sums them up in groups.""")

ex('B.7.5', 'sujet de synthèse : former des groupes et les évaluer',
   r"""On dispose de six observations à une dimension : 1, 2, 3, 8, 9 et 10.

(a) Appliquer l'algorithme des \(k\)-means avec \(k=2\), en partant des centres 1 et 2, jusqu'à la stabilité.

(b) Calculer l'inertie totale, l'inertie intra-classes et l'inertie inter-classes de la partition obtenue, et vérifier le théorème de Huygens. Quelle part de l'inertie la partition explique-t-elle ?

(c) Calculer l'indice de silhouette de l'observation 3. Interpréter.

(d) Dans un autre domaine, 1 000 paniers d'achats contiennent du pain dans 400 cas, du beurre dans 200 cas et les deux dans 150 cas. Calculer le support, la confiance et le lift de la règle « pain \(\Rightarrow\) beurre ». Interpréter.""",
   r"""(a) Avec les centres 1 et 2, l'observation 1 rejoint le premier centre, et les observations 2 à 10, plus proches de 2, le second. Les nouveaux centres valent 1 et \((2+3+8+9+10)/5=6{,}4\). On réaffecte : 2 et 3 sont plus proches de 1 que de \(6{,}4\), et 8, 9 et 10 plus proches de \(6{,}4\). Les classes deviennent \(\{1,2,3\}\) et \(\{8,9,10\}\), de centres 2 et 9 ; une nouvelle affectation ne change rien : l'algorithme s'arrête.

(b) La moyenne générale vaut \(5{,}5\). L'inertie totale, en somme des carrés, vaut \(20{,}25+12{,}25+6{,}25+6{,}25+12{,}25+20{,}25=77{,}5\). L'inertie intra-classes vaut \((1+0+1)+(1+0+1)=4\), et l'inertie inter-classes \(3\times 3{,}5^2+3\times 3{,}5^2=73{,}5\). On vérifie que \(77{,}5=4+73{,}5\). La partition explique \(73{,}5/77{,}5\approx 95\) % de l'inertie.

(c) La distance moyenne de l'observation 3 à sa classe vaut \(a=(2+1)/2=1{,}5\), et sa distance moyenne à l'autre classe \(b=(5+6+7)/3=6\). La silhouette vaut \(s=(b-a)/\max(a,b)=4{,}5/6=0{,}75\) : l'observation est nettement plus proche de sa classe que de l'autre, elle est bien classée.

(d) Le support vaut \(150/1~000=0{,}15\) : 15 % des paniers contiennent les deux produits. La confiance vaut \(150/400=0{,}375\) : 37,5 % des paniers qui contiennent du pain contiennent aussi du beurre. Le lift rapporte cette confiance à la fréquence du beurre, \(0{,}2\) : il vaut \(1{,}875\). Acheter du pain multiplie presque par deux la probabilité d'acheter du beurre : la règle traduit une association réelle, utile pour placer les produits ou proposer des promotions croisées.""",
   'synthesis problem: forming groups and evaluating them',
   r"""Six one-dimensional observations are available: 1, 2, 3, 8, 9 and 10.

(a) Apply the \(k\)-means algorithm with \(k=2\), starting from the centres 1 and 2, until stability.

(b) Compute the total inertia, the within-cluster inertia and the between-cluster inertia of the partition obtained, and check Huygens’ theorem. Which share of the inertia does the partition explain?

(c) Compute the silhouette index of observation 3. Interpret.

(d) In another field, 1,000 shopping baskets contain bread in 400 cases, butter in 200 cases and both in 150 cases. Compute the support, the confidence and the lift of the rule “bread \(\Rightarrow\) butter”. Interpret.""",
   r"""(a) With the centres 1 and 2, observation 1 joins the first centre, and observations 2 to 10, closer to 2, the second. The new centres are 1 and \((2+3+8+9+10)/5=6.4\). Reassigning: 2 and 3 are closer to 1 than to \(6.4\), and 8, 9 and 10 closer to \(6.4\). The clusters become \(\{1,2,3\}\) and \(\{8,9,10\}\), with centres 2 and 9; a new assignment changes nothing: the algorithm stops.

(b) The overall mean is \(5.5\). The total inertia, as a sum of squares, is \(20.25+12.25+6.25+6.25+12.25+20.25=77.5\). The within-cluster inertia is \((1+0+1)+(1+0+1)=4\), and the between-cluster inertia \(3\times 3.5^2+3\times 3.5^2=73.5\). Indeed \(77.5=4+73.5\). The partition explains \(73.5/77.5\approx 95\) % of the inertia.

(c) The mean distance of observation 3 to its cluster is \(a=(2+1)/2=1.5\), and its mean distance to the other cluster \(b=(5+6+7)/3=6\). The silhouette is \(s=(b-a)/\max(a,b)=4.5/6=0.75\): the observation is clearly closer to its cluster than to the other, it is well classified.

(d) The support is \(150/1~000=0.15\): 15 % of the baskets contain both products. The confidence is \(150/400=0.375\): 37.5 % of the baskets that contain bread also contain butter. The lift divides this confidence by the frequency of butter, \(0.2\): it equals \(1.875\). Buying bread almost doubles the probability of buying butter: the rule expresses a real association, useful for placing products or offering cross promotions.""")

# ============================================================================================ économétrie appliquée
ex('A.5.4', 'sujet de synthèse : de l’importation des données au diagnostic',
   r"""Un étudiant étudie le nombre de médailles obtenues par 150 pays aux Jeux olympiques, à partir d'un fichier qui contient le pays, son PIB par habitant, sa population, son nombre de sportifs engagés et son niveau de développement (quatre catégories).

(a) Donner le type de chaque variable. Le fichier utilise le point-virgule comme séparateur et la virgule comme marque décimale : comment l'importer en R et en Python ?

(b) Le nombre de médailles est nul pour 68 % des pays et atteint 113 pour l'un d'eux. Quels graphiques choisir pour représenter sa distribution, et sa relation avec le nombre de sportifs ? Quelle transformation envisager ?

(c) L'étudiant obtient \(\widehat{M}=-1{,}2+0{,}09S\), où \(S\) est le nombre de sportifs, avec une erreur-type de \(0{,}005\) pour la pente. Interpréter la pente et tester sa nullité. Quelle prédiction le modèle donne-t-il pour un pays qui engage 5 sportifs ?

(d) Le test de White donne une \(p\)-value de \(0{,}001\), le test de Shapiro-Wilk de \(0{,}0001\). Conclure et proposer une amélioration.""",
   r"""(a) Le pays est une variable qualitative, un identifiant. Le PIB par habitant et la population sont quantitatives continues ; le nombre de sportifs et le nombre de médailles, quantitatives discrètes, des comptages ; le niveau de développement, qualitative ordinale. En R, on utilise \texttt{read.csv2}, dont le séparateur par défaut est le point-virgule et la marque décimale la virgule ; en Python, \texttt{pd.read\_csv} avec les arguments \texttt{sep=";"} et \texttt{decimal=","}.

(b) Pour la distribution, très asymétrique, un histogramme, complété d'une boîte à moustaches ; pour la relation, un nuage de points du nombre de médailles en fonction du nombre de sportifs, avec la droite de régression. On envisage la transformation \(\log(1+M)\), qui étale les petites valeurs et rapproche les grandes, en ajoutant 1 parce que de nombreux pays n'ont aucune médaille.

(c) Un sportif de plus est associé, en moyenne, à \(0{,}09\) médaille de plus, soit environ une médaille pour onze sportifs. La statistique de Student vaut \(0{,}09/0{,}005=18\) : la pente est très significative. Pour \(S=5\), le modèle prédit \(-1{,}2+0{,}45=-0{,}75\) médaille, une valeur impossible : le modèle linéaire décrit mal les petits pays.

(d) Les deux \(p\)-values sont très faibles : on rejette l'homoscédasticité et la normalité des perturbations. Les estimations restent sans biais si le modèle est bien spécifié, mais les erreurs-types usuelles sont fausses. On utilise des erreurs-types robustes, et l'on reconsidère la spécification : une régression de \(\log(1+M)\), ou un modèle de comptage comme la régression de Poisson, respecte la nature du nombre de médailles et évite les prédictions négatives.""",
   'synthesis problem: from importing the data to the diagnosis',
   r"""A student studies the number of medals obtained by 150 countries at the Olympic Games, from a file that contains the country, its GDP per capita, its population, its number of athletes entered and its level of development (four categories).

(a) Give the type of each variable. The file uses the semicolon as separator and the comma as decimal mark: how should it be imported in R and in Python?

(b) The number of medals is zero for 68 % of the countries and reaches 113 for one of them. Which graphs should be chosen to represent its distribution, and its relationship with the number of athletes? Which transformation should be considered?

(c) The student obtains \(\widehat{M}=-1.2+0.09S\), where \(S\) is the number of athletes, with a standard error of \(0.005\) for the slope. Interpret the slope and test its nullity. What prediction does the model give for a country that enters 5 athletes?

(d) The White test gives a \(p\)-value of \(0.001\), the Shapiro-Wilk test of \(0.0001\). Conclude and suggest an improvement.""",
   r"""(a) The country is a qualitative variable, an identifier. GDP per capita and population are continuous quantitative variables; the number of athletes and the number of medals, discrete quantitative variables, counts; the level of development, an ordinal qualitative variable. In R, \texttt{read.csv2} is used, whose default separator is the semicolon and decimal mark the comma; in Python, \texttt{pd.read\_csv} with the arguments \texttt{sep=";"} and \texttt{decimal=","}.

(b) For the distribution, very skewed, a histogram, completed by a box plot; for the relationship, a scatter plot of the number of medals against the number of athletes, with the regression line. The transformation \(\log(1+M)\) is considered, which spreads out small values and brings large ones closer, adding 1 because many countries have no medal.

(c) One more athlete is associated, on average, with \(0.09\) more medals, that is about one medal for eleven athletes. The Student statistic is \(0.09/0.005=18\): the slope is highly significant. For \(S=5\), the model predicts \(-1.2+0.45=-0.75\) medal, an impossible value: the linear model describes small countries poorly.

(d) Both \(p\)-values are very small: homoskedasticity and normality of the disturbances are rejected. The estimates remain unbiased if the model is well specified, but the usual standard errors are wrong. Robust standard errors are used, and the specification is reconsidered: a regression of \(\log(1+M)\), or a count model such as the Poisson regression, respects the nature of the number of medals and avoids negative predictions.""")

ex('B.9.4', 'sujet de synthèse : indicateurs, frais et évaluation d’une stratégie',
   r"""(a) Sur les 20 dernières séances, la moyenne mobile d'un cours vaut 100 et son écart-type \(2{,}5\). Calculer les bandes de Bollinger à deux écarts-types. Le cours clôture à 106 : que signale cette position ?

(b) Sur 14 séances, la hausse moyenne vaut \(1{,}2\) et la baisse moyenne \(0{,}8\). Calculer le RSI, \(100-100/(1+\text{RS})\), avec \(\text{RS}\) le rapport de la hausse moyenne à la baisse moyenne. Interpréter.

(c) Une stratégie a un rendement brut de 12 % par an et effectue 200 transactions par an, chacune coûtant \(0{,}1\) % en frais. Calculer son rendement net. Qu'en conclure ?

(d) Une autre stratégie a un rendement annuel moyen de 8 %, une volatilité de 16 % et un taux sans risque de 2 %. Calculer son ratio de Sharpe. Sa valeur est passée de 100 à 130, puis est tombée à 91, avant de remonter à 120 : calculer la perte maximale. Pourquoi faut-il évaluer une stratégie sur une période qui n'a pas servi à la régler ?""",
   r"""(a) Les bandes valent \(100\pm 2\times 2{,}5\), soit 95 et 105. Un cours de 106 est au-dessus de la bande supérieure : il est exceptionnellement élevé par rapport à sa moyenne récente. Selon la lecture adoptée, c'est le signe d'une tendance haussière forte ou d'un excès susceptible de se corriger ; l'indicateur seul ne tranche pas.

(b) On a \(\text{RS}=1{,}2/0{,}8=1{,}5\), d'où \(\text{RSI}=100-100/2{,}5=60\). La valeur est entre 30 et 70 : le marché n'est ni suracheté ni survendu, avec une légère dominante haussière.

(c) Les frais coûtent \(200\times 0{,}1=20\) points de rendement par an : le rendement net vaut \(12-20=-8\) %. Une stratégie rentable avant frais devient perdante : les frais doivent être intégrés au test de toute stratégie, et ils pénalisent d'abord les stratégies qui échangent beaucoup.

(d) Le ratio de Sharpe vaut \((8-2)/16=0{,}375\). La perte maximale se mesure du plus haut au plus bas qui le suit : \((91-130)/130=-30\) %. Régler les paramètres d'une stratégie sur une période puis l'évaluer sur la même période revient à l'ajuster au hasard de cette période : la performance mesurée est trop optimiste. On réserve donc une période de test, jamais utilisée pour le réglage, qui seule mesure ce que la stratégie aurait donné sur des données nouvelles.""",
   'synthesis problem: indicators, fees and evaluation of a strategy',
   r"""(a) Over the last 20 sessions, the moving average of a price is 100 and its standard deviation \(2.5\). Compute the Bollinger bands at two standard deviations. The price closes at 106: what does this position signal?

(b) Over 14 sessions, the average gain is \(1.2\) and the average loss \(0.8\). Compute the RSI, \(100-100/(1+\text{RS})\), with \(\text{RS}\) the ratio of the average gain to the average loss. Interpret.

(c) A strategy has a gross return of 12 % a year and carries out 200 trades a year, each costing \(0.1\) % in fees. Compute its net return. What can be concluded?

(d) Another strategy has an average annual return of 8 %, a volatility of 16 % and a risk-free rate of 2 %. Compute its Sharpe ratio. Its value went from 100 to 130, then fell to 91, before rising back to 120: compute the maximum drawdown. Why must a strategy be evaluated on a period that was not used to tune it?""",
   r"""(a) The bands are \(100\pm 2\times 2.5\), that is 95 and 105. A price of 106 is above the upper band: it is exceptionally high compared with its recent average. Depending on the reading adopted, it is the sign of a strong upward trend or of an excess likely to correct; the indicator alone does not decide.

(b) We have \(\text{RS}=1.2/0.8=1.5\), hence \(\text{RSI}=100-100/2.5=60\). The value is between 30 and 70: the market is neither overbought nor oversold, with a slight upward tendency.

(c) Fees cost \(200\times 0.1=20\) points of return a year: the net return is \(12-20=-8\) %. A strategy profitable before fees becomes a losing one: fees must be built into the test of any strategy, and they penalise first the strategies that trade a lot.

(d) The Sharpe ratio is \((8-2)/16=0.375\). The maximum drawdown is measured from the peak to the trough that follows it: \((91-130)/130=-30\) %. Tuning the parameters of a strategy on a period and then evaluating it on the same period amounts to fitting it to the chance of that period: the measured performance is too optimistic. A test period, never used for tuning, is therefore set aside, which alone measures what the strategy would have given on new data.""")

ex('EA.3.5', 'sujet de synthèse : évaluer une réforme avec un panel',
   r"""On évalue une réforme du temps de travail adoptée par certaines régions, à l'aide d'un panel de 40 régions observées pendant 10 ans.

(a) Le modèle à effets fixes donne un effet de \(-0{,}5\), d'erreur-type \(0{,}15\) ; le modèle à effets aléatoires, \(-0{,}2\), d'erreur-type \(0{,}10\). Calculer la statistique de Hausman et conclure, sachant que le quantile d'ordre 95 % d'une loi \(\chi^2(1)\) vaut \(3{,}84\).

(b) On compare les régions qui adoptent la réforme en 2018 aux autres : le résultat moyen passe de 50 à 54 dans les premières, de 48 à 50 dans les secondes. Calculer l'estimateur des doubles différences. Quelle hypothèse exige-t-il ?

(c) Une étude d'événement donne des coefficients de \(0{,}1\), \(-0{,}2\) et \(0{,}1\) pour les trois années qui précèdent la réforme, avec des erreurs-types de \(0{,}3\). Que montrent-ils ?

(d) En réalité, les régions ont adopté la réforme à des dates différentes, de 2016 à 2020. Pourquoi le modèle à double effet fixe peut-il alors être trompeur, et que faire ?""",
   r"""(a) On a :
\[H=\dfrac{(-0{,}5+0{,}2)^2}{0{,}15^2-0{,}10^2}=\dfrac{0{,}09}{0{,}0125}=7{,}2\]
Comme \(7{,}2>3{,}84\), on rejette l'hypothèse que l'effet régional n'est pas corrélé aux régresseurs : seul l'estimateur à effets fixes est convergent, et on le retient.

(b) L'estimateur vaut \((54-50)-(50-48)=4-2=2\). Il suppose que, sans la réforme, les régions qui l'ont adoptée auraient évolué comme les autres : c'est l'hypothèse de tendances parallèles.

(c) Les coefficients antérieurs à la réforme sont petits et non significatifs, puisqu'ils sont tous inférieurs à leur erreur-type en valeur absolue : avant la réforme, les deux groupes de régions suivaient des évolutions semblables. Cela rend l'hypothèse de tendances parallèles crédible, sans la démontrer pour la période qui suit.

(d) Avec des adoptions échelonnées, le modèle à double effet fixe compare aussi des régions déjà traitées à des régions traitées plus tard, ce qui revient à utiliser des unités traitées comme contrôles. Si l'effet de la réforme évolue avec le temps, ces comparaisons sont biaisées, et l'estimation globale peut avoir des poids négatifs, voire un signe trompeur. On utilise alors des estimateurs robustes, comme celui de Callaway et Sant'Anna, qui comparent chaque cohorte à des régions pas encore ou jamais traitées, puis agrègent les effets obtenus.""",
   'synthesis problem: evaluating a reform with a panel',
   r"""A reform of working time adopted by some regions is evaluated with a panel of 40 regions observed over 10 years.

(a) The fixed effects model gives an effect of \(-0.5\), with standard error \(0.15\); the random effects model, \(-0.2\), with standard error \(0.10\). Compute the Hausman statistic and conclude, given that the quantile of order 95 % of a \(\chi^2(1)\) distribution is \(3.84\).

(b) The regions that adopt the reform in 2018 are compared with the others: the mean outcome goes from 50 to 54 in the former, from 48 to 50 in the latter. Compute the difference-in-differences estimator. Which assumption does it require?

(c) An event study gives coefficients of \(0.1\), \(-0.2\) and \(0.1\) for the three years before the reform, with standard errors of \(0.3\). What do they show?

(d) In reality, the regions adopted the reform at different dates, from 2016 to 2020. Why can the two-way fixed effects model then be misleading, and what should be done?""",
   r"""(a) We have:
\[H=\dfrac{(-0.5+0.2)^2}{0.15^2-0.10^2}=\dfrac{0.09}{0.0125}=7.2\]
Since \(7.2>3.84\), the hypothesis that the regional effect is uncorrelated with the regressors is rejected: only the fixed effects estimator is consistent, and it is kept.

(b) The estimator is \((54-50)-(50-48)=4-2=2\). It assumes that, without the reform, the regions that adopted it would have changed like the others: this is the parallel trends assumption.

(c) The coefficients before the reform are small and not significant, since they are all below their standard error in absolute value: before the reform, the two groups of regions followed similar paths. This makes the parallel trends assumption credible, without proving it for the period that follows.

(d) With staggered adoptions, the two-way fixed effects model also compares regions already treated with regions treated later, which amounts to using treated units as controls. If the effect of the reform changes over time, these comparisons are biased, and the overall estimate can have negative weights, even a misleading sign. Robust estimators are then used, such as that of Callaway and Sant'Anna, which compare each cohort with regions not yet or never treated, then aggregate the effects obtained.""")

ex('EA.4.5', 'sujet de synthèse : choisir et appliquer une méthode d’évaluation',
   r"""(a) Pour chacune des situations suivantes, proposer une méthode d'évaluation : une aide versée aux entreprises de moins de 50 salariés ; une loterie qui attribue des places en internat ; une politique adoptée par une seule région, comparée à vingt autres ; un programme suivi volontairement, avec un riche ensemble de caractéristiques observées ; une réforme appliquée à certaines communes à partir d'une date donnée.

(b) Une bourse est attribuée au-dessus d'une note de 14, mais tous les éligibles ne la demandent pas : la probabilité de recevoir la bourse passe de 0 à \(0{,}4\) au seuil, et le taux de réussite de \(0{,}30\) à \(0{,}36\). Estimer l'effet de la bourse. Pour qui est-il identifié ?

(c) Pour chaque méthode de la question (a), énoncer l'hypothèse principale qui la rend valide.

(d) Pourquoi l'expérience aléatoire est-elle la référence, et pourquoi n'est-elle pas toujours possible ?""",
   r"""(a) L'aide aux entreprises de moins de 50 salariés appelle une régression sur discontinuité, autour du seuil de 50. La loterie fournit une expérience aléatoire, ou un instrument si tous les gagnants n'entrent pas à l'internat. La politique d'une seule région appelle un contrôle synthétique. Le programme volontaire avec de nombreuses caractéristiques observées appelle un appariement ou une pondération sur le score de propension. La réforme appliquée à certaines communes à partir d'une date appelle les doubles différences.

(b) La discontinuité est floue : on divise le saut du résultat par le saut de la probabilité de traitement, \((0{,}36-0{,}30)/0{,}4=0{,}15\). La bourse augmenterait le taux de réussite de 15 points pour les étudiants situés près du seuil qui la demandent parce qu'ils y sont éligibles, les complieurs : c'est un effet local.

(c) La régression sur discontinuité suppose que les caractéristiques des entreprises varient continûment au seuil, sans manipulation de l'effectif. L'instrument suppose que la loterie n'agit sur le résultat qu'à travers l'internat. Le contrôle synthétique suppose que la combinaison des régions témoins reproduit ce qu'aurait été la région traitée sans la politique. Le score de propension suppose l'absence de facteur de confusion inobservé. Les doubles différences supposent des tendances parallèles.

(d) Le tirage au sort rend les groupes comparables en moyenne sur toutes les caractéristiques, observées ou non : la différence des moyennes estime l'effet sans hypothèse supplémentaire. Il n'est pas toujours possible pour des raisons éthiques, comme refuser un traitement efficace, juridiques, comme l'égalité devant la loi, ou pratiques, comme une réforme déjà adoptée. Les méthodes quasi expérimentales cherchent alors une source de variation qui s'en rapproche.""",
   'synthesis problem: choosing and applying an evaluation method',
   r"""(a) For each of the following situations, suggest an evaluation method: an aid paid to firms with fewer than 50 employees; a lottery that allocates places in boarding schools; a policy adopted by a single region, compared with twenty others; a programme followed voluntarily, with a rich set of observed characteristics; a reform applied to some municipalities from a given date.

(b) A scholarship is granted above a mark of 14, but not all eligible students apply for it: the probability of receiving the scholarship jumps from 0 to \(0.4\) at the threshold, and the success rate from \(0.30\) to \(0.36\). Estimate the effect of the scholarship. For whom is it identified?

(c) For each method of question (a), state the main assumption that makes it valid.

(d) Why is the random experiment the reference, and why is it not always possible?""",
   r"""(a) The aid to firms with fewer than 50 employees calls for a regression discontinuity, around the threshold of 50. The lottery provides a random experiment, or an instrument if not all winners enter the boarding school. The policy of a single region calls for a synthetic control. The voluntary programme with many observed characteristics calls for matching or weighting on the propensity score. The reform applied to some municipalities from a given date calls for differences in differences.

(b) The discontinuity is fuzzy: the jump in the outcome is divided by the jump in the probability of treatment, \((0.36-0.30)/0.4=0.15\). The scholarship would raise the success rate by 15 points for the students near the threshold who apply for it because they are eligible, the compliers: it is a local effect.

(c) The regression discontinuity assumes that the characteristics of the firms vary continuously at the threshold, with no manipulation of the workforce. The instrument assumes that the lottery only acts on the outcome through the boarding school. The synthetic control assumes that the combination of control regions reproduces what the treated region would have been without the policy. The propensity score assumes the absence of an unobserved confounding factor. Differences in differences assume parallel trends.

(d) Random assignment makes the groups comparable on average on all characteristics, observed or not: the difference in means estimates the effect without further assumption. It is not always possible for ethical reasons, such as refusing an effective treatment, legal ones, such as equality before the law, or practical ones, such as a reform already adopted. Quasi-experimental methods then look for a source of variation that comes close to it.""")


ex('EA.5.5', 'sujet de synthèse : construire une base de prix immobiliers',
   r"""On veut étudier le prix des appartements dans une grande ville à partir des données publiques, et le relier à leur performance énergétique.

(a) Énumérer les sources à mobiliser, la manière d'y accéder sans compte et la principale précaution propre à chacune.

(b) Le fichier national des ventes de 2025 compte une ligne par local et par parcelle. Écrire en quelques lignes les règles qui permettent d'obtenir une ligne par vente d'un seul appartement, et dire pourquoi on ne peut pas sommer les valeurs foncières.

(c) Après nettoyage, on obtient 9 812 ventes et un prix médian de 4 150 euros par mètre carré, alors que les statistiques DVF publiées donnent 4 300 euros pour la commune sur une période plus longue. Faut-il s'inquiéter ? Quel écart aurait signalé une erreur ?

(d) L'indice Notaires-INSEE de la France métropolitaine passe de 126,8 au troisième trimestre de 2025 à 125,4 au troisième trimestre de 2026, valeur provisoire. Calculer le glissement annuel et dire comment le citer.

(e) Quelles informations l'étude doit-elle mentionner pour être reproductible ?""",
   r"""(a) Les ventes viennent des demandes de valeurs foncières, dont on obtient le fichier annuel par l'API du catalogue de data.gouv.fr ; une vente y occupe plusieurs lignes, et les données personnelles interdisent de publier des ventes individuelles. Les diagnostics de performance énergétique viennent de l'API de l'ADEME ; la base n'est pas représentative du parc, et l'appariement avec les ventes passe par l'adresse géocodée ou par la BDNB, interrogeable par son API ouverte dans la limite de 10 000 appels par mois. L'indice Notaires-INSEE, lu par la grammaire SDMX de l'INSEE, sert de référence pour l'évolution des prix ; sa dernière valeur est provisoire. Les statistiques DVF d'Etalab, interrogées par l'API tabulaire de data.gouv.fr, servent de point de contrôle.

(b) On garde les mutations de nature « Vente » de la commune ; on compte par mutation les locaux principaux (appartements, maisons, locaux commerciaux) et l'on ne garde que les mutations d'un seul appartement ; on supprime les lignes répétées d'une même mutation ; on écarte les surfaces de moins de 9 mètres carrés et les prix au mètre carré hors d'un intervalle plausible. La valeur foncière est le prix total de la mutation, répété sur chacune de ses lignes : la sommer compterait une même vente plusieurs fois.

(c) L'écart relatif vaut \(4\,150/4\,300-1\approx -3{,}5~\%\). Il s'explique par la différence de période, l'évolution des prix et les règles de nettoyage, qui ne sont pas exactement celles d'Etalab : il n'y a pas lieu de s'inquiéter. Un écart de plusieurs milliers d'euros par mètre carré, ou un prix médian double, aurait signalé une erreur, le plus souvent une valeur foncière divisée par la surface d'une seule ligne d'une vente multiple.

(d) Le glissement annuel vaut :
\[\dfrac{125{,}4}{126{,}8}-1\approx -1{,}1~\%\]
On le cite comme un résultat provisoire, avec la date de l'extraction, puisque la dernière valeur sera révisée.

(e) L'étude mentionne les producteurs et les jeux utilisés, leur licence, les dates d'extraction, les requêtes ou les programmes, les règles de nettoyage et le nombre d'observations à chaque étape ; elle conserve une copie des données brutes, puisque les sources sont mises à jour et parfois réorganisées.""",
   'synthesis problem: building a database of property prices',
   r"""One wants to study the price of flats in a large city from public data, and to relate it to their energy performance.

(a) List the sources to be used, how to access them without an account and the main precaution specific to each.

(b) The national file of 2025 sales has one row per premises and per plot. Write in a few lines the rules that give one row per sale of a single flat, and say why property values cannot be summed.

(c) After cleaning, 9,812 sales and a median price of 4,150 euros per square metre are obtained, whereas the published DVF statistics give 4,300 euros for the municipality over a longer period. Should one worry? What gap would have signalled an error?

(d) The Notaires-INSEE index for metropolitan France goes from 126.8 in the third quarter of 2025 to 125.4 in the third quarter of 2026, a provisional value. Compute the year-on-year change and say how to cite it.

(e) What information must the study mention to be reproducible?""",
   r"""(a) Sales come from the property transaction records (DVF), whose annual file is obtained through the data.gouv.fr catalogue API; a sale takes several rows, and personal data rules forbid publishing individual sales. Energy performance diagnoses come from ADEME's API; the database is not representative of the stock, and matching with sales goes through the geocoded address or through the BDNB, which can be queried with its open API within a limit of 10,000 calls per month. The Notaires-INSEE index, read with INSEE's SDMX grammar, serves as the reference for price changes; its last value is provisional. Etalab's DVF statistics, queried with the data.gouv.fr tabular API, serve as a check point.

(b) Transactions of nature “Vente” in the municipality are kept; the main premises (flats, houses, commercial premises) are counted per transaction and only transactions of a single flat are kept; repeated rows of a same transaction are removed; areas under 9 square metres and prices per square metre outside a plausible interval are excluded. The property value is the total price of the transaction, repeated on each of its rows: summing it would count the same sale several times.

(c) The relative gap is \(4\,150/4\,300-1\approx -3{,}5~\%\). It is explained by the difference in period, the change in prices and the cleaning rules, which are not exactly Etalab's: there is no cause for concern. A gap of several thousand euros per square metre, or a doubled median price, would have signalled an error, most often a property value divided by the area of a single row of a multiple sale.

(d) The year-on-year change is:
\[\dfrac{125{,}4}{126{,}8}-1\approx -1{,}1~\%\]
It is cited as a provisional result, with the extraction date, since the last value will be revised.

(e) The study mentions the producers and datasets used, their licence, the extraction dates, the requests or programs, the cleaning rules and the number of observations at each step; it keeps a copy of the raw data, since the sources are updated and sometimes reorganised.""")

# ============================================================ intelligence artificielle, chapitre 6 : l'IA responsable
ex('IAR.4', 'sujet de synthèse : un score de crédit face au droit',
   r"""Une jeune entreprise de 40 salariés, qui réalise 12 millions d'euros de chiffre d'affaires, développe un modèle d'évaluation de la solvabilité des particuliers et le vend à des banques de l'Union, qui l'utilisent pour accorder ou refuser des crédits à la consommation.

(a) Qualifier le système au regard du règlement sur l'IA : niveau de risque, rôle de l'entreprise et des banques, date d'application des obligations correspondantes.

(b) Sur un échantillon de validation, le groupe A compte 500 demandeurs, dont 400 ont remboursé ; le modèle en accepte 300, dont 280 ont remboursé. Le groupe B compte 300 demandeurs, dont 200 ont remboursé ; le modèle en accepte 120, dont 110 ont remboursé. Calculer le ratio d'impact disparate, les taux de vrais positifs et les valeurs prédictives positives des deux groupes, et commenter.

(c) Quels droits un demandeur refusé tire-t-il du RGPD et du règlement sur l'IA ? Quelle analyse la banque doit-elle conduire avant d'utiliser le système ?

(d) Calculer le plafond de l'amende qu'encourrait l'entreprise pour un manquement à ses obligations de fournisseur.""",
   r"""(a) L'évaluation de la solvabilité des personnes physiques figure à l'annexe III (accès aux services privés essentiels) : le système est à haut risque, et la dérogation de l'article 6, paragraphe 3, est exclue puisqu'il profile les demandeurs. L'entreprise, qui le développe et le commercialise sous son nom, est fournisseur : gestion des risques et de la qualité, gouvernance des données et analyse des biais, documentation, journalisation, contrôle humain, robustesse, évaluation de conformité, marquage CE et enregistrement. Les banques sont déployeurs. Ces obligations s'appliquent à compter du 2 décembre 2027.

(b) Les taux d'acceptation valent \(300/500=0{,}6\) et \(120/300=0{,}4\), d'où un ratio d'impact disparate de \(0{,}4/0{,}6\approx 0{,}67\), inférieur à 0,8. Les taux de vrais positifs valent \(280/400=0{,}7\) et \(110/200=0{,}55\) ; les valeurs prédictives positives \(280/300\approx 0{,}93\) et \(110/120\approx 0{,}92\). La parité prédictive est à peu près respectée, mais un bon payeur du groupe B a nettement moins de chances d'obtenir un crédit qu'un bon payeur du groupe A : l'égalité des chances n'est pas satisfaite. Le fournisseur doit rechercher la cause (variable de substitution, sous-représentation du groupe B), corriger et documenter l'arbitrage retenu.

(c) Si la banque s'appuie de manière déterminante sur le score, le refus est une décision automatisée au sens de l'article 22 du RGPD (arrêt SCHUFA) : le demandeur a droit à une intervention humaine, à exprimer son point de vue et à contester, ainsi qu'à une explication intelligible de la logique appliquée (arrêt Dun \& Bradstreet), le secret des affaires ne justifiant pas un refus pur et simple. Le règlement sur l'IA lui donne en outre le droit d'être informé et d'obtenir une explication claire du rôle du système dans la décision. Avant la première utilisation, la banque réalise une analyse d'impact sur les droits fondamentaux (article 27, qui vise expressément l'évaluation du crédit) et une analyse d'impact relative à la protection des données.

(d) L'entreprise est une PME : on retient le moins élevé de 15 millions d'euros et de 3 % du chiffre d'affaires, soit \(\min(15;\,0{,}03\times 12)=0{,}36\) million d'euros. Pour une pratique interdite, le plafond serait \(\min(35;\,0{,}07\times 12)=0{,}84\) million d'euros.""",
   'synthesis problem: a credit score and the law',
   r"""A young company with 40 employees and a turnover of 12 million euros develops a model for assessing the creditworthiness of individuals and sells it to banks in the Union, which use it to grant or refuse consumer loans.

(a) Qualify the system under the AI regulation: risk level, role of the company and of the banks, date of application of the corresponding obligations.

(b) In a validation sample, group A has 500 applicants, 400 of whom repaid; the model accepts 300 of them, 280 of whom repaid. Group B has 300 applicants, 200 of whom repaid; the model accepts 120 of them, 110 of whom repaid. Compute the disparate impact ratio, the true positive rates and the positive predictive values of both groups, and comment.

(c) What rights does a refused applicant derive from the GDPR and the AI regulation? What assessment must the bank carry out before using the system?

(d) Compute the cap on the fine the company would face for a breach of its obligations as a provider.""",
   r"""(a) Creditworthiness assessment of natural persons is listed in Annex III (access to essential private services): the system is high-risk, and the derogation of Article 6, paragraph 3, is excluded since it profiles applicants. The company, which develops it and markets it under its own name, is the provider: risk and quality management, data governance and bias analysis, documentation, logging, human oversight, robustness, conformity assessment, CE marking and registration. The banks are deployers. These obligations apply from 2 December 2027.

(b) The acceptance rates are \(300/500=0.6\) and \(120/300=0.4\), hence a disparate impact ratio of \(0.4/0.6\approx 0.67\), below 0.8. The true positive rates are \(280/400=0.7\) and \(110/200=0.55\); the positive predictive values \(280/300\approx 0.93\) and \(110/120\approx 0.92\). Predictive parity is roughly met, but a good payer in group B has a markedly lower chance of obtaining credit than a good payer in group A: equal opportunity is not satisfied. The provider must look for the cause (proxy, under-representation of group B), correct it and document the trade-off chosen.

(c) If the bank draws strongly on the score, the refusal is an automated decision within the meaning of Article 22 of the GDPR (SCHUFA judgment): the applicant is entitled to human intervention, to express their point of view and to contest, as well as to an intelligible explanation of the logic applied (Dun \& Bradstreet judgment), trade secrets not justifying an outright refusal. The AI regulation also gives them the right to be informed and to obtain a clear explanation of the role of the system in the decision. Before first use, the bank carries out a fundamental rights impact assessment (Article 27, which expressly covers credit assessment) and a data protection impact assessment.

(d) The company is an SME: the lower of 15 million euros and 3% of turnover is used, that is \(\min(15;\,0.03\times 12)=0.36\) million euros. For a prohibited practice, the cap would be \(\min(35;\,0.07\times 12)=0.84\) million euros.""")
