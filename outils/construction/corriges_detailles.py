"""Corrigés détaillés (audit de décembre 2026) : les corrigés les plus brefs du site, réécrits pas à pas.

Chaque entrée remplace le corrigé d'un exercice existant (page, rang dans la page), dont on vérifie le début
pour ne rien remplacer par erreur. exercices_fin.py appelle appliquer(FIN) ; la traduction anglaise de chaque
nouveau corrigé est écrite dans i18n/en/donnees-audit.txt par gen_trad_audit.py.
"""
import re

D = []


def co(page, rang, debut, fr, en, src='F'):
    D.append(dict(page=page, rang=rang, debut=debut, fr=fr.strip(), en=en.strip(), src=src))


def cr(page, rang, debut, fr, en):
    """Corrigé d'un exercice de rappel du chapitre 1 (exercices_cours.RAPPELS)."""
    co(page, rang, debut, fr, en, src='R')


co('3.2.1', 0, '(a) Les colonnes de',
   r"""(a) Le terme de la ligne \(j\) et de la colonne \(k\) de \(\textbf{X}^T\textbf{X}\) est le produit scalaire des colonnes \(j\) et \(k\) de \(\textbf{X}\), qui valent \(\textbf{1}=(1,1,1,1)^T\), \(\textbf{X}_1\) et \(\textbf{X}_2\). Sur la diagonale, on trouve les normes au carré, toutes égales à 4 : par exemple, \(\left<\textbf{X}_1,\textbf{X}_1\right>=1+1+1+1=4\). Hors de la diagonale, les produits scalaires sont nuls :
\[\begin{aligned}\left<\textbf{1},\textbf{X}_1\right>&=-1+1-1+1=0\\\left<\textbf{1},\textbf{X}_2\right>&=-1-1+1+1=0\\\left<\textbf{X}_1,\textbf{X}_2\right>&=1-1-1+1=0\end{aligned}\]
Les colonnes sont donc deux à deux orthogonales. De même, les produits scalaires des colonnes avec \(\textbf{Y}\) valent :
\[\begin{aligned}\left<\textbf{1},\textbf{Y}\right>&=1+3+4+8=16\\\left<\textbf{X}_1,\textbf{Y}\right>&=-1+3-4+8=6\\\left<\textbf{X}_2,\textbf{Y}\right>&=-1-3+4+8=8\end{aligned}\]
On obtient :
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}4&0&0\\0&4&0\\0&0&4\end{pmatrix}\qquad\textbf{X}^T\textbf{Y}=\begin{pmatrix}16\\6\\8\end{pmatrix}\]

(b) La matrice \(\textbf{X}^T\textbf{X}\) est diagonale : on l'inverse en inversant chacun de ses termes diagonaux, d'où \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\). Il reste à multiplier \(\textbf{X}^T\textbf{Y}\) par \(\frac{1}{4}\) : \(\widehat{b}_0=16/4=4\), \(\widehat{b}_1=6/4=1{,}5\) et \(\widehat{b}_2=8/4=2\), soit \(\widehat{\textbf{b}}=(4\,;1{,}5\,;2)^T\). La constante est la moyenne de \(Y\), puisque les régresseurs sont centrés. Quand les régresseurs sont orthogonaux, chaque coefficient s'obtient comme dans une régression simple : \(\widehat{b}_j=\left<\textbf{X}_j,\textbf{Y}\right>/\left<\textbf{X}_j,\textbf{X}_j\right>\).""",
   r"""(a) The entry in row \(j\) and column \(k\) of \(\textbf{X}^T\textbf{X}\) is the dot product of columns \(j\) and \(k\) of \(\textbf{X}\), which are \(\textbf{1}=(1,1,1,1)^T\), \(\textbf{X}_1\) and \(\textbf{X}_2\). On the diagonal, we find the squared norms, all equal to 4: for instance, \(\left<\textbf{X}_1,\textbf{X}_1\right>=1+1+1+1=4\). Off the diagonal, the dot products are zero:
\[\begin{aligned}\left<\textbf{1},\textbf{X}_1\right>&=-1+1-1+1=0\\\left<\textbf{1},\textbf{X}_2\right>&=-1-1+1+1=0\\\left<\textbf{X}_1,\textbf{X}_2\right>&=1-1-1+1=0\end{aligned}\]
The columns are therefore pairwise orthogonal. Likewise, the dot products of the columns with \(\textbf{Y}\) are:
\[\begin{aligned}\left<\textbf{1},\textbf{Y}\right>&=1+3+4+8=16\\\left<\textbf{X}_1,\textbf{Y}\right>&=-1+3-4+8=6\\\left<\textbf{X}_2,\textbf{Y}\right>&=-1-3+4+8=8\end{aligned}\]
We get:
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}4&0&0\\0&4&0\\0&0&4\end{pmatrix}\qquad\textbf{X}^T\textbf{Y}=\begin{pmatrix}16\\6\\8\end{pmatrix}\]

(b) The matrix \(\textbf{X}^T\textbf{X}\) is diagonal: it is inverted by inverting each of its diagonal entries, hence \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\). It remains to multiply \(\textbf{X}^T\textbf{Y}\) by \(\frac{1}{4}\): \(\widehat{b}_0=16/4=4\), \(\widehat{b}_1=6/4=1{,}5\) and \(\widehat{b}_2=8/4=2\), that is \(\widehat{\textbf{b}}=(4\,;1{,}5\,;2)^T\). The constant is the mean of \(Y\), since the regressors are centred. When the regressors are orthogonal, each coefficient is obtained as in a simple regression: \(\widehat{b}_j=\left<\textbf{X}_j,\textbf{Y}\right>/\left<\textbf{X}_j,\textbf{X}_j\right>\).""")

co('3.2.2', 0, '(a) On a \\(\\widehat{\\textbf{Y}}',
   r"""(a) Les valeurs ajustées valent \(\widehat{Y}_i=4+1{,}5\,X_{1,i}+2\,X_{2,i}\). Pour la première observation, \(X_{1,1}=-1\) et \(X_{2,1}=-1\), d'où \(\widehat{Y}_1=4-1{,}5-2=0{,}5\). De même, \(\widehat{Y}_2=4+1{,}5-2=3{,}5\), \(\widehat{Y}_3=4-1{,}5+2=4{,}5\) et \(\widehat{Y}_4=4+1{,}5+2=7{,}5\). Les résidus \(\widehat{u}_i=Y_i-\widehat{Y}_i\) valent \(1-0{,}5=0{,}5\), \(3-3{,}5=-0{,}5\), \(4-4{,}5=-0{,}5\) et \(8-7{,}5=0{,}5\). On vérifie l'orthogonalité colonne par colonne : \(\left<\widehat{\textbf{u}},\textbf{1}\right>=0{,}5-0{,}5-0{,}5+0{,}5=0\), \(\left<\widehat{\textbf{u}},\textbf{X}_1\right>=-0{,}5-0{,}5+0{,}5+0{,}5=0\) et \(\left<\widehat{\textbf{u}},\textbf{X}_2\right>=-0{,}5+0{,}5-0{,}5+0{,}5=0\). Ces trois égalités forment \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\) : ce sont les équations normales.

(b) La somme des carrés des résidus vaut \(\text{SCR}=0{,}25+0{,}25+0{,}25+0{,}25=1\). La moyenne de \(Y\) vaut \(16/4=4\) ; les écarts à la moyenne valent \(-3\), \(-1\), 0 et 4, d'où \(\text{SCT}=9+1+0+16=26\). Le coefficient de détermination vaut \(R^2=1-\frac{\text{SCR}}{\text{SCT}}=1-\frac{1}{26}=\frac{25}{26}\approx 0{,}962\) : le modèle explique 96,2 % de la variabilité de \(Y\) dans l'échantillon. On peut le vérifier par la somme des carrés expliquée, qui vaut bien \(\text{SCT}-\text{SCR}\) :
\[\begin{aligned}\text{SCE}&=(0{,}5-4)^2+(3{,}5-4)^2+(4{,}5-4)^2+(7{,}5-4)^2\\&=12{,}25+0{,}25+0{,}25+12{,}25=25\end{aligned}\]
""",
   r"""(a) The fitted values are \(\widehat{Y}_i=4+1{,}5\,X_{1,i}+2\,X_{2,i}\). For the first observation, \(X_{1,1}=-1\) and \(X_{2,1}=-1\), hence \(\widehat{Y}_1=4-1{,}5-2=0{,}5\). Likewise, \(\widehat{Y}_2=4+1{,}5-2=3{,}5\), \(\widehat{Y}_3=4-1{,}5+2=4{,}5\) and \(\widehat{Y}_4=4+1{,}5+2=7{,}5\). The residuals \(\widehat{u}_i=Y_i-\widehat{Y}_i\) are \(1-0{,}5=0{,}5\), \(3-3{,}5=-0{,}5\), \(4-4{,}5=-0{,}5\) and \(8-7{,}5=0{,}5\). Orthogonality is checked column by column: \(\left<\widehat{\textbf{u}},\textbf{1}\right>=0{,}5-0{,}5-0{,}5+0{,}5=0\), \(\left<\widehat{\textbf{u}},\textbf{X}_1\right>=-0{,}5-0{,}5+0{,}5+0{,}5=0\) and \(\left<\widehat{\textbf{u}},\textbf{X}_2\right>=-0{,}5+0{,}5-0{,}5+0{,}5=0\). These three equalities make up \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\): they are the normal equations.

(b) The residual sum of squares is \(\text{SCR}=0{,}25+0{,}25+0{,}25+0{,}25=1\). The mean of \(Y\) is \(16/4=4\); the deviations from the mean are \(-3\), \(-1\), 0 and 4, hence \(\text{SCT}=9+1+0+16=26\). The coefficient of determination is \(R^2=1-\frac{\text{SCR}}{\text{SCT}}=1-\frac{1}{26}=\frac{25}{26}\approx 0{,}962\): the model explains 96.2% of the variability of \(Y\) in the sample. This can be checked with the explained sum of squares, which indeed equals \(\text{SCT}-\text{SCR}\):
\[\begin{aligned}\text{SCE}&=(0{,}5-4)^2+(3{,}5-4)^2+(4{,}5-4)^2+(7{,}5-4)^2\\&=12{,}25+0{,}25+0{,}25+12{,}25=25\end{aligned}\]
""")

co('3.2.3', 0, '(a) Comme \\((\\textbf{X}^T',
   r"""(a) L'exercice de calcul des estimateurs a montré que \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\), d'où \(\textbf{H}=\frac{1}{4}\textbf{X}\textbf{X}^T\). Le terme \((i,j)\) de \(\textbf{X}\textbf{X}^T\) est le produit scalaire des lignes \(i\) et \(j\) de \(\textbf{X}\), qui valent \((1,-1,-1)\), \((1,1,-1)\), \((1,-1,1)\) et \((1,1,1)\). Chaque ligne a pour norme au carré \(1+1+1=3\). Pour les lignes 1 et 2 : \(1\times 1+(-1)\times 1+(-1)\times(-1)=1\) ; pour les lignes 1 et 4 : \(1-1-1=-1\) ; les autres produits se calculent de la même façon. On obtient :
\[\textbf{H}=\frac{1}{4}\begin{pmatrix}3&1&1&-1\\1&3&-1&1\\1&-1&3&1\\-1&1&1&3\end{pmatrix}\]
Les leviers sont les termes diagonaux : \(h_{i,i}=\frac{3}{4}\) pour chacune des quatre observations.

(b) La trace vaut \(\text{Tr}(\textbf{H})=4\times\frac{3}{4}=3\), le nombre de coefficients \(k+1\) : c'est vrai pour toute matrice de projection sur l'espace engendré par les colonnes de \(\textbf{X}\). Le levier moyen vaut \(\overline{\textbf{h}}=3/4\) et le seuil \(2\times\frac{3}{4}=1{,}5\). Comme un levier ne dépasse jamais 1, aucun point n'est signalé. La règle est toutefois peu informative ici : avec quatre observations pour trois coefficients, chaque observation pèse lourdement sur l'ajustement.""",
   r"""(a) The exercise on computing the estimators showed that \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\), hence \(\textbf{H}=\frac{1}{4}\textbf{X}\textbf{X}^T\). The entry \((i,j)\) of \(\textbf{X}\textbf{X}^T\) is the dot product of rows \(i\) and \(j\) of \(\textbf{X}\), which are \((1,-1,-1)\), \((1,1,-1)\), \((1,-1,1)\) and \((1,1,1)\). Each row has squared norm \(1+1+1=3\). For rows 1 and 2: \(1\times 1+(-1)\times 1+(-1)\times(-1)=1\); for rows 1 and 4: \(1-1-1=-1\); the other products are computed in the same way. We get:
\[\textbf{H}=\frac{1}{4}\begin{pmatrix}3&1&1&-1\\1&3&-1&1\\1&-1&3&1\\-1&1&1&3\end{pmatrix}\]
The leverages are the diagonal entries: \(h_{i,i}=\frac{3}{4}\) for each of the four observations.

(b) The trace is \(\text{Tr}(\textbf{H})=4\times\frac{3}{4}=3\), the number of coefficients \(k+1\): this holds for any projection matrix onto the space spanned by the columns of \(\textbf{X}\). The average leverage is \(\overline{\textbf{h}}=3/4\) and the threshold \(2\times\frac{3}{4}=1{,}5\). Since a leverage never exceeds 1, no point is flagged. The rule is however not very informative here: with four observations for three coefficients, each observation weighs heavily on the fit.""")

co('3.3.2', 0, '(a) On a \\(\\textbf{Var}(\\widehat',
   r"""(a) Sous les hypothèses de Gauss-Markov, \(\textbf{Var}(\widehat{\textbf{b}})=\sigma^2(\textbf{X}^T\textbf{X})^{-1}\). Les colonnes de \(\textbf{X}\) sont orthogonales et de norme au carré 4, donc \(\textbf{X}^T\textbf{X}=4\,\textbf{I}_3\) et \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\). On obtient :
\[\textbf{Var}(\widehat{\textbf{b}})=\frac{\sigma^2}{4}\textbf{I}_3=\begin{pmatrix}\sigma^2/4&0&0\\0&\sigma^2/4&0\\0&0&\sigma^2/4\end{pmatrix}\]
Chaque estimateur a pour variance \(\sigma^2/4\), et les covariances entre estimateurs sont nulles.

(b) La variance d'une somme est la somme des variances plus deux fois la covariance :
\[\begin{aligned}\textbf{Var}(\widehat{b}_1+\widehat{b}_2)&=\textbf{Var}(\widehat{b}_1)+\textbf{Var}(\widehat{b}_2)+2\,\textbf{Cov}(\widehat{b}_1,\widehat{b}_2)\\&=\frac{\sigma^2}{4}+\frac{\sigma^2}{4}+2\times 0=\frac{\sigma^2}{2}\end{aligned}\]
Les covariances sont les termes hors diagonale de \(\sigma^2(\textbf{X}^T\textbf{X})^{-1}\) ; elles sont nulles parce que \(\textbf{X}^T\textbf{X}\) est diagonale, c'est-à-dire parce que les colonnes de \(\textbf{X}\) sont orthogonales. Avec des régresseurs corrélés, \((\textbf{X}^T\textbf{X})^{-1}\) aurait des termes hors diagonale non nuls, et les estimateurs seraient eux aussi corrélés.""",
   r"""(a) Under the Gauss-Markov assumptions, \(\textbf{Var}(\widehat{\textbf{b}})=\sigma^2(\textbf{X}^T\textbf{X})^{-1}\). The columns of \(\textbf{X}\) are orthogonal with squared norm 4, so \(\textbf{X}^T\textbf{X}=4\,\textbf{I}_3\) and \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\). We get:
\[\textbf{Var}(\widehat{\textbf{b}})=\frac{\sigma^2}{4}\textbf{I}_3=\begin{pmatrix}\sigma^2/4&0&0\\0&\sigma^2/4&0\\0&0&\sigma^2/4\end{pmatrix}\]
Each estimator has variance \(\sigma^2/4\), and the covariances between estimators are zero.

(b) The variance of a sum is the sum of the variances plus twice the covariance:
\[\begin{aligned}\textbf{Var}(\widehat{b}_1+\widehat{b}_2)&=\textbf{Var}(\widehat{b}_1)+\textbf{Var}(\widehat{b}_2)+2\,\textbf{Cov}(\widehat{b}_1,\widehat{b}_2)\\&=\frac{\sigma^2}{4}+\frac{\sigma^2}{4}+2\times 0=\frac{\sigma^2}{2}\end{aligned}\]
The covariances are the off-diagonal entries of \(\sigma^2(\textbf{X}^T\textbf{X})^{-1}\); they are zero because \(\textbf{X}^T\textbf{X}\) is diagonal, that is, because the columns of \(\textbf{X}\) are orthogonal. With correlated regressors, \((\textbf{X}^T\textbf{X})^{-1}\) would have non-zero off-diagonal entries, and the estimators would be correlated too.""")

co('3.4.1', 0, '(a) On a \\(\\text{SCR}=1',
   r"""(a) La somme des carrés des résidus vaut \(\text{SCR}=0{,}5^2+(-0{,}5)^2+(-0{,}5)^2+0{,}5^2=4\times 0{,}25=1\). Le modèle compte \(k+1=3\) coefficients (la constante et deux pentes), donc \(n-(k+1)=4-3=1\). L'estimateur sans biais vaut \(\widehat{\sigma^2}=\frac{\text{SCR}}{n-(k+1)}=\frac{1}{1}=1\). On divise par \(n-(k+1)\) et non par \(n\) : les résidus vérifient les trois relations \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\), et ils sont en moyenne plus petits que les perturbations. Diviser par \(n=4\) donnerait 0,25, une valeur systématiquement trop faible.

(b) Il reste \(n-(k+1)=1\) degré de liberté : connaissant un seul résidu, on retrouve les trois autres grâce aux trois équations normales. Avec trois observations, on aurait trois équations pour trois inconnues : le plan passerait exactement par les trois points, tous les résidus seraient nuls, et \(\widehat{\sigma^2}\) s'écrirait \(0/0\). La variance des perturbations ne pourrait pas être estimée.""",
   r"""(a) The residual sum of squares is \(\text{SCR}=0{,}5^2+(-0{,}5)^2+(-0{,}5)^2+0{,}5^2=4\times 0{,}25=1\). The model has \(k+1=3\) coefficients (the constant and two slopes), so \(n-(k+1)=4-3=1\). The unbiased estimator is \(\widehat{\sigma^2}=\frac{\text{SCR}}{n-(k+1)}=\frac{1}{1}=1\). We divide by \(n-(k+1)\) and not by \(n\): the residuals satisfy the three relations \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\), and they are on average smaller than the disturbances. Dividing by \(n=4\) would give 0.25, a systematically too small value.

(b) Only \(n-(k+1)=1\) degree of freedom remains: knowing a single residual, the other three are recovered from the three normal equations. With three observations, there would be three equations for three unknowns: the plane would go exactly through the three points, all residuals would be zero, and \(\widehat{\sigma^2}\) would read \(0/0\). The variance of the disturbances could not be estimated.""")

co('3.4.2', 0, '(a) On a \\(\\widehat{\\textbf{Var}}',
   r"""(a) On remplace la variance inconnue \(\sigma^2\) par son estimateur sans biais dans \(\textbf{Var}(\widehat{\textbf{b}})=\sigma^2(\textbf{X}^T\textbf{X})^{-1}\). Les colonnes de \(\textbf{X}\) étant orthogonales et de norme au carré 4, \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\), et l'on a \(\widehat{\sigma^2}=1\). On obtient :
\[\widehat{\textbf{Var}}(\widehat{\textbf{b}})=1\times\frac{1}{4}\textbf{I}_3=\begin{pmatrix}0{,}25&0&0\\0&0{,}25&0\\0&0&0{,}25\end{pmatrix}\]

(b) L'erreur-type d'un coefficient est la racine carrée du terme diagonal correspondant : \(\sqrt{0{,}25}=0{,}5\) pour chacun des trois coefficients. Ils sont estimés avec la même précision parce que les trois colonnes de \(\textbf{X}\) ont la même norme. Les rapports des estimations \(4\), \(1{,}5\) et \(2\) à leurs erreurs-types valent \(4/0{,}5=8\), \(1{,}5/0{,}5=3\) et \(2/0{,}5=4\) : ce sont les statistiques de Student qui serviront, au chapitre 4, à tester la significativité des coefficients.""",
   r"""(a) The unknown variance \(\sigma^2\) is replaced by its unbiased estimator in \(\textbf{Var}(\widehat{\textbf{b}})=\sigma^2(\textbf{X}^T\textbf{X})^{-1}\). The columns of \(\textbf{X}\) being orthogonal with squared norm 4, \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\), and we have \(\widehat{\sigma^2}=1\). We get:
\[\widehat{\textbf{Var}}(\widehat{\textbf{b}})=1\times\frac{1}{4}\textbf{I}_3=\begin{pmatrix}0{,}25&0&0\\0&0{,}25&0\\0&0&0{,}25\end{pmatrix}\]

(b) The standard error of a coefficient is the square root of the corresponding diagonal entry: \(\sqrt{0{,}25}=0{,}5\) for each of the three coefficients. They are estimated with the same precision because the three columns of \(\textbf{X}\) have the same norm. The ratios of the estimates \(4\), \(1{,}5\) and \(2\) to their standard errors are \(4/0{,}5=8\), \(1{,}5/0{,}5=3\) and \(2/0{,}5=4\): these are the Student statistics that will be used, in chapter 4, to test the significance of the coefficients.""")

co('3.4.3', 0, '(a) On a \\(\\textbf{Var}(\\widehat{\\textbf{u}})',
   r"""(a) Les résidus s'écrivent \(\widehat{\textbf{u}}=(\textbf{I}_4-\textbf{H})\textbf{Y}\). Comme \((\textbf{I}_4-\textbf{H})\textbf{X}=\textbf{0}\), on a aussi \(\widehat{\textbf{u}}=(\textbf{I}_4-\textbf{H})\textbf{u}\). La matrice \(\textbf{I}_4-\textbf{H}\) est symétrique et idempotente, d'où :
\[\textbf{Var}(\widehat{\textbf{u}})=(\textbf{I}_4-\textbf{H})\,\sigma^2\textbf{I}_4\,(\textbf{I}_4-\textbf{H})^T=\sigma^2(\textbf{I}_4-\textbf{H})\]
Le terme diagonal donne \(\textbf{Var}(\widehat{u}_i)=\sigma^2(1-h_{i,i})=\sigma^2\left(1-\frac{3}{4}\right)=\frac{\sigma^2}{4}\) : chaque résidu est quatre fois moins variable que la perturbation correspondante, car l'ajustement absorbe une grande partie des perturbations.

(b) Non. Les termes hors diagonale de \(\textbf{Var}(\widehat{\textbf{u}})\) valent \(-\sigma^2h_{i,j}\). Les lignes 1 et 2 de \(\textbf{X}\), \((1,-1,-1)\) et \((1,1,-1)\), ont pour produit scalaire \(1-1+1=1\), d'où \(h_{1,2}=\frac{1}{4}\) et \(\textbf{Cov}(\widehat{u}_1,\widehat{u}_2)=-\frac{\sigma^2}{4}\). La corrélation vaut même \(\left(-\frac{\sigma^2}{4}\right)/\frac{\sigma^2}{4}=-1\) : avec un seul degré de liberté, les quatre résidus sont toujours proportionnels au même vecteur \((1,-1,-1,1)\). Les résidus sont liés parce qu'ils vérifient \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\), même lorsque les perturbations sont indépendantes.""",
   r"""(a) The residuals read \(\widehat{\textbf{u}}=(\textbf{I}_4-\textbf{H})\textbf{Y}\). Since \((\textbf{I}_4-\textbf{H})\textbf{X}=\textbf{0}\), we also have \(\widehat{\textbf{u}}=(\textbf{I}_4-\textbf{H})\textbf{u}\). The matrix \(\textbf{I}_4-\textbf{H}\) is symmetric and idempotent, hence:
\[\textbf{Var}(\widehat{\textbf{u}})=(\textbf{I}_4-\textbf{H})\,\sigma^2\textbf{I}_4\,(\textbf{I}_4-\textbf{H})^T=\sigma^2(\textbf{I}_4-\textbf{H})\]
The diagonal entry gives \(\textbf{Var}(\widehat{u}_i)=\sigma^2(1-h_{i,i})=\sigma^2\left(1-\frac{3}{4}\right)=\frac{\sigma^2}{4}\): each residual is four times less variable than the corresponding disturbance, because the fit absorbs a large part of the disturbances.

(b) No. The off-diagonal entries of \(\textbf{Var}(\widehat{\textbf{u}})\) are \(-\sigma^2h_{i,j}\). Rows 1 and 2 of \(\textbf{X}\), \((1,-1,-1)\) and \((1,1,-1)\), have dot product \(1-1+1=1\), hence \(h_{1,2}=\frac{1}{4}\) and \(\textbf{Cov}(\widehat{u}_1,\widehat{u}_2)=-\frac{\sigma^2}{4}\). The correlation is even \(\left(-\frac{\sigma^2}{4}\right)/\frac{\sigma^2}{4}=-1\): with a single degree of freedom, the four residuals are always proportional to the same vector \((1,-1,-1,1)\). The residuals are linked because they satisfy \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\), even when the disturbances are independent.""")

co('3.6.3', 0, '(a) Pour les pentes,',
   r"""(a) Les régresseurs étant centrés, la constante vaut la moyenne de \(Y\), 4, et la régression ridge porte sur les pentes : \(\widehat{\textbf{b}}_{\text{ridge}}=(\textbf{Z}^T\textbf{Z}+\lambda\textbf{I}_2)^{-1}\textbf{Z}^T\textbf{Y}\), où \(\textbf{Z}\) a pour colonnes \(\textbf{X}_1\) et \(\textbf{X}_2\). Ces colonnes sont orthogonales et de norme au carré 4, donc \(\textbf{Z}^T\textbf{Z}+\lambda\textbf{I}_2=(4+\lambda)\textbf{I}_2\), dont l'inverse vaut \(\frac{1}{4+\lambda}\textbf{I}_2\). Avec \(\textbf{Z}^T\textbf{Y}=(6,8)^T\), on obtient \(\widehat{b}_{1,\text{ridge}}=\frac{6}{4+\lambda}\) et \(\widehat{b}_{2,\text{ridge}}=\frac{8}{4+\lambda}\). Comme \(\widehat{b}_1=\frac{6}{4}\), on a bien \(\frac{6}{4+\lambda}=\frac{4}{4+\lambda}\times\frac{6}{4}=\frac{4}{4+\lambda}\widehat{b}_1\), et de même pour \(\widehat{b}_2\). Pour \(\lambda=4\), le facteur vaut \(\frac{4}{8}=\frac{1}{2}\) : les pentes passent de 1,5 et 2 à 0,75 et 1.

(b) Notons \(c=\frac{4}{4+\lambda}\), compris entre 0 et 1. On a \(\textbf{Var}(\widehat{b}_{j,\text{ridge}})=c^2\,\textbf{Var}(\widehat{b}_j)=c^2\frac{\sigma^2}{4}\) : pour \(\lambda=4\), la variance est divisée par 4. En revanche, \(\mathbb{E}[\widehat{b}_{j,\text{ridge}}]=c\,b_j\) : le biais vaut \((c-1)b_j=-\frac{\lambda}{4+\lambda}b_j\), soit \(-b_j/2\) pour \(\lambda=4\). L'estimateur ridge est biaisé vers 0, mais beaucoup moins variable. Ce compromis est avantageux en cas de quasi-multicolinéarité, quand la variance des MCO est très grande ; ici, les régresseurs étant orthogonaux, il n'y a pas de multicolinéarité à corriger.""",
   r"""(a) The regressors being centred, the constant equals the mean of \(Y\), 4, and the ridge regression concerns the slopes: \(\widehat{\textbf{b}}_{\text{ridge}}=(\textbf{Z}^T\textbf{Z}+\lambda\textbf{I}_2)^{-1}\textbf{Z}^T\textbf{Y}\), where \(\textbf{Z}\) has columns \(\textbf{X}_1\) and \(\textbf{X}_2\). These columns are orthogonal with squared norm 4, so \(\textbf{Z}^T\textbf{Z}+\lambda\textbf{I}_2=(4+\lambda)\textbf{I}_2\), whose inverse is \(\frac{1}{4+\lambda}\textbf{I}_2\). With \(\textbf{Z}^T\textbf{Y}=(6,8)^T\), we get \(\widehat{b}_{1,\text{ridge}}=\frac{6}{4+\lambda}\) and \(\widehat{b}_{2,\text{ridge}}=\frac{8}{4+\lambda}\). Since \(\widehat{b}_1=\frac{6}{4}\), we indeed have \(\frac{6}{4+\lambda}=\frac{4}{4+\lambda}\times\frac{6}{4}=\frac{4}{4+\lambda}\widehat{b}_1\), and likewise for \(\widehat{b}_2\). For \(\lambda=4\), the factor is \(\frac{4}{8}=\frac{1}{2}\): the slopes go from 1.5 and 2 to 0.75 and 1.

(b) Write \(c=\frac{4}{4+\lambda}\), between 0 and 1. We have \(\textbf{Var}(\widehat{b}_{j,\text{ridge}})=c^2\,\textbf{Var}(\widehat{b}_j)=c^2\frac{\sigma^2}{4}\): for \(\lambda=4\), the variance is divided by 4. On the other hand, \(\mathbb{E}[\widehat{b}_{j,\text{ridge}}]=c\,b_j\): the bias is \((c-1)b_j=-\frac{\lambda}{4+\lambda}b_j\), that is \(-b_j/2\) for \(\lambda=4\). The ridge estimator is biased towards 0, but much less variable. This trade-off pays off under near-multicollinearity, when the OLS variance is very large; here, the regressors being orthogonal, there is no multicollinearity to correct.""")

co('3.9.4', 0, '(a) On a \\(R^2_{\\text{McF}}',
   r"""(a) Le pseudo-\(R^2\) de McFadden compare la log-vraisemblance du modèle, \(\ln L=-40\), à celle du modèle réduit à la constante, \(\ln L_0=-60\) :
\[R^2_{\text{McF}}=1-\frac{\ln L}{\ln L_0}=1-\frac{-40}{-60}=1-\frac{2}{3}=\frac{1}{3}\approx 0{,}33\]
Il vaut 0 si les régresseurs n'améliorent pas du tout la vraisemblance, et se rapproche de 1 quand le modèle prédit presque parfaitement. Il ne s'interprète pas comme une part de variance expliquée, et des valeurs entre 0,2 et 0,4 indiquent déjà un bon ajustement.

(b) L'hypothèse nulle est \((H_0) : b_1=b_2=b_3=0\), soit trois contraintes. La statistique du rapport de vraisemblance vaut \(LR=2(\ln L-\ln L_0)=2\big(-40-(-60)\big)=2\times 20=40\). Sous l'hypothèse nulle, elle suit asymptotiquement une loi du \(\chi^2\) à 3 degrés de liberté, le nombre de contraintes. Comme \(40>7{,}81\), on rejette l'hypothèse nulle au seuil de 5 % : les trois régresseurs sont conjointement significatifs.""",
   r"""(a) McFadden's pseudo-\(R^2\) compares the log-likelihood of the model, \(\ln L=-40\), with that of the constant-only model, \(\ln L_0=-60\):
\[R^2_{\text{McF}}=1-\frac{\ln L}{\ln L_0}=1-\frac{-40}{-60}=1-\frac{2}{3}=\frac{1}{3}\approx 0{,}33\]
It equals 0 if the regressors do not improve the likelihood at all, and gets close to 1 when the model predicts almost perfectly. It is not interpreted as a share of explained variance, and values between 0.2 and 0.4 already indicate a good fit.

(b) The null hypothesis is \((H_0) : b_1=b_2=b_3=0\), that is three restrictions. The likelihood ratio statistic is \(LR=2(\ln L-\ln L_0)=2\big(-40-(-60)\big)=2\times 20=40\). Under the null hypothesis, it asymptotically follows a \(\chi^2\) distribution with 3 degrees of freedom, the number of restrictions. Since \(40>7{,}81\), the null hypothesis is rejected at the 5% level: the three regressors are jointly significant.""")

co('4.2.3', 0, '(a) On a \\(\\widehat{F}=',
   r"""(a) Avec \(n=5\) observations et \(k=1\) régresseur, le test de significativité globale a \(k=1\) et \(n-(k+1)=3\) degrés de liberté. La statistique vaut :
\[\widehat{F}=\frac{R^2}{1-R^2}\times\frac{n-(k+1)}{k}=\frac{0{,}64}{0{,}36}\times\frac{3}{1}\approx 1{,}778\times 3\approx 5{,}33\]
Le carré de la statistique de Student vaut \(2{,}31^2\approx 5{,}34\) : à l'arrondi près, c'est la même valeur. Avec un seul régresseur, le test de Fisher global et le test de Student bilatéral de la pente sont un seul et même test, et le quantile 10,13 est le carré du quantile de Student \(t_{0{,}025}(3)\approx 3{,}18\). Comme \(5{,}33<10{,}13\), on ne rejette pas la nullité de la pente au niveau de 5 %.

(b) Les contraintes font passer la somme des carrés des résidus de 50 à 62 ; la hausse, \(62-50=12\), est divisée par le nombre de contraintes, \(p=2\), soit 6. Le dénominateur est la variance estimée du modèle non contraint, \(50/(n-K)=50/26\approx 1{,}923\). La statistique vaut \(\widehat{F}=6/1{,}923\approx 3{,}12\). Comme \(3{,}12<3{,}37\), on ne rejette pas les contraintes : les imposer ne dégrade pas significativement l'ajustement, et l'on peut retenir le modèle contraint, plus simple.""",
   r"""(a) With \(n=5\) observations and \(k=1\) regressor, the overall significance test has \(k=1\) and \(n-(k+1)=3\) degrees of freedom. The statistic is:
\[\widehat{F}=\frac{R^2}{1-R^2}\times\frac{n-(k+1)}{k}=\frac{0{,}64}{0{,}36}\times\frac{3}{1}\approx 1{,}778\times 3\approx 5{,}33\]
The square of the Student statistic is \(2{,}31^2\approx 5{,}34\): up to rounding, it is the same value. With a single regressor, the overall Fisher test and the two-sided Student test of the slope are one and the same test, and the quantile 10.13 is the square of the Student quantile \(t_{0{,}025}(3)\approx 3{,}18\). Since \(5{,}33<10{,}13\), the nullity of the slope is not rejected at the 5% level.

(b) The restrictions raise the residual sum of squares from 50 to 62; the increase, \(62-50=12\), is divided by the number of restrictions, \(p=2\), giving 6. The denominator is the estimated variance of the unrestricted model, \(50/(n-K)=50/26\approx 1{,}923\). The statistic is \(\widehat{F}=6/1{,}923\approx 3{,}12\). Since \(3{,}12<3{,}37\), the restrictions are not rejected: imposing them does not significantly worsen the fit, and the restricted model, simpler, can be retained.""")

co('4.3.3', 0, '(a) Hypothèse nulle',
   r"""(a) L'hypothèse nulle d'absence d'autocorrélation jusqu'à l'ordre 2 s'écrit \((H_0)\) : les coefficients de \(\widehat{u}_{t-1}\) et de \(\widehat{u}_{t-2}\) sont nuls, soit \(p=2\) contraintes. La régression auxiliaire compte 5 coefficients (la constante, les deux régresseurs et les deux retards), donc \(n-5=55\) degrés de liberté. Le modèle contraint est la régression des résidus sur la constante et les deux régresseurs ; les résidus étant orthogonaux à ces variables, son \(R^2\) est nul. La statistique de Fisher, écrite avec les \(R^2\), vaut :
\[\widehat{F}=\frac{(R^2-0)/2}{(1-R^2)/(n-5)}=\frac{0{,}12/2}{0{,}88/55}=\frac{0{,}06}{0{,}016}=3{,}75\]

(b) Sous l'hypothèse nulle, \(\widehat{F}\) suit une loi de Fisher à 2 et 55 degrés de liberté. Comme \(3{,}75>3{,}16\), on rejette l'absence d'autocorrélation au niveau de 5 % : les résidus passés aident à prévoir le résidu présent. Les écarts-types usuels des MCO ne sont alors plus valables, et l'on recourt aux moindres carrés quasi généralisés ou aux erreurs-types de Newey-West.""",
   r"""(a) The null hypothesis of no autocorrelation up to order 2 reads \((H_0)\): the coefficients of \(\widehat{u}_{t-1}\) and \(\widehat{u}_{t-2}\) are zero, that is \(p=2\) restrictions. The auxiliary regression has 5 coefficients (the constant, the two regressors and the two lags), hence \(n-5=55\) degrees of freedom. The restricted model is the regression of the residuals on the constant and the two regressors; the residuals being orthogonal to these variables, its \(R^2\) is zero. The Fisher statistic, written with the \(R^2\), is:
\[\widehat{F}=\frac{(R^2-0)/2}{(1-R^2)/(n-5)}=\frac{0{,}12/2}{0{,}88/55}=\frac{0{,}06}{0{,}016}=3{,}75\]

(b) Under the null hypothesis, \(\widehat{F}\) follows a Fisher distribution with 2 and 55 degrees of freedom. Since \(3{,}75>3{,}16\), the absence of autocorrelation is rejected at the 5% level: past residuals help predict the present residual. The usual OLS standard errors are then no longer valid, and feasible generalised least squares or Newey-West standard errors are used.""")

co('4.4.1', 0, '(a) Chaque sous-échantillon',
   r"""(a) Chaque sous-échantillon compte 16 observations et 2 coefficients (une constante et une pente), donc \(16-2=14\) degrés de liberté. On estime la variance des perturbations dans chaque groupe : \(\widehat{\sigma^2}_1=20/14\approx 1{,}43\) pour les petites valeurs de \(X\), \(\widehat{\sigma^2}_2=60/14\approx 4{,}29\) pour les grandes. La statistique de Goldfeld-Quandt est leur rapport, la plus grande au numérateur ; les degrés de liberté étant égaux, ils se simplifient :
\[\text{GQ}=\frac{60/14}{20/14}=\frac{60}{20}=3\]

(b) Sous l'hypothèse d'homoscédasticité, GQ suit une loi de Fisher à 14 et 14 degrés de liberté. Comme \(3>2{,}48\), on rejette l'homoscédasticité au niveau de 5 % : la variance des perturbations est environ trois fois plus forte pour les grandes valeurs de \(X\). On retire les observations centrales parce que leurs variances sont intermédiaires : elles rapprocheraient les deux estimations et masqueraient l'écart. Les retirer sépare davantage les deux groupes et rend le test plus puissant, au prix de quelques observations.""",
   r"""(a) Each subsample has 16 observations and 2 coefficients (a constant and a slope), hence \(16-2=14\) degrees of freedom. The disturbance variance is estimated in each group: \(\widehat{\sigma^2}_1=20/14\approx 1{,}43\) for small values of \(X\), \(\widehat{\sigma^2}_2=60/14\approx 4{,}29\) for large ones. The Goldfeld-Quandt statistic is their ratio, the larger one in the numerator; the degrees of freedom being equal, they cancel out:
\[\text{GQ}=\frac{60/14}{20/14}=\frac{60}{20}=3\]

(b) Under homoskedasticity, GQ follows a Fisher distribution with 14 and 14 degrees of freedom. Since \(3>2{,}48\), homoskedasticity is rejected at the 5% level: the disturbance variance is about three times larger for large values of \(X\). The central observations are removed because their variances are intermediate: they would bring the two estimates closer and hide the gap. Removing them separates the two groups further and makes the test more powerful, at the cost of a few observations.""")

co('4.4.2', 0, '(a) On a \\(\\text{BP}=',
   r"""(a) La régression auxiliaire explique les carrés des résidus par les trois régresseurs ; si les perturbations sont homoscédastiques, ceux-ci ne doivent rien expliquer. La statistique vaut \(\text{BP}=nR^2_{\text{aux.}}=80\times 0{,}12=9{,}6\). Sous l'hypothèse d'homoscédasticité, elle suit asymptotiquement une loi du \(\chi^2\) dont le nombre de degrés de liberté est le nombre de régresseurs de la régression auxiliaire, hors constante, soit 3. Comme \(9{,}6>7{,}81\), on rejette l'homoscédasticité au niveau de 5 %.

(b) Le test de Goldfeld-Quandt ne considère qu'une variable, selon laquelle il faut classer les observations, et suppose que la variance varie de façon monotone avec elle. Le test de Breusch-Pagan envisage que plusieurs régresseurs influent ensemble sur la variance, sans classement des observations ni hypothèse de monotonie. Il indique aussi, par les coefficients de la régression auxiliaire, quelles variables semblent expliquer la variance.""",
   r"""(a) The auxiliary regression explains the squared residuals by the three regressors; if the disturbances are homoskedastic, these should explain nothing. The statistic is \(\text{BP}=nR^2_{\text{aux.}}=80\times 0{,}12=9{,}6\). Under homoskedasticity, it asymptotically follows a \(\chi^2\) distribution whose number of degrees of freedom is the number of regressors of the auxiliary regression, excluding the constant, that is 3. Since \(9{,}6>7{,}81\), homoskedasticity is rejected at the 5% level.

(b) The Goldfeld-Quandt test only considers one variable, by which the observations must be sorted, and assumes that the variance changes monotonically with it. The Breusch-Pagan test allows several regressors to act together on the variance, without sorting the observations or assuming monotonicity. It also shows, through the coefficients of the auxiliary regression, which variables seem to explain the variance.""")

co('5.1.2', 0, '(a) On a \\(\\mathbb{P}([X=1])',
   r"""(a) On obtient la loi marginale de \(X\) en sommant les probabilités conjointes sur les valeurs de \(Y\) : \(\mathbb{P}([X=1])=\mathbb{P}([X=1]\cap[Y=0])+\mathbb{P}([X=1]\cap[Y=1])=0{,}1+0{,}4=0{,}5\), et \(\mathbb{P}([X=0])=0{,}3+0{,}2=0{,}5\). De même, \(\mathbb{P}([Y=1])=0{,}2+0{,}4=0{,}6\) et \(\mathbb{P}([Y=0])=0{,}3+0{,}1=0{,}4\). Chaque loi a bien pour somme 1.

(b) L'indépendance exige \(\mathbb{P}([X=x]\cap[Y=y])=\mathbb{P}([X=x])\,\mathbb{P}([Y=y])\) pour les quatre couples de valeurs. Pour \(x=1\) et \(y=1\), on a \(0{,}4\neq 0{,}5\times 0{,}6=0{,}3\) : un seul couple suffit, \(X\) et \(Y\) ne sont pas indépendantes. Pour la covariance, \(X\) et \(Y\) valant 0 ou 1, on a \(\mathbb{E}[X]=\mathbb{P}([X=1])=0{,}5\), \(\mathbb{E}[Y]=0{,}6\), et \(XY\) vaut 1 seulement si \(X=1\) et \(Y=1\), d'où \(\mathbb{E}[XY]=0{,}4\). On a donc \(\textbf{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]=0{,}4-0{,}3=0{,}1\). Avec \(\textbf{Var}(X)=0{,}5\times 0{,}5=0{,}25\) et \(\textbf{Var}(Y)=0{,}6\times 0{,}4=0{,}24\), la corrélation vaut \(0{,}1/\sqrt{0{,}25\times 0{,}24}\approx 0{,}41\) : une liaison positive modérée.""",
   r"""(a) The marginal distribution of \(X\) is obtained by summing the joint probabilities over the values of \(Y\): \(\mathbb{P}([X=1])=\mathbb{P}([X=1]\cap[Y=0])+\mathbb{P}([X=1]\cap[Y=1])=0{,}1+0{,}4=0{,}5\), and \(\mathbb{P}([X=0])=0{,}3+0{,}2=0{,}5\). Likewise, \(\mathbb{P}([Y=1])=0{,}2+0{,}4=0{,}6\) and \(\mathbb{P}([Y=0])=0{,}3+0{,}1=0{,}4\). Each distribution indeed sums to 1.

(b) Independence requires \(\mathbb{P}([X=x]\cap[Y=y])=\mathbb{P}([X=x])\,\mathbb{P}([Y=y])\) for the four pairs of values. For \(x=1\) and \(y=1\), we have \(0{,}4\neq 0{,}5\times 0{,}6=0{,}3\): a single pair is enough, \(X\) and \(Y\) are not independent. For the covariance, \(X\) and \(Y\) taking the values 0 or 1, we have \(\mathbb{E}[X]=\mathbb{P}([X=1])=0{,}5\), \(\mathbb{E}[Y]=0{,}6\), and \(XY\) equals 1 only if \(X=1\) and \(Y=1\), hence \(\mathbb{E}[XY]=0{,}4\). Therefore \(\textbf{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]=0{,}4-0{,}3=0{,}1\). With \(\textbf{Var}(X)=0{,}5\times 0{,}5=0{,}25\) and \(\textbf{Var}(Y)=0{,}6\times 0{,}4=0{,}24\), the correlation is \(0{,}1/\sqrt{0{,}25\times 0{,}24}\approx 0{,}41\): a moderate positive association.""")

co('6.4.1', 1, '(a) Avec \\(q=4\\)',
   r"""(a) L'équation complète de \(X_1\) compte 9 coefficients : la constante, 4 retards de \(X_1\) et 4 retards de \(X_2\). L'équation contrainte supprime les 4 retards de \(X_2\) : il y a \(q=9-5=4\) contraintes. Le dénominateur utilise les degrés de liberté de l'équation complète, \(n-k=200-9=191\). La hausse de la somme des carrés des résidus vaut \(520-490=30\), soit \(30/4=7{,}5\) par contrainte ; la variance estimée de l'équation complète vaut \(490/191\approx 2{,}565\). On obtient :
\[F=\dfrac{(520-490)/4}{490/191}=\dfrac{7{,}5}{2{,}565}\approx 2{,}92\]

(b) Sous l'hypothèse de non-causalité, \(F\) suit une loi de Fisher à 4 et 191 degrés de liberté. Comme \(2{,}92>2{,}42\), on rejette l'hypothèse de non-causalité au niveau de 5 % : le passé de \(X_2\) améliore significativement la prévision de \(X_1\), une fois le passé de \(X_1\) connu. C'est tout ce que dit la causalité au sens de Granger : elle ne prouve pas que \(X_2\) a un effet causal sur \(X_1\), car une troisième variable peut faire varier \(X_2\) avant \(X_1\).""",
   r"""(a) The full equation of \(X_1\) has 9 coefficients: the constant, 4 lags of \(X_1\) and 4 lags of \(X_2\). The restricted equation removes the 4 lags of \(X_2\): there are \(q=9-5=4\) restrictions. The denominator uses the degrees of freedom of the full equation, \(n-k=200-9=191\). The increase in the residual sum of squares is \(520-490=30\), that is \(30/4=7{,}5\) per restriction; the estimated variance of the full equation is \(490/191\approx 2{,}565\). We get:
\[F=\dfrac{(520-490)/4}{490/191}=\dfrac{7{,}5}{2{,}565}\approx 2{,}92\]

(b) Under the non-causality hypothesis, \(F\) follows a Fisher distribution with 4 and 191 degrees of freedom. Since \(2{,}92>2{,}42\), the non-causality hypothesis is rejected at the 5% level: the past of \(X_2\) significantly improves the forecast of \(X_1\), once the past of \(X_1\) is known. That is all Granger causality says: it does not prove that \(X_2\) has a causal effect on \(X_1\), because a third variable may move \(X_2\) before \(X_1\).""")

co('B.3.2', 0, '(a) On a \\(\\widehat{F}^{(1)}',
   r"""(a) Le premier facteur a \(k_1-1=2-1=1\) degré de liberté. La somme des carrés résiduelle en a \(k_1k_2(m-1)=2\times 3\times 3=18\) : chacune des 6 cases contient 4 individus, et l'on perd un degré de liberté par case en estimant sa moyenne. Les carrés moyens valent \(30/1=30\) pour le sexe et \(90/18=5\) pour les résidus. La statistique est leur rapport :
\[\widehat{F}^{(1)}=\frac{30/(2-1)}{90/(2\times 3\times 3)}=\frac{30}{5}=6\]
Sous l'hypothèse d'absence d'effet du sexe, elle suit une loi de Fisher à 1 et 18 degrés de liberté. Comme \(6>4{,}41\), on rejette cette hypothèse au niveau de 5 % : il existe un effet principal du sexe.

(b) Il y a interaction lorsque l'effet d'un facteur dépend de la modalité de l'autre. Par exemple, si les femmes de moins de 25 ans vont au cinéma 4 fois par an de plus que les hommes du même âge, alors que l'écart est nul après 50 ans, l'effet du sexe dépend de l'âge. Dans ce cas, l'effet principal du sexe, moyenne des écarts sur les tranches d'âge, résume mal la situation, et l'on interprète plutôt les moyennes de chaque case.""",
   r"""(a) The first factor has \(k_1-1=2-1=1\) degree of freedom. The residual sum of squares has \(k_1k_2(m-1)=2\times 3\times 3=18\): each of the 6 cells contains 4 individuals, and one degree of freedom per cell is lost in estimating its mean. The mean squares are \(30/1=30\) for sex and \(90/18=5\) for the residuals. The statistic is their ratio:
\[\widehat{F}^{(1)}=\frac{30/(2-1)}{90/(2\times 3\times 3)}=\frac{30}{5}=6\]
Under the hypothesis of no effect of sex, it follows a Fisher distribution with 1 and 18 degrees of freedom. Since \(6>4{,}41\), this hypothesis is rejected at the 5% level: there is a main effect of sex.

(b) There is interaction when the effect of one factor depends on the category of the other. For instance, if women under 25 go to the cinema 4 more times a year than men of the same age, while the gap is zero after 50, the effect of sex depends on age. In this case, the main effect of sex, the average of the gaps over the age groups, summarises the situation poorly, and the means of each cell are interpreted instead.""")

co('B.5.1', 0, '(a) Les marges valent',
   r"""(a) Les marges en ligne valent \(30+20=50\) achats en ligne et \(10+40=50\) en magasin ; les marges en colonne, \(30+10=40\) clients de moins de 35 ans et \(20+40=60\) de 35 ans et plus. L'effectif théorique d'une case vaut \(\frac{n_{i,\bullet}n_{\bullet,j}}{n}\) : \(\frac{50\times 40}{100}=20\) pour les moins de 35 ans et \(\frac{50\times 60}{100}=30\) pour les plus âgés, sur chacune des deux lignes. Le tableau attendu sous l'indépendance vaut donc :
\[\textbf{N}^\star=\begin{pmatrix}20&30\\20&30\end{pmatrix}\]

(b) Les écarts entre effectifs observés et théoriques valent \(30-20=10\), \(20-30=-10\), \(10-20=-10\) et \(40-30=10\). On somme les carrés des écarts divisés par les effectifs théoriques :
\[D^2=\frac{10^2}{20}+\frac{10^2}{30}+\frac{10^2}{20}+\frac{10^2}{30}=5+3{,}33+5+3{,}33\approx 16{,}7\]
Le nombre de degrés de liberté vaut \((2-1)(2-1)=1\). Comme \(16{,}7>3{,}84\), on rejette l'indépendance au niveau de 5 % : le canal d'achat dépend de l'âge. Les profils le montrent : 30 des 40 clients de moins de 35 ans achètent en ligne, soit 75 %, contre 20 des 60 plus âgés, soit 33 %.""",
   r"""(a) The row margins are \(30+20=50\) online purchases and \(10+40=50\) in-store; the column margins, \(30+10=40\) customers under 35 and \(20+40=60\) aged 35 and over. The expected count of a cell is \(\frac{n_{i,\bullet}n_{\bullet,j}}{n}\): \(\frac{50\times 40}{100}=20\) for the under-35s and \(\frac{50\times 60}{100}=30\) for the older ones, on each of the two rows. The table expected under independence is therefore:
\[\textbf{N}^\star=\begin{pmatrix}20&30\\20&30\end{pmatrix}\]

(b) The gaps between observed and expected counts are \(30-20=10\), \(20-30=-10\), \(10-20=-10\) and \(40-30=10\). The squared gaps divided by the expected counts are summed:
\[D^2=\frac{10^2}{20}+\frac{10^2}{30}+\frac{10^2}{20}+\frac{10^2}{30}=5+3{,}33+5+3{,}33\approx 16{,}7\]
The number of degrees of freedom is \((2-1)(2-1)=1\). Since \(16{,}7>3{,}84\), independence is rejected at the 5% level: the purchase channel depends on age. The profiles show it: 30 of the 40 customers under 35 buy online, that is 75%, against 20 of the 60 older ones, that is 33%.""")

co('4.2.1', 0, '(a) Cette somme suit',
   r"""(a) Chaque \(Z_i\) est centrée et de variance 1, donc \(\mathbb{E}[Z_i^2]=\textbf{Var}(Z_i)+\mathbb{E}[Z_i]^2=1\). Pour une loi normale centrée réduite, \(\mathbb{E}[Z_i^4]=3\), d'où \(\textbf{Var}(Z_i^2)=\mathbb{E}[Z_i^4]-\mathbb{E}[Z_i^2]^2=3-1=2\). La somme \(Z_1^2+Z_2^2+Z_3^2\) suit une loi du \(\chi^2\) à 3 degrés de liberté ; son espérance vaut \(1+1+1=3\) et, les termes étant indépendants, sa variance vaut \(2+2+2=6\). En général, une loi du \(\chi^2\) à \(p\) degrés de liberté a pour espérance \(p\) et pour variance \(2p\).

(b) Avec \(n=5\) observations et 2 coefficients, \(\frac{(n-2)\widehat{\sigma^2}}{\sigma^2}=\frac{3\,\widehat{\sigma^2}}{\sigma^2}\) suit une loi du \(\chi^2\) à 3 degrés de liberté. On a \(3\times 1{,}2=3{,}6\), et, avec probabilité 0,95 :
\[0{,}216\leq\dfrac{3{,}6}{\sigma^2}\leq 9{,}348\]
On inverse chaque inégalité, ce qui en change le sens : \(\sigma^2\leq 3{,}6/0{,}216\approx 16{,}7\) et \(\sigma^2\geq 3{,}6/9{,}348\approx 0{,}385\). L'intervalle de confiance à 95 % vaut \([0{,}385\,;16{,}7]\). Il est très large : avec trois degrés de liberté, la variance des perturbations est très mal connue.""",
   r"""(a) Each \(Z_i\) is centred with variance 1, so \(\mathbb{E}[Z_i^2]=\textbf{Var}(Z_i)+\mathbb{E}[Z_i]^2=1\). For a standard normal distribution, \(\mathbb{E}[Z_i^4]=3\), hence \(\textbf{Var}(Z_i^2)=\mathbb{E}[Z_i^4]-\mathbb{E}[Z_i^2]^2=3-1=2\). The sum \(Z_1^2+Z_2^2+Z_3^2\) follows a \(\chi^2\) distribution with 3 degrees of freedom; its expectation is \(1+1+1=3\) and, the terms being independent, its variance is \(2+2+2=6\). In general, a \(\chi^2\) distribution with \(p\) degrees of freedom has expectation \(p\) and variance \(2p\).

(b) With \(n=5\) observations and 2 coefficients, \(\frac{(n-2)\widehat{\sigma^2}}{\sigma^2}=\frac{3\,\widehat{\sigma^2}}{\sigma^2}\) follows a \(\chi^2\) distribution with 3 degrees of freedom. We have \(3\times 1{,}2=3{,}6\), and, with probability 0.95:
\[0{,}216\leq\dfrac{3{,}6}{\sigma^2}\leq 9{,}348\]
Each inequality is inverted, which reverses it: \(\sigma^2\leq 3{,}6/0{,}216\approx 16{,}7\) and \(\sigma^2\geq 3{,}6/9{,}348\approx 0{,}385\). The 95% confidence interval is \([0{,}385\,;16{,}7]\). It is very wide: with three degrees of freedom, the disturbance variance is very poorly known.""")

co('2.3.2', 0, '(a) On a \\(\\text{SCT}=',
   r"""(a) La moyenne de \(Y\) vaut \((3+5+4+7+6)/5=25/5=5\). Les écarts à la moyenne valent \(-2\), 0, \(-1\), 2 et 1, d'où \(\text{SCT}=4+0+1+4+1=10\). Les valeurs ajustées \(\widehat{Y}_i=2{,}6+0{,}8X_i\) valent \(3{,}4\), \(4{,}2\), 5, \(5{,}8\) et \(6{,}6\) ; leurs écarts à la moyenne valent \(-1{,}6\), \(-0{,}8\), 0, \(0{,}8\) et \(1{,}6\), d'où \(\text{SCE}=2{,}56+0{,}64+0+0{,}64+2{,}56=6{,}4\). Les résidus \(Y_i-\widehat{Y}_i\) valent \(-0{,}4\), \(0{,}8\), \(-1\), \(1{,}2\) et \(-0{,}6\), d'où \(\text{SCR}=0{,}16+0{,}64+1+1{,}44+0{,}36=3{,}6\). On a bien \(\text{SCT}=\text{SCE}+\text{SCR}\), soit \(10=6{,}4+3{,}6\).

(b) Le coefficient de détermination vaut \(R^2=\frac{\text{SCE}}{\text{SCT}}=\frac{6{,}4}{10}=0{,}64\), ou, de façon équivalente, \(1-\frac{\text{SCR}}{\text{SCT}}=1-0{,}36\) : 64 % de la variabilité de \(Y\) dans l'échantillon est expliquée par celle de \(X\). En régression simple, \(R^2\) est aussi le carré du coefficient de corrélation linéaire entre \(X\) et \(Y\), ici \(0{,}8\).""",
   r"""(a) The mean of \(Y\) is \((3+5+4+7+6)/5=25/5=5\). The deviations from the mean are \(-2\), 0, \(-1\), 2 and 1, hence \(\text{SCT}=4+0+1+4+1=10\). The fitted values \(\widehat{Y}_i=2{,}6+0{,}8X_i\) are \(3{,}4\), \(4{,}2\), 5, \(5{,}8\) and \(6{,}6\); their deviations from the mean are \(-1{,}6\), \(-0{,}8\), 0, \(0{,}8\) and \(1{,}6\), hence \(\text{SCE}=2{,}56+0{,}64+0+0{,}64+2{,}56=6{,}4\). The residuals \(Y_i-\widehat{Y}_i\) are \(-0{,}4\), \(0{,}8\), \(-1\), \(1{,}2\) and \(-0{,}6\), hence \(\text{SCR}=0{,}16+0{,}64+1+1{,}44+0{,}36=3{,}6\). We do have \(\text{SCT}=\text{SCE}+\text{SCR}\), that is \(10=6{,}4+3{,}6\).

(b) The coefficient of determination is \(R^2=\frac{\text{SCE}}{\text{SCT}}=\frac{6{,}4}{10}=0{,}64\), or, equivalently, \(1-\frac{\text{SCR}}{\text{SCT}}=1-0{,}36\): 64% of the variability of \(Y\) in the sample is explained by that of \(X\). In simple regression, \(R^2\) is also the square of the linear correlation coefficient between \(X\) and \(Y\), here \(0{,}8\).""")

co('2.6.4', 0, '(a) On remarque que',
   r"""(a) Comme \(c=0{,}5>0\), l'exposant \(b+ct\) tend vers \(+\infty\) quand \(t\) tend vers \(+\infty\), donc \(\mathrm{e}^{-(b+ct)}\) tend vers 0 et le dénominateur tend vers 1. Il s'ensuit que \(y(t)\) tend vers \(a=100\) : à long terme, tous les ménages sont équipés. Le paramètre \(a\) est le niveau de saturation.

(b) En notant \(E=\mathrm{e}^{-(b+ct)}\), dont la dérivée vaut \(-cE\), on obtient \(y'(t)=\frac{a\,c\,E}{(1+E)^2}\), que l'on peut écrire \(y'(t)=c\,y(t)\left(1-\frac{y(t)}{a}\right)\). La vitesse de diffusion est un polynôme du second degré en \(y\), nul en 0 et en \(a\), maximal au milieu : en \(y=\frac{a}{2}=50\) %. On cherche la date correspondante : \(y(t)=\frac{a}{2}\) équivaut à \(1+E=2\), soit \(E=1\), soit \(b+ct=0\), d'où \(t=-\frac{b}{c}=\frac{4}{0{,}5}=8\) ans. C'est le point d'inflexion de la courbe. La diffusion y progresse de \(y'(8)=0{,}5\times 50\times\left(1-\frac{50}{100}\right)=12{,}5\) points de pourcentage par an.""",
   r"""(a) Since \(c=0{,}5>0\), the exponent \(b+ct\) tends to \(+\infty\) as \(t\) tends to \(+\infty\), so \(\mathrm{e}^{-(b+ct)}\) tends to 0 and the denominator tends to 1. It follows that \(y(t)\) tends to \(a=100\): in the long run, all households are equipped. The parameter \(a\) is the saturation level.

(b) Writing \(E=\mathrm{e}^{-(b+ct)}\), whose derivative is \(-cE\), we get \(y'(t)=\frac{a\,c\,E}{(1+E)^2}\), which can be written \(y'(t)=c\,y(t)\left(1-\frac{y(t)}{a}\right)\). The diffusion speed is a second-degree polynomial in \(y\), zero at 0 and at \(a\), maximal in the middle: at \(y=\frac{a}{2}=50\)%. The corresponding date is sought: \(y(t)=\frac{a}{2}\) is equivalent to \(1+E=2\), that is \(E=1\), that is \(b+ct=0\), hence \(t=-\frac{b}{c}=\frac{4}{0{,}5}=8\) years. This is the inflection point of the curve. Diffusion then progresses by \(y'(8)=0{,}5\times 50\times\left(1-\frac{50}{100}\right)=12{,}5\) percentage points per year.""")


def appliquer(FIN):
    """Remplace les corrigés concernés (appelé à la fin de exercices_fin.py)."""
    for d in D:
        if d['src'] != 'F':
            continue
        L = FIN[d['page']]
        en, ancien = L[d['rang']]
        assert ancien.startswith(d['debut']) or ancien == d['fr'], (d['page'], d['rang'], ancien[:40])
        L[d['rang']] = (en, d['fr'])


def appliquer_rappels(RAPPELS):
    """Remplace les corrigés des exercices de rappel concernés (appelé à la fin de exercices_cours.py)."""
    for d in D:
        if d['src'] != 'R':
            continue
        L = RAPPELS[d['page']]
        en, ancien = L[d['rang']]
        assert ancien.startswith(d['debut']) or ancien == d['fr'], (d['page'], d['rang'], ancien[:40])
        L[d['rang']] = (en, d['fr'])
import corriges_detailles_2  # noqa: E402,F401  (seconde vague)
