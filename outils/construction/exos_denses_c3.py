"""Second exercice corrigé des pages du chapitre 3 d'économétrie (décembre 2026). Le jeu de données (N) sert de fil
rouge : six observations de deux régresseurs centrés, X1 = (-2, -1, 0, 0, 1, 2), X2 = (-1, -1, 0, 1, 0, 1), et
Y = (7, 6, 11, 11, 10, 15) ; on trouve b = (10, 1, 2), des résidus (1, -1, 1, -1, -1, 1), SCR = 6 et une variance
estimée des perturbations égale à 2."""
from exos_denses import ex

N_FR = (r"On considère le jeu de données (N) : six observations de deux régresseurs centrés et d'une variable \(Y\), avec "
        r"\(\textbf{X}_1=(-2,-1,0,0,1,2)^T\), \(\textbf{X}_2=(-1,-1,0,1,0,1)^T\) et \(\textbf{Y}=(7,6,11,11,10,15)^T\). On étudie "
        r"le modèle \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) sous les hypothèses de Gauss-Markov.")
N_EN = (r"Consider the data set (N): six observations of two centred regressors and of a variable \(Y\), with "
        r"\(\textbf{X}_1=(-2,-1,0,0,1,2)^T\), \(\textbf{X}_2=(-1,-1,0,1,0,1)^T\) and \(\textbf{Y}=(7,6,11,11,10,15)^T\). The model "
        r"\(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) is studied under the Gauss-Markov assumptions.")
N_RES_FR = r" Les moindres carrés donnent \(\widehat{\textbf{b}}=(10,1,2)^T\) et les résidus \(\widehat{\textbf{u}}=(1,-1,1,-1,-1,1)^T\)."
N_RES_EN = r" Least squares give \(\widehat{\textbf{b}}=(10,1,2)^T\) and the residuals \(\widehat{\textbf{u}}=(1,-1,1,-1,-1,1)^T\)."
INV_FR = (r" On admet que :" + "\n"
          r"\[\left(\textbf{X}^T\textbf{X}\right)^{-1}=\begin{pmatrix}1/6&0&0\\0&4/15&-1/3\\0&-1/3&2/3\end{pmatrix}\]")
INV_EN = (r" It is admitted that:" + "\n"
          r"\[\left(\textbf{X}^T\textbf{X}\right)^{-1}=\begin{pmatrix}1/6&0&0\\0&4/15&-1/3\\0&-1/3&2/3\end{pmatrix}\]")

# ---------------------------------------------------------------------------------------------- 3.1.1
ex('3.1.1', 'le biais d’omission sur le jeu de données (N)',
   N_FR + N_RES_FR + r"""

(a) Calculer la pente \(\widetilde{b}_1\) de la régression de \(\textbf{Y}\) sur \(\textbf{X}_1\) seul, avec constante.

(b) Calculer la pente \(\widehat{\delta}\) de la régression de \(\textbf{X}_2\) sur \(\textbf{X}_1\), puis vérifier que \(\widetilde{b}_1=\widehat{b}_1+\widehat{b}_2\widehat{\delta}\). Que vaut la constante de la régression simple ?

(c) On imagine que \(Y\) est un salaire, \(X_1\) le nombre d'années d'études et \(X_2\) une aptitude non observée, corrélée positivement avec les études. Dans quel sens l'omission de l'aptitude biaise-t-elle l'effet estimé des études ?""",
   r"""(a) Les deux régresseurs sont centrés et \(\overline{\textbf{Y}}=60/6=10\). La pente de la régression simple vaut \(\sum_iX_{1,i}(Y_i-10)/\sum_iX_{1,i}^2\). Les écarts de \(\textbf{Y}\) à sa moyenne valent \((-3,-4,1,1,0,5)\), d'où \(\sum_iX_{1,i}(Y_i-10)=6+4+0+0+0+10=20\), et \(\sum_iX_{1,i}^2=10\). Ainsi, \(\widetilde{b}_1=20/10=2\), le double de l'effet estimé dans la régression multiple.

(b) Par le même calcul, \(\widehat{\delta}=\sum_iX_{1,i}X_{2,i}/\sum_iX_{1,i}^2=(2+1+0+0+0+2)/10=0{,}5\). On vérifie que \(\widehat{b}_1+\widehat{b}_2\widehat{\delta}=1+2\times 0{,}5=2=\widetilde{b}_1\) : la régression simple attribue à \(X_1\) son propre effet, plus l'effet de \(X_2\) multiplié par la part de \(X_2\) qui accompagne \(X_1\). La constante de la régression simple vaut \(\overline{\textbf{Y}}-\widetilde{b}_1\overline{\textbf{X}}_1=10\), égale à \(\widehat{b}_0\) : comme les deux régresseurs sont centrés, l'omission ne biaise pas la constante.

(c) Le biais vaut \(b_2\delta\), où \(b_2\) est l'effet de l'aptitude sur le salaire et \(\delta\) la pente de la régression de l'aptitude sur les études. Les deux sont positifs : l'aptitude augmente le salaire, et les individus les plus aptes font en moyenne plus d'études. La régression du salaire sur les études seules surestime donc le rendement des études : elle lui attribue une partie de l'effet de l'aptitude, comme ici où la pente passe de 1 à 2.""",
   'omitted variable bias on the data set (N)',
   N_EN + N_RES_EN + r"""

(a) Compute the slope \(\widetilde{b}_1\) of the regression of \(\textbf{Y}\) on \(\textbf{X}_1\) alone, with a constant.

(b) Compute the slope \(\widehat{\delta}\) of the regression of \(\textbf{X}_2\) on \(\textbf{X}_1\), then check that \(\widetilde{b}_1=\widehat{b}_1+\widehat{b}_2\widehat{\delta}\). What is the constant of the simple regression?

(c) Imagine that \(Y\) is a wage, \(X_1\) the number of years of education and \(X_2\) an unobserved ability, positively correlated with education. In which direction does omitting ability bias the estimated effect of education?""",
   r"""(a) The two regressors are centred and \(\overline{\textbf{Y}}=60/6=10\). The slope of the simple regression is \(\sum_iX_{1,i}(Y_i-10)/\sum_iX_{1,i}^2\). The deviations of \(\textbf{Y}\) from its mean are \((-3,-4,1,1,0,5)\), hence \(\sum_iX_{1,i}(Y_i-10)=6+4+0+0+0+10=20\), and \(\sum_iX_{1,i}^2=10\). Thus \(\widetilde{b}_1=20/10=2\), twice the effect estimated in the multiple regression.

(b) By the same computation, \(\widehat{\delta}=\sum_iX_{1,i}X_{2,i}/\sum_iX_{1,i}^2=(2+1+0+0+0+2)/10=0.5\). Indeed \(\widehat{b}_1+\widehat{b}_2\widehat{\delta}=1+2\times 0.5=2=\widetilde{b}_1\): the simple regression attributes to \(X_1\) its own effect, plus the effect of \(X_2\) multiplied by the part of \(X_2\) that goes with \(X_1\). The constant of the simple regression is \(\overline{\textbf{Y}}-\widetilde{b}_1\overline{\textbf{X}}_1=10\), equal to \(\widehat{b}_0\): since the two regressors are centred, the omission does not bias the constant.

(c) The bias is \(b_2\delta\), where \(b_2\) is the effect of ability on the wage and \(\delta\) the slope of the regression of ability on education. Both are positive: ability raises the wage, and the most able individuals study longer on average. The regression of the wage on education alone therefore overestimates the return to education: it attributes to it part of the effect of ability, as here where the slope goes from 1 to 2.""", 2)

# ---------------------------------------------------------------------------------------------- 3.1.2
ex('3.1.2', 'écrire la matrice de variance des perturbations',
   r"""Un modèle linéaire est estimé sur trois observations. Écrire la matrice de variance \(\text{\textbf{Var}}(\textbf{u})\) des perturbations dans chacun des cas suivants, puis dire quelles hypothèses de Gauss-Markov sont satisfaites.

(a) Les perturbations sont non corrélées et de variance 4.

(b) Les perturbations sont non corrélées, et \(\text{\textbf{Var}}(u_i)=2X_i\), avec \(X_1=1\), \(X_2=2\) et \(X_3=3\).

(c) Les perturbations ont toutes la variance 1, et \(\text{\textbf{Cov}}(u_i,u_j)=0{,}5^{|i-j|}\) pour \(i\neq j\).""",
   r"""(a) Les termes diagonaux sont les variances, les autres les covariances, qui sont nulles :
\[\text{\textbf{Var}}(\textbf{u})=\begin{pmatrix}4&0&0\\0&4&0\\0&0&4\end{pmatrix}=4\textbf{I}_3\]
Les deux hypothèses portant sur la matrice de variance sont satisfaites : homoscédasticité, puisque la diagonale est constante, et absence de corrélation, puisque les termes hors de la diagonale sont nuls.

(b) Ici, les variances valent \(2\), \(4\) et \(6\) :
\[\text{\textbf{Var}}(\textbf{u})=\begin{pmatrix}2&0&0\\0&4&0\\0&0&6\end{pmatrix}\]
L'absence de corrélation est respectée, mais pas l'homoscédasticité : la matrice est diagonale sans être proportionnelle à l'identité.

(c) Les covariances valent \(0{,}5\) entre deux observations voisines et \(0{,}5^2=0{,}25\) entre la première et la troisième :
\[\text{\textbf{Var}}(\textbf{u})=\begin{pmatrix}1&0{,}5&0{,}25\\0{,}5&1&0{,}5\\0{,}25&0{,}5&1\end{pmatrix}\]
L'homoscédasticité est respectée, mais pas l'absence de corrélation. Cette structure, où la corrélation décroît avec l'écart entre les dates, est celle d'un processus autorégressif d'ordre 1, fréquent dans les séries temporelles. Dans les cas (b) et (c), la matrice s'écrit \(\sigma^2\boldsymbol{\Omega}\) avec \(\boldsymbol{\Omega}\neq\textbf{I}\) : c'est le cadre des moindres carrés généralisés.""",
   'writing the variance matrix of the disturbances',
   r"""A linear model is estimated on three observations. Write the variance matrix \(\text{\textbf{Var}}(\textbf{u})\) of the disturbances in each of the following cases, then say which Gauss-Markov assumptions hold.

(a) The disturbances are uncorrelated and have variance 4.

(b) The disturbances are uncorrelated, and \(\text{\textbf{Var}}(u_i)=2X_i\), with \(X_1=1\), \(X_2=2\) and \(X_3=3\).

(c) The disturbances all have variance 1, and \(\text{\textbf{Cov}}(u_i,u_j)=0.5^{|i-j|}\) for \(i\neq j\).""",
   r"""(a) The diagonal terms are the variances, the others the covariances, which are zero:
\[\text{\textbf{Var}}(\textbf{u})=\begin{pmatrix}4&0&0\\0&4&0\\0&0&4\end{pmatrix}=4\textbf{I}_3\]
Both assumptions about the variance matrix hold: homoskedasticity, since the diagonal is constant, and no correlation, since the off-diagonal terms are zero.

(b) Here, the variances are \(2\), \(4\) and \(6\):
\[\text{\textbf{Var}}(\textbf{u})=\begin{pmatrix}2&0&0\\0&4&0\\0&0&6\end{pmatrix}\]
No correlation holds, but not homoskedasticity: the matrix is diagonal without being proportional to the identity.

(c) The covariances are \(0.5\) between two neighbouring observations and \(0.5^2=0.25\) between the first and the third:
\[\text{\textbf{Var}}(\textbf{u})=\begin{pmatrix}1&0.5&0.25\\0.5&1&0.5\\0.25&0.5&1\end{pmatrix}\]
Homoskedasticity holds, but not the absence of correlation. This structure, where the correlation decreases with the gap between dates, is that of a first-order autoregressive process, common in time series. In cases (b) and (c), the matrix can be written \(\sigma^2\boldsymbol{\Omega}\) with \(\boldsymbol{\Omega}\neq\textbf{I}\): this is the setting of generalised least squares.""", 1)

# ---------------------------------------------------------------------------------------------- 3.2.1
ex('3.2.1', 'le calcul matriciel des estimateurs sur le jeu de données (N)',
   N_FR + r"""

(a) Écrire la matrice \(\textbf{X}\), puis calculer \(\textbf{X}^T\textbf{X}\) et \(\textbf{X}^T\textbf{Y}\).

(b) Vérifier que l'inverse du bloc \(\begin{pmatrix}10&5\\5&4\end{pmatrix}\) vaut \(\frac{1}{15}\begin{pmatrix}4&-5\\-5&10\end{pmatrix}\), puis calculer \(\widehat{\textbf{b}}=\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{Y}\).

(c) Pourquoi le calcul se sépare-t-il en deux blocs indépendants, la constante d'un côté et les deux pentes de l'autre ?""",
   r"""(a) La matrice \(\textbf{X}\) a une première colonne de 1, puis les colonnes \(\textbf{X}_1\) et \(\textbf{X}_2\). Chaque terme de \(\textbf{X}^T\textbf{X}\) est le produit scalaire de deux colonnes : \(\textbf{1}^T\textbf{1}=6\), \(\textbf{1}^T\textbf{X}_1=\textbf{1}^T\textbf{X}_2=0\), \(\textbf{X}_1^T\textbf{X}_1=4+1+0+0+1+4=10\), \(\textbf{X}_2^T\textbf{X}_2=1+1+0+1+0+1=4\) et \(\textbf{X}_1^T\textbf{X}_2=2+1+0+0+0+2=5\). De même, \(\textbf{1}^T\textbf{Y}=60\), \(\textbf{X}_1^T\textbf{Y}=-14-6+0+0+10+30=20\) et \(\textbf{X}_2^T\textbf{Y}=-7-6+0+11+0+15=13\) :
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}6&0&0\\0&10&5\\0&5&4\end{pmatrix}\qquad\textbf{X}^T\textbf{Y}=\begin{pmatrix}60\\20\\13\end{pmatrix}\]

(b) Le déterminant du bloc vaut \(10\times 4-5\times 5=15\), et l'inverse d'une matrice \(2\times 2\) s'obtient en échangeant les termes diagonaux, en changeant le signe des autres et en divisant par le déterminant : on retrouve la matrice annoncée. On en déduit \(\widehat{b}_0=60/6=10\), puis :
\[\begin{pmatrix}\widehat{b}_1\\\widehat{b}_2\end{pmatrix}=\dfrac{1}{15}\begin{pmatrix}4&-5\\-5&10\end{pmatrix}\begin{pmatrix}20\\13\end{pmatrix}=\dfrac{1}{15}\begin{pmatrix}80-65\\-100+130\end{pmatrix}=\begin{pmatrix}1\\2\end{pmatrix}\]

(c) Les régresseurs étant centrés, leurs colonnes sont orthogonales à la colonne de 1 : la matrice \(\textbf{X}^T\textbf{X}\) est diagonale par blocs, et son inverse aussi. La constante est alors la moyenne de \(\textbf{Y}\), et les pentes ne dépendent que des produits croisés des régresseurs et de \(\textbf{Y}\). Les deux régresseurs, eux, ne sont pas orthogonaux entre eux, puisque \(\textbf{X}_1^T\textbf{X}_2=5\) : le calcul des deux pentes ne se sépare pas, et chacune dépend de l'autre régresseur.""",
   'computing the estimators with matrices on the data set (N)',
   N_EN + r"""

(a) Write the matrix \(\textbf{X}\), then compute \(\textbf{X}^T\textbf{X}\) and \(\textbf{X}^T\textbf{Y}\).

(b) Check that the inverse of the block \(\begin{pmatrix}10&5\\5&4\end{pmatrix}\) is \(\frac{1}{15}\begin{pmatrix}4&-5\\-5&10\end{pmatrix}\), then compute \(\widehat{\textbf{b}}=\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{Y}\).

(c) Why does the computation split into two independent blocks, the constant on one side and the two slopes on the other?""",
   r"""(a) The matrix \(\textbf{X}\) has a first column of 1, then the columns \(\textbf{X}_1\) and \(\textbf{X}_2\). Each term of \(\textbf{X}^T\textbf{X}\) is the scalar product of two columns: \(\textbf{1}^T\textbf{1}=6\), \(\textbf{1}^T\textbf{X}_1=\textbf{1}^T\textbf{X}_2=0\), \(\textbf{X}_1^T\textbf{X}_1=4+1+0+0+1+4=10\), \(\textbf{X}_2^T\textbf{X}_2=1+1+0+1+0+1=4\) and \(\textbf{X}_1^T\textbf{X}_2=2+1+0+0+0+2=5\). Likewise, \(\textbf{1}^T\textbf{Y}=60\), \(\textbf{X}_1^T\textbf{Y}=-14-6+0+0+10+30=20\) and \(\textbf{X}_2^T\textbf{Y}=-7-6+0+11+0+15=13\):
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}6&0&0\\0&10&5\\0&5&4\end{pmatrix}\qquad\textbf{X}^T\textbf{Y}=\begin{pmatrix}60\\20\\13\end{pmatrix}\]

(b) The determinant of the block is \(10\times 4-5\times 5=15\), and the inverse of a \(2\times 2\) matrix is obtained by swapping the diagonal terms, changing the sign of the others and dividing by the determinant: the stated matrix is recovered. Hence \(\widehat{b}_0=60/6=10\), then:
\[\begin{pmatrix}\widehat{b}_1\\\widehat{b}_2\end{pmatrix}=\dfrac{1}{15}\begin{pmatrix}4&-5\\-5&10\end{pmatrix}\begin{pmatrix}20\\13\end{pmatrix}=\dfrac{1}{15}\begin{pmatrix}80-65\\-100+130\end{pmatrix}=\begin{pmatrix}1\\2\end{pmatrix}\]

(c) The regressors being centred, their columns are orthogonal to the column of 1: the matrix \(\textbf{X}^T\textbf{X}\) is block diagonal, and so is its inverse. The constant is then the mean of \(\textbf{Y}\), and the slopes only depend on the cross products of the regressors and \(\textbf{Y}\). The two regressors, however, are not orthogonal to each other, since \(\textbf{X}_1^T\textbf{X}_2=5\): the computation of the two slopes does not split, and each depends on the other regressor.""", 2)

# ---------------------------------------------------------------------------------------------- 3.2.2
ex('3.2.2', 'résidus, analyse de la variance et coefficient ajusté sur le jeu de données (N)',
   N_FR + N_RES_FR + r"""

(a) Vérifier que \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\).

(b) Calculer la somme des carrés totale, la somme des carrés des résidus, la somme des carrés expliquée, puis \(R^2\) et le coefficient de détermination ajusté \(\overline{R}^2\).

(c) On ajoute un troisième régresseur sans aucun lien avec \(Y\). Que deviennent \(R^2\) et \(\overline{R}^2\) ?""",
   r"""(a) On calcule les trois produits scalaires : \(\textbf{1}^T\widehat{\textbf{u}}=1-1+1-1-1+1=0\), \(\textbf{X}_1^T\widehat{\textbf{u}}=-2+1+0+0-1+2=0\) et \(\textbf{X}_2^T\widehat{\textbf{u}}=-1+1+0-1+0+1=0\). Les résidus sont orthogonaux à toutes les colonnes de \(\textbf{X}\) : ce sont les équations normales.

(b) Les écarts de \(\textbf{Y}\) à sa moyenne 10 valent \((-3,-4,1,1,0,5)\), d'où \(\text{SCT}=9+16+1+1+0+25=52\). On a \(\text{SCR}=\widehat{\textbf{u}}^T\widehat{\textbf{u}}=6\), et \(\text{SCE}=\text{SCT}-\text{SCR}=46\). Ainsi :
\[R^2=\dfrac{46}{52}\approx 0{,}885\qquad\overline{R}^2=1-\dfrac{\text{SCR}/(n-k-1)}{\text{SCT}/(n-1)}=1-\dfrac{6/3}{52/5}\approx 0{,}808\]
Ici, la correction est forte, car il ne reste que \(n-k-1=3\) degrés de liberté.

(c) Le coefficient \(R^2\) ne peut qu'augmenter, ou au mieux rester stable : les moindres carrés peuvent toujours donner un coefficient nul au nouveau régresseur, si bien que la somme des carrés des résidus ne peut pas augmenter, et elle diminue dès que l'échantillon fait apparaître une corrélation fortuite. Le coefficient ajusté divise en revanche cette somme par \(n-k-1\), qui passe de 3 à 2 : il baisse si le gain d'ajustement ne compense pas la perte d'un degré de liberté. Pour qu'il ne baisse pas, il faudrait que la somme des carrés des résidus tombe au-dessous de \(6\times 2/3=4\).""",
   'residuals, analysis of variance and adjusted coefficient on the data set (N)',
   N_EN + N_RES_EN + r"""

(a) Check that \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\).

(b) Compute the total sum of squares, the residual sum of squares, the explained sum of squares, then \(R^2\) and the adjusted coefficient of determination \(\overline{R}^2\).

(c) A third regressor, completely unrelated to \(Y\), is added. What become \(R^2\) and \(\overline{R}^2\)?""",
   r"""(a) The three scalar products are computed: \(\textbf{1}^T\widehat{\textbf{u}}=1-1+1-1-1+1=0\), \(\textbf{X}_1^T\widehat{\textbf{u}}=-2+1+0+0-1+2=0\) and \(\textbf{X}_2^T\widehat{\textbf{u}}=-1+1+0-1+0+1=0\). The residuals are orthogonal to all the columns of \(\textbf{X}\): these are the normal equations.

(b) The deviations of \(\textbf{Y}\) from its mean 10 are \((-3,-4,1,1,0,5)\), hence \(\text{SCT}=9+16+1+1+0+25=52\). We have \(\text{SCR}=\widehat{\textbf{u}}^T\widehat{\textbf{u}}=6\), and \(\text{SCE}=\text{SCT}-\text{SCR}=46\). Thus:
\[R^2=\dfrac{46}{52}\approx 0.885\qquad\overline{R}^2=1-\dfrac{\text{SCR}/(n-k-1)}{\text{SCT}/(n-1)}=1-\dfrac{6/3}{52/5}\approx 0.808\]
Here, the correction is strong, because only \(n-k-1=3\) degrees of freedom remain.

(c) The coefficient \(R^2\) can only increase, or at best remain stable: least squares can always give a zero coefficient to the new regressor, so that the residual sum of squares cannot increase, and it decreases as soon as the sample shows a chance correlation. The adjusted coefficient, on the other hand, divides this sum by \(n-k-1\), which goes from 3 to 2: it falls if the gain in fit does not offset the loss of a degree of freedom. For it not to fall, the residual sum of squares would have to drop below \(6\times 2/3=4\).""", 1)

# ---------------------------------------------------------------------------------------------- 3.2.3
ex('3.2.3', 'un point ordinaire par chacune de ses coordonnées, mais influent',
   N_FR + N_RES_FR + r""" Pour des régresseurs centrés, le levier de l'observation \(i\) vaut \(h_{ii}=\frac{1}{n}+\textbf{x}_i^T\textbf{A}^{-1}\textbf{x}_i\), où \(\textbf{x}_i=(X_{1,i},X_{2,i})^T\) et \(\textbf{A}^{-1}=\frac{1}{15}\begin{pmatrix}4&-5\\-5&10\end{pmatrix}\).

(a) Calculer les leviers des observations 3 et 4. Les autres valent \(0{,}567\), \(0{,}433\), \(0{,}433\) et \(0{,}567\) ; vérifier que la somme des six leviers vaut 3.

(b) Calculer la distance de Cook de l'observation 4, \(D_4=\frac{\widehat{u}_4^2}{(k+1)\widehat{\sigma^2}}\times\frac{h_{44}}{(1-h_{44})^2}\), avec \(\widehat{\sigma^2}=2\) et \(k+1=3\) paramètres. Conclure.

(c) Pourquoi l'observation 4 est-elle si influente, alors que ni \(X_{1,4}=0\) ni \(X_{2,4}=1\) ne sont des valeurs extrêmes ?""",
   r"""(a) L'observation 3 a \(\textbf{x}_3=(0,0)^T\), au centre du nuage des régresseurs : \(h_{33}=1/6\approx 0{,}167\), le plus petit levier possible avec une constante. L'observation 4 a \(\textbf{x}_4=(0,1)^T\), et \(\textbf{x}_4^T\textbf{A}^{-1}\textbf{x}_4\) est le terme en bas à droite de \(\textbf{A}^{-1}\), soit \(10/15\) : \(h_{44}=1/6+2/3=5/6\approx 0{,}833\). La somme vaut \(0{,}567+0{,}433+0{,}167+0{,}833+0{,}433+0{,}567=3\), le nombre de paramètres : c'est la trace de la matrice de projection.

(b) Avec \(\widehat{u}_4=-1\), on obtient :
\[D_4=\dfrac{1}{3\times 2}\times\dfrac{0{,}833}{(1-0{,}833)^2}=\dfrac{1}{6}\times 30=5\]
Une distance de Cook supérieure à 1 signale une observation très influente : retirer l'observation 4 modifierait fortement les estimations. Son résidu est pourtant modeste ; c'est son levier qui fait son influence.

(c) Les deux régresseurs sont fortement corrélés (\(r=5/\sqrt{40}\approx 0{,}79\)) : dans l'échantillon, \(X_2\) est élevé quand \(X_1\) l'est. L'observation 4 rompt ce schéma, avec \(X_2=1\) pour \(X_1=0\). C'est la seule qui permette de séparer l'effet de \(X_2\) de celui de \(X_1\), si bien que l'estimation de \(b_2\) repose largement sur elle. Le levier mesure l'écart d'un point au centre du nuage selon la métrique définie par \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\), qui tient compte des corrélations : un point peut être atypique par la combinaison de ses coordonnées sans l'être par aucune d'elles.""",
   'a point ordinary in each of its coordinates, yet influential',
   N_EN + N_RES_EN + r""" For centred regressors, the leverage of observation \(i\) is \(h_{ii}=\frac{1}{n}+\textbf{x}_i^T\textbf{A}^{-1}\textbf{x}_i\), where \(\textbf{x}_i=(X_{1,i},X_{2,i})^T\) and \(\textbf{A}^{-1}=\frac{1}{15}\begin{pmatrix}4&-5\\-5&10\end{pmatrix}\).

(a) Compute the leverages of observations 3 and 4. The others are \(0.567\), \(0.433\), \(0.433\) and \(0.567\); check that the sum of the six leverages is 3.

(b) Compute Cook's distance of observation 4, \(D_4=\frac{\widehat{u}_4^2}{(k+1)\widehat{\sigma^2}}\times\frac{h_{44}}{(1-h_{44})^2}\), with \(\widehat{\sigma^2}=2\) and \(k+1=3\) parameters. Conclude.

(c) Why is observation 4 so influential, whereas neither \(X_{1,4}=0\) nor \(X_{2,4}=1\) is an extreme value?""",
   r"""(a) Observation 3 has \(\textbf{x}_3=(0,0)^T\), at the centre of the cloud of regressors: \(h_{33}=1/6\approx 0.167\), the smallest possible leverage with a constant. Observation 4 has \(\textbf{x}_4=(0,1)^T\), and \(\textbf{x}_4^T\textbf{A}^{-1}\textbf{x}_4\) is the bottom-right term of \(\textbf{A}^{-1}\), that is \(10/15\): \(h_{44}=1/6+2/3=5/6\approx 0.833\). The sum is \(0.567+0.433+0.167+0.833+0.433+0.567=3\), the number of parameters: it is the trace of the projection matrix.

(b) With \(\widehat{u}_4=-1\):
\[D_4=\dfrac{1}{3\times 2}\times\dfrac{0.833}{(1-0.833)^2}=\dfrac{1}{6}\times 30=5\]
A Cook's distance above 1 signals a very influential observation: removing observation 4 would strongly change the estimates. Its residual is nevertheless modest; its leverage is what makes it influential.

(c) The two regressors are strongly correlated (\(r=5/\sqrt{40}\approx 0.79\)): in the sample, \(X_2\) is high when \(X_1\) is. Observation 4 breaks this pattern, with \(X_2=1\) for \(X_1=0\). It is the only one that makes it possible to separate the effect of \(X_2\) from that of \(X_1\), so that the estimation of \(b_2\) relies largely on it. The leverage measures the distance of a point from the centre of the cloud according to the metric defined by \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\), which takes the correlations into account: a point can be atypical through the combination of its coordinates without being so in any of them.""", 3)

# théorème de Frisch-Waugh-Lovell : démonstration complète, usages et application au jeu (N)
# (exercice approfondi demandé par l'auteur le 7 décembre 2026)
ex('3.2.3', 'le théorème de Frisch-Waugh-Lovell',
   r"""Ce problème établit le théorème de Frisch-Waugh-Lovell, qui obtient le coefficient d'un groupe de régresseurs d'une régression multiple par une régression entre résidus, puis en tire plusieurs conséquences.

Soit \(n\) et \(K\) deux entiers naturels, avec \(K\geq 2\) et \(n>K\). On considère le modèle \(\textbf{Y}=\textbf{X}\textbf{b}+\textbf{u}\), où \(\textbf{X}\) est une matrice certaine à \(n\) lignes et \(K\) colonnes, de rang \(K\), et où les perturbations vérifient les hypothèses de Gauss-Markov, avec \(\text{\textbf{Var}}(\textbf{u})=\sigma^2\textbf{I}_n\). On partitionne les colonnes de \(\textbf{X}\) en deux blocs, \(\textbf{X}=(\textbf{X}_1\;\;\textbf{X}_2)\), où \(\textbf{X}_1\) compte \(K_1\) colonnes et \(\textbf{X}_2\) en compte \(K_2\), avec \(K_1\geq 1\), \(K_2\geq 1\) et \(K_1+K_2=K\). On partitionne de même le vecteur des coefficients, \(\textbf{b}=(\textbf{b}_1^T,\textbf{b}_2^T)^T\), et l'estimateur des moindres carrés ordinaires, \(\widehat{\textbf{b}}=(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{Y}=(\widehat{\textbf{b}}_1^T,\widehat{\textbf{b}}_2^T)^T\), et l'on note \(\widehat{\textbf{u}}:=\textbf{Y}-\textbf{X}\widehat{\textbf{b}}\) le vecteur des résidus. Comme dans le cours, pour toute matrice \(\textbf{Z}\) à \(n\) lignes dont la matrice \(\textbf{Z}^T\textbf{Z}\) est inversible, on pose \(\textbf{H}_{\textbf{Z}}:=\textbf{Z}(\textbf{Z}^T\textbf{Z})^{-1}\textbf{Z}^T\) et \(\textbf{M}_{\textbf{Z}}:=\textbf{I}_n-\textbf{H}_{\textbf{Z}}\). On pose enfin \(\textbf{H}_1:=\textbf{H}_{\textbf{X}_1}\), \(\textbf{M}_1:=\textbf{M}_{\textbf{X}_1}\), \(\widetilde{\textbf{Y}}:=\textbf{M}_1\textbf{Y}\) et \(\widetilde{\textbf{X}}_2:=\textbf{M}_1\textbf{X}_2\) : ce sont les résidus des régressions de \(\textbf{Y}\) et de chaque colonne de \(\textbf{X}_2\) sur les colonnes de \(\textbf{X}_1\).

(a) Justifier que la matrice \(\textbf{M}_1\) est bien définie, rappeler pourquoi elle est symétrique, idempotente et vérifie \(\textbf{M}_1\textbf{X}_1=\textbf{0}\), puis montrer que la matrice \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) est inversible.

(b) Écrire par blocs les équations normales \(\textbf{X}^T\textbf{X}\widehat{\textbf{b}}=\textbf{X}^T\textbf{Y}\), et en déduire que \(\textbf{X}_1^T\widehat{\textbf{u}}=\textbf{0}\).

(c) Démontrer le théorème de Frisch-Waugh-Lovell :
\[\widehat{\textbf{b}}_2=\left(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\right)^{-1}\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}\]
Montrer aussi que \(\widehat{\textbf{b}}_2=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\widetilde{\textbf{X}}_2^T\textbf{Y}\), et interpréter ces deux égalités.

(d) Montrer que les résidus de la régression de \(\widetilde{\textbf{Y}}\) sur \(\widetilde{\textbf{X}}_2\) sont exactement les résidus \(\widehat{\textbf{u}}\) de la régression complète, puis que \(\text{\textbf{Var}}(\widehat{\textbf{b}}_2)=\sigma^2(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\). Un logiciel qui estime la régression de \(\widetilde{\textbf{Y}}\) sur \(\widetilde{\textbf{X}}_2\), sans constante, divise la somme des carrés des résidus par \(n-K_2\) : que faut-il corriger pour obtenir les bons écarts-types ?

(e) Montrer que, si \(\textbf{X}_1^T\textbf{X}_2=\textbf{0}\), alors \(\widehat{\textbf{b}}_2\) est l'estimateur de la régression de \(\textbf{Y}\) sur \(\textbf{X}_2\) seul. On suppose ensuite que \(\textbf{X}_1=\textbf{1}\), le vecteur dont les \(n\) coordonnées valent 1, et que \(K_2=1\), le bloc \(\textbf{X}_2\) étant un vecteur \(\textbf{x}=(x_1,\ldots,x_n)^T\) : expliciter le réel \(\widehat{b}_2\) en fonction des observations, et reconnaître un résultat du chapitre 2.

(f) On suppose que les \(n\) observations se répartissent en \(G\) groupes non vides et que \(\textbf{X}_1\) est la matrice à \(n\) lignes et \(G\) colonnes des indicatrices de ces groupes : son coefficient situé à la ligne \(i\) et à la colonne \(g\) vaut 1 si l'observation \(i\) appartient au groupe \(g\), et 0 sinon. On note \(n_g\) l'effectif du groupe \(g\), \(g(i)\) le groupe de l'observation \(i\) et, pour tout vecteur \(\textbf{z}=(z_1,\ldots,z_n)^T\), \(\overline{z}_g\) la moyenne des \(z_i\) du groupe \(g\). Montrer que la coordonnée \(i\) du vecteur \(\textbf{M}_1\textbf{z}\) vaut \(z_i-\overline{z}_{g(i)}\). En déduire une façon d'obtenir \(\widehat{\textbf{b}}_2\) sans estimer les \(G\) coefficients des indicatrices, et citer deux situations où elle sert.

(g) On reprend le jeu de données (N) : \(\textbf{X}_1=(-2,-1,0,0,1,2)^T\), \(\textbf{X}_2=(-1,-1,0,1,0,1)^T\) et \(\textbf{Y}=(7,6,11,11,10,15)^T\), pour lesquels les moindres carrés donnent \(\widehat{\textbf{b}}=(10,1,2)^T\) et \(\widehat{\textbf{u}}=(1,-1,1,-1,-1,1)^T\). On prend pour premier bloc la constante et la variable \(\textbf{X}_1\) du jeu (N) (\(K_1=2\)), et pour second bloc la variable \(\textbf{X}_2\) (\(K_2=1\)). Calculer \(\widetilde{\textbf{X}}_2\), \(\widetilde{\textbf{Y}}\), puis \(\widehat{b}_2\) par le théorème, et vérifier les résultats de la question (d) : résidus, variance estimée de \(\widehat{b}_2\) avec \(\widehat{\sigma^2}=\text{SCR}/(n-K)\), et écart-type qu'afficherait un logiciel sur la régression entre résidus. Comparer enfin avec la pente de la régression de \(\textbf{Y}\) sur la constante et \(\textbf{X}_2\) seul.""",
   r"""(a) Les colonnes de \(\textbf{X}_1\) sont des colonnes de \(\textbf{X}\). Comme \(\textbf{X}\) est de rang \(K\), ses \(K\) colonnes forment une famille libre, et toute sous-famille d'une famille libre est libre : \(\textbf{X}_1\) est donc de rang \(K_1\). La matrice \(\textbf{X}_1^T\textbf{X}_1\), carrée d'ordre \(K_1\), est alors inversible. En effet, si un vecteur \(\textbf{v}\) de \(\R^{K_1}\) vérifie \(\textbf{X}_1^T\textbf{X}_1\textbf{v}=\textbf{0}\), on a \(\textbf{v}^T\textbf{X}_1^T\textbf{X}_1\textbf{v}=(\textbf{X}_1\textbf{v})^T(\textbf{X}_1\textbf{v})=0\) : cette somme des carrés des coordonnées de \(\textbf{X}_1\textbf{v}\) étant nulle, on a \(\textbf{X}_1\textbf{v}=\textbf{0}\), puis \(\textbf{v}=\textbf{0}\) puisque les colonnes de \(\textbf{X}_1\) sont libres. Le noyau de \(\textbf{X}_1^T\textbf{X}_1\) est réduit au vecteur nul, et \(\textbf{M}_1\) est bien définie.

Les calculs du cours qui montrent que \(\textbf{M}_{\textbf{X}}\) est symétrique, idempotente et vérifie \(\textbf{M}_{\textbf{X}}\textbf{X}=\textbf{0}\) n'utilisent que l'inversibilité de \(\textbf{X}^T\textbf{X}\) et la symétrie de son inverse : ils s'appliquent mot pour mot à \(\textbf{X}_1\). On a donc \(\textbf{M}_1^T=\textbf{M}_1\), \(\textbf{M}_1^2=\textbf{M}_1\) et \(\textbf{M}_1\textbf{X}_1=\textbf{0}\).

La matrice \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) est carrée d'ordre \(K_2\) ; il suffit de montrer que son noyau est réduit au vecteur nul. Soit \(\textbf{v}\) un vecteur de \(\R^{K_2}\) tel que \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\textbf{v}=\textbf{0}\). Comme plus haut, on obtient \(\widetilde{\textbf{X}}_2\textbf{v}=\textbf{0}\), c'est-à-dire \(\textbf{M}_1\textbf{X}_2\textbf{v}=\textbf{0}\), soit encore \(\textbf{X}_2\textbf{v}=\textbf{H}_1\textbf{X}_2\textbf{v}=\textbf{X}_1\textbf{w}\), où l'on a posé \(\textbf{w}:=(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T\textbf{X}_2\textbf{v}\). On a donc :
\[\textbf{X}\begin{pmatrix}-\textbf{w}\\\textbf{v}\end{pmatrix}=-\textbf{X}_1\textbf{w}+\textbf{X}_2\textbf{v}=\textbf{0}\]
Les colonnes de \(\textbf{X}\) étant libres, le vecteur formé de \(-\textbf{w}\) et de \(\textbf{v}\) est nul, et en particulier \(\textbf{v}=\textbf{0}\) : la matrice \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) est inversible. Autrement dit, aucune combinaison linéaire non nulle des colonnes de \(\textbf{X}_2\) n'est entièrement expliquée par les colonnes de \(\textbf{X}_1\) : il reste à \(\textbf{X}_2\) une variation propre, qui permet d'estimer \(\textbf{b}_2\).

(b) Par définition de \(\widehat{\textbf{b}}\), on a \(\textbf{X}^T\textbf{X}\widehat{\textbf{b}}=\textbf{X}^T\textbf{Y}\). Le produit par blocs donne :
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}\textbf{X}_1^T\textbf{X}_1&\textbf{X}_1^T\textbf{X}_2\\\textbf{X}_2^T\textbf{X}_1&\textbf{X}_2^T\textbf{X}_2\end{pmatrix}\]
et :
\[\textbf{X}^T\textbf{Y}=\begin{pmatrix}\textbf{X}_1^T\textbf{Y}\\\textbf{X}_2^T\textbf{Y}\end{pmatrix}\]
Les équations normales s'écrivent donc :
\[\left\{\begin{aligned}\textbf{X}_1^T\textbf{X}_1\widehat{\textbf{b}}_1+\textbf{X}_1^T\textbf{X}_2\widehat{\textbf{b}}_2&=\textbf{X}_1^T\textbf{Y}\\\textbf{X}_2^T\textbf{X}_1\widehat{\textbf{b}}_1+\textbf{X}_2^T\textbf{X}_2\widehat{\textbf{b}}_2&=\textbf{X}_2^T\textbf{Y}\end{aligned}\right.\]
La première équation s'écrit \(\textbf{X}_1^T(\textbf{Y}-\textbf{X}_1\widehat{\textbf{b}}_1-\textbf{X}_2\widehat{\textbf{b}}_2)=\textbf{0}\), c'est-à-dire \(\textbf{X}_1^T\widehat{\textbf{u}}=\textbf{0}\) : les résidus sont orthogonaux à chaque colonne de \(\textbf{X}_1\). La seconde donne de même \(\textbf{X}_2^T\widehat{\textbf{u}}=\textbf{0}\).

(c) La matrice \(\textbf{X}_1^T\textbf{X}_1\) étant inversible, la première équation donne :
\[\widehat{\textbf{b}}_1=(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T\left(\textbf{Y}-\textbf{X}_2\widehat{\textbf{b}}_2\right)\]
On reporte cette expression dans la seconde équation, en reconnaissant \(\textbf{X}_1(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T=\textbf{H}_1\). Il vient :
\[\textbf{X}_2^T\textbf{H}_1\left(\textbf{Y}-\textbf{X}_2\widehat{\textbf{b}}_2\right)+\textbf{X}_2^T\textbf{X}_2\widehat{\textbf{b}}_2=\textbf{X}_2^T\textbf{Y}\]
soit, en regroupant les termes :
\[\textbf{X}_2^T(\textbf{I}_n-\textbf{H}_1)\textbf{X}_2\,\widehat{\textbf{b}}_2=\textbf{X}_2^T(\textbf{I}_n-\textbf{H}_1)\textbf{Y}\]
c'est-à-dire \(\textbf{X}_2^T\textbf{M}_1\textbf{X}_2\widehat{\textbf{b}}_2=\textbf{X}_2^T\textbf{M}_1\textbf{Y}\). Or \(\textbf{M}_1\) est symétrique et idempotente, donc \(\textbf{M}_1=\textbf{M}_1^T\textbf{M}_1\), d'où, d'une part :
\[\textbf{X}_2^T\textbf{M}_1\textbf{X}_2=(\textbf{M}_1\textbf{X}_2)^T(\textbf{M}_1\textbf{X}_2)=\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\]
et, d'autre part :
\[\textbf{X}_2^T\textbf{M}_1\textbf{Y}=(\textbf{M}_1\textbf{X}_2)^T(\textbf{M}_1\textbf{Y})=\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}\]
On obtient \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\widehat{\textbf{b}}_2=\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}\), et, la matrice \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) étant inversible d'après la question (a) :
\[\widehat{\textbf{b}}_2=\left(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\right)^{-1}\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}\]
Par ailleurs, \(\textbf{M}_1\) étant seulement symétrique, on a aussi \(\textbf{X}_2^T\textbf{M}_1\textbf{Y}=(\textbf{M}_1\textbf{X}_2)^T\textbf{Y}=\widetilde{\textbf{X}}_2^T\textbf{Y}\), d'où \(\widehat{\textbf{b}}_2=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\widetilde{\textbf{X}}_2^T\textbf{Y}\).

La première égalité dit que \(\widehat{\textbf{b}}_2\) est l'estimateur des moindres carrés de la régression, sans constante, de \(\widetilde{\textbf{Y}}\) sur \(\widetilde{\textbf{X}}_2\). On peut donc l'obtenir en deux temps : on retire d'abord de \(\textbf{Y}\) et de chaque colonne de \(\textbf{X}_2\) tout ce qui s'explique linéairement par \(\textbf{X}_1\), puis on régresse le résidu de \(\textbf{Y}\) sur les résidus de \(\textbf{X}_2\). C'est le sens exact de l'expression « toutes choses égales par ailleurs » : seule la part de la variation de \(\textbf{X}_2\) qui n'est pas liée linéairement à \(\textbf{X}_1\) sert à estimer \(\textbf{b}_2\). La seconde égalité montre qu'il est inutile de purger \(\textbf{Y}\) pour obtenir le coefficient : il suffit de purger \(\textbf{X}_2\). En échangeant les rôles des deux blocs, on obtient de même \(\widehat{\textbf{b}}_1\) à partir des résidus des régressions sur \(\textbf{X}_2\).

(d) On a \(\widehat{\textbf{u}}=\textbf{Y}-\textbf{X}_1\widehat{\textbf{b}}_1-\textbf{X}_2\widehat{\textbf{b}}_2\). En multipliant à gauche par \(\textbf{M}_1\), et comme \(\textbf{M}_1\textbf{X}_1=\textbf{0}\), il vient \(\textbf{M}_1\widehat{\textbf{u}}=\textbf{M}_1\textbf{Y}-\textbf{M}_1\textbf{X}_2\widehat{\textbf{b}}_2\), c'est-à-dire :
\[\textbf{M}_1\widehat{\textbf{u}}=\widetilde{\textbf{Y}}-\widetilde{\textbf{X}}_2\widehat{\textbf{b}}_2\]
D'après la question (b), \(\textbf{X}_1^T\widehat{\textbf{u}}=\textbf{0}\), donc \(\textbf{H}_1\widehat{\textbf{u}}=\textbf{X}_1(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T\widehat{\textbf{u}}=\textbf{0}\) et \(\textbf{M}_1\widehat{\textbf{u}}=\widehat{\textbf{u}}\). On obtient \(\widetilde{\textbf{Y}}-\widetilde{\textbf{X}}_2\widehat{\textbf{b}}_2=\widehat{\textbf{u}}\). Comme \(\widehat{\textbf{b}}_2\) est, d'après la question (c), le coefficient de la régression de \(\widetilde{\textbf{Y}}\) sur \(\widetilde{\textbf{X}}_2\), le membre de gauche est le vecteur de ses résidus : il coïncide avec \(\widehat{\textbf{u}}\), et les deux régressions ont la même somme des carrés des résidus.

Posons \(\textbf{A}:=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\widetilde{\textbf{X}}_2^T\), de sorte que \(\widehat{\textbf{b}}_2=\textbf{A}\textbf{Y}\) d'après la question (c). Comme \(\widetilde{\textbf{X}}_2^T=\textbf{X}_2^T\textbf{M}_1\), on a \(\textbf{A}\textbf{X}_1=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\textbf{X}_2^T\textbf{M}_1\textbf{X}_1=\textbf{0}\) et \(\textbf{A}\textbf{X}_2=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\textbf{X}_2^T\textbf{M}_1\textbf{X}_2=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2=\textbf{I}_{K_2}\). Comme \(\textbf{Y}=\textbf{X}_1\textbf{b}_1+\textbf{X}_2\textbf{b}_2+\textbf{u}\), il vient :
\[\widehat{\textbf{b}}_2=\textbf{b}_2+\textbf{A}\textbf{u}\]
On retrouve que \(\widehat{\textbf{b}}_2\) est sans biais, puisque \(\mathbb{E}[\textbf{u}]=\textbf{0}\), et, la matrice \(\textbf{A}\) étant certaine :
\[\text{\textbf{Var}}(\widehat{\textbf{b}}_2)=\textbf{A}\,\text{\textbf{Var}}(\textbf{u})\,\textbf{A}^T=\sigma^2\textbf{A}\textbf{A}^T\]
La matrice \(\textbf{G}:=\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) étant symétrique, on a \(\textbf{A}^T=\widetilde{\textbf{X}}_2\textbf{G}^{-1}\), puis \(\textbf{A}\textbf{A}^T=\textbf{G}^{-1}\textbf{G}\,\textbf{G}^{-1}=\textbf{G}^{-1}\), d'où :
\[\text{\textbf{Var}}(\widehat{\textbf{b}}_2)=\sigma^2(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\]
L'estimateur sans biais de \(\sigma^2\) est \(\widehat{\sigma^2}=\widehat{\textbf{u}}^T\widehat{\textbf{u}}/(n-K)\) : la régression complète estime \(K\) coefficients. Le logiciel qui régresse \(\widetilde{\textbf{Y}}\) sur \(\widetilde{\textbf{X}}_2\) trouve la même somme des carrés des résidus, mais la divise par \(n-K_2\), car il ignore que les \(K_1\) coefficients de \(\textbf{X}_1\) ont été estimés lors de la première étape. Sa variance estimée est trop petite, et ses écarts-types doivent être multipliés par \(\sqrt{(n-K_2)/(n-K)}\). Le coefficient est juste, mais pas son écart-type, sauf si \(K_1\) est négligeable devant \(n\).

(e) Si \(\textbf{X}_1^T\textbf{X}_2=\textbf{0}\), alors \(\textbf{H}_1\textbf{X}_2\) est nul, comme produit de \(\textbf{X}_1(\textbf{X}_1^T\textbf{X}_1)^{-1}\) par \(\textbf{X}_1^T\textbf{X}_2\), donc \(\widetilde{\textbf{X}}_2=\textbf{X}_2\), et la seconde égalité de la question (c) donne \(\widehat{\textbf{b}}_2=(\textbf{X}_2^T\textbf{X}_2)^{-1}\textbf{X}_2^T\textbf{Y}\) : c'est l'estimateur de la régression de \(\textbf{Y}\) sur \(\textbf{X}_2\) seul. Lorsque les deux blocs de régresseurs sont orthogonaux, omettre \(\textbf{X}_1\) ne change donc pas l'estimation de \(\textbf{b}_2\) : c'est le cas où le biais de variable omise est nul. Dès que \(\textbf{X}_1^T\textbf{X}_2\neq\textbf{0}\), les deux estimations diffèrent en général.

Si \(\textbf{X}_1=\textbf{1}\), on a \(\textbf{1}^T\textbf{1}=n\), donc \(\textbf{H}_1=\frac{1}{n}\textbf{1}\textbf{1}^T\). Pour tout vecteur \(\textbf{z}\), \(\textbf{1}^T\textbf{z}=z_1+\cdots+z_n\), donc \(\textbf{H}_1\textbf{z}=\overline{\textbf{z}}\,\textbf{1}\), où \(\overline{\textbf{z}}\) est la moyenne des coordonnées de \(\textbf{z}\), et \(\textbf{M}_1\textbf{z}=\textbf{z}-\overline{\textbf{z}}\,\textbf{1}\) : la matrice \(\textbf{M}_1\) centre les vecteurs. Ainsi, \(\widetilde{\textbf{X}}_2\) a pour coordonnées les \(x_i-\overline{\textbf{x}}\), et \(\widetilde{\textbf{Y}}\) les \(Y_i-\overline{\textbf{Y}}\). Avec \(K_2=1\), la matrice \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) est un réel, et le théorème donne :
\[\widehat{b}_2=\dfrac{\sum_{i=1}^{n}(x_i-\overline{\textbf{x}})(Y_i-\overline{\textbf{Y}})}{\sum_{i=1}^{n}(x_i-\overline{\textbf{x}})^2}\]
On reconnaît l'estimateur de la pente de la régression linéaire simple du chapitre 2. Le théorème généralise ce résultat : dans la régression simple, la constante « absorbe » les moyennes, et l'on régresse les écarts à la moyenne ; dans la régression multiple, le bloc \(\textbf{X}_1\) absorbe tout ce qui s'explique linéairement par ses colonnes.

(f) Chaque observation appartient à un et un seul groupe. Le coefficient de \(\textbf{X}_1^T\textbf{X}_1\) situé à la ligne \(g\) et à la colonne \(h\) est le produit scalaire des indicatrices des groupes \(g\) et \(h\) : il compte les observations qui appartiennent aux deux groupes, et vaut donc \(n_g\) si \(g=h\) et 0 sinon. Ainsi, \(\textbf{X}_1^T\textbf{X}_1\) est la matrice diagonale des effectifs \(n_1,\ldots,n_G\), inversible puisque les groupes sont non vides. De même, la coordonnée \(g\) du vecteur \(\textbf{X}_1^T\textbf{z}\) est la somme des \(z_i\) du groupe \(g\), égale à \(n_g\overline{z}_g\). On a donc :
\[(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T\textbf{z}=\left(\overline{z}_1,\ldots,\overline{z}_G\right)^T\]
La ligne \(i\) de \(\textbf{X}_1\) ne contient qu'un seul 1, dans la colonne \(g(i)\) : la coordonnée \(i\) du vecteur \(\textbf{H}_1\textbf{z}\) est donc \(\overline{z}_{g(i)}\), et celle de \(\textbf{M}_1\textbf{z}=\textbf{z}-\textbf{H}_1\textbf{z}\) vaut \(z_i-\overline{z}_{g(i)}\).

D'après la question (c), on obtient donc \(\widehat{\textbf{b}}_2\) en retranchant à \(Y_i\) et à chaque régresseur de \(\textbf{X}_2\) leur moyenne dans le groupe de l'observation \(i\), puis en régressant, sans constante, les écarts de \(\textbf{Y}\) sur les écarts des régresseurs. On n'estime ni n'inverse jamais de matrice d'ordre \(G\). C'est l'estimateur intra-individuel, ou à effets fixes, des données de panel (cours d'économétrie appliquée, chapitre 3), où les groupes sont les individus, qui peuvent être des milliers. C'est aussi le cas des variables saisonnières : régresser des séries désaisonnalisées par des indicatrices de trimestre donne les mêmes coefficients qu'introduire ces indicatrices dans la régression (Lovell, 1963). Frisch et Waugh (1933) avaient établi le résultat pour une tendance linéaire : retirer la tendance de chaque série puis régresser équivaut à introduire la tendance parmi les régresseurs. D'après la question (d), les écarts-types doivent alors tenir compte des \(G\) moyennes estimées : on divise la somme des carrés des résidus par \(n-G-K_2\), et non par \(n-K_2\).

(g) Le premier bloc a pour colonnes \(\textbf{1}\) et \(\textbf{X}_1\). Ces deux vecteurs sont orthogonaux, car \(\textbf{X}_1\) est centré ; la régression d'un vecteur \(\textbf{z}\) sur ce bloc a donc pour constante la moyenne de \(\textbf{z}\), et pour pente \(\sum_iX_{1,i}z_i/\sum_iX_{1,i}^2\), avec \(\sum_iX_{1,i}^2=4+1+0+0+1+4=10\).

Pour \(\textbf{X}_2\), la moyenne est nulle, et \(\sum_iX_{1,i}X_{2,i}=2+1+0+0+0+2=5\), d'où une pente de \(0{,}5\) et \(\widetilde{\textbf{X}}_2=\textbf{X}_2-0{,}5\,\textbf{X}_1\), soit :
\[\widetilde{\textbf{X}}_2=(0,\,-0{,}5,\,0,\,1,\,-0{,}5,\,0)^T\]
Pour \(\textbf{Y}\), la moyenne vaut \(60/6=10\), et \(\sum_iX_{1,i}Y_i=-14-6+0+0+10+30=20\), d'où une pente de 2 et \(\widetilde{\textbf{Y}}=\textbf{Y}-10\times\textbf{1}-2\,\textbf{X}_1\), soit :
\[\widetilde{\textbf{Y}}=(1,\,-2,\,1,\,1,\,-2,\,1)^T\]
On a \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2=0{,}25+1+0{,}25=1{,}5\) et \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}=0+1+0+1+1+0=3\), donc \(\widehat{b}_2=3/1{,}5=2\) : c'est bien la troisième coordonnée de \(\widehat{\textbf{b}}\). On vérifie aussi la seconde égalité de la question (c) : \(\widetilde{\textbf{X}}_2^T\textbf{Y}=0-3+0+11-5+0=3\), qui donne le même coefficient.

Les résidus de la régression entre résidus sont \(\widetilde{\textbf{Y}}-2\,\widetilde{\textbf{X}}_2=(1,\,-1,\,1,\,-1,\,-1,\,1)^T\) : ce sont exactement les résidus \(\widehat{\textbf{u}}\) de la régression complète, et \(\text{SCR}=6\). Avec \(n-K=6-3=3\), on a \(\widehat{\sigma^2}=6/3=2\), et la variance estimée de \(\widehat{b}_2\) vaut \(2/1{,}5=4/3\), soit un écart-type d'environ \(1{,}155\). On retrouve le terme diagonal \(2/3\) de \((\textbf{X}^T\textbf{X})^{-1}\) relatif à \(\textbf{X}_2\), multiplié par \(\widehat{\sigma^2}=2\) : la formule d'inversion par blocs montre en effet que ce bloc de \((\textbf{X}^T\textbf{X})^{-1}\) est \((\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\). Un logiciel appliqué à la régression entre résidus diviserait la somme des carrés des résidus par \(n-K_2=5\) : il trouverait \(6/5=1{,}2\), une variance de \(1{,}2/1{,}5=0{,}8\) et un écart-type d'environ \(0{,}894\), trop petit d'un facteur \(\sqrt{5/3}\approx 1{,}291\).

Enfin, la régression de \(\textbf{Y}\) sur la constante et \(\textbf{X}_2\) seul a pour pente \(\sum_iX_{2,i}(Y_i-10)/\sum_iX_{2,i}^2=(3+4+0+1+0+5)/4=13/4=3{,}25\), et non 2. L'écart vient de ce que la variable omise \(\textbf{X}_1\) est corrélée à \(\textbf{X}_2\) (\(\textbf{X}_1^T\textbf{X}_2=5\neq 0\)) et a un coefficient non nul : il vaut \(\widehat{b}_1\times 5/4=1{,}25\), où \(5/4\) est la pente de la régression de \(\textbf{X}_1\) sur \(\textbf{X}_2\). Le théorème de Frisch-Waugh-Lovell dit précisément comment corriger : régresser \(\textbf{Y}\) sur la part de \(\textbf{X}_2\) que \(\textbf{X}_1\) n'explique pas.

Ce résultat a trois usages principaux. Il donne un sens précis à l'interprétation « toutes choses égales par ailleurs » d'un coefficient de régression multiple, et permet de la représenter : le nuage des points \((\widetilde{X}_{2,i},\widetilde{Y}_i)\), dont la droite des moindres carrés passant par l'origine a pour pente \(\widehat{b}_2\), est le nuage partiel de la figure interactive de la partie du cours consacrée aux effets marginaux ; il révèle les points influents ou une forme non linéaire qu'un nuage de \(Y\) contre \(X_2\) masquerait. Il allège les calculs lorsque \(\textbf{X}_1\) compte de très nombreuses colonnes, comme des indicatrices d'individus ou de dates. Enfin, il sert d'outil de démonstration : formule du biais de variable omise, variance d'un coefficient, et, plus récemment, méthodes d'apprentissage automatique qui « partialisent » une variable de traitement et la variable expliquée avant de régresser un résidu sur l'autre.""",
   'the Frisch-Waugh-Lovell theorem',
   r"""This problem establishes the Frisch-Waugh-Lovell theorem, which obtains the coefficients of a group of regressors in a multiple regression by a regression between residuals, and then draws several consequences from it.

Let \(n\) and \(K\) be two natural numbers, with \(K\geq 2\) and \(n>K\). Consider the model \(\textbf{Y}=\textbf{X}\textbf{b}+\textbf{u}\), where \(\textbf{X}\) is a non-random matrix with \(n\) rows and \(K\) columns, of rank \(K\), and where the disturbances satisfy the Gauss-Markov assumptions, with \(\text{\textbf{Var}}(\textbf{u})=\sigma^2\textbf{I}_n\). The columns of \(\textbf{X}\) are split into two blocks, \(\textbf{X}=(\textbf{X}_1\;\;\textbf{X}_2)\), where \(\textbf{X}_1\) has \(K_1\) columns and \(\textbf{X}_2\) has \(K_2\), with \(K_1\geq 1\), \(K_2\geq 1\) and \(K_1+K_2=K\). The vector of coefficients, \(\textbf{b}=(\textbf{b}_1^T,\textbf{b}_2^T)^T\), and the ordinary least squares estimator, \(\widehat{\textbf{b}}=(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{Y}=(\widehat{\textbf{b}}_1^T,\widehat{\textbf{b}}_2^T)^T\), are split in the same way, and \(\widehat{\textbf{u}}:=\textbf{Y}-\textbf{X}\widehat{\textbf{b}}\) denotes the vector of residuals. As in the course, for any matrix \(\textbf{Z}\) with \(n\) rows such that \(\textbf{Z}^T\textbf{Z}\) is invertible, let \(\textbf{H}_{\textbf{Z}}:=\textbf{Z}(\textbf{Z}^T\textbf{Z})^{-1}\textbf{Z}^T\) and \(\textbf{M}_{\textbf{Z}}:=\textbf{I}_n-\textbf{H}_{\textbf{Z}}\). Finally, let \(\textbf{H}_1:=\textbf{H}_{\textbf{X}_1}\), \(\textbf{M}_1:=\textbf{M}_{\textbf{X}_1}\), \(\widetilde{\textbf{Y}}:=\textbf{M}_1\textbf{Y}\) and \(\widetilde{\textbf{X}}_2:=\textbf{M}_1\textbf{X}_2\): these are the residuals of the regressions of \(\textbf{Y}\) and of each column of \(\textbf{X}_2\) on the columns of \(\textbf{X}_1\).

(a) Justify that the matrix \(\textbf{M}_1\) is well defined, recall why it is symmetric, idempotent and satisfies \(\textbf{M}_1\textbf{X}_1=\textbf{0}\), then show that the matrix \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) is invertible.

(b) Write the normal equations \(\textbf{X}^T\textbf{X}\widehat{\textbf{b}}=\textbf{X}^T\textbf{Y}\) by blocks, and deduce that \(\textbf{X}_1^T\widehat{\textbf{u}}=\textbf{0}\).

(c) Prove the Frisch-Waugh-Lovell theorem:
\[\widehat{\textbf{b}}_2=\left(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\right)^{-1}\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}\]
Also show that \(\widehat{\textbf{b}}_2=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\widetilde{\textbf{X}}_2^T\textbf{Y}\), and interpret these two equalities.

(d) Show that the residuals of the regression of \(\widetilde{\textbf{Y}}\) on \(\widetilde{\textbf{X}}_2\) are exactly the residuals \(\widehat{\textbf{u}}\) of the full regression, then that \(\text{\textbf{Var}}(\widehat{\textbf{b}}_2)=\sigma^2(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\). A software package that estimates the regression of \(\widetilde{\textbf{Y}}\) on \(\widetilde{\textbf{X}}_2\), without a constant, divides the residual sum of squares by \(n-K_2\): what must be corrected to obtain the right standard errors?

(e) Show that, if \(\textbf{X}_1^T\textbf{X}_2=\textbf{0}\), then \(\widehat{\textbf{b}}_2\) is the estimator of the regression of \(\textbf{Y}\) on \(\textbf{X}_2\) alone. Then assume that \(\textbf{X}_1=\textbf{1}\), the vector whose \(n\) coordinates equal 1, and that \(K_2=1\), the block \(\textbf{X}_2\) being a vector \(\textbf{x}=(x_1,\ldots,x_n)^T\): write the real number \(\widehat{b}_2\) explicitly in terms of the observations, and recognise a result of chapter 2.

(f) Assume that the \(n\) observations are divided into \(G\) non-empty groups and that \(\textbf{X}_1\) is the matrix with \(n\) rows and \(G\) columns of the indicators of these groups: its coefficient in row \(i\) and column \(g\) equals 1 if observation \(i\) belongs to group \(g\), and 0 otherwise. Let \(n_g\) be the size of group \(g\), \(g(i)\) the group of observation \(i\) and, for any vector \(\textbf{z}=(z_1,\ldots,z_n)^T\), \(\overline{z}_g\) the mean of the \(z_i\) of group \(g\). Show that coordinate \(i\) of the vector \(\textbf{M}_1\textbf{z}\) equals \(z_i-\overline{z}_{g(i)}\). Deduce a way of obtaining \(\widehat{\textbf{b}}_2\) without estimating the \(G\) coefficients of the indicators, and give two situations where it is used.

(g) Consider again the data set (N): \(\textbf{X}_1=(-2,-1,0,0,1,2)^T\), \(\textbf{X}_2=(-1,-1,0,1,0,1)^T\) and \(\textbf{Y}=(7,6,11,11,10,15)^T\), for which least squares give \(\widehat{\textbf{b}}=(10,1,2)^T\) and \(\widehat{\textbf{u}}=(1,-1,1,-1,-1,1)^T\). The first block is made of the constant and of the variable \(\textbf{X}_1\) of data set (N) (\(K_1=2\)), and the second block of the variable \(\textbf{X}_2\) (\(K_2=1\)). Compute \(\widetilde{\textbf{X}}_2\), \(\widetilde{\textbf{Y}}\), then \(\widehat{b}_2\) by the theorem, and check the results of question (d): residuals, estimated variance of \(\widehat{b}_2\) with \(\widehat{\sigma^2}=\text{RSS}/(n-K)\), and the standard error that a software package would display for the regression between residuals. Finally, compare with the slope of the regression of \(\textbf{Y}\) on the constant and \(\textbf{X}_2\) alone.""",
   r"""(a) The columns of \(\textbf{X}_1\) are columns of \(\textbf{X}\). Since \(\textbf{X}\) has rank \(K\), its \(K\) columns form a linearly independent family, and any subfamily of a linearly independent family is linearly independent: \(\textbf{X}_1\) therefore has rank \(K_1\). The matrix \(\textbf{X}_1^T\textbf{X}_1\), square of order \(K_1\), is then invertible. Indeed, if a vector \(\textbf{v}\) of \(\R^{K_1}\) satisfies \(\textbf{X}_1^T\textbf{X}_1\textbf{v}=\textbf{0}\), then \(\textbf{v}^T\textbf{X}_1^T\textbf{X}_1\textbf{v}=(\textbf{X}_1\textbf{v})^T(\textbf{X}_1\textbf{v})=0\): since this sum of the squares of the coordinates of \(\textbf{X}_1\textbf{v}\) is zero, \(\textbf{X}_1\textbf{v}=\textbf{0}\), and then \(\textbf{v}=\textbf{0}\) because the columns of \(\textbf{X}_1\) are linearly independent. The kernel of \(\textbf{X}_1^T\textbf{X}_1\) is reduced to the zero vector, and \(\textbf{M}_1\) is well defined.

The computations of the course showing that \(\textbf{M}_{\textbf{X}}\) is symmetric, idempotent and satisfies \(\textbf{M}_{\textbf{X}}\textbf{X}=\textbf{0}\) only use the invertibility of \(\textbf{X}^T\textbf{X}\) and the symmetry of its inverse: they apply word for word to \(\textbf{X}_1\). Hence \(\textbf{M}_1^T=\textbf{M}_1\), \(\textbf{M}_1^2=\textbf{M}_1\) and \(\textbf{M}_1\textbf{X}_1=\textbf{0}\).

The matrix \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) is square of order \(K_2\); it suffices to show that its kernel is reduced to the zero vector. Let \(\textbf{v}\) be a vector of \(\R^{K_2}\) such that \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\textbf{v}=\textbf{0}\). As above, \(\widetilde{\textbf{X}}_2\textbf{v}=\textbf{0}\), that is \(\textbf{M}_1\textbf{X}_2\textbf{v}=\textbf{0}\), or again \(\textbf{X}_2\textbf{v}=\textbf{H}_1\textbf{X}_2\textbf{v}=\textbf{X}_1\textbf{w}\), where \(\textbf{w}:=(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T\textbf{X}_2\textbf{v}\). Hence:
\[\textbf{X}\begin{pmatrix}-\textbf{w}\\\textbf{v}\end{pmatrix}=-\textbf{X}_1\textbf{w}+\textbf{X}_2\textbf{v}=\textbf{0}\]
Since the columns of \(\textbf{X}\) are linearly independent, the vector made of \(-\textbf{w}\) and \(\textbf{v}\) is zero, and in particular \(\textbf{v}=\textbf{0}\): the matrix \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) is invertible. In other words, no non-zero linear combination of the columns of \(\textbf{X}_2\) is entirely explained by the columns of \(\textbf{X}_1\): \(\textbf{X}_2\) keeps a variation of its own, which makes it possible to estimate \(\textbf{b}_2\).

(b) By definition of \(\widehat{\textbf{b}}\), \(\textbf{X}^T\textbf{X}\widehat{\textbf{b}}=\textbf{X}^T\textbf{Y}\). The block product gives:
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}\textbf{X}_1^T\textbf{X}_1&\textbf{X}_1^T\textbf{X}_2\\\textbf{X}_2^T\textbf{X}_1&\textbf{X}_2^T\textbf{X}_2\end{pmatrix}\]
and:
\[\textbf{X}^T\textbf{Y}=\begin{pmatrix}\textbf{X}_1^T\textbf{Y}\\\textbf{X}_2^T\textbf{Y}\end{pmatrix}\]
The normal equations are therefore:
\[\left\{\begin{aligned}\textbf{X}_1^T\textbf{X}_1\widehat{\textbf{b}}_1+\textbf{X}_1^T\textbf{X}_2\widehat{\textbf{b}}_2&=\textbf{X}_1^T\textbf{Y}\\\textbf{X}_2^T\textbf{X}_1\widehat{\textbf{b}}_1+\textbf{X}_2^T\textbf{X}_2\widehat{\textbf{b}}_2&=\textbf{X}_2^T\textbf{Y}\end{aligned}\right.\]
The first equation reads \(\textbf{X}_1^T(\textbf{Y}-\textbf{X}_1\widehat{\textbf{b}}_1-\textbf{X}_2\widehat{\textbf{b}}_2)=\textbf{0}\), that is \(\textbf{X}_1^T\widehat{\textbf{u}}=\textbf{0}\): the residuals are orthogonal to each column of \(\textbf{X}_1\). The second one similarly gives \(\textbf{X}_2^T\widehat{\textbf{u}}=\textbf{0}\).

(c) Since the matrix \(\textbf{X}_1^T\textbf{X}_1\) is invertible, the first equation gives:
\[\widehat{\textbf{b}}_1=(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T\left(\textbf{Y}-\textbf{X}_2\widehat{\textbf{b}}_2\right)\]
This expression is substituted into the second equation, recognising \(\textbf{X}_1(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T=\textbf{H}_1\). This gives:
\[\textbf{X}_2^T\textbf{H}_1\left(\textbf{Y}-\textbf{X}_2\widehat{\textbf{b}}_2\right)+\textbf{X}_2^T\textbf{X}_2\widehat{\textbf{b}}_2=\textbf{X}_2^T\textbf{Y}\]
that is, grouping the terms:
\[\textbf{X}_2^T(\textbf{I}_n-\textbf{H}_1)\textbf{X}_2\,\widehat{\textbf{b}}_2=\textbf{X}_2^T(\textbf{I}_n-\textbf{H}_1)\textbf{Y}\]
in other words \(\textbf{X}_2^T\textbf{M}_1\textbf{X}_2\widehat{\textbf{b}}_2=\textbf{X}_2^T\textbf{M}_1\textbf{Y}\). Now \(\textbf{M}_1\) is symmetric and idempotent, so \(\textbf{M}_1=\textbf{M}_1^T\textbf{M}_1\), hence, on the one hand:
\[\textbf{X}_2^T\textbf{M}_1\textbf{X}_2=(\textbf{M}_1\textbf{X}_2)^T(\textbf{M}_1\textbf{X}_2)=\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\]
and, on the other hand:
\[\textbf{X}_2^T\textbf{M}_1\textbf{Y}=(\textbf{M}_1\textbf{X}_2)^T(\textbf{M}_1\textbf{Y})=\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}\]
This gives \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\widehat{\textbf{b}}_2=\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}\) and, since the matrix \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) is invertible by question (a):
\[\widehat{\textbf{b}}_2=\left(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\right)^{-1}\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}\]
Moreover, using only the symmetry of \(\textbf{M}_1\), we also have \(\textbf{X}_2^T\textbf{M}_1\textbf{Y}=(\textbf{M}_1\textbf{X}_2)^T\textbf{Y}=\widetilde{\textbf{X}}_2^T\textbf{Y}\), hence \(\widehat{\textbf{b}}_2=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\widetilde{\textbf{X}}_2^T\textbf{Y}\).

The first equality says that \(\widehat{\textbf{b}}_2\) is the least squares estimator of the regression, without a constant, of \(\widetilde{\textbf{Y}}\) on \(\widetilde{\textbf{X}}_2\). It can therefore be obtained in two steps: first remove from \(\textbf{Y}\) and from each column of \(\textbf{X}_2\) everything that is linearly explained by \(\textbf{X}_1\), then regress the residual of \(\textbf{Y}\) on the residuals of \(\textbf{X}_2\). This is the exact meaning of the phrase “all other things being equal”: only the part of the variation of \(\textbf{X}_2\) that is not linearly related to \(\textbf{X}_1\) is used to estimate \(\textbf{b}_2\). The second equality shows that purging \(\textbf{Y}\) is unnecessary to obtain the coefficient: purging \(\textbf{X}_2\) is enough. Swapping the roles of the two blocks, \(\widehat{\textbf{b}}_1\) is obtained in the same way from the residuals of the regressions on \(\textbf{X}_2\).

(d) We have \(\widehat{\textbf{u}}=\textbf{Y}-\textbf{X}_1\widehat{\textbf{b}}_1-\textbf{X}_2\widehat{\textbf{b}}_2\). Multiplying on the left by \(\textbf{M}_1\), and since \(\textbf{M}_1\textbf{X}_1=\textbf{0}\), we get \(\textbf{M}_1\widehat{\textbf{u}}=\textbf{M}_1\textbf{Y}-\textbf{M}_1\textbf{X}_2\widehat{\textbf{b}}_2\), that is:
\[\textbf{M}_1\widehat{\textbf{u}}=\widetilde{\textbf{Y}}-\widetilde{\textbf{X}}_2\widehat{\textbf{b}}_2\]
By question (b), \(\textbf{X}_1^T\widehat{\textbf{u}}=\textbf{0}\), so \(\textbf{H}_1\widehat{\textbf{u}}=\textbf{X}_1(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T\widehat{\textbf{u}}=\textbf{0}\) and \(\textbf{M}_1\widehat{\textbf{u}}=\widehat{\textbf{u}}\). Hence \(\widetilde{\textbf{Y}}-\widetilde{\textbf{X}}_2\widehat{\textbf{b}}_2=\widehat{\textbf{u}}\). Since \(\widehat{\textbf{b}}_2\) is, by question (c), the coefficient of the regression of \(\widetilde{\textbf{Y}}\) on \(\widetilde{\textbf{X}}_2\), the left-hand side is the vector of its residuals: it coincides with \(\widehat{\textbf{u}}\), and the two regressions have the same residual sum of squares.

Let \(\textbf{A}:=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\widetilde{\textbf{X}}_2^T\), so that \(\widehat{\textbf{b}}_2=\textbf{A}\textbf{Y}\) by question (c). Since \(\widetilde{\textbf{X}}_2^T=\textbf{X}_2^T\textbf{M}_1\), we have \(\textbf{A}\textbf{X}_1=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\textbf{X}_2^T\textbf{M}_1\textbf{X}_1=\textbf{0}\) and \(\textbf{A}\textbf{X}_2=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\textbf{X}_2^T\textbf{M}_1\textbf{X}_2=(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2=\textbf{I}_{K_2}\). Since \(\textbf{Y}=\textbf{X}_1\textbf{b}_1+\textbf{X}_2\textbf{b}_2+\textbf{u}\), this gives:
\[\widehat{\textbf{b}}_2=\textbf{b}_2+\textbf{A}\textbf{u}\]
We find again that \(\widehat{\textbf{b}}_2\) is unbiased, since \(\mathbb{E}[\textbf{u}]=\textbf{0}\), and, the matrix \(\textbf{A}\) being non-random:
\[\text{\textbf{Var}}(\widehat{\textbf{b}}_2)=\textbf{A}\,\text{\textbf{Var}}(\textbf{u})\,\textbf{A}^T=\sigma^2\textbf{A}\textbf{A}^T\]
Since the matrix \(\textbf{G}:=\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) is symmetric, we have \(\textbf{A}^T=\widetilde{\textbf{X}}_2\textbf{G}^{-1}\), and then \(\textbf{A}\textbf{A}^T=\textbf{G}^{-1}\textbf{G}\,\textbf{G}^{-1}=\textbf{G}^{-1}\), hence:
\[\text{\textbf{Var}}(\widehat{\textbf{b}}_2)=\sigma^2(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\]
The unbiased estimator of \(\sigma^2\) is \(\widehat{\sigma^2}=\widehat{\textbf{u}}^T\widehat{\textbf{u}}/(n-K)\): the full regression estimates \(K\) coefficients. The software package that regresses \(\widetilde{\textbf{Y}}\) on \(\widetilde{\textbf{X}}_2\) finds the same residual sum of squares, but divides it by \(n-K_2\), because it does not know that the \(K_1\) coefficients of \(\textbf{X}_1\) were estimated in the first step. Its estimated variance is too small, and its standard errors must be multiplied by \(\sqrt{(n-K_2)/(n-K)}\). The coefficient is right, but not its standard error, unless \(K_1\) is negligible compared with \(n\).

(e) If \(\textbf{X}_1^T\textbf{X}_2=\textbf{0}\), then \(\textbf{H}_1\textbf{X}_2\) is zero, as the product of \(\textbf{X}_1(\textbf{X}_1^T\textbf{X}_1)^{-1}\) and \(\textbf{X}_1^T\textbf{X}_2\), so \(\widetilde{\textbf{X}}_2=\textbf{X}_2\), and the second equality of question (c) gives \(\widehat{\textbf{b}}_2=(\textbf{X}_2^T\textbf{X}_2)^{-1}\textbf{X}_2^T\textbf{Y}\): this is the estimator of the regression of \(\textbf{Y}\) on \(\textbf{X}_2\) alone. When the two blocks of regressors are orthogonal, omitting \(\textbf{X}_1\) therefore does not change the estimate of \(\textbf{b}_2\): this is the case where the omitted variable bias is zero. As soon as \(\textbf{X}_1^T\textbf{X}_2\neq\textbf{0}\), the two estimates generally differ.

If \(\textbf{X}_1=\textbf{1}\), then \(\textbf{1}^T\textbf{1}=n\), so \(\textbf{H}_1=\frac{1}{n}\textbf{1}\textbf{1}^T\). For any vector \(\textbf{z}\), \(\textbf{1}^T\textbf{z}=z_1+\cdots+z_n\), so \(\textbf{H}_1\textbf{z}=\overline{\textbf{z}}\,\textbf{1}\), where \(\overline{\textbf{z}}\) is the mean of the coordinates of \(\textbf{z}\), and \(\textbf{M}_1\textbf{z}=\textbf{z}-\overline{\textbf{z}}\,\textbf{1}\): the matrix \(\textbf{M}_1\) centres vectors. Thus the coordinates of \(\widetilde{\textbf{X}}_2\) are the \(x_i-\overline{\textbf{x}}\), and those of \(\widetilde{\textbf{Y}}\) are the \(Y_i-\overline{\textbf{Y}}\). With \(K_2=1\), the matrix \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2\) is a real number, and the theorem gives:
\[\widehat{b}_2=\dfrac{\sum_{i=1}^{n}(x_i-\overline{\textbf{x}})(Y_i-\overline{\textbf{Y}})}{\sum_{i=1}^{n}(x_i-\overline{\textbf{x}})^2}\]
We recognise the estimator of the slope of the simple linear regression of chapter 2. The theorem generalises this result: in the simple regression, the constant “absorbs” the means, and the deviations from the mean are regressed; in the multiple regression, the block \(\textbf{X}_1\) absorbs everything that is linearly explained by its columns.

(f) Each observation belongs to exactly one group. The coefficient of \(\textbf{X}_1^T\textbf{X}_1\) in row \(g\) and column \(h\) is the inner product of the indicators of groups \(g\) and \(h\): it counts the observations that belong to both groups, and therefore equals \(n_g\) if \(g=h\) and 0 otherwise. Thus \(\textbf{X}_1^T\textbf{X}_1\) is the diagonal matrix of the sizes \(n_1,\ldots,n_G\), invertible since the groups are non-empty. Similarly, coordinate \(g\) of the vector \(\textbf{X}_1^T\textbf{z}\) is the sum of the \(z_i\) of group \(g\), equal to \(n_g\overline{z}_g\). Hence:
\[(\textbf{X}_1^T\textbf{X}_1)^{-1}\textbf{X}_1^T\textbf{z}=\left(\overline{z}_1,\ldots,\overline{z}_G\right)^T\]
Row \(i\) of \(\textbf{X}_1\) contains a single 1, in column \(g(i)\): coordinate \(i\) of the vector \(\textbf{H}_1\textbf{z}\) is therefore \(\overline{z}_{g(i)}\), and that of \(\textbf{M}_1\textbf{z}=\textbf{z}-\textbf{H}_1\textbf{z}\) equals \(z_i-\overline{z}_{g(i)}\).

By question (c), \(\widehat{\textbf{b}}_2\) is therefore obtained by subtracting from \(Y_i\) and from each regressor of \(\textbf{X}_2\) their mean in the group of observation \(i\), then regressing, without a constant, the deviations of \(\textbf{Y}\) on the deviations of the regressors. No matrix of order \(G\) is ever estimated or inverted. This is the within, or fixed effects, estimator of panel data (applied econometrics course, chapter 3), where the groups are the individuals, who may number in the thousands. It is also the case of seasonal variables: regressing series seasonally adjusted by quarter indicators gives the same coefficients as including these indicators in the regression (Lovell, 1963). Frisch and Waugh (1933) had established the result for a linear trend: removing the trend from each series and then regressing is equivalent to including the trend among the regressors. By question (d), the standard errors must then account for the \(G\) estimated means: the residual sum of squares is divided by \(n-G-K_2\), and not by \(n-K_2\).

(g) The first block has columns \(\textbf{1}\) and \(\textbf{X}_1\). These two vectors are orthogonal, because \(\textbf{X}_1\) is centred; the regression of a vector \(\textbf{z}\) on this block therefore has the mean of \(\textbf{z}\) as its constant, and \(\sum_iX_{1,i}z_i/\sum_iX_{1,i}^2\) as its slope, with \(\sum_iX_{1,i}^2=4+1+0+0+1+4=10\).

For \(\textbf{X}_2\), the mean is zero, and \(\sum_iX_{1,i}X_{2,i}=2+1+0+0+0+2=5\), hence a slope of \(0.5\) and \(\widetilde{\textbf{X}}_2=\textbf{X}_2-0.5\,\textbf{X}_1\), that is:
\[\widetilde{\textbf{X}}_2=(0,\,-0.5,\,0,\,1,\,-0.5,\,0)^T\]
For \(\textbf{Y}\), the mean is \(60/6=10\), and \(\sum_iX_{1,i}Y_i=-14-6+0+0+10+30=20\), hence a slope of 2 and \(\widetilde{\textbf{Y}}=\textbf{Y}-10\times\textbf{1}-2\,\textbf{X}_1\), that is:
\[\widetilde{\textbf{Y}}=(1,\,-2,\,1,\,1,\,-2,\,1)^T\]
We have \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2=0.25+1+0.25=1.5\) and \(\widetilde{\textbf{X}}_2^T\widetilde{\textbf{Y}}=0+1+0+1+1+0=3\), so \(\widehat{b}_2=3/1.5=2\): this is indeed the third coordinate of \(\widehat{\textbf{b}}\). The second equality of question (c) can also be checked: \(\widetilde{\textbf{X}}_2^T\textbf{Y}=0-3+0+11-5+0=3\), which gives the same coefficient.

The residuals of the regression between residuals are \(\widetilde{\textbf{Y}}-2\,\widetilde{\textbf{X}}_2=(1,\,-1,\,1,\,-1,\,-1,\,1)^T\): these are exactly the residuals \(\widehat{\textbf{u}}\) of the full regression, and \(\text{RSS}=6\). With \(n-K=6-3=3\), \(\widehat{\sigma^2}=6/3=2\), and the estimated variance of \(\widehat{b}_2\) is \(2/1.5=4/3\), a standard error of about \(1.155\). This is the diagonal term \(2/3\) of \((\textbf{X}^T\textbf{X})^{-1}\) for \(\textbf{X}_2\), multiplied by \(\widehat{\sigma^2}=2\): the block inversion formula indeed shows that this block of \((\textbf{X}^T\textbf{X})^{-1}\) is \((\widetilde{\textbf{X}}_2^T\widetilde{\textbf{X}}_2)^{-1}\). A software package applied to the regression between residuals would divide the residual sum of squares by \(n-K_2=5\): it would find \(6/5=1.2\), a variance of \(1.2/1.5=0.8\) and a standard error of about \(0.894\), too small by a factor \(\sqrt{5/3}\approx 1.291\).

Finally, the regression of \(\textbf{Y}\) on the constant and \(\textbf{X}_2\) alone has slope \(\sum_iX_{2,i}(Y_i-10)/\sum_iX_{2,i}^2=(3+4+0+1+0+5)/4=13/4=3.25\), and not 2. The gap comes from the fact that the omitted variable \(\textbf{X}_1\) is correlated with \(\textbf{X}_2\) (\(\textbf{X}_1^T\textbf{X}_2=5\neq 0\)) and has a non-zero coefficient: it equals \(\widehat{b}_1\times 5/4=1.25\), where \(5/4\) is the slope of the regression of \(\textbf{X}_1\) on \(\textbf{X}_2\). The Frisch-Waugh-Lovell theorem says precisely how to correct it: regress \(\textbf{Y}\) on the part of \(\textbf{X}_2\) that \(\textbf{X}_1\) does not explain.

This result has three main uses. It gives a precise meaning to the “all other things being equal” interpretation of a multiple regression coefficient, and makes it possible to represent it: the cloud of points \((\widetilde{X}_{2,i},\widetilde{Y}_i)\), whose least squares line through the origin has slope \(\widehat{b}_2\), is the partial cloud of the interactive figure of the part of the course devoted to marginal effects; it reveals influential points or a non-linear shape that a cloud of \(Y\) against \(X_2\) would hide. It lightens computations when \(\textbf{X}_1\) has a very large number of columns, such as indicators of individuals or dates. Finally, it serves as a tool for proofs: omitted variable bias formula, variance of a coefficient and, more recently, machine learning methods that “partial out” a treatment variable and the dependent variable before regressing one residual on the other.""",
   niveau=3)

# ---------------------------------------------------------------------------------------------- 3.3.1
ex('3.3.1', 'l’effet d’une perturbation sur les estimateurs',
   N_FR + INV_FR + r"""

(a) Rappeler pourquoi \(\widehat{\textbf{b}}-\textbf{b}=\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{u}\). Calculer la variation des trois estimateurs lorsque seule la perturbation de la première observation vaut 1, les autres étant nulles.

(b) En déduire que \(\widehat{\textbf{b}}\) est sans biais lorsque \(\mathbb{E}[\textbf{u}]=\textbf{0}\).

(c) On suppose maintenant que \(\mathbb{E}[u_i]=0{,}5X_{2,i}\), par exemple parce qu'une variable omise est proportionnelle à \(X_2\). Calculer \(\mathbb{E}[\widehat{\textbf{b}}]\). Quel coefficient est biaisé ?""",
   r"""(a) On remplace \(\textbf{Y}\) par \(\textbf{X}\textbf{b}+\textbf{u}\) dans la formule des estimateurs : \(\widehat{\textbf{b}}=\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{X}\textbf{b}+\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{u}=\textbf{b}+\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{u}\). Si \(\textbf{u}=(1,0,0,0,0,0)^T\), alors \(\textbf{X}^T\textbf{u}\) est la première ligne de \(\textbf{X}\), soit \((1,-2,-1)^T\), et :
\[\widehat{\textbf{b}}-\textbf{b}=\begin{pmatrix}1/6\\-8/15+1/3\\2/3-2/3\end{pmatrix}=\begin{pmatrix}1/6\\-0{,}2\\0\end{pmatrix}\]
Une perturbation positive sur la première observation relève la constante de \(1/6\) et abaisse la pente de \(X_1\) de \(0{,}2\), sans toucher à celle de \(X_2\).

(b) La matrice \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\) n'est pas aléatoire, et l'espérance est linéaire : \(\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\mathbb{E}[\textbf{u}]=\textbf{b}\). Les effets des perturbations, comme celui de la question (a), se compensent en moyenne.

(c) Ici, \(\mathbb{E}[\textbf{u}]=0{,}5\textbf{X}_2\), qui est la troisième colonne de \(\textbf{X}\) multipliée par \(0{,}5\). Or \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{X}\) est l'identité, si bien que \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{X}_2=(0,0,1)^T\). Ainsi :
\[\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+0{,}5\begin{pmatrix}0\\0\\1\end{pmatrix}=\begin{pmatrix}b_0\\b_1\\b_2+0{,}5\end{pmatrix}\]
Seul le coefficient de \(X_2\) est biaisé, de \(0{,}5\) : une erreur moyenne proportionnelle à un régresseur est absorbée par le coefficient de ce régresseur, comme une erreur moyenne constante est absorbée par la constante.""",
   'the effect of a disturbance on the estimators',
   N_EN + INV_EN + r"""

(a) Recall why \(\widehat{\textbf{b}}-\textbf{b}=\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{u}\). Compute the change in the three estimators when only the disturbance of the first observation equals 1, the others being zero.

(b) Deduce that \(\widehat{\textbf{b}}\) is unbiased when \(\mathbb{E}[\textbf{u}]=\textbf{0}\).

(c) Now assume that \(\mathbb{E}[u_i]=0.5X_{2,i}\), for instance because an omitted variable is proportional to \(X_2\). Compute \(\mathbb{E}[\widehat{\textbf{b}}]\). Which coefficient is biased?""",
   r"""(a) In the formula of the estimators, \(\textbf{Y}\) is replaced by \(\textbf{X}\textbf{b}+\textbf{u}\): \(\widehat{\textbf{b}}=\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{X}\textbf{b}+\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{u}=\textbf{b}+\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{u}\). If \(\textbf{u}=(1,0,0,0,0,0)^T\), then \(\textbf{X}^T\textbf{u}\) is the first row of \(\textbf{X}\), that is \((1,-2,-1)^T\), and:
\[\widehat{\textbf{b}}-\textbf{b}=\begin{pmatrix}1/6\\-8/15+1/3\\2/3-2/3\end{pmatrix}=\begin{pmatrix}1/6\\-0.2\\0\end{pmatrix}\]
A positive disturbance on the first observation raises the constant by \(1/6\) and lowers the slope of \(X_1\) by \(0.2\), without affecting that of \(X_2\).

(b) The matrix \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\) is not random, and the expectation is linear: \(\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\mathbb{E}[\textbf{u}]=\textbf{b}\). The effects of the disturbances, like that of question (a), offset each other on average.

(c) Here, \(\mathbb{E}[\textbf{u}]=0.5\textbf{X}_2\), which is the third column of \(\textbf{X}\) multiplied by \(0.5\). Now \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{X}\) is the identity, so that \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{X}_2=(0,0,1)^T\). Thus:
\[\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+0.5\begin{pmatrix}0\\0\\1\end{pmatrix}=\begin{pmatrix}b_0\\b_1\\b_2+0.5\end{pmatrix}\]
Only the coefficient of \(X_2\) is biased, by \(0.5\): a mean error proportional to a regressor is absorbed by the coefficient of this regressor, just as a constant mean error is absorbed by the constant.""", 2)

# ---------------------------------------------------------------------------------------------- 3.3.2
ex('3.3.2', 'une somme bien estimée, une différence mal estimée',
   N_FR + INV_FR + r""" On prend \(\sigma^2=2\).

(a) Écrire la matrice de variance \(\text{\textbf{Var}}(\widehat{\textbf{b}})\). Calculer la corrélation entre \(\widehat{b}_1\) et \(\widehat{b}_2\).

(b) Calculer \(\text{\textbf{Var}}(\widehat{b}_1+\widehat{b}_2)\) et \(\text{\textbf{Var}}(\widehat{b}_1-\widehat{b}_2)\).

(c) Interpréter ces résultats au regard de la corrélation entre les deux régresseurs.""",
   r"""(a) On a \(\text{\textbf{Var}}(\widehat{\textbf{b}})=\sigma^2\left(\textbf{X}^T\textbf{X}\right)^{-1}\), d'où :
\[\text{\textbf{Var}}(\widehat{\textbf{b}})=\begin{pmatrix}1/3&0&0\\0&8/15&-2/3\\0&-2/3&4/3\end{pmatrix}\]
La corrélation entre \(\widehat{b}_1\) et \(\widehat{b}_2\) vaut \(-\frac{2}{3}\big/\sqrt{\frac{8}{15}\times\frac{4}{3}}=-0{,}667/0{,}843\approx -0{,}79\). La constante, elle, n'est corrélée à aucune pente, car les régresseurs sont centrés.

(b) La variance d'une somme ou d'une différence fait intervenir la covariance :
\[\text{\textbf{Var}}(\widehat{b}_1+\widehat{b}_2)=\dfrac{8}{15}+\dfrac{4}{3}+2\times\left(-\dfrac{2}{3}\right)\approx 0{,}533\qquad\text{\textbf{Var}}(\widehat{b}_1-\widehat{b}_2)=\dfrac{8}{15}+\dfrac{4}{3}-2\times\left(-\dfrac{2}{3}\right)=3{,}2\]

(c) Les deux régresseurs sont corrélés positivement (\(r\approx 0{,}79\)) : ils varient le plus souvent ensemble, et les données renseignent bien sur l'effet d'une hausse simultanée des deux, mesuré par \(b_1+b_2\), mais mal sur la part qui revient à chacun. Si l'on surestime \(b_1\), on sous-estime \(b_2\) pour reproduire le même effet conjoint, d'où la corrélation négative entre les estimateurs. La somme est estimée avec un écart-type de \(0{,}73\), la différence avec un écart-type de \(1{,}79\) : six fois plus de variance. C'est le symptôme typique de la quasi-multicolinéarité.""",
   'a well-estimated sum, a poorly estimated difference',
   N_EN + INV_EN + r""" Take \(\sigma^2=2\).

(a) Write the variance matrix \(\text{\textbf{Var}}(\widehat{\textbf{b}})\). Compute the correlation between \(\widehat{b}_1\) and \(\widehat{b}_2\).

(b) Compute \(\text{\textbf{Var}}(\widehat{b}_1+\widehat{b}_2)\) and \(\text{\textbf{Var}}(\widehat{b}_1-\widehat{b}_2)\).

(c) Interpret these results in the light of the correlation between the two regressors.""",
   r"""(a) We have \(\text{\textbf{Var}}(\widehat{\textbf{b}})=\sigma^2\left(\textbf{X}^T\textbf{X}\right)^{-1}\), hence:
\[\text{\textbf{Var}}(\widehat{\textbf{b}})=\begin{pmatrix}1/3&0&0\\0&8/15&-2/3\\0&-2/3&4/3\end{pmatrix}\]
The correlation between \(\widehat{b}_1\) and \(\widehat{b}_2\) is \(-\frac{2}{3}\big/\sqrt{\frac{8}{15}\times\frac{4}{3}}=-0.667/0.843\approx -0.79\). The constant is correlated with neither slope, because the regressors are centred.

(b) The variance of a sum or a difference involves the covariance:
\[\text{\textbf{Var}}(\widehat{b}_1+\widehat{b}_2)=\dfrac{8}{15}+\dfrac{4}{3}+2\times\left(-\dfrac{2}{3}\right)\approx 0.533\qquad\text{\textbf{Var}}(\widehat{b}_1-\widehat{b}_2)=\dfrac{8}{15}+\dfrac{4}{3}-2\times\left(-\dfrac{2}{3}\right)=3.2\]

(c) The two regressors are positively correlated (\(r\approx 0.79\)): they mostly vary together, and the data give good information on the effect of a simultaneous rise in both, measured by \(b_1+b_2\), but poor information on the share that goes to each. If \(b_1\) is overestimated, \(b_2\) is underestimated to reproduce the same joint effect, hence the negative correlation between the estimators. The sum is estimated with a standard deviation of \(0.73\), the difference with a standard deviation of \(1.79\): six times more variance. This is the typical symptom of near multicollinearity.""", 2)

# ---------------------------------------------------------------------------------------------- 3.3.3
ex('3.3.3', 'deux estimateurs concurrents sur le jeu de données (N)',
   N_FR + r""" Les moindres carrés donnent \(\widehat{b}_1=1\) et \(\widehat{b}_2=2\), avec \(\text{\textbf{Var}}(\widehat{b}_1)=4\sigma^2/15\) et \(\text{\textbf{Var}}(\widehat{b}_2)=2\sigma^2/3\). On considère les estimateurs \(\widetilde{b}_1:=Y_5-Y_3\) et \(\widetilde{b}_2:=Y_4-Y_3\).

(a) Écrire \(\widetilde{b}_1=\textbf{c}^T\textbf{Y}\) et vérifier les conditions d'absence de biais \(\textbf{c}^T\textbf{1}=0\), \(\textbf{c}^T\textbf{X}_1=1\) et \(\textbf{c}^T\textbf{X}_2=0\). Faire de même pour \(\widetilde{b}_2\).

(b) Calculer \(\widetilde{b}_1\), \(\widetilde{b}_2\) et leurs variances.

(c) Comparer aux moindres carrés et relier au théorème de Gauss-Markov.""",
   r"""(a) On a \(\widetilde{b}_1=\textbf{c}^T\textbf{Y}\) avec \(\textbf{c}=(0,0,-1,0,1,0)^T\). Alors \(\textbf{c}^T\textbf{1}=-1+1=0\), \(\textbf{c}^T\textbf{X}_1=-0+1=1\) et \(\textbf{c}^T\textbf{X}_2=-0+0=0\). Comme \(\mathbb{E}[\textbf{c}^T\textbf{Y}]=b_0\,\textbf{c}^T\textbf{1}+b_1\,\textbf{c}^T\textbf{X}_1+b_2\,\textbf{c}^T\textbf{X}_2\), on obtient \(\mathbb{E}[\widetilde{b}_1]=b_1\). De même, \(\widetilde{b}_2=\textbf{d}^T\textbf{Y}\) avec \(\textbf{d}=(0,0,-1,1,0,0)^T\), et \(\textbf{d}^T\textbf{1}=0\), \(\textbf{d}^T\textbf{X}_1=0\), \(\textbf{d}^T\textbf{X}_2=1\) : \(\widetilde{b}_2\) est sans biais pour \(b_2\). L'idée est de comparer deux observations qui ne diffèrent que par un régresseur.

(b) Sur les données, \(\widetilde{b}_1=10-11=-1\) et \(\widetilde{b}_2=11-11=0\). Leurs variances valent \(\sigma^2\textbf{c}^T\textbf{c}=2\sigma^2\) et \(\sigma^2\textbf{d}^T\textbf{d}=2\sigma^2\).

(c) Les moindres carrés donnent \(1\) et \(2\), avec des variances \(0{,}267\sigma^2\) et \(0{,}667\sigma^2\). Les estimateurs concurrents sont sans biais, mais leurs variances sont 7,5 fois et 3 fois plus grandes : ils n'utilisent que deux observations sur six. Le théorème de Gauss-Markov garantit que, parmi tous les estimateurs linéaires sans biais, celui des moindres carrés a la plus petite variance, coefficient par coefficient. L'écart entre \(-1\) et \(1\) pour \(b_1\) illustre ce que coûte, sur un échantillon, un estimateur trop dispersé.""",
   'two competing estimators on the data set (N)',
   N_EN + r""" Least squares give \(\widehat{b}_1=1\) and \(\widehat{b}_2=2\), with \(\text{\textbf{Var}}(\widehat{b}_1)=4\sigma^2/15\) and \(\text{\textbf{Var}}(\widehat{b}_2)=2\sigma^2/3\). Consider the estimators \(\widetilde{b}_1:=Y_5-Y_3\) and \(\widetilde{b}_2:=Y_4-Y_3\).

(a) Write \(\widetilde{b}_1=\textbf{c}^T\textbf{Y}\) and check the unbiasedness conditions \(\textbf{c}^T\textbf{1}=0\), \(\textbf{c}^T\textbf{X}_1=1\) and \(\textbf{c}^T\textbf{X}_2=0\). Do the same for \(\widetilde{b}_2\).

(b) Compute \(\widetilde{b}_1\), \(\widetilde{b}_2\) and their variances.

(c) Compare with least squares and relate to the Gauss-Markov theorem.""",
   r"""(a) We have \(\widetilde{b}_1=\textbf{c}^T\textbf{Y}\) with \(\textbf{c}=(0,0,-1,0,1,0)^T\). Then \(\textbf{c}^T\textbf{1}=-1+1=0\), \(\textbf{c}^T\textbf{X}_1=-0+1=1\) and \(\textbf{c}^T\textbf{X}_2=-0+0=0\). Since \(\mathbb{E}[\textbf{c}^T\textbf{Y}]=b_0\,\textbf{c}^T\textbf{1}+b_1\,\textbf{c}^T\textbf{X}_1+b_2\,\textbf{c}^T\textbf{X}_2\), this gives \(\mathbb{E}[\widetilde{b}_1]=b_1\). Likewise, \(\widetilde{b}_2=\textbf{d}^T\textbf{Y}\) with \(\textbf{d}=(0,0,-1,1,0,0)^T\), and \(\textbf{d}^T\textbf{1}=0\), \(\textbf{d}^T\textbf{X}_1=0\), \(\textbf{d}^T\textbf{X}_2=1\): \(\widetilde{b}_2\) is unbiased for \(b_2\). The idea is to compare two observations that differ by a single regressor.

(b) On the data, \(\widetilde{b}_1=10-11=-1\) and \(\widetilde{b}_2=11-11=0\). Their variances are \(\sigma^2\textbf{c}^T\textbf{c}=2\sigma^2\) and \(\sigma^2\textbf{d}^T\textbf{d}=2\sigma^2\).

(c) Least squares give \(1\) and \(2\), with variances \(0.267\sigma^2\) and \(0.667\sigma^2\). The competing estimators are unbiased, but their variances are 7.5 times and 3 times larger: they only use two observations out of six. The Gauss-Markov theorem guarantees that, among all linear unbiased estimators, the least squares one has the smallest variance, coefficient by coefficient. The gap between \(-1\) and \(1\) for \(b_1\) illustrates what an overly dispersed estimator costs on a sample.""", 2)

# ---------------------------------------------------------------------------------------------- 3.4.1
ex('3.4.1', 'variance des perturbations et degrés de liberté sur le jeu de données (N)',
   N_FR + N_RES_FR + r"""

(a) Calculer l'estimateur sans biais \(\widehat{\sigma^2}\) de la variance des perturbations.

(b) Quel estimateur obtiendrait-on en divisant par \(n\) ? Quel est son biais relatif ?

(c) Calculer le facteur de correction \(n/(n-k-1)\) pour \(n=6\), \(n=30\) et \(n=300\), avec \(k=2\) régresseurs. Quand la correction compte-t-elle ?""",
   r"""(a) On a \(\text{SCR}=1+1+1+1+1+1=6\), et \(n-k-1=6-2-1=3\) degrés de liberté, car trois paramètres ont été estimés :
\[\widehat{\sigma^2}=\dfrac{\text{SCR}}{n-k-1}=\dfrac{6}{3}=2\]

(b) En divisant par \(n=6\), on obtiendrait 1. Comme \(\mathbb{E}[\text{SCR}]=(n-k-1)\sigma^2\), l'espérance de cet estimateur vaut \(\frac{3}{6}\sigma^2=0{,}5\sigma^2\) : il sous-estime la variance de moitié. Les résidus sont contraints par trois équations normales, si bien qu'ils ne varient librement que dans un espace de dimension 3, et non 6.

(c) Les facteurs valent \(6/3=2\), \(30/27\approx 1{,}11\) et \(300/297\approx 1{,}01\). Sur un petit échantillon, ou dès que le nombre de régresseurs n'est pas négligeable devant \(n\), la correction est décisive ; sur un grand échantillon avec peu de régresseurs, elle ne change presque rien.""",
   'variance of the disturbances and degrees of freedom on the data set (N)',
   N_EN + N_RES_EN + r"""

(a) Compute the unbiased estimator \(\widehat{\sigma^2}\) of the variance of the disturbances.

(b) Which estimator would be obtained by dividing by \(n\)? What is its relative bias?

(c) Compute the correction factor \(n/(n-k-1)\) for \(n=6\), \(n=30\) and \(n=300\), with \(k=2\) regressors. When does the correction matter?""",
   r"""(a) We have \(\text{SCR}=1+1+1+1+1+1=6\), and \(n-k-1=6-2-1=3\) degrees of freedom, because three parameters have been estimated:
\[\widehat{\sigma^2}=\dfrac{\text{SCR}}{n-k-1}=\dfrac{6}{3}=2\]

(b) Dividing by \(n=6\) would give 1. Since \(\mathbb{E}[\text{SCR}]=(n-k-1)\sigma^2\), the expectation of this estimator is \(\frac{3}{6}\sigma^2=0.5\sigma^2\): it underestimates the variance by half. The residuals are constrained by three normal equations, so that they vary freely only in a space of dimension 3, not 6.

(c) The factors are \(6/3=2\), \(30/27\approx 1.11\) and \(300/297\approx 1.01\). On a small sample, or as soon as the number of regressors is not negligible compared with \(n\), the correction is decisive; on a large sample with few regressors, it changes almost nothing.""", 1)

# ---------------------------------------------------------------------------------------------- 3.4.2
ex('3.4.2', 'construire le tableau de résultats du jeu de données (N)',
   N_FR + N_RES_FR + INV_FR + r""" On a \(\widehat{\sigma^2}=2\).

(a) Calculer les erreurs-types des trois estimateurs.

(b) Calculer les statistiques \(t\) de nullité de chaque coefficient et présenter les résultats sous la forme d'un tableau de logiciel : coefficient, erreur-type, statistique \(t\).

(c) Avec 3 degrés de liberté, le quantile d'ordre \(97{,}5\) % de la loi de Student vaut \(3{,}182\). Que conclure pour chaque coefficient ?""",
   r"""(a) Les erreurs-types sont les racines des termes diagonaux de \(\widehat{\sigma^2}\left(\textbf{X}^T\textbf{X}\right)^{-1}\) : \(\sqrt{2/6}\approx 0{,}577\) pour la constante, \(\sqrt{8/15}\approx 0{,}730\) pour \(\widehat{b}_1\) et \(\sqrt{4/3}\approx 1{,}155\) pour \(\widehat{b}_2\).

(b) La statistique \(t\) est le rapport du coefficient à son erreur-type :
\[\begin{array}{lccc}&\text{Coefficient}&\text{Erreur-type}&t\\\text{Constante}&10&0{,}577&17{,}32\\X_1&1&0{,}730&1{,}37\\X_2&2&1{,}155&1{,}73\end{array}\]

(c) La constante est très significative (\(17{,}32>3{,}182\)). En revanche, ni \(\widehat{b}_1\) ni \(\widehat{b}_2\) ne sont significativement différents de 0 au niveau de 5 %, alors que le modèle explique 88,5 % de la dispersion de \(Y\). Deux causes se cumulent : un très petit échantillon, qui donne un quantile élevé, et la forte corrélation entre les régresseurs, qui gonfle les erreurs-types des pentes. Le test de Fisher de significativité globale, étudié au chapitre 5, permet de vérifier que les deux régresseurs sont pourtant utiles ensemble.""",
   'building the results table of the data set (N)',
   N_EN + N_RES_EN + INV_EN + r""" We have \(\widehat{\sigma^2}=2\).

(a) Compute the standard errors of the three estimators.

(b) Compute the \(t\) statistics for the nullity of each coefficient and present the results in the form of a software table: coefficient, standard error, \(t\) statistic.

(c) With 3 degrees of freedom, the quantile of order \(97.5\) % of the Student distribution is \(3.182\). What can be concluded for each coefficient?""",
   r"""(a) The standard errors are the square roots of the diagonal terms of \(\widehat{\sigma^2}\left(\textbf{X}^T\textbf{X}\right)^{-1}\): \(\sqrt{2/6}\approx 0.577\) for the constant, \(\sqrt{8/15}\approx 0.730\) for \(\widehat{b}_1\) and \(\sqrt{4/3}\approx 1.155\) for \(\widehat{b}_2\).

(b) The \(t\) statistic is the ratio of the coefficient to its standard error:
\[\begin{array}{lccc}&\text{Coefficient}&\text{Std. error}&t\\\text{Constant}&10&0.577&17.32\\X_1&1&0.730&1.37\\X_2&2&1.155&1.73\end{array}\]

(c) The constant is highly significant (\(17.32>3.182\)). On the other hand, neither \(\widehat{b}_1\) nor \(\widehat{b}_2\) is significantly different from 0 at the 5 % level, although the model explains 88.5 % of the dispersion of \(Y\). Two causes add up: a very small sample, which gives a high quantile, and the strong correlation between the regressors, which inflates the standard errors of the slopes. The Fisher test of overall significance, studied in chapter 5, makes it possible to check that the two regressors are nevertheless useful together.""", 2)

# ---------------------------------------------------------------------------------------------- 3.4.3
ex('3.4.3', 'des résidus de variances différentes',
   N_FR + N_RES_FR + r""" Les leviers valent \(0{,}567\), \(0{,}433\), \(0{,}167\), \(0{,}833\), \(0{,}433\) et \(0{,}567\), et \(\widehat{\sigma^2}=2\).

(a) Rappeler l'expression de \(\text{\textbf{Var}}(\widehat{u}_i)\) et calculer la variance estimée des résidus des observations 3 et 4.

(b) Calculer les résidus studentisés \(\widehat{u}_i/\sqrt{\widehat{\sigma^2}(1-h_{ii})}\) des six observations.

(c) Tous les résidus bruts ont la même valeur absolue. Pourquoi le résidu de l'observation 4 est-il pourtant le plus remarquable ?""",
   r"""(a) On a \(\text{\textbf{Var}}(\widehat{u}_i)=\sigma^2(1-h_{ii})\). Pour l'observation 3, la variance estimée vaut \(2\times(1-0{,}167)\approx 1{,}67\) ; pour l'observation 4, \(2\times(1-0{,}833)\approx 0{,}33\). Les résidus n'ont pas tous la même variance, même lorsque les perturbations sont homoscédastiques.

(b) Les dénominateurs valent \(\sqrt{2(1-h_{ii})}\), soit \(0{,}931\), \(1{,}065\), \(1{,}291\), \(0{,}577\), \(1{,}065\) et \(0{,}931\). Les résidus studentisés valent donc environ \(1{,}07\), \(-0{,}94\), \(0{,}77\), \(-1{,}73\), \(-0{,}94\) et \(1{,}07\).

(c) Un résidu brut de \(-1\) est banal pour l'observation 3, dont le résidu a une variance de \(1{,}67\), mais important pour l'observation 4, dont le résidu n'a qu'une variance de \(0{,}33\) : son fort levier attire la droite, ou plutôt le plan, vers elle, et la contraint à un petit résidu. Rapporté à son écart-type, le résidu de l'observation 4 est le plus grand de l'échantillon. C'est pourquoi l'on compare des résidus studentisés, et non des résidus bruts, pour repérer les observations atypiques. Aucun ne dépasse 2 ici, mais l'observation 4 mérite attention, d'autant plus que sa distance de Cook est élevée.""",
   'residuals with different variances',
   N_EN + N_RES_EN + r""" The leverages are \(0.567\), \(0.433\), \(0.167\), \(0.833\), \(0.433\) and \(0.567\), and \(\widehat{\sigma^2}=2\).

(a) Recall the expression of \(\text{\textbf{Var}}(\widehat{u}_i)\) and compute the estimated variance of the residuals of observations 3 and 4.

(b) Compute the studentised residuals \(\widehat{u}_i/\sqrt{\widehat{\sigma^2}(1-h_{ii})}\) of the six observations.

(c) All the raw residuals have the same absolute value. Why is the residual of observation 4 nevertheless the most remarkable?""",
   r"""(a) We have \(\text{\textbf{Var}}(\widehat{u}_i)=\sigma^2(1-h_{ii})\). For observation 3, the estimated variance is \(2\times(1-0.167)\approx 1.67\); for observation 4, \(2\times(1-0.833)\approx 0.33\). The residuals do not all have the same variance, even when the disturbances are homoskedastic.

(b) The denominators are \(\sqrt{2(1-h_{ii})}\), that is \(0.931\), \(1.065\), \(1.291\), \(0.577\), \(1.065\) and \(0.931\). The studentised residuals are therefore about \(1.07\), \(-0.94\), \(0.77\), \(-1.73\), \(-0.94\) and \(1.07\).

(c) A raw residual of \(-1\) is ordinary for observation 3, whose residual has a variance of \(1.67\), but large for observation 4, whose residual only has a variance of \(0.33\): its high leverage pulls the regression plane towards it and constrains it to a small residual. Relative to its standard deviation, the residual of observation 4 is the largest in the sample. This is why studentised residuals, and not raw residuals, are compared to spot atypical observations. None exceeds 2 here, but observation 4 deserves attention, all the more so as its Cook's distance is high.""", 2)

# ---------------------------------------------------------------------------------------------- 3.5.1
ex('3.5.1', 'moindres carrés ordinaires et généralisés sur trois observations',
   r"""On étudie le modèle sans constante \(Y_i=bX_i+u_i\) sur trois observations, \(\textbf{X}=(1,2,4)^T\) et \(\textbf{Y}=(2,3,9)^T\). Les perturbations sont non corrélées, de variance \(\text{\textbf{Var}}(u_i)=\sigma^2X_i\).

(a) Calculer l'estimateur des moindres carrés ordinaires \(\widehat{b}=\sum_iX_iY_i/\sum_iX_i^2\) et sa variance, \(\sigma^2\sum_iX_i^3/\left(\sum_iX_i^2\right)^2\).

(b) Diviser le modèle par \(\sqrt{X_i}\), puis en déduire l'estimateur des moindres carrés généralisés et sa variance.

(c) Comparer les deux estimateurs. Pourquoi l'estimateur généralisé s'interprète-t-il simplement ici ?""",
   r"""(a) On a \(\sum_iX_iY_i=2+6+36=44\) et \(\sum_iX_i^2=1+4+16=21\), d'où \(\widehat{b}=44/21\approx 2{,}095\). Sa variance vaut \(\sigma^2(1+8+64)/21^2=73\sigma^2/441\approx 0{,}166\sigma^2\).

(b) Le modèle transformé s'écrit \(Y_i/\sqrt{X_i}=b\sqrt{X_i}+u_i/\sqrt{X_i}\), et sa perturbation a la variance \(\sigma^2X_i/X_i=\sigma^2\) : il vérifie les hypothèses de Gauss-Markov. Les moindres carrés ordinaires appliqués au modèle transformé donnent l'estimateur des moindres carrés généralisés :
\[\widehat{b}_{\text{MCG}}=\dfrac{\sum_i\sqrt{X_i}\,Y_i/\sqrt{X_i}}{\sum_i\left(\sqrt{X_i}\right)^2}=\dfrac{\sum_iY_i}{\sum_iX_i}=\dfrac{14}{7}=2\]
Sa variance vaut \(\sigma^2/\sum_iX_i=\sigma^2/7\approx 0{,}143\sigma^2\).

(c) Les deux estimateurs sont sans biais, mais l'estimateur généralisé est plus précis, avec une variance inférieure de 14 % : c'est le théorème d'Aitken. Les moindres carrés ordinaires donnent beaucoup de poids à l'observation \(X_3=4\), dont la perturbation est la plus dispersée, alors que l'estimateur généralisé la pondère moins. Ici, l'estimateur généralisé est simplement le rapport des sommes, ou des moyennes, \(\overline{\textbf{Y}}/\overline{\textbf{X}}\) : quand la variance est proportionnelle au régresseur, c'est l'estimateur linéaire sans biais le plus précis.""",
   'ordinary and generalised least squares on three observations',
   r"""The model without a constant \(Y_i=bX_i+u_i\) is studied on three observations, \(\textbf{X}=(1,2,4)^T\) and \(\textbf{Y}=(2,3,9)^T\). The disturbances are uncorrelated, with variance \(\text{\textbf{Var}}(u_i)=\sigma^2X_i\).

(a) Compute the ordinary least squares estimator \(\widehat{b}=\sum_iX_iY_i/\sum_iX_i^2\) and its variance, \(\sigma^2\sum_iX_i^3/\left(\sum_iX_i^2\right)^2\).

(b) Divide the model by \(\sqrt{X_i}\), then deduce the generalised least squares estimator and its variance.

(c) Compare the two estimators. Why does the generalised estimator have a simple interpretation here?""",
   r"""(a) We have \(\sum_iX_iY_i=2+6+36=44\) and \(\sum_iX_i^2=1+4+16=21\), hence \(\widehat{b}=44/21\approx 2.095\). Its variance is \(\sigma^2(1+8+64)/21^2=73\sigma^2/441\approx 0.166\sigma^2\).

(b) The transformed model is \(Y_i/\sqrt{X_i}=b\sqrt{X_i}+u_i/\sqrt{X_i}\), and its disturbance has variance \(\sigma^2X_i/X_i=\sigma^2\): it satisfies the Gauss-Markov assumptions. Ordinary least squares applied to the transformed model give the generalised least squares estimator:
\[\widehat{b}_{\text{MCG}}=\dfrac{\sum_i\sqrt{X_i}\,Y_i/\sqrt{X_i}}{\sum_i\left(\sqrt{X_i}\right)^2}=\dfrac{\sum_iY_i}{\sum_iX_i}=\dfrac{14}{7}=2\]
Its variance is \(\sigma^2/\sum_iX_i=\sigma^2/7\approx 0.143\sigma^2\).

(c) Both estimators are unbiased, but the generalised estimator is more precise, with a variance 14 % lower: this is Aitken's theorem. Ordinary least squares give a lot of weight to the observation \(X_3=4\), whose disturbance is the most dispersed, whereas the generalised estimator weights it less. Here, the generalised estimator is simply the ratio of the sums, or of the means, \(\overline{\textbf{Y}}/\overline{\textbf{X}}\): when the variance is proportional to the regressor, it is the most precise linear unbiased estimator.""", 2)

# ---------------------------------------------------------------------------------------------- 3.5.2
ex('3.5.2', 'estimer la forme de l’hétéroscédasticité',
   r"""Pour mettre en œuvre les moindres carrés quasi-généralisés, on régresse les carrés des résidus des moindres carrés ordinaires sur une variable \(Z\), strictement positive, et l'on obtient \(\widehat{u}_i^2\approx -1+2Z_i\).

(a) Calculer les variances estimées des perturbations pour \(Z=1\), \(Z=2\) et \(Z=3\), puis les poids \(1/\widehat{\sigma}_i\) des moindres carrés pondérés.

(b) Décrire le modèle transformé que l'on estime ensuite. Pourquoi l'estimateur obtenu n'est-il pas exactement celui des moindres carrés généralisés ?

(c) Quel problème poserait une observation avec \(Z=0{,}4\) ? Comment l'éviter ?""",
   r"""(a) Les variances estimées valent \(-1+2=1\), \(-1+4=3\) et \(-1+6=5\), d'où les écarts-types \(1\), \(\sqrt{3}\approx 1{,}73\) et \(\sqrt{5}\approx 2{,}24\), et les poids \(1\), \(0{,}577\) et \(0{,}447\). Les observations les plus bruitées reçoivent le moins de poids.

(b) On divise chaque terme du modèle, y compris la constante, par \(\widehat{\sigma}_i\), puis l'on applique les moindres carrés ordinaires au modèle transformé : la constante devient le régresseur \(1/\widehat{\sigma}_i\), et le modèle transformé n'a plus de constante propre. L'estimateur n'est pas celui des moindres carrés généralisés, car il utilise des variances estimées et non les vraies : il n'est plus linéaire en \(\textbf{Y}\), et ses propriétés ne valent qu'asymptotiquement. Il est convergent et, en grand échantillon, aussi précis que l'estimateur généralisé si la forme de la variance est correcte.

(c) Pour \(Z=0{,}4\), la variance estimée vaudrait \(-1+0{,}8=-0{,}2\) : une variance négative n'a pas de sens, et le poids ne peut pas être calculé. On évite ce problème en modélisant le logarithme du carré des résidus, par exemple \(\ln\left(\widehat{u}_i^2\right)=c+dZ_i\), puis en prenant \(\widehat{\sigma}_i^2=e^{\widehat{c}+\widehat{d}Z_i}\), toujours positif.""",
   'estimating the form of heteroskedasticity',
   r"""To implement feasible generalised least squares, the squares of the ordinary least squares residuals are regressed on a strictly positive variable \(Z\), giving \(\widehat{u}_i^2\approx -1+2Z_i\).

(a) Compute the estimated variances of the disturbances for \(Z=1\), \(Z=2\) and \(Z=3\), then the weights \(1/\widehat{\sigma}_i\) of weighted least squares.

(b) Describe the transformed model that is then estimated. Why is the estimator obtained not exactly the generalised least squares one?

(c) What problem would an observation with \(Z=0.4\) raise? How can it be avoided?""",
   r"""(a) The estimated variances are \(-1+2=1\), \(-1+4=3\) and \(-1+6=5\), hence the standard deviations \(1\), \(\sqrt{3}\approx 1.73\) and \(\sqrt{5}\approx 2.24\), and the weights \(1\), \(0.577\) and \(0.447\). The noisiest observations receive the least weight.

(b) Each term of the model, including the constant, is divided by \(\widehat{\sigma}_i\), then ordinary least squares are applied to the transformed model: the constant becomes the regressor \(1/\widehat{\sigma}_i\), and the transformed model no longer has a constant of its own. The estimator is not the generalised least squares one, because it uses estimated variances and not the true ones: it is no longer linear in \(\textbf{Y}\), and its properties only hold asymptotically. It is consistent and, in large samples, as precise as the generalised estimator if the form of the variance is correct.

(c) For \(Z=0.4\), the estimated variance would be \(-1+0.8=-0.2\): a negative variance makes no sense, and the weight cannot be computed. This problem is avoided by modelling the logarithm of the squared residuals, for instance \(\ln\left(\widehat{u}_i^2\right)=c+dZ_i\), then taking \(\widehat{\sigma}_i^2=e^{\widehat{c}+\widehat{d}Z_i}\), always positive.""", 2)

# ---------------------------------------------------------------------------------------------- 3.5.3
ex('3.5.3', 'moyenne, variance et prévisions d’un processus AR(1)',
   r"""On considère le processus stationnaire \(y_t=2+0{,}8y_{t-1}+v_t\), où \((v_t)\) est un bruit blanc de variance 1.

(a) Calculer l'espérance et la variance de \(y_t\).

(b) Calculer les autocorrélations d'ordres 1, 2 et 3.

(c) On observe \(y_T=12\). Calculer les prévisions \(\mathbb{E}[y_{T+1}]\), \(\mathbb{E}[y_{T+2}]\) et \(\mathbb{E}[y_{T+3}]\) sachant \(y_T\). Vers quoi tendent-elles ? Que se passerait-il si le coefficient valait 1 ?""",
   r"""(a) Le processus étant stationnaire, \(\mathbb{E}[y_t]=\mathbb{E}[y_{t-1}]=\mu\), d'où \(\mu=2+0{,}8\mu\) et \(\mu=2/0{,}2=10\). De même, \(v_t\) n'est pas corrélé à \(y_{t-1}\), si bien que \(\text{\textbf{Var}}(y_t)=0{,}8^2\,\text{\textbf{Var}}(y_{t-1})+1\), d'où :
\[\text{\textbf{Var}}(y_t)=\dfrac{1}{1-0{,}64}\approx 2{,}78\]

(b) Pour un AR(1), l'autocorrélation d'ordre \(h\) vaut \(\rho^h\) : on trouve \(0{,}8\), \(0{,}64\) et \(0{,}512\). Elles décroissent géométriquement, sans s'annuler : un choc se fait sentir longtemps, mais de moins en moins.

(c) On a \(\mathbb{E}[y_{T+1}]=2+0{,}8\times 12=11{,}6\), puis \(\mathbb{E}[y_{T+2}]=2+0{,}8\times 11{,}6=11{,}28\) et \(\mathbb{E}[y_{T+3}]=2+0{,}8\times 11{,}28\approx 11{,}02\). L'écart à la moyenne, 2 au départ, est multiplié par \(0{,}8\) à chaque date : les prévisions tendent vers la moyenne 10. Si le coefficient valait 1, le processus serait une marche aléatoire avec dérive : la prévision augmenterait de 2 à chaque date sans jamais revenir, et la variance de \(y_t\) croîtrait avec \(t\). Le processus ne serait plus stationnaire.""",
   'mean, variance and forecasts of an AR(1) process',
   r"""Consider the stationary process \(y_t=2+0.8y_{t-1}+v_t\), where \((v_t)\) is a white noise with variance 1.

(a) Compute the expectation and the variance of \(y_t\).

(b) Compute the autocorrelations of orders 1, 2 and 3.

(c) The value \(y_T=12\) is observed. Compute the forecasts \(\mathbb{E}[y_{T+1}]\), \(\mathbb{E}[y_{T+2}]\) and \(\mathbb{E}[y_{T+3}]\) given \(y_T\). What do they tend to? What would happen if the coefficient were 1?""",
   r"""(a) The process being stationary, \(\mathbb{E}[y_t]=\mathbb{E}[y_{t-1}]=\mu\), hence \(\mu=2+0.8\mu\) and \(\mu=2/0.2=10\). Likewise, \(v_t\) is uncorrelated with \(y_{t-1}\), so that \(\text{\textbf{Var}}(y_t)=0.8^2\,\text{\textbf{Var}}(y_{t-1})+1\), hence:
\[\text{\textbf{Var}}(y_t)=\dfrac{1}{1-0.64}\approx 2.78\]

(b) For an AR(1), the autocorrelation of order \(h\) is \(\rho^h\): this gives \(0.8\), \(0.64\) and \(0.512\). They decrease geometrically, without vanishing: a shock is felt for a long time, but less and less.

(c) We have \(\mathbb{E}[y_{T+1}]=2+0.8\times 12=11.6\), then \(\mathbb{E}[y_{T+2}]=2+0.8\times 11.6=11.28\) and \(\mathbb{E}[y_{T+3}]=2+0.8\times 11.28\approx 11.02\). The gap to the mean, 2 at the start, is multiplied by \(0.8\) at each date: the forecasts tend to the mean 10. If the coefficient were 1, the process would be a random walk with drift: the forecast would rise by 2 at each date without ever coming back, and the variance of \(y_t\) would grow with \(t\). The process would no longer be stationary.""", 2)

# ---------------------------------------------------------------------------------------------- 3.5.3b
ex('3.5.3b', 'estimer le coefficient d’autocorrélation et transformer les données',
   r"""Une régression \(Y_t=a+bX_t+u_t\) sur huit trimestres donne les résidus \((1;\,1{,}5;\,1;\,0{,}5;\,-0{,}5;\,-1;\,-1{,}5;\,-0{,}5)\).

(a) Estimer le coefficient d'autocorrélation d'ordre 1 par \(\widehat{\rho}=\sum_{t=2}^{8}\widehat{u}_t\widehat{u}_{t-1}\big/\sum_{t=2}^{8}\widehat{u}_{t-1}^2\).

(b) Calculer la statistique de Durbin-Watson et la comparer à \(2(1-\widehat{\rho})\).

(c) Écrire le modèle transformé utilisé par la méthode de Cochrane-Orcutt. Que deviennent la constante et la première observation ?""",
   r"""(a) Les produits de résidus successifs valent \(1{,}5\), \(1{,}5\), \(0{,}5\), \(-0{,}25\), \(0{,}5\), \(1{,}5\) et \(0{,}75\), de somme 6. Les carrés des sept premiers résidus valent \(1\), \(2{,}25\), \(1\), \(0{,}25\), \(0{,}25\), \(1\) et \(2{,}25\), de somme 8. Ainsi, \(\widehat{\rho}=6/8=0{,}75\) : les résidus restent longtemps du même signe, signe d'une forte autocorrélation positive.

(b) Les différences successives des résidus valent \(0{,}5\), \(-0{,}5\), \(-0{,}5\), \(-1\), \(-0{,}5\), \(-0{,}5\) et \(1\), et la somme de leurs carrés vaut \(3{,}25\). La somme des carrés des huit résidus vaut \(8{,}25\), d'où :
\[\text{DW}=\dfrac{3{,}25}{8{,}25}\approx 0{,}39\]
L'approximation donne \(2(1-0{,}75)=0{,}5\), du même ordre ; l'écart tient au petit nombre d'observations. Une statistique si proche de 0 signale une autocorrélation positive.

(c) On écrit le modèle à la date \(t\), on lui retranche \(\widehat{\rho}\) fois le modèle à la date \(t-1\), et l'on obtient :
\[Y_t-0{,}75Y_{t-1}=0{,}25a+b\left(X_t-0{,}75X_{t-1}\right)+v_t\]
où \(v_t=u_t-\rho u_{t-1}\) n'est plus autocorrélé si les perturbations suivent un AR(1). La constante du modèle transformé vaut \((1-\widehat{\rho})a\) : on retrouve \(a\) en divisant par \(0{,}25\). La première observation est perdue, faute de \(Y_0\) ; la méthode de Prais-Winsten la conserve en la multipliant par \(\sqrt{1-\widehat{\rho}^2}\approx 0{,}66\), ce qui compte sur un échantillon aussi court.""",
   'estimating the autocorrelation coefficient and transforming the data',
   r"""A regression \(Y_t=a+bX_t+u_t\) over eight quarters gives the residuals \((1;\,1.5;\,1;\,0.5;\,-0.5;\,-1;\,-1.5;\,-0.5)\).

(a) Estimate the first-order autocorrelation coefficient by \(\widehat{\rho}=\sum_{t=2}^{8}\widehat{u}_t\widehat{u}_{t-1}\big/\sum_{t=2}^{8}\widehat{u}_{t-1}^2\).

(b) Compute the Durbin-Watson statistic and compare it with \(2(1-\widehat{\rho})\).

(c) Write the transformed model used by the Cochrane-Orcutt method. What become the constant and the first observation?""",
   r"""(a) The products of successive residuals are \(1.5\), \(1.5\), \(0.5\), \(-0.25\), \(0.5\), \(1.5\) and \(0.75\), with sum 6. The squares of the first seven residuals are \(1\), \(2.25\), \(1\), \(0.25\), \(0.25\), \(1\) and \(2.25\), with sum 8. Thus \(\widehat{\rho}=6/8=0.75\): the residuals keep the same sign for a long time, a sign of strong positive autocorrelation.

(b) The successive differences of the residuals are \(0.5\), \(-0.5\), \(-0.5\), \(-1\), \(-0.5\), \(-0.5\) and \(1\), and the sum of their squares is \(3.25\). The sum of the squares of the eight residuals is \(8.25\), hence:
\[\text{DW}=\dfrac{3.25}{8.25}\approx 0.39\]
The approximation gives \(2(1-0.75)=0.5\), of the same order; the gap is due to the small number of observations. A statistic so close to 0 signals positive autocorrelation.

(c) The model at date \(t\) is written, \(\widehat{\rho}\) times the model at date \(t-1\) is subtracted from it, and this gives:
\[Y_t-0.75Y_{t-1}=0.25a+b\left(X_t-0.75X_{t-1}\right)+v_t\]
where \(v_t=u_t-\rho u_{t-1}\) is no longer autocorrelated if the disturbances follow an AR(1). The constant of the transformed model is \((1-\widehat{\rho})a\): \(a\) is recovered by dividing by \(0.25\). The first observation is lost, for lack of \(Y_0\); the Prais-Winsten method keeps it by multiplying it by \(\sqrt{1-\widehat{\rho}^2}\approx 0.66\), which matters on such a short sample.""", 2)

# ---------------------------------------------------------------------------------------------- 3.6.1
ex('3.6.1', 'des coefficients non significatifs, un modèle significatif',
   N_FR + r""" Les moindres carrés donnent \(\widehat{b}_1=1\) et \(\widehat{b}_2=2\), avec des statistiques \(t\) de \(1{,}37\) et \(1{,}73\), et \(R^2=46/52\).

(a) Calculer la corrélation empirique entre \(\textbf{X}_1\) et \(\textbf{X}_2\), puis le facteur d'inflation de la variance \(1/(1-r_{12}^2)\).

(b) Calculer la statistique de Fisher du test de significativité globale, \(F=\frac{R^2/k}{(1-R^2)/(n-k-1)}\), et la comparer au quantile d'ordre 95 % d'une loi \(\mathcal{F}(2,3)\), qui vaut \(9{,}55\). Avec 3 degrés de liberté, le quantile de Student d'ordre \(97{,}5\) % vaut \(3{,}182\). Conclure.

(c) Proposer deux réponses à ce problème.""",
   r"""(a) Les régresseurs sont centrés, d'où \(r_{12}=\sum_iX_{1,i}X_{2,i}/\sqrt{\sum_iX_{1,i}^2\sum_iX_{2,i}^2}=5/\sqrt{10\times 4}\approx 0{,}79\). Le facteur d'inflation vaut \(1/(1-0{,}625)\approx 2{,}67\) : la variance de chaque pente est 2,67 fois plus grande que si les régresseurs étaient orthogonaux.

(b) Avec \(R^2=46/52\approx 0{,}885\), on obtient :
\[F=\dfrac{0{,}885/2}{0{,}115/3}\approx\dfrac{0{,}442}{0{,}0385}\approx 11{,}5\]
Comme \(11{,}5>9{,}55\), on rejette au niveau de 5 % l'hypothèse que les deux pentes sont nulles. Pourtant, aucune n'est significative seule, puisque \(1{,}37\) et \(1{,}73\) sont inférieurs à \(3{,}182\). Il n'y a pas de contradiction : les données montrent clairement que \(X_1\) et \(X_2\) ensemble expliquent \(Y\), mais ne permettent pas de répartir cet effet entre eux, parce que les deux régresseurs varient ensemble. C'est le symptôme classique de la quasi-multicolinéarité.

(c) La première réponse consiste à collecter des données supplémentaires, en particulier des observations où les deux régresseurs ne varient pas ensemble, comme l'observation 4. La seconde consiste à imposer une contrainte justifiée par la théorie, par exemple \(b_1=b_2\), ou à ne garder qu'une combinaison des deux régresseurs : on estime alors bien l'effet conjoint, au prix de l'hypothèse imposée. Retirer simplement l'un des deux régresseurs, en revanche, introduirait un biais d'omission : la pente de \(X_1\) seul vaut 2, et non 1.""",
   'non-significant coefficients, a significant model',
   N_EN + r""" Least squares give \(\widehat{b}_1=1\) and \(\widehat{b}_2=2\), with \(t\) statistics of \(1.37\) and \(1.73\), and \(R^2=46/52\).

(a) Compute the sample correlation between \(\textbf{X}_1\) and \(\textbf{X}_2\), then the variance inflation factor \(1/(1-r_{12}^2)\).

(b) Compute the Fisher statistic of the test of overall significance, \(F=\frac{R^2/k}{(1-R^2)/(n-k-1)}\), and compare it with the quantile of order 95 % of an \(\mathcal{F}(2,3)\) distribution, which is \(9.55\). With 3 degrees of freedom, the Student quantile of order \(97.5\) % is \(3.182\). Conclude.

(c) Suggest two responses to this problem.""",
   r"""(a) The regressors are centred, hence \(r_{12}=\sum_iX_{1,i}X_{2,i}/\sqrt{\sum_iX_{1,i}^2\sum_iX_{2,i}^2}=5/\sqrt{10\times 4}\approx 0.79\). The inflation factor is \(1/(1-0.625)\approx 2.67\): the variance of each slope is 2.67 times larger than if the regressors were orthogonal.

(b) With \(R^2=46/52\approx 0.885\):
\[F=\dfrac{0.885/2}{0.115/3}\approx\dfrac{0.442}{0.0385}\approx 11.5\]
Since \(11.5>9.55\), the hypothesis that both slopes are zero is rejected at the 5 % level. Yet neither is significant on its own, since \(1.37\) and \(1.73\) are below \(3.182\). There is no contradiction: the data clearly show that \(X_1\) and \(X_2\) together explain \(Y\), but do not make it possible to split this effect between them, because the two regressors vary together. This is the classic symptom of near multicollinearity.

(c) The first response is to collect additional data, in particular observations in which the two regressors do not vary together, such as observation 4. The second is to impose a constraint justified by theory, for instance \(b_1=b_2\), or to keep only a combination of the two regressors: the joint effect is then well estimated, at the cost of the imposed assumption. Simply removing one of the two regressors, on the other hand, would introduce an omitted variable bias: the slope of \(X_1\) alone is 2, not 1.""", 2)

# ---------------------------------------------------------------------------------------------- 3.6.2
ex('3.6.2', 'imposer l’égalité de deux coefficients sur le jeu de données (N)',
   N_FR + N_RES_FR + r""" On veut imposer la contrainte \(b_1=b_2\).

(a) Écrire la contrainte sous la forme \(\textbf{R}\textbf{b}=r\).

(b) En notant \(c\) la valeur commune des deux pentes, montrer que le modèle contraint s'écrit \(Y_i=b_0+cZ_i+u_i\) avec \(Z_i:=X_{1,i}+X_{2,i}\). Calculer l'estimateur contraint \(\widetilde{c}\) et la somme des carrés des résidus contrainte.

(c) Comparer \(\text{\textbf{Var}}(\widetilde{c})\) à \(\text{\textbf{Var}}(\widehat{b}_1)\). À quelle condition l'estimateur contraint est-il sans biais ?""",
   r"""(a) La contrainte s'écrit \(b_1-b_2=0\), soit \(\textbf{R}=(0,1,-1)\) et \(r=0\).

(b) Sous la contrainte, \(b_1X_{1,i}+b_2X_{2,i}=c\left(X_{1,i}+X_{2,i}\right)=cZ_i\). On a \(\textbf{Z}=(-3,-2,0,1,1,3)^T\), qui est centré, d'où \(\sum_iZ_i^2=9+4+0+1+1+9=24\) et \(\sum_iZ_i(Y_i-10)=9+8+0+1+0+15=33\) :
\[\widetilde{c}=\dfrac{33}{24}=1{,}375\]
La constante reste égale à 10. Les résidus contraints valent \(Y_i-10-1{,}375Z_i\), soit \(1{,}125\), \(-1{,}25\), \(1\), \(-0{,}375\), \(-1{,}375\) et \(0{,}875\), et leur somme des carrés vaut \(6{,}625\), un peu plus que les 6 du modèle non contraint : imposer une contrainte ne peut qu'augmenter la somme des carrés des résidus.

(c) On a \(\text{\textbf{Var}}(\widetilde{c})=\sigma^2/\sum_iZ_i^2=\sigma^2/24\approx 0{,}042\sigma^2\), contre \(\text{\textbf{Var}}(\widehat{b}_1)=4\sigma^2/15\approx 0{,}267\sigma^2\) : la contrainte divise la variance par plus de six, car elle supprime la difficulté de répartir l'effet entre deux régresseurs corrélés. L'estimateur contraint n'est sans biais que si la contrainte est vraie ; si \(b_1\neq b_2\), il estime en moyenne une combinaison des deux pentes. La contrainte échange donc de la variance contre un risque de biais.""",
   'imposing the equality of two coefficients on the data set (N)',
   N_EN + N_RES_EN + r""" The constraint \(b_1=b_2\) is to be imposed.

(a) Write the constraint in the form \(\textbf{R}\textbf{b}=r\).

(b) Letting \(c\) denote the common value of the two slopes, show that the constrained model is \(Y_i=b_0+cZ_i+u_i\) with \(Z_i:=X_{1,i}+X_{2,i}\). Compute the constrained estimator \(\widetilde{c}\) and the constrained residual sum of squares.

(c) Compare \(\text{\textbf{Var}}(\widetilde{c})\) with \(\text{\textbf{Var}}(\widehat{b}_1)\). Under which condition is the constrained estimator unbiased?""",
   r"""(a) The constraint is \(b_1-b_2=0\), that is \(\textbf{R}=(0,1,-1)\) and \(r=0\).

(b) Under the constraint, \(b_1X_{1,i}+b_2X_{2,i}=c\left(X_{1,i}+X_{2,i}\right)=cZ_i\). We have \(\textbf{Z}=(-3,-2,0,1,1,3)^T\), which is centred, hence \(\sum_iZ_i^2=9+4+0+1+1+9=24\) and \(\sum_iZ_i(Y_i-10)=9+8+0+1+0+15=33\):
\[\widetilde{c}=\dfrac{33}{24}=1.375\]
The constant remains equal to 10. The constrained residuals are \(Y_i-10-1.375Z_i\), that is \(1.125\), \(-1.25\), \(1\), \(-0.375\), \(-1.375\) and \(0.875\), and their sum of squares is \(6.625\), slightly more than the 6 of the unconstrained model: imposing a constraint can only increase the residual sum of squares.

(c) We have \(\text{\textbf{Var}}(\widetilde{c})=\sigma^2/\sum_iZ_i^2=\sigma^2/24\approx 0.042\sigma^2\), against \(\text{\textbf{Var}}(\widehat{b}_1)=4\sigma^2/15\approx 0.267\sigma^2\): the constraint divides the variance by more than six, because it removes the difficulty of splitting the effect between two correlated regressors. The constrained estimator is unbiased only if the constraint is true; if \(b_1\neq b_2\), it estimates on average a combination of the two slopes. The constraint therefore trades variance for a risk of bias.""", 2)

# ---------------------------------------------------------------------------------------------- 3.6.2b
ex('3.6.2b', 'tester la contrainte d’égalité sur le jeu de données (N)',
   r"""Sur le jeu de données (N), \(n=6\) et \(k=2\), la somme des carrés des résidus vaut 6 sans contrainte et \(6{,}625\) sous la contrainte \(b_1=b_2\).

(a) Calculer l'estimateur sans biais de la variance des perturbations dans le modèle non contraint, puis dans le modèle contraint, en supposant la contrainte vraie.

(b) Calculer la statistique de Fisher du test de la contrainte. Le quantile d'ordre 95 % d'une loi \(\mathcal{F}(1,3)\) vaut \(10{,}13\). Conclure.

(c) Le non-rejet prouve-t-il que \(b_1=b_2\) ?""",
   r"""(a) Sans contrainte, on a estimé trois paramètres, d'où \(\widehat{\sigma^2}=6/3=2\). Sous la contrainte, on n'en estime plus que deux, la constante et la pente commune : le nombre de degrés de liberté passe à \(n-k-1+q=3+1=4\), où \(q=1\) est le nombre de contraintes, et \(\widetilde{\sigma^2}=6{,}625/4\approx 1{,}66\). Si la contrainte est vraie, ce second estimateur est sans biais et plus précis, car il repose sur un degré de liberté de plus.

(b) La statistique compare la hausse de la somme des carrés des résidus, rapportée au nombre de contraintes, à la variance estimée sans contrainte :
\[F=\dfrac{(6{,}625-6)/1}{6/3}=\dfrac{0{,}625}{2}\approx 0{,}31\]
Comme \(0{,}31<10{,}13\), on ne rejette pas la contrainte au niveau de 5 %.

(c) Non. Le test ne trouve pas de raison de rejeter l'égalité, mais avec six observations et des pentes estimées avec de grandes erreurs-types, il n'aurait guère pu détecter une différence modérée : sa puissance est faible. On peut retenir le modèle contraint comme une simplification compatible avec les données, à condition de la justifier aussi par l'économie du problème.""",
   'testing the equality constraint on the data set (N)',
   r"""On the data set (N), \(n=6\) and \(k=2\), the residual sum of squares is 6 without a constraint and \(6.625\) under the constraint \(b_1=b_2\).

(a) Compute the unbiased estimator of the variance of the disturbances in the unconstrained model, then in the constrained model, assuming the constraint is true.

(b) Compute the Fisher statistic of the test of the constraint. The quantile of order 95 % of an \(\mathcal{F}(1,3)\) distribution is \(10.13\). Conclude.

(c) Does the non-rejection prove that \(b_1=b_2\)?""",
   r"""(a) Without a constraint, three parameters were estimated, hence \(\widehat{\sigma^2}=6/3=2\). Under the constraint, only two are estimated, the constant and the common slope: the number of degrees of freedom becomes \(n-k-1+q=3+1=4\), where \(q=1\) is the number of constraints, and \(\widetilde{\sigma^2}=6.625/4\approx 1.66\). If the constraint is true, this second estimator is unbiased and more precise, because it rests on one more degree of freedom.

(b) The statistic compares the rise in the residual sum of squares, divided by the number of constraints, with the variance estimated without a constraint:
\[F=\dfrac{(6.625-6)/1}{6/3}=\dfrac{0.625}{2}\approx 0.31\]
Since \(0.31<10.13\), the constraint is not rejected at the 5 % level.

(c) No. The test finds no reason to reject the equality, but with six observations and slopes estimated with large standard errors, it could hardly have detected a moderate difference: its power is low. The constrained model can be kept as a simplification compatible with the data, provided it is also justified by the economics of the problem.""", 2)

# ---------------------------------------------------------------------------------------------- 3.7.1
ex('3.7.1', 'retirer la constante d’un modèle multiple',
   N_FR + N_RES_FR + r""" On estime maintenant le modèle sans constante \(Y_i=b_1X_{1,i}+b_2X_{2,i}+u_i\).

(a) Montrer que les estimateurs des deux pentes sont inchangés. Pourquoi ?

(b) Calculer les résidus du modèle sans constante, leur somme et la somme de leurs carrés.

(c) Calculer le coefficient de détermination non centré \(1-\text{SCR}/\sum_iY_i^2\). Que montre cet exemple ?""",
   r"""(a) Sans constante, les estimateurs valent \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{Y}\), où \(\textbf{X}\) n'a plus que les colonnes \(\textbf{X}_1\) et \(\textbf{X}_2\). Le bloc \(\textbf{X}^T\textbf{X}\) et le vecteur \(\textbf{X}^T\textbf{Y}=(20,13)^T\) sont ceux du modèle avec constante, d'où les mêmes pentes, 1 et 2. C'est parce que les régresseurs sont centrés, donc orthogonaux à la colonne de 1 : retirer la constante ne change rien à leur projection.

(b) Les valeurs ajustées perdent la constante 10 : les résidus valent les anciens résidus augmentés de 10, soit \((11,9,11,9,9,11)\). Leur somme vaut 60, et non plus 0, et la somme de leurs carrés vaut \(\sum_i(\widehat{u}_i+10)^2=6+0+600=606\), le double produit étant nul puisque les anciens résidus sont de somme nulle.

(c) On a \(\sum_iY_i^2=49+36+121+121+100+225=652\), d'où \(1-606/652\approx 0{,}07\). Retirer la constante détruit l'ajustement : le modèle impose \(\widehat{Y}=0\) quand les régresseurs sont nuls, alors que \(Y\) vaut 10 en moyenne au centre du nuage. On ne retire la constante que lorsque la théorie impose que \(Y\) soit nul quand tous les régresseurs le sont, ce qui n'est presque jamais le cas avec des régresseurs centrés.""",
   'removing the constant from a multiple model',
   N_EN + N_RES_EN + r""" The model without a constant \(Y_i=b_1X_{1,i}+b_2X_{2,i}+u_i\) is now estimated.

(a) Show that the estimators of the two slopes are unchanged. Why?

(b) Compute the residuals of the model without a constant, their sum and the sum of their squares.

(c) Compute the uncentred coefficient of determination \(1-\text{SCR}/\sum_iY_i^2\). What does this example show?""",
   r"""(a) Without a constant, the estimators are \(\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{Y}\), where \(\textbf{X}\) only has the columns \(\textbf{X}_1\) and \(\textbf{X}_2\). The block \(\textbf{X}^T\textbf{X}\) and the vector \(\textbf{X}^T\textbf{Y}=(20,13)^T\) are those of the model with a constant, hence the same slopes, 1 and 2. This is because the regressors are centred, hence orthogonal to the column of 1: removing the constant changes nothing in their projection.

(b) The fitted values lose the constant 10: the residuals are the former residuals increased by 10, that is \((11,9,11,9,9,11)\). Their sum is 60, and no longer 0, and the sum of their squares is \(\sum_i(\widehat{u}_i+10)^2=6+0+600=606\), the cross product being zero since the former residuals sum to zero.

(c) We have \(\sum_iY_i^2=49+36+121+121+100+225=652\), hence \(1-606/652\approx 0.07\). Removing the constant destroys the fit: the model imposes \(\widehat{Y}=0\) when the regressors are zero, whereas \(Y\) is 10 on average at the centre of the cloud. The constant is only removed when theory requires \(Y\) to be zero when all the regressors are, which is almost never the case with centred regressors.""", 2)

# ---------------------------------------------------------------------------------------------- 3.7.2
ex('3.7.2', 'effets marginaux avec un terme quadratique et une interaction',
   r"""(a) On estime le salaire horaire en fonction de l'expérience \(E\), en années : \(\widehat{W}=8+0{,}6E-0{,}01E^2\). Calculer l'effet marginal d'une année d'expérience pour \(E=0\), \(E=10\) et \(E=20\). Pour quelle expérience le salaire prédit est-il maximal, et que vaut-il ?

(b) On estime la productivité \(Y\) d'un salarié en fonction de ses heures de formation \(X_1\) et de ses années d'études \(X_2\) : \(\widehat{Y}=2+0{,}5X_1+0{,}3X_2+0{,}1X_1X_2\). Calculer l'effet marginal d'une heure de formation pour \(X_2=0\) et pour \(X_2=4\).

(c) Dans le modèle (b), le coefficient \(0{,}5\) est-il « l'effet de la formation » ? Comment rendre ce coefficient plus facile à interpréter ?""",
   r"""(a) L'effet marginal est la dérivée du salaire prédit par rapport à l'expérience : \(0{,}6-0{,}02E\). Il vaut \(0{,}6\) euro par heure pour \(E=0\), \(0{,}4\) pour \(E=10\) et \(0{,}2\) pour \(E=20\) : chaque année d'expérience rapporte moins que la précédente. La dérivée s'annule pour \(E=0{,}6/0{,}02=30\), où le salaire prédit vaut \(8+18-9=17\) euros. Au-delà, le modèle prédit une baisse du salaire, ce qui mérite d'être confronté aux données : le maximum n'est crédible que si l'échantillon compte des salariés de plus de 30 ans d'expérience.

(b) L'effet marginal de la formation est la dérivée par rapport à \(X_1\) : \(0{,}5+0{,}1X_2\). Il vaut \(0{,}5\) pour \(X_2=0\) et \(0{,}9\) pour \(X_2=4\) : la formation est d'autant plus efficace que le salarié a fait d'études, ce que traduit le terme d'interaction.

(c) Non. Le coefficient \(0{,}5\) est l'effet de la formation pour \(X_2=0\), c'est-à-dire pour un salarié sans aucune année d'études, qui n'existe peut-être pas dans l'échantillon. Pour le rendre interprétable, on centre \(X_2\) avant de former l'interaction : en remplaçant \(X_2\) par \(X_2-\overline{\textbf{X}}_2\), le coefficient de \(X_1\) devient l'effet de la formation pour un salarié au niveau d'études moyen. Les valeurs prédites, elles, ne changent pas.""",
   'marginal effects with a quadratic term and an interaction',
   r"""(a) The hourly wage is estimated as a function of experience \(E\), in years: \(\widehat{W}=8+0.6E-0.01E^2\). Compute the marginal effect of a year of experience for \(E=0\), \(E=10\) and \(E=20\). For which experience is the predicted wage highest, and what is it?

(b) The productivity \(Y\) of an employee is estimated as a function of training hours \(X_1\) and years of education \(X_2\): \(\widehat{Y}=2+0.5X_1+0.3X_2+0.1X_1X_2\). Compute the marginal effect of one hour of training for \(X_2=0\) and for \(X_2=4\).

(c) In model (b), is the coefficient \(0.5\) “the effect of training”? How can this coefficient be made easier to interpret?""",
   r"""(a) The marginal effect is the derivative of the predicted wage with respect to experience: \(0.6-0.02E\). It is \(0.6\) euro per hour for \(E=0\), \(0.4\) for \(E=10\) and \(0.2\) for \(E=20\): each year of experience pays less than the previous one. The derivative vanishes for \(E=0.6/0.02=30\), where the predicted wage is \(8+18-9=17\) euros. Beyond that, the model predicts a fall in the wage, which deserves to be checked against the data: the maximum is only credible if the sample includes employees with more than 30 years of experience.

(b) The marginal effect of training is the derivative with respect to \(X_1\): \(0.5+0.1X_2\). It is \(0.5\) for \(X_2=0\) and \(0.9\) for \(X_2=4\): training is all the more effective as the employee has studied longer, which is what the interaction term expresses.

(c) No. The coefficient \(0.5\) is the effect of training for \(X_2=0\), that is for an employee with no year of education, who may not exist in the sample. To make it interpretable, \(X_2\) is centred before forming the interaction: replacing \(X_2\) by \(X_2-\overline{\textbf{X}}_2\), the coefficient of \(X_1\) becomes the effect of training for an employee with the average level of education. The predicted values, for their part, do not change.""", 2)

# ---------------------------------------------------------------------------------------------- 3.7.4 (affichée 3.7.5)
ex('3.7.4', 'coefficient ajusté, AIC et BIC face à face',
   r"""On compare trois modèles emboîtés expliquant la même variable sur \(n=40\) observations, dont la somme des carrés totale vaut 200. Ils ont respectivement \(K=2\), \(K=3\) et \(K=4\) paramètres, et des sommes des carrés des résidus de 120, 100 et 97.

(a) Calculer le coefficient de détermination ajusté de chaque modèle. Lequel retient-il ?

(b) Calculer les critères \(\text{AIC}=n\ln(\text{SCR}/n)+2K\) et \(\text{BIC}=n\ln(\text{SCR}/n)+K\ln(n)\). Lequel des modèles retiennent-ils ?

(c) Expliquer pourquoi les critères ne désignent pas tous le même modèle.""",
   r"""(a) On a \(\overline{R}^2=1-\frac{\text{SCR}/(n-K)}{\text{SCT}/(n-1)}\), avec \(\text{SCT}/(n-1)=200/39\approx 5{,}128\). On trouve \(1-(120/38)/5{,}128\approx 0{,}384\), \(1-(100/37)/5{,}128\approx 0{,}473\) et \(1-(97/36)/5{,}128\approx 0{,}475\). Le coefficient ajusté retient, de justesse, le modèle à quatre paramètres.

(b) Le terme d'ajustement vaut \(40\ln(3)\approx 43{,}94\), \(40\ln(2{,}5)\approx 36{,}65\) et \(40\ln(2{,}425)\approx 35{,}43\). Avec \(\ln(40)\approx 3{,}69\), on obtient :
\[\begin{array}{lccc}&K=2&K=3&K=4\\\text{AIC}&47{,}9&42{,}7&43{,}4\\\text{BIC}&51{,}3&47{,}7&50{,}2\end{array}\]
Les deux critères retiennent le modèle à trois paramètres, qui a la valeur la plus faible.

(c) Le quatrième paramètre réduit la somme des carrés des résidus de 3 %, ce qui abaisse le terme d'ajustement d'environ \(1{,}2\). Cela suffit à augmenter le coefficient ajusté, dont la pénalité implicite est faible, mais pas à compenser la pénalité de 2 de l'AIC, ni celle de \(3{,}69\) du BIC. Les critères diffèrent par la sévérité de leur pénalité : le coefficient ajusté retient un régresseur dès que sa statistique \(t\) dépasse 1 en valeur absolue, l'AIC exige davantage, et le BIC davantage encore dès que \(n\geq 8\). On retient ici le modèle à trois paramètres, sur lequel les deux critères d'information s'accordent.""",
   'adjusted coefficient, AIC and BIC compared',
   r"""Three nested models explaining the same variable are compared on \(n=40\) observations, whose total sum of squares is 200. They have \(K=2\), \(K=3\) and \(K=4\) parameters respectively, and residual sums of squares of 120, 100 and 97.

(a) Compute the adjusted coefficient of determination of each model. Which one does it select?

(b) Compute the criteria \(\text{AIC}=n\ln(\text{SCR}/n)+2K\) and \(\text{BIC}=n\ln(\text{SCR}/n)+K\ln(n)\). Which model do they select?

(c) Explain why the criteria do not all point to the same model.""",
   r"""(a) We have \(\overline{R}^2=1-\frac{\text{SCR}/(n-K)}{\text{SCT}/(n-1)}\), with \(\text{SCT}/(n-1)=200/39\approx 5.128\). This gives \(1-(120/38)/5.128\approx 0.384\), \(1-(100/37)/5.128\approx 0.473\) and \(1-(97/36)/5.128\approx 0.475\). The adjusted coefficient narrowly selects the model with four parameters.

(b) The fit term is \(40\ln(3)\approx 43.94\), \(40\ln(2.5)\approx 36.65\) and \(40\ln(2.425)\approx 35.43\). With \(\ln(40)\approx 3.69\):
\[\begin{array}{lccc}&K=2&K=3&K=4\\\text{AIC}&47.9&42.7&43.4\\\text{BIC}&51.3&47.7&50.2\end{array}\]
Both criteria select the model with three parameters, which has the lowest value.

(c) The fourth parameter reduces the residual sum of squares by 3 %, which lowers the fit term by about \(1.2\). This is enough to raise the adjusted coefficient, whose implicit penalty is small, but not to offset the penalty of 2 of the AIC, nor that of \(3.69\) of the BIC. The criteria differ in the severity of their penalty: the adjusted coefficient keeps a regressor as soon as its \(t\) statistic exceeds 1 in absolute value, the AIC requires more, and the BIC even more as soon as \(n\geq 8\). The model with three parameters, on which the two information criteria agree, is kept here.""", 1)

# ---------------------------------------------------------------------------------------------- 3.8.1
ex('3.8.1', 'des indicatrices de trimestre',
   r"""On explique les ventes trimestrielles \(Y_t\) d'un magasin par une constante et trois indicatrices de trimestre, \(T_2\), \(T_3\) et \(T_4\), valant 1 au trimestre correspondant et 0 sinon. On obtient \(\widehat{Y}=100+20T_2+35T_3-10T_4\).

(a) Quelles sont les ventes moyennes prédites de chaque trimestre ? Comment interpréter le coefficient 35 ?

(b) Pourquoi n'a-t-on pas introduit aussi l'indicatrice \(T_1\) du premier trimestre ?

(c) Calculer la moyenne annuelle des ventes trimestrielles prédites, puis l'effet saisonnier de chaque trimestre, défini comme l'écart entre ses ventes prédites et cette moyenne.""",
   r"""(a) Au premier trimestre, toutes les indicatrices sont nulles et les ventes prédites valent 100. Aux trimestres suivants, on ajoute le coefficient de l'indicatrice correspondante : 120, 135 et 90. Le coefficient 35 est l'écart entre les ventes moyennes du troisième trimestre et celles du premier, qui sert de référence.

(b) La somme des quatre indicatrices vaut 1 à chaque date, comme la colonne de la constante : avec les quatre indicatrices et la constante, les colonnes de \(\textbf{X}\) seraient liées, \(\textbf{X}^T\textbf{X}\) ne serait pas inversible, et les coefficients ne seraient pas identifiés. C'est le piège des variables indicatrices. On retire donc une indicatrice, dont la modalité devient la référence, ou bien la constante.

(c) La moyenne annuelle vaut \((100+120+135+90)/4=111{,}25\). Les effets saisonniers valent \(-11{,}25\), \(8{,}75\), \(23{,}75\) et \(-21{,}25\), de somme nulle. Retrancher à chaque trimestre son effet saisonnier donne une série corrigée des variations saisonnières, qui permet de comparer des trimestres différents.""",
   'quarterly dummies',
   r"""The quarterly sales \(Y_t\) of a shop are explained by a constant and three quarterly dummies, \(T_2\), \(T_3\) and \(T_4\), equal to 1 in the corresponding quarter and 0 otherwise. The result is \(\widehat{Y}=100+20T_2+35T_3-10T_4\).

(a) What are the predicted average sales of each quarter? How should the coefficient 35 be interpreted?

(b) Why was the dummy \(T_1\) of the first quarter not introduced as well?

(c) Compute the annual mean of the predicted quarterly sales, then the seasonal effect of each quarter, defined as the gap between its predicted sales and this mean.""",
   r"""(a) In the first quarter, all the dummies are zero and the predicted sales are 100. In the following quarters, the coefficient of the corresponding dummy is added: 120, 135 and 90. The coefficient 35 is the gap between the average sales of the third quarter and those of the first, which serves as the reference.

(b) The sum of the four dummies equals 1 at each date, like the column of the constant: with the four dummies and the constant, the columns of \(\textbf{X}\) would be linearly dependent, \(\textbf{X}^T\textbf{X}\) would not be invertible, and the coefficients would not be identified. This is the dummy variable trap. One dummy is therefore removed, and its category becomes the reference, or else the constant is removed.

(c) The annual mean is \((100+120+135+90)/4=111.25\). The seasonal effects are \(-11.25\), \(8.75\), \(23.75\) and \(-21.25\), with zero sum. Subtracting from each quarter its seasonal effect gives a seasonally adjusted series, which makes it possible to compare different quarters.""", 1)

# ---------------------------------------------------------------------------------------------- 3.8.2
ex('3.8.2', 'les doubles différences par une régression',
   r"""On évalue une politique par la régression \(Y=b_0+b_1T+b_2P+b_3T\times P+u\), où \(T\) vaut 1 pour le groupe traité et \(P\) vaut 1 après la mise en place de la politique. Les moyennes observées valent 20 avant et 26 après dans le groupe traité, 18 avant et 21 après dans le groupe témoin.

(a) Exprimer les quatre moyennes en fonction des coefficients du modèle.

(b) En déduire les estimations des quatre coefficients. Lequel mesure l'effet de la politique ?

(c) Sous quelle hypothèse cette estimation est-elle l'effet causal de la politique ? Que deviendrait l'estimation si, sans la politique, le groupe traité avait progressé d'une unité de plus que le groupe témoin ?""",
   r"""(a) Pour le groupe témoin avant la politique, \(T=P=0\) et la moyenne vaut \(b_0\) ; après, \(b_0+b_2\). Pour le groupe traité avant, \(b_0+b_1\) ; après, \(b_0+b_1+b_2+b_3\).

(b) On identifie terme à terme : \(b_0=18\), \(b_1=20-18=2\), \(b_2=21-18=3\) et \(b_3=26-18-2-3=3\). Le coefficient \(b_3\) de l'interaction mesure l'effet de la politique : c'est l'estimateur des doubles différences, \((26-20)-(21-18)=6-3=3\). Le coefficient \(b_1\) est l'écart initial entre les groupes, et \(b_2\) l'évolution commune.

(c) L'hypothèse est celle des tendances parallèles : sans la politique, le groupe traité aurait évolué comme le groupe témoin, de 3 unités. L'écart initial \(b_1\) peut être quelconque, puisqu'il est retranché. Si le groupe traité avait de toute façon progressé de 4 unités, l'effet véritable ne serait que de \(6-4=2\) : l'estimation de 3 contiendrait un biais de 1. On vérifie cette hypothèse en comparant les évolutions des deux groupes sur plusieurs périodes antérieures à la politique.""",
   'differences in differences by a regression',
   r"""A policy is evaluated by the regression \(Y=b_0+b_1T+b_2P+b_3T\times P+u\), where \(T\) equals 1 for the treated group and \(P\) equals 1 after the policy is introduced. The observed means are 20 before and 26 after in the treated group, 18 before and 21 after in the control group.

(a) Express the four means as functions of the coefficients of the model.

(b) Deduce the estimates of the four coefficients. Which one measures the effect of the policy?

(c) Under which assumption is this estimate the causal effect of the policy? What would the estimate become if, without the policy, the treated group had risen by one unit more than the control group?""",
   r"""(a) For the control group before the policy, \(T=P=0\) and the mean is \(b_0\); after, \(b_0+b_2\). For the treated group before, \(b_0+b_1\); after, \(b_0+b_1+b_2+b_3\).

(b) Matching term by term: \(b_0=18\), \(b_1=20-18=2\), \(b_2=21-18=3\) and \(b_3=26-18-2-3=3\). The coefficient \(b_3\) of the interaction measures the effect of the policy: it is the difference-in-differences estimator, \((26-20)-(21-18)=6-3=3\). The coefficient \(b_1\) is the initial gap between the groups, and \(b_2\) the common change.

(c) The assumption is that of parallel trends: without the policy, the treated group would have changed like the control group, by 3 units. The initial gap \(b_1\) can be anything, since it is subtracted. If the treated group had risen by 4 units anyway, the true effect would only be \(6-4=2\): the estimate of 3 would contain a bias of 1. This assumption is checked by comparing the changes of the two groups over several periods before the policy.""", 2)

# ---------------------------------------------------------------------------------------------- 3.8.3
ex('3.8.3', 'hétéroscédasticité et seuil de classement du modèle de probabilité linéaire',
   r"""On estime un modèle de probabilité linéaire \(P(Y_i=1)=\textbf{x}_i^T\textbf{b}\).

(a) Montrer que la perturbation \(u_i=Y_i-p_i\), avec \(p_i:=\textbf{x}_i^T\textbf{b}\), a pour variance \(p_i(1-p_i)\). La calculer pour \(p_i=0{,}1\), \(0{,}5\) et \(0{,}9\). Quelle hypothèse de Gauss-Markov est violée ?

(b) Huit clients ont des probabilités prédites de \(0{,}9\), \(0{,}8\), \(0{,}7\), \(0{,}6\), \(0{,}4\), \(0{,}3\), \(0{,}2\) et \(0{,}1\), et ont effectivement acheté pour \(Y=(1,1,0,1,0,1,0,0)\). Avec un seuil de \(0{,}5\), calculer le taux de bonnes prédictions, la sensibilité et la spécificité.

(c) Reprendre la question avec un seuil de \(0{,}25\). Quel seuil choisir ?""",
   r"""(a) La variable \(Y_i\) suit une loi de Bernoulli de paramètre \(p_i\), et \(u_i=Y_i-p_i\) a la même variance que \(Y_i\), soit \(p_i(1-p_i)\). Elle vaut \(0{,}09\) pour \(p_i=0{,}1\), \(0{,}25\) pour \(p_i=0{,}5\) et \(0{,}09\) pour \(p_i=0{,}9\). La variance dépend des régresseurs à travers \(p_i\) : l'homoscédasticité est violée par construction, et l'on utilise des erreurs-types robustes.

(b) Avec le seuil de \(0{,}5\), on prédit un achat pour les quatre premiers clients. Parmi eux, trois ont acheté et un non ; parmi les quatre autres, un a acheté et trois non. Le taux de bonnes prédictions vaut \((3+3)/8=75\) %. La sensibilité, part des acheteurs correctement repérés, vaut \(3/4=75\) %, et la spécificité, part des non-acheteurs correctement repérés, vaut aussi \(3/4=75\) %.

(c) Avec le seuil de \(0{,}25\), on prédit un achat pour les six premiers clients. Les quatre acheteurs sont repérés, et deux non-acheteurs sur quatre sont classés à tort : la sensibilité monte à 100 %, la spécificité tombe à 50 %, et le taux de bonnes prédictions reste de 75 %. Le choix du seuil dépend du coût des erreurs : si manquer un acheteur coûte bien plus cher que démarcher un client qui n'achètera pas, on abaisse le seuil ; dans le cas inverse, on le relève.""",
   'heteroskedasticity and classification threshold of the linear probability model',
   r"""A linear probability model \(P(Y_i=1)=\textbf{x}_i^T\textbf{b}\) is estimated.

(a) Show that the disturbance \(u_i=Y_i-p_i\), with \(p_i:=\textbf{x}_i^T\textbf{b}\), has variance \(p_i(1-p_i)\). Compute it for \(p_i=0.1\), \(0.5\) and \(0.9\). Which Gauss-Markov assumption is violated?

(b) Eight customers have predicted probabilities of \(0.9\), \(0.8\), \(0.7\), \(0.6\), \(0.4\), \(0.3\), \(0.2\) and \(0.1\), and actually bought according to \(Y=(1,1,0,1,0,1,0,0)\). With a threshold of \(0.5\), compute the rate of correct predictions, the sensitivity and the specificity.

(c) Redo the question with a threshold of \(0.25\). Which threshold should be chosen?""",
   r"""(a) The variable \(Y_i\) follows a Bernoulli distribution with parameter \(p_i\), and \(u_i=Y_i-p_i\) has the same variance as \(Y_i\), that is \(p_i(1-p_i)\). It is \(0.09\) for \(p_i=0.1\), \(0.25\) for \(p_i=0.5\) and \(0.09\) for \(p_i=0.9\). The variance depends on the regressors through \(p_i\): homoskedasticity is violated by construction, and robust standard errors are used.

(b) With the threshold of \(0.5\), a purchase is predicted for the first four customers. Among them, three bought and one did not; among the other four, one bought and three did not. The rate of correct predictions is \((3+3)/8=75\) %. The sensitivity, the share of buyers correctly spotted, is \(3/4=75\) %, and the specificity, the share of non-buyers correctly spotted, is also \(3/4=75\) %.

(c) With the threshold of \(0.25\), a purchase is predicted for the first six customers. All four buyers are spotted, and two non-buyers out of four are wrongly classified: the sensitivity rises to 100 %, the specificity falls to 50 %, and the rate of correct predictions remains 75 %. The choice of threshold depends on the cost of errors: if missing a buyer costs far more than approaching a customer who will not buy, the threshold is lowered; in the opposite case, it is raised.""", 2)

# ---------------------------------------------------------------------------------------------- 3.8.4
ex('3.8.4', 'un effet qui dépend du point de départ',
   r"""Un modèle à indice donne \(P(Y=1)=\Lambda(-2+0{,}8X)\), avec \(\Lambda(z)=1/(1+e^{-z})\), dont la dérivée vaut \(\Lambda(z)(1-\Lambda(z))\).

(a) Calculer la probabilité prédite pour \(X=0\), \(X=2{,}5\) et \(X=5\).

(b) Calculer l'effet marginal de \(X\) en ces trois points. Où est-il maximal ?

(c) Comparer avec un modèle de probabilité linéaire. Pourquoi l'effet décroissant aux extrémités est-il plus réaliste ?""",
   r"""(a) Les indices valent \(-2\), \(0\) et \(2\). On obtient \(\Lambda(-2)=1/(1+e^{2})\approx 0{,}119\), \(\Lambda(0)=0{,}5\) et \(\Lambda(2)\approx 0{,}881\).

(b) L'effet marginal vaut \(0{,}8\,\Lambda(z)(1-\Lambda(z))\) : \(0{,}8\times 0{,}119\times 0{,}881\approx 0{,}084\) pour \(X=0\), \(0{,}8\times 0{,}25=0{,}2\) pour \(X=2{,}5\), et de nouveau \(0{,}084\) pour \(X=5\), par symétrie de la fonction logistique. Il est maximal là où la probabilité vaut \(0{,}5\), c'est-à-dire pour \(X=2{,}5\), et il vaut alors le quart du coefficient.

(c) Dans un modèle de probabilité linéaire, l'effet marginal serait le même partout, et la probabilité prédite finirait par sortir de l'intervalle \([0,1]\). Avec un modèle à indice, l'effet est faible quand la probabilité est déjà proche de 0 ou de 1 : il est difficile de faire passer de 1 % à 0 % la probabilité d'un événement presque impossible, ou de 99 % à 100 % celle d'un événement presque certain. C'est au voisinage de \(0{,}5\), là où les individus sont indécis, qu'une variation de \(X\) change le plus souvent la décision.""",
   'an effect that depends on the starting point',
   r"""An index model gives \(P(Y=1)=\Lambda(-2+0.8X)\), with \(\Lambda(z)=1/(1+e^{-z})\), whose derivative is \(\Lambda(z)(1-\Lambda(z))\).

(a) Compute the predicted probability for \(X=0\), \(X=2.5\) and \(X=5\).

(b) Compute the marginal effect of \(X\) at these three points. Where is it largest?

(c) Compare with a linear probability model. Why is the effect that decreases at the extremes more realistic?""",
   r"""(a) The indices are \(-2\), \(0\) and \(2\). This gives \(\Lambda(-2)=1/(1+e^{2})\approx 0.119\), \(\Lambda(0)=0.5\) and \(\Lambda(2)\approx 0.881\).

(b) The marginal effect is \(0.8\,\Lambda(z)(1-\Lambda(z))\): \(0.8\times 0.119\times 0.881\approx 0.084\) for \(X=0\), \(0.8\times 0.25=0.2\) for \(X=2.5\), and again \(0.084\) for \(X=5\), by symmetry of the logistic function. It is largest where the probability is \(0.5\), that is for \(X=2.5\), and it then equals a quarter of the coefficient.

(c) In a linear probability model, the marginal effect would be the same everywhere, and the predicted probability would end up leaving the interval \([0,1]\). With an index model, the effect is small when the probability is already close to 0 or 1: it is hard to bring the probability of an almost impossible event from 1 % to 0 %, or that of an almost certain event from 99 % to 100 %. It is near \(0.5\), where individuals are undecided, that a change in \(X\) most often changes the decision.""", 2)

# ---------------------------------------------------------------------------------------------- 3.9.1
ex('3.9.1', 'probabilités et rapport de cotes d’un logit avec une indicatrice',
   r"""Une banque estime la probabilité de défaut d'un emprunteur par le logit \(P(D=1)=\Lambda(-3+0{,}04R+1{,}2C)\), où \(R\) est le taux d'endettement, en %, et \(C\) une indicatrice valant 1 si l'emprunteur est au chômage.

(a) Calculer la probabilité de défaut d'un emprunteur endetté à 25 %, selon qu'il est en emploi ou au chômage.

(b) Interpréter le coefficient \(1{,}2\) à l'aide du rapport de cotes.

(c) De combien la cote est-elle multipliée lorsque le taux d'endettement augmente de 10 points ? La probabilité est-elle multipliée par le même facteur ?""",
   r"""(a) Pour un emprunteur en emploi, l'indice vaut \(-3+0{,}04\times 25=-2\), et \(\Lambda(-2)=1/(1+e^{2})\approx 0{,}119\). Au chômage, l'indice vaut \(-2+1{,}2=-0{,}8\), et \(\Lambda(-0{,}8)=1/(1+e^{0{,}8})\approx 0{,}310\). La probabilité de défaut passe de 12 % à 31 %.

(b) Dans un logit, la cote \(P/(1-P)\) vaut l'exponentielle de l'indice. Passer de l'emploi au chômage ajoute \(1{,}2\) à l'indice, donc multiplie la cote par \(e^{1{,}2}\approx 3{,}32\), quel que soit le taux d'endettement. On le vérifie : la cote passe de \(0{,}119/0{,}881\approx 0{,}135\) à \(0{,}310/0{,}690\approx 0{,}449\), soit un rapport de \(3{,}32\).

(c) Dix points d'endettement de plus ajoutent \(0{,}4\) à l'indice et multiplient la cote par \(e^{0{,}4}\approx 1{,}49\). La probabilité, elle, n'est pas multipliée par un facteur constant : pour un emprunteur en emploi, elle passe de \(\Lambda(-2)\approx 0{,}119\) à \(\Lambda(-1{,}6)\approx 0{,}168\), soit un facteur de \(1{,}41\) ; plus la probabilité de départ est élevée, plus ce facteur s'éloigne de \(1{,}49\). C'est pourquoi on interprète les coefficients d'un logit en rapports de cotes, et non en rapports de probabilités.""",
   'probabilities and odds ratio of a logit with a dummy',
   r"""A bank estimates the probability of default of a borrower by the logit \(P(D=1)=\Lambda(-3+0.04R+1.2C)\), where \(R\) is the debt ratio, in %, and \(C\) a dummy equal to 1 if the borrower is unemployed.

(a) Compute the probability of default of a borrower with a debt ratio of 25 %, depending on whether the borrower is employed or unemployed.

(b) Interpret the coefficient \(1.2\) with the odds ratio.

(c) By how much are the odds multiplied when the debt ratio rises by 10 points? Is the probability multiplied by the same factor?""",
   r"""(a) For an employed borrower, the index is \(-3+0.04\times 25=-2\), and \(\Lambda(-2)=1/(1+e^{2})\approx 0.119\). When unemployed, the index is \(-2+1.2=-0.8\), and \(\Lambda(-0.8)=1/(1+e^{0.8})\approx 0.310\). The probability of default goes from 12 % to 31 %.

(b) In a logit, the odds \(P/(1-P)\) equal the exponential of the index. Going from employment to unemployment adds \(1.2\) to the index, so multiplies the odds by \(e^{1.2}\approx 3.32\), whatever the debt ratio. Indeed, the odds go from \(0.119/0.881\approx 0.135\) to \(0.310/0.690\approx 0.449\), a ratio of \(3.32\).

(c) Ten more points of debt add \(0.4\) to the index and multiply the odds by \(e^{0.4}\approx 1.49\). The probability, for its part, is not multiplied by a constant factor: for an employed borrower, it goes from \(\Lambda(-2)\approx 0.119\) to \(\Lambda(-1.6)\approx 0.168\), a factor of \(1.41\); the higher the starting probability, the further this factor is from \(1.49\). This is why the coefficients of a logit are interpreted as odds ratios, and not as probability ratios.""", 1)

# ---------------------------------------------------------------------------------------------- 3.9.2
ex('3.9.2', 'passer d’un probit à un logit',
   r"""Un probit estimé donne \(P(Y=1)=\Phi(-1{,}2+0{,}3X)\). On donne \(\Phi(1{,}2)\approx 0{,}885\) et \(\varphi(0)\approx 0{,}399\).

(a) Calculer la probabilité prédite pour \(X=4\) et pour \(X=8\).

(b) Les coefficients d'un logit sont en pratique environ \(1{,}6\) fois ceux d'un probit estimé sur les mêmes données. Pourquoi ? En déduire les coefficients approximatifs du logit, et la probabilité qu'il prédit pour \(X=8\), sachant que \(\Lambda(1{,}92)\approx 0{,}872\).

(c) Calculer l'effet marginal de \(X\) en \(X=4\) dans le probit, puis dans le logit approché. Que remarque-t-on ?""",
   r"""(a) Pour \(X=4\), l'indice vaut \(-1{,}2+1{,}2=0\), et \(\Phi(0)=0{,}5\). Pour \(X=8\), l'indice vaut \(-1{,}2+2{,}4=1{,}2\), et \(\Phi(1{,}2)\approx 0{,}885\).

(b) Les deux modèles supposent une variable latente dont la perturbation suit une loi normale centrée réduite pour le probit, une loi logistique pour le logit. La loi logistique a un écart-type de \(\pi/\sqrt{3}\approx 1{,}81\) : les coefficients du logit sont exprimés dans une unité plus petite, et sont donc plus grands. Le facteur \(1{,}6\), plutôt que \(1{,}81\), est celui qui égalise le mieux les deux fonctions de répartition au centre de la distribution. Le logit approché est \(\Lambda(-1{,}92+0{,}48X)\) ; pour \(X=8\), son indice vaut \(1{,}92\) et la probabilité \(0{,}872\), très proche des \(0{,}885\) du probit.

(c) Dans le probit, l'effet marginal vaut \(0{,}3\,\varphi(0)\approx 0{,}3\times 0{,}399\approx 0{,}120\). Dans le logit, il vaut \(0{,}48\,\Lambda(0)(1-\Lambda(0))=0{,}48\times 0{,}25=0{,}120\). Les coefficients diffèrent, mais les effets marginaux et les probabilités prédites sont presque identiques : on compare des modèles par leurs effets marginaux, jamais par leurs coefficients bruts.""",
   'going from a probit to a logit',
   r"""An estimated probit gives \(P(Y=1)=\Phi(-1.2+0.3X)\). We are given \(\Phi(1.2)\approx 0.885\) and \(\varphi(0)\approx 0.399\).

(a) Compute the predicted probability for \(X=4\) and for \(X=8\).

(b) The coefficients of a logit are in practice about \(1.6\) times those of a probit estimated on the same data. Why? Deduce the approximate coefficients of the logit, and the probability it predicts for \(X=8\), given that \(\Lambda(1.92)\approx 0.872\).

(c) Compute the marginal effect of \(X\) at \(X=4\) in the probit, then in the approximate logit. What do you notice?""",
   r"""(a) For \(X=4\), the index is \(-1.2+1.2=0\), and \(\Phi(0)=0.5\). For \(X=8\), the index is \(-1.2+2.4=1.2\), and \(\Phi(1.2)\approx 0.885\).

(b) Both models assume a latent variable whose disturbance follows a standard normal distribution for the probit, a logistic distribution for the logit. The logistic distribution has a standard deviation of \(\pi/\sqrt{3}\approx 1.81\): the coefficients of the logit are expressed in a smaller unit, and are therefore larger. The factor \(1.6\), rather than \(1.81\), is the one that best matches the two distribution functions at the centre of the distribution. The approximate logit is \(\Lambda(-1.92+0.48X)\); for \(X=8\), its index is \(1.92\) and the probability \(0.872\), very close to the \(0.885\) of the probit.

(c) In the probit, the marginal effect is \(0.3\,\varphi(0)\approx 0.3\times 0.399\approx 0.120\). In the logit, it is \(0.48\,\Lambda(0)(1-\Lambda(0))=0.48\times 0.25=0.120\). The coefficients differ, but the marginal effects and the predicted probabilities are almost identical: models are compared through their marginal effects, never through their raw coefficients.""", 2)

# ---------------------------------------------------------------------------------------------- 3.9.3
ex('3.9.3', 'effet marginal moyen et effet marginal au point moyen',
   r"""Un logit estimé donne \(P(Y=1)=\Lambda(-1+0{,}5X)\). L'échantillon compte trois individus, avec \(X=0\), \(X=2\) et \(X=6\).

(a) Calculer la probabilité prédite et l'effet marginal \(0{,}5\,\Lambda(z)(1-\Lambda(z))\) pour chaque individu.

(b) Calculer l'effet marginal moyen, moyenne des trois effets individuels, puis l'effet marginal au point moyen, calculé en \(X=\overline{\textbf{X}}\).

(c) Pourquoi les deux mesures diffèrent-elles ? Laquelle préférer ?""",
   r"""(a) Les indices valent \(-1\), \(0\) et \(2\), d'où les probabilités \(\Lambda(-1)\approx 0{,}269\), \(\Lambda(0)=0{,}5\) et \(\Lambda(2)\approx 0{,}881\). Les effets marginaux valent \(0{,}5\times 0{,}269\times 0{,}731\approx 0{,}098\), \(0{,}5\times 0{,}25=0{,}125\) et \(0{,}5\times 0{,}881\times 0{,}119\approx 0{,}052\).

(b) L'effet marginal moyen vaut \((0{,}098+0{,}125+0{,}052)/3\approx 0{,}092\). Le point moyen est \(\overline{\textbf{X}}=8/3\), où l'indice vaut \(-1+4/3\approx 0{,}333\), la probabilité \(\Lambda(0{,}333)\approx 0{,}583\) et l'effet marginal \(0{,}5\times 0{,}583\times 0{,}417\approx 0{,}122\).

(c) L'effet marginal est une fonction non linéaire de \(X\) : la moyenne des effets n'est pas l'effet à la moyenne. Ici, le troisième individu, dont la probabilité est déjà proche de 1, a un effet faible, que l'effet au point moyen ignore. L'effet marginal moyen décrit l'effet d'une petite hausse de \(X\) pour l'ensemble de l'échantillon, tel qu'il est ; l'effet au point moyen décrit un individu fictif, qui peut ne ressembler à personne, en particulier avec des indicatrices dont la moyenne n'est ni 0 ni 1. On préfère en général l'effet marginal moyen.""",
   'average marginal effect and marginal effect at the mean',
   r"""An estimated logit gives \(P(Y=1)=\Lambda(-1+0.5X)\). The sample has three individuals, with \(X=0\), \(X=2\) and \(X=6\).

(a) Compute the predicted probability and the marginal effect \(0.5\,\Lambda(z)(1-\Lambda(z))\) for each individual.

(b) Compute the average marginal effect, the mean of the three individual effects, then the marginal effect at the mean, computed at \(X=\overline{\textbf{X}}\).

(c) Why do the two measures differ? Which one should be preferred?""",
   r"""(a) The indices are \(-1\), \(0\) and \(2\), hence the probabilities \(\Lambda(-1)\approx 0.269\), \(\Lambda(0)=0.5\) and \(\Lambda(2)\approx 0.881\). The marginal effects are \(0.5\times 0.269\times 0.731\approx 0.098\), \(0.5\times 0.25=0.125\) and \(0.5\times 0.881\times 0.119\approx 0.052\).

(b) The average marginal effect is \((0.098+0.125+0.052)/3\approx 0.092\). The mean point is \(\overline{\textbf{X}}=8/3\), where the index is \(-1+4/3\approx 0.333\), the probability \(\Lambda(0.333)\approx 0.583\) and the marginal effect \(0.5\times 0.583\times 0.417\approx 0.122\).

(c) The marginal effect is a non-linear function of \(X\): the mean of the effects is not the effect at the mean. Here, the third individual, whose probability is already close to 1, has a small effect, which the effect at the mean ignores. The average marginal effect describes the effect of a small rise in \(X\) for the whole sample, as it is; the effect at the mean describes a fictitious individual, who may resemble no one, in particular with dummies whose mean is neither 0 nor 1. The average marginal effect is generally preferred.""", 2)

# ---------------------------------------------------------------------------------------------- 3.9.4
ex('3.9.4', 'vraisemblance, pseudo-R² et taux de bonnes prédictions',
   r"""Un logit, estimé sur quatre individus, prédit les probabilités \(0{,}8\), \(0{,}6\), \(0{,}3\) et \(0{,}1\), alors que les valeurs observées sont \(Y=(1,0,1,0)\).

(a) Calculer la log-vraisemblance du modèle, \(\sum_i\left[Y_i\ln(p_i)+(1-Y_i)\ln(1-p_i)\right]\).

(b) Calculer la log-vraisemblance du modèle réduit à la constante, qui prédit pour tous la fréquence observée de \(Y=1\), puis le pseudo-\(R^2\) de McFadden.

(c) Avec un seuil de \(0{,}5\), calculer le taux de bonnes prédictions. Comparer avec celui d'une règle qui prédit toujours la classe la plus fréquente.""",
   r"""(a) Chaque individu contribue par le logarithme de la probabilité que le modèle attribue à ce qui s'est réellement produit : \(\ln(0{,}8)\) pour le premier, qui a \(Y=1\), \(\ln(1-0{,}6)=\ln(0{,}4)\) pour le deuxième, \(\ln(0{,}3)\) pour le troisième et \(\ln(0{,}9)\) pour le quatrième. La log-vraisemblance vaut \(-0{,}223-0{,}916-1{,}204-0{,}105\approx -2{,}449\).

(b) La fréquence observée de \(Y=1\) vaut \(1/2\), et le modèle réduit attribue la probabilité \(0{,}5\) à chaque issue : sa log-vraisemblance vaut \(4\ln(0{,}5)\approx -2{,}773\). Le pseudo-\(R^2\) vaut :
\[1-\dfrac{\ln L}{\ln L_0}=1-\dfrac{-2{,}449}{-2{,}773}\approx 0{,}117\]
Le modèle améliore peu la vraisemblance par rapport à la seule constante.

(c) Avec le seuil de \(0{,}5\), on prédit \(Y=1\) pour les deux premiers individus et \(Y=0\) pour les deux autres. Le premier et le quatrième sont bien classés, le deuxième et le troisième mal classés : le taux de bonnes prédictions vaut 50 %. Une règle qui prédit toujours la même classe ferait aussi bien ici, puisque les deux classes sont également fréquentes. Le taux de bonnes prédictions doit toujours être comparé à ce taux de référence, qui peut être très élevé lorsque l'une des classes est rare.""",
   'likelihood, pseudo-R² and rate of correct predictions',
   r"""A logit, estimated on four individuals, predicts the probabilities \(0.8\), \(0.6\), \(0.3\) and \(0.1\), whereas the observed values are \(Y=(1,0,1,0)\).

(a) Compute the log-likelihood of the model, \(\sum_i\left[Y_i\ln(p_i)+(1-Y_i)\ln(1-p_i)\right]\).

(b) Compute the log-likelihood of the model reduced to the constant, which predicts for everyone the observed frequency of \(Y=1\), then McFadden's pseudo-\(R^2\).

(c) With a threshold of \(0.5\), compute the rate of correct predictions. Compare with that of a rule that always predicts the most frequent class.""",
   r"""(a) Each individual contributes the logarithm of the probability that the model assigns to what actually happened: \(\ln(0.8)\) for the first, who has \(Y=1\), \(\ln(1-0.6)=\ln(0.4)\) for the second, \(\ln(0.3)\) for the third and \(\ln(0.9)\) for the fourth. The log-likelihood is \(-0.223-0.916-1.204-0.105\approx -2.449\).

(b) The observed frequency of \(Y=1\) is \(1/2\), and the reduced model assigns probability \(0.5\) to each outcome: its log-likelihood is \(4\ln(0.5)\approx -2.773\). The pseudo-\(R^2\) is:
\[1-\dfrac{\ln L}{\ln L_0}=1-\dfrac{-2.449}{-2.773}\approx 0.117\]
The model improves the likelihood little compared with the constant alone.

(c) With the threshold of \(0.5\), \(Y=1\) is predicted for the first two individuals and \(Y=0\) for the other two. The first and the fourth are correctly classified, the second and the third misclassified: the rate of correct predictions is 50 %. A rule that always predicts the same class would do as well here, since the two classes are equally frequent. The rate of correct predictions must always be compared with this reference rate, which can be very high when one of the classes is rare.""", 2)
