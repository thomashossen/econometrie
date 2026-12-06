"""Corrigés détaillés, seconde vague (audit de décembre 2026) : les corrigés de moins de 45 mots hors formules,
réécrits pas à pas. Même format que corriges_detailles.py (cr pour les exercices de rappel du chapitre 1,
co pour les exercices de fin de page)."""
from corriges_detailles import co, cr

# ---------------------------------------------------------------------------- chapitre 1
co('1.1.3', 0, '(a) Un seul',
   r"""(a) On se demande d'abord combien d'individus sont observés, puis à combien de dates. Ici, un seul « individu », la France, est observé chaque mois pendant 25 ans, soit environ 300 dates : c'est une série temporelle. L'ordre des observations compte, puisque le chômage d'un mois dépend de celui du mois précédent.

(b) Ici, 2 000 individus différents sont observés à une seule date, en 2023 : ce sont des données en coupe transversale. L'ordre des lignes du fichier n'a alors aucune importance.

(c) Ici, les mêmes 27 individus, les pays, sont observés chaque année de 2010 à 2023, soit 14 dates : ce sont des données de panel, qui comptent \(27\times 14=378\) observations. Elles permettent à la fois de comparer les pays entre eux et de suivre chacun au cours du temps.""",
   r"""(a) One first asks how many individuals are observed, then at how many dates. Here, a single “individual”, France, is observed every month for 25 years, that is about 300 dates: this is a time series. The order of the observations matters, since unemployment in one month depends on that of the previous month.

(b) Here, 2,000 different individuals are observed at a single date, in 2023: these are cross-sectional data. The order of the rows of the file then does not matter at all.

(c) Here, the same 27 individuals, the countries, are observed every year from 2010 to 2023, that is 14 dates: these are panel data, with \(27\times 14=378\) observations. They allow both comparing countries with each other and following each one over time.""")

cr('1.2.1', 2, '(a) On opère',
   r"""(a) La somme de deux matrices de même dimension et la multiplication par un réel se font terme à terme. Le terme de la ligne 1 et de la colonne 2 de \(\textbf{A}+\textbf{B}\) vaut ainsi \(-2+1=-1\), et celui de la ligne 2 et de la colonne 2 vaut \(3+2=5\). Pour \(2\textbf{A}-\textbf{B}\), on double chaque terme de \(\textbf{A}\) avant de retrancher le terme correspondant de \(\textbf{B}\) : en ligne 1 et en colonne 1, \(2\times 1-4=-2\). On obtient :
\[\textbf{A}+\textbf{B}=\begin{pmatrix}5&-1\\-1&5\end{pmatrix}\qquad 3\textbf{A}=\begin{pmatrix}3&-6\\0&9\end{pmatrix}\qquad 2\textbf{A}-\textbf{B}=\begin{pmatrix}-2&-5\\1&4\end{pmatrix}\]
(b) La transposée s'obtient en échangeant les lignes et les colonnes. La matrice \(\textbf{A}+\textbf{B}\) a ses deux termes hors de la diagonale égaux à \(-1\) : elle est symétrique, donc égale à sa transposée. Par ailleurs, en transposant séparément \(\textbf{A}\) et \(\textbf{B}\), puis en additionnant :
\[\textbf{A}^T+\textbf{B}^T=\begin{pmatrix}1&0\\-2&3\end{pmatrix}+\begin{pmatrix}4&-1\\1&2\end{pmatrix}=\begin{pmatrix}5&-1\\-1&5\end{pmatrix}\]
On retrouve bien \((\textbf{A}+\textbf{B})^T\) : transposer puis additionner, ou additionner puis transposer, donne le même résultat.""",
   r"""(a) The sum of two matrices of the same dimension and the multiplication by a real number are done entry by entry. The entry in row 1 and column 2 of \(\textbf{A}+\textbf{B}\) is thus \(-2+1=-1\), and that in row 2 and column 2 is \(3+2=5\). For \(2\textbf{A}-\textbf{B}\), each entry of \(\textbf{A}\) is doubled before subtracting the corresponding entry of \(\textbf{B}\): in row 1 and column 1, \(2\times 1-4=-2\). We obtain:
\[\textbf{A}+\textbf{B}=\begin{pmatrix}5&-1\\-1&5\end{pmatrix}\qquad 3\textbf{A}=\begin{pmatrix}3&-6\\0&9\end{pmatrix}\qquad 2\textbf{A}-\textbf{B}=\begin{pmatrix}-2&-5\\1&4\end{pmatrix}\]
(b) The transpose is obtained by swapping rows and columns. The matrix \(\textbf{A}+\textbf{B}\) has both off-diagonal entries equal to \(-1\): it is symmetric, hence equal to its transpose. Moreover, by transposing \(\textbf{A}\) and \(\textbf{B}\) separately, then adding:
\[\textbf{A}^T+\textbf{B}^T=\begin{pmatrix}1&0\\-2&3\end{pmatrix}+\begin{pmatrix}4&-1\\1&2\end{pmatrix}=\begin{pmatrix}5&-1\\-1&5\end{pmatrix}\]
We do recover \((\textbf{A}+\textbf{B})^T\): transposing then adding, or adding then transposing, gives the same result.""")

cr('1.2.1', 4, '(a) Multiplier',
   r"""(a) Le terme de la ligne \(i\) et de la colonne \(j\) de \(\textbf{A}\textbf{I}_2\) est le produit de la ligne \(i\) de \(\textbf{A}\) par la colonne \(j\) de \(\textbf{I}_2\). Cette colonne ne contient qu'un 1, en position \(j\) : le produit vaut donc \(a_{i,j}\). Par exemple, le terme de la ligne 1 et de la colonne 1 vaut \(2\times 1+1\times 0=2\), et celui de la ligne 2 et de la colonne 1 vaut \((-1)\times 1+3\times 0=-1\). On a donc \(\textbf{A}\textbf{I}_2=\textbf{A}\), et le même raisonnement sur les lignes de \(\textbf{I}_2\) donne \(\textbf{I}_2\textbf{A}=\textbf{A}\).

(b) Chaque terme de \(\textbf{A}^2=\textbf{A}\times\textbf{A}\) est le produit d'une ligne de \(\textbf{A}\) par une colonne de \(\textbf{A}\). Le terme de la ligne 1 et de la colonne 1 vaut \(2\times 2+1\times(-1)=3\), celui de la ligne 1 et de la colonne 2 vaut \(2\times 1+1\times 3=5\), celui de la ligne 2 et de la colonne 1 vaut \((-1)\times 2+3\times(-1)=-5\) et celui de la ligne 2 et de la colonne 2 vaut \((-1)\times 1+3\times 3=8\). On calcule ensuite \(5\textbf{A}\) et \(7\textbf{I}_2\) terme à terme, puis la combinaison :
\[\textbf{A}^2-5\textbf{A}+7\textbf{I}_2=\begin{pmatrix}3-10+7&5-5+0\\-5+5+0&8-15+7\end{pmatrix}=\begin{pmatrix}0&0\\0&0\end{pmatrix}\]
La matrice \(\textbf{A}\) annule donc le polynôme \(x^2-5x+7\), ce que l'exercice suivant utilise pour l'inverser.""",
   r"""(a) The entry in row \(i\) and column \(j\) of \(\textbf{A}\textbf{I}_2\) is the product of row \(i\) of \(\textbf{A}\) by column \(j\) of \(\textbf{I}_2\). This column contains a single 1, in position \(j\): the product is therefore \(a_{i,j}\). For instance, the entry in row 1 and column 1 is \(2\times 1+1\times 0=2\), and that in row 2 and column 1 is \((-1)\times 1+3\times 0=-1\). Hence \(\textbf{A}\textbf{I}_2=\textbf{A}\), and the same reasoning on the rows of \(\textbf{I}_2\) gives \(\textbf{I}_2\textbf{A}=\textbf{A}\).

(b) Each entry of \(\textbf{A}^2=\textbf{A}\times\textbf{A}\) is the product of a row of \(\textbf{A}\) by a column of \(\textbf{A}\). The entry in row 1 and column 1 is \(2\times 2+1\times(-1)=3\), that in row 1 and column 2 is \(2\times 1+1\times 3=5\), that in row 2 and column 1 is \((-1)\times 2+3\times(-1)=-5\) and that in row 2 and column 2 is \((-1)\times 1+3\times 3=8\). Then \(5\textbf{A}\) and \(7\textbf{I}_2\) are computed entry by entry, and the combination:
\[\textbf{A}^2-5\textbf{A}+7\textbf{I}_2=\begin{pmatrix}3-10+7&5-5+0\\-5+5+0&8-15+7\end{pmatrix}=\begin{pmatrix}0&0\\0&0\end{pmatrix}\]
The matrix \(\textbf{A}\) therefore cancels the polynomial \(x^2-5x+7\), which the next exercise uses to invert it.""")

cr('1.2.1', 5, '(a) On calcule',
   r"""(a) Pour vérifier que \(\textbf{B}\) est l'inverse de \(\textbf{A}\), il suffit de calculer le produit \(\textbf{AB}\) et de constater qu'il vaut \(\textbf{I}_2\). Le facteur \(\frac{1}{7}\) se met en facteur, et chaque terme est le produit d'une ligne de \(\textbf{A}\) par une colonne de la matrice entre parenthèses :
\[\textbf{AB}=\dfrac{1}{7}\begin{pmatrix}2\times 3+1\times 1&2\times(-1)+1\times 2\\-1\times 3+3\times 1&(-1)\times(-1)+3\times 2\end{pmatrix}=\dfrac{1}{7}\begin{pmatrix}7&0\\0&7\end{pmatrix}=\textbf{I}_2\]
Le calcul de \(\textbf{BA}\) donne de même \(\textbf{I}_2\) ; pour une matrice carrée, l'une des deux égalités suffit d'ailleurs à garantir l'autre. Donc \(\textbf{A}\) est inversible et \(\textbf{A}^{-1}=\textbf{B}\).

(b) L'égalité \(\textbf{A}^2-5\textbf{A}+7\textbf{I}_2=\textbf{0}\) s'écrit \(7\textbf{I}_2=5\textbf{A}-\textbf{A}^2\). En mettant \(\textbf{A}\) en facteur à gauche, on obtient \(7\textbf{I}_2=\textbf{A}(5\textbf{I}_2-\textbf{A})\), puis, en divisant par 7 :
\[\textbf{A}\times\dfrac{1}{7}\left(5\textbf{I}_2-\textbf{A}\right)=\textbf{I}_2\]
La mise en facteur à droite donne la même égalité dans l'autre ordre. Donc \(\textbf{A}^{-1}=\frac{1}{7}(5\textbf{I}_2-\textbf{A})\). Il reste à calculer cette matrice terme à terme :
\[5\textbf{I}_2-\textbf{A}=\begin{pmatrix}5-2&0-1\\0+1&5-3\end{pmatrix}=\begin{pmatrix}3&-1\\1&2\end{pmatrix}\]
On retrouve bien \(\textbf{B}\).""",
   r"""(a) To check that \(\textbf{B}\) is the inverse of \(\textbf{A}\), it is enough to compute the product \(\textbf{AB}\) and to see that it equals \(\textbf{I}_2\). The factor \(\frac{1}{7}\) is taken out, and each entry is the product of a row of \(\textbf{A}\) by a column of the matrix in brackets:
\[\textbf{AB}=\dfrac{1}{7}\begin{pmatrix}2\times 3+1\times 1&2\times(-1)+1\times 2\\-1\times 3+3\times 1&(-1)\times(-1)+3\times 2\end{pmatrix}=\dfrac{1}{7}\begin{pmatrix}7&0\\0&7\end{pmatrix}=\textbf{I}_2\]
Computing \(\textbf{BA}\) likewise gives \(\textbf{I}_2\); for a square matrix, either equality is in fact enough to guarantee the other. Hence \(\textbf{A}\) is invertible and \(\textbf{A}^{-1}=\textbf{B}\).

(b) The equality \(\textbf{A}^2-5\textbf{A}+7\textbf{I}_2=\textbf{0}\) reads \(7\textbf{I}_2=5\textbf{A}-\textbf{A}^2\). Factoring \(\textbf{A}\) out on the left, we get \(7\textbf{I}_2=\textbf{A}(5\textbf{I}_2-\textbf{A})\), then, dividing by 7:
\[\textbf{A}\times\dfrac{1}{7}\left(5\textbf{I}_2-\textbf{A}\right)=\textbf{I}_2\]
Factoring out on the right gives the same equality in the other order. Hence \(\textbf{A}^{-1}=\frac{1}{7}(5\textbf{I}_2-\textbf{A})\). It remains to compute this matrix entry by entry:
\[5\textbf{I}_2-\textbf{A}=\begin{pmatrix}5-2&0-1\\0+1&5-3\end{pmatrix}=\begin{pmatrix}3&-1\\1&2\end{pmatrix}\]
We do recover \(\textbf{B}\).""")

cr('1.2.2', 0, '(a) Le produit',
   r"""(a) On calcule le produit de \(\textbf{P}\) par la matrice proposée, ligne par colonne : le terme de la ligne 1 et de la colonne 1 vaut \(1\times 1+1\times 0=1\), celui de la ligne 1 et de la colonne 2 vaut \(1\times(-1)+1\times 1=0\), celui de la ligne 2 et de la colonne 1 vaut 0 et celui de la ligne 2 et de la colonne 2 vaut \(0\times(-1)+1\times 1=1\). Le produit vaut \(\textbf{I}_2\) : la matrice proposée est bien \(\textbf{P}^{-1}\). On calcule ensuite \(\textbf{A}\) en deux temps. Multiplier \(\textbf{P}\) à droite par la matrice diagonale \(\textbf{D}\) multiplie sa première colonne par 2 et sa seconde par 3, d'où \(\textbf{PD}=\begin{pmatrix}2&3\\0&3\end{pmatrix}\). Il vient alors :
\[\textbf{A}=\textbf{PD}\,\textbf{P}^{-1}=\begin{pmatrix}2&3\\0&3\end{pmatrix}\begin{pmatrix}1&-1\\0&1\end{pmatrix}=\begin{pmatrix}2&1\\0&3\end{pmatrix}\]
(b) Dans le produit \(\textbf{A}^k=(\textbf{PDP}^{-1})(\textbf{PDP}^{-1})\cdots(\textbf{PDP}^{-1})\), chaque produit intermédiaire \(\textbf{P}^{-1}\textbf{P}\) vaut \(\textbf{I}_2\) et disparaît : il reste \(\textbf{A}^k=\textbf{PD}^k\textbf{P}^{-1}\). Une puissance de matrice diagonale s'obtient en élevant chaque terme diagonal à la puissance \(k\), d'où \(\textbf{D}^k=\text{diag}(2^k,3^k)\). Le même calcul qu'en (a), avec \(2^k\) et \(3^k\) à la place de 2 et 3, donne :
\[\textbf{A}^k=\begin{pmatrix}2^k&3^k-2^k\\0&3^k\end{pmatrix}\]
Pour \(k=2\), la formule donne \(\begin{pmatrix}4&5\\0&9\end{pmatrix}\). Le calcul direct de \(\textbf{A}\times\textbf{A}\) donne le même résultat : le terme de la ligne 1 et de la colonne 2, par exemple, vaut \(2\times 1+1\times 3=5\).""",
   r"""(a) The product of \(\textbf{P}\) by the proposed matrix is computed row by column: the entry in row 1 and column 1 is \(1\times 1+1\times 0=1\), that in row 1 and column 2 is \(1\times(-1)+1\times 1=0\), that in row 2 and column 1 is 0 and that in row 2 and column 2 is \(0\times(-1)+1\times 1=1\). The product equals \(\textbf{I}_2\): the proposed matrix is indeed \(\textbf{P}^{-1}\). Then \(\textbf{A}\) is computed in two steps. Multiplying \(\textbf{P}\) on the right by the diagonal matrix \(\textbf{D}\) multiplies its first column by 2 and its second by 3, hence \(\textbf{PD}=\begin{pmatrix}2&3\\0&3\end{pmatrix}\). We then get:
\[\textbf{A}=\textbf{PD}\,\textbf{P}^{-1}=\begin{pmatrix}2&3\\0&3\end{pmatrix}\begin{pmatrix}1&-1\\0&1\end{pmatrix}=\begin{pmatrix}2&1\\0&3\end{pmatrix}\]
(b) In the product \(\textbf{A}^k=(\textbf{PDP}^{-1})(\textbf{PDP}^{-1})\cdots(\textbf{PDP}^{-1})\), each intermediate product \(\textbf{P}^{-1}\textbf{P}\) equals \(\textbf{I}_2\) and disappears: what remains is \(\textbf{A}^k=\textbf{PD}^k\textbf{P}^{-1}\). A power of a diagonal matrix is obtained by raising each diagonal entry to the power \(k\), hence \(\textbf{D}^k=\text{diag}(2^k,3^k)\). The same computation as in (a), with \(2^k\) and \(3^k\) instead of 2 and 3, gives:
\[\textbf{A}^k=\begin{pmatrix}2^k&3^k-2^k\\0&3^k\end{pmatrix}\]
For \(k=2\), the formula gives \(\begin{pmatrix}4&5\\0&9\end{pmatrix}\). Computing \(\textbf{A}\times\textbf{A}\) directly gives the same result: the entry in row 1 and column 2, for instance, is \(2\times 1+1\times 3=5\).""")

cr('1.2.2', 1, '(a) On a',
   r"""(a) Le polynôme caractéristique est le déterminant de \(\textbf{A}-\lambda\textbf{I}_2\), matrice obtenue en retranchant \(\lambda\) aux termes diagonaux de \(\textbf{A}\). Le déterminant d'une matrice d'ordre 2 est le produit des termes diagonaux diminué du produit des deux autres termes :
\[\chi(\lambda)=(4-\lambda)(3-\lambda)-1\times 2=12-7\lambda+\lambda^2-2=\lambda^2-7\lambda+10\]
Les deux racines ont pour somme 7 et pour produit 10 : ce sont 2 et 5, et \(\chi(\lambda)=(\lambda-2)(\lambda-5)\). Les valeurs propres de \(\textbf{A}\) sont donc 2 et 5. On peut vérifier que leur somme est égale à la trace, \(4+3=7\), et leur produit au déterminant, \(4\times 3-1\times 2=10\).

(b) Un vecteur propre associé à \(\lambda\) est une solution non nulle \(\textbf{X}=(x,y)^T\) du système \((\textbf{A}-\lambda\textbf{I}_2)\textbf{X}=\textbf{0}\). Pour \(\lambda=5\), la matrice \(\textbf{A}-5\textbf{I}_2\) a pour lignes \((-1,1)\) et \((2,-2)\) : les deux équations se réduisent à \(-x+y=0\), soit \(y=x\), et le vecteur \((1,1)^T\) convient. On vérifie que \(\textbf{A}(1,1)^T=(5,5)^T\). Pour \(\lambda=2\), la matrice \(\textbf{A}-2\textbf{I}_2\) a deux lignes égales à \((2,1)\) : on obtient \(2x+y=0\), soit \(y=-2x\), et le vecteur \((1,-2)^T\) convient, puisque \(\textbf{A}(1,-2)^T=(2,-4)^T\). Une matrice d'ordre 2 qui a deux valeurs propres distinctes est diagonalisable. En plaçant les vecteurs propres en colonnes dans \(\textbf{P}\), dans le même ordre que les valeurs propres dans \(\textbf{D}\), il vient :
\[\textbf{A}=\textbf{PDP}^{-1}\qquad\text{avec}\qquad\textbf{P}=\begin{pmatrix}1&1\\1&-2\end{pmatrix}\quad\text{et}\quad\textbf{D}=\begin{pmatrix}5&0\\0&2\end{pmatrix}\]""",
   r"""(a) The characteristic polynomial is the determinant of \(\textbf{A}-\lambda\textbf{I}_2\), the matrix obtained by subtracting \(\lambda\) from the diagonal entries of \(\textbf{A}\). The determinant of a matrix of order 2 is the product of the diagonal entries minus the product of the other two entries:
\[\chi(\lambda)=(4-\lambda)(3-\lambda)-1\times 2=12-7\lambda+\lambda^2-2=\lambda^2-7\lambda+10\]
The two roots have sum 7 and product 10: they are 2 and 5, and \(\chi(\lambda)=(\lambda-2)(\lambda-5)\). The eigenvalues of \(\textbf{A}\) are therefore 2 and 5. One can check that their sum equals the trace, \(4+3=7\), and their product the determinant, \(4\times 3-1\times 2=10\).

(b) An eigenvector associated with \(\lambda\) is a nonzero solution \(\textbf{X}=(x,y)^T\) of the system \((\textbf{A}-\lambda\textbf{I}_2)\textbf{X}=\textbf{0}\). For \(\lambda=5\), the matrix \(\textbf{A}-5\textbf{I}_2\) has rows \((-1,1)\) and \((2,-2)\): both equations reduce to \(-x+y=0\), that is \(y=x\), and the vector \((1,1)^T\) works. One checks that \(\textbf{A}(1,1)^T=(5,5)^T\). For \(\lambda=2\), the matrix \(\textbf{A}-2\textbf{I}_2\) has two rows equal to \((2,1)\): we get \(2x+y=0\), that is \(y=-2x\), and the vector \((1,-2)^T\) works, since \(\textbf{A}(1,-2)^T=(2,-4)^T\). A matrix of order 2 with two distinct eigenvalues is diagonalisable. Placing the eigenvectors as columns of \(\textbf{P}\), in the same order as the eigenvalues in \(\textbf{D}\), we get:
\[\textbf{A}=\textbf{PDP}^{-1}\qquad\text{avec}\qquad\textbf{P}=\begin{pmatrix}1&1\\1&-2\end{pmatrix}\quad\text{et}\quad\textbf{D}=\begin{pmatrix}5&0\\0&2\end{pmatrix}\]""")

cr('1.2.2', 2, '\\(\\textbf{B}\\) est',
   r"""La matrice \(\textbf{B}\) est triangulaire inférieure : tous ses termes situés au-dessus de la diagonale sont nuls. La matrice \(\textbf{B}-\lambda\textbf{I}_3\) l'est aussi, et le déterminant d'une matrice triangulaire est le produit de ses termes diagonaux :
\[\chi(\lambda)=(2-\lambda)(3-\lambda)(1-\lambda)\]
Les valeurs propres sont donc 2, 3 et 1. Elles sont distinctes, et une matrice d'ordre 3 qui a trois valeurs propres distinctes est diagonalisable.

On cherche ensuite, pour chaque valeur propre, une solution non nulle \(\textbf{X}=(x,y,z)^T\) du système \((\textbf{B}-\lambda\textbf{I}_3)\textbf{X}=\textbf{0}\). Pour \(\lambda=2\), la matrice \(\textbf{B}-2\textbf{I}_3\) a pour lignes \((0,0,0)\), \((1,1,0)\) et \((0,0,-1)\) : le système se réduit à \(x+y=0\) et \(z=0\), et le vecteur \((1,-1,0)^T\) convient. Pour \(\lambda=3\), les lignes sont \((-1,0,0)\), \((1,0,0)\) et \((0,0,-2)\) : on obtient \(x=0\) et \(z=0\), \(y\) restant libre, et le vecteur \((0,1,0)^T\) convient. Pour \(\lambda=1\), les lignes sont \((1,0,0)\), \((1,2,0)\) et \((0,0,0)\) : on obtient \(x=0\), puis \(y=0\), \(z\) restant libre, et le vecteur \((0,0,1)^T\) convient. En plaçant ces vecteurs en colonnes, dans l'ordre des valeurs propres :
\[\textbf{B}=\textbf{PDP}^{-1}\qquad\text{avec}\qquad\textbf{P}=\begin{pmatrix}1&0&0\\-1&1&0\\0&0&1\end{pmatrix}\quad\text{et}\quad\textbf{D}=\begin{pmatrix}2&0&0\\0&3&0\\0&0&1\end{pmatrix}\]
On vérifie par exemple que \(\textbf{B}(1,-1,0)^T=(2,1-3,0)^T=(2,-2,0)^T=2\,(1,-1,0)^T\).""",
   r"""The matrix \(\textbf{B}\) is lower triangular: all its entries above the diagonal are zero. So is the matrix \(\textbf{B}-\lambda\textbf{I}_3\), and the determinant of a triangular matrix is the product of its diagonal entries:
\[\chi(\lambda)=(2-\lambda)(3-\lambda)(1-\lambda)\]
The eigenvalues are therefore 2, 3 and 1. They are distinct, and a matrix of order 3 with three distinct eigenvalues is diagonalisable.

Next, for each eigenvalue, a nonzero solution \(\textbf{X}=(x,y,z)^T\) of the system \((\textbf{B}-\lambda\textbf{I}_3)\textbf{X}=\textbf{0}\) is sought. For \(\lambda=2\), the matrix \(\textbf{B}-2\textbf{I}_3\) has rows \((0,0,0)\), \((1,1,0)\) and \((0,0,-1)\): the system reduces to \(x+y=0\) and \(z=0\), and the vector \((1,-1,0)^T\) works. For \(\lambda=3\), the rows are \((-1,0,0)\), \((1,0,0)\) and \((0,0,-2)\): we get \(x=0\) and \(z=0\), \(y\) remaining free, and the vector \((0,1,0)^T\) works. For \(\lambda=1\), the rows are \((1,0,0)\), \((1,2,0)\) and \((0,0,0)\): we get \(x=0\), then \(y=0\), \(z\) remaining free, and the vector \((0,0,1)^T\) works. Placing these vectors as columns, in the order of the eigenvalues:
\[\textbf{B}=\textbf{PDP}^{-1}\qquad\text{avec}\qquad\textbf{P}=\begin{pmatrix}1&0&0\\-1&1&0\\0&0&1\end{pmatrix}\quad\text{et}\quad\textbf{D}=\begin{pmatrix}2&0&0\\0&3&0\\0&0&1\end{pmatrix}\]
One checks for instance that \(\textbf{B}(1,-1,0)^T=(2,1-3,0)^T=(2,-2,0)^T=2\,(1,-1,0)^T\).""")

cr('1.2.3', 3, '(a) On a',
   r"""(a) Le produit scalaire de deux vecteurs est la somme des produits de leurs coordonnées de même rang :
\[\left<\textbf{X}_1,\textbf{X}_2\right>=1\times 2+2\times(-1)+2\times 0=2-2+0=0\]
Un produit scalaire nul signifie que les deux vecteurs sont orthogonaux. C'est cette propriété qui caractérisera les résidus des moindres carrés, orthogonaux aux régresseurs.

(b) La norme d'un vecteur est la racine carrée de son produit scalaire avec lui-même, c'est-à-dire de la somme des carrés de ses coordonnées :
\[||\textbf{X}_1||=\sqrt{1^2+2^2+2^2}=\sqrt{9}=3\qquad||\textbf{X}_2||=\sqrt{2^2+(-1)^2+0^2}=\sqrt{5}\]
Pour obtenir un vecteur normé, c'est-à-dire de norme 1, colinéaire à \(\textbf{X}_1\), on divise \(\textbf{X}_1\) par sa norme : le vecteur \(\frac{1}{3}\textbf{X}_1=\left(\frac{1}{3},\frac{2}{3},\frac{2}{3}\right)^T\) convient. On vérifie que la somme des carrés de ses coordonnées vaut \(\frac{1+4+4}{9}=1\).""",
   r"""(a) The dot product of two vectors is the sum of the products of their coordinates of the same rank:
\[\left<\textbf{X}_1,\textbf{X}_2\right>=1\times 2+2\times(-1)+2\times 0=2-2+0=0\]
A zero dot product means that the two vectors are orthogonal. This is the property that will characterise least squares residuals, orthogonal to the regressors.

(b) The norm of a vector is the square root of its dot product with itself, that is, of the sum of the squares of its coordinates:
\[||\textbf{X}_1||=\sqrt{1^2+2^2+2^2}=\sqrt{9}=3\qquad||\textbf{X}_2||=\sqrt{2^2+(-1)^2+0^2}=\sqrt{5}\]
To obtain a normalised vector, that is, with norm 1, collinear with \(\textbf{X}_1\), \(\textbf{X}_1\) is divided by its norm: the vector \(\frac{1}{3}\textbf{X}_1=\left(\frac{1}{3},\frac{2}{3},\frac{2}{3}\right)^T\) works. One checks that the sum of the squares of its coordinates is \(\frac{1+4+4}{9}=1\).""")

cr('1.2.3', 5, '(a) On a',
   r"""(a) La matrice \(\textbf{A}-\lambda\textbf{I}_2\) a pour termes diagonaux \(2-\lambda\) et pour autres termes 1. En utilisant l'identité \(a^2-b^2=(a-b)(a+b)\), il vient :
\[\chi(\lambda)=(2-\lambda)^2-1=(2-\lambda-1)(2-\lambda+1)=(1-\lambda)(3-\lambda)\]
Les valeurs propres sont donc 1 et 3. Pour \(\lambda=1\), le système \((\textbf{A}-\textbf{I}_2)\textbf{X}=\textbf{0}\) se réduit à \(x+y=0\) : le vecteur \((1,-1)^T\) convient. Pour \(\lambda=3\), il se réduit à \(-x+y=0\) : le vecteur \((1,1)^T\) convient. Leur produit scalaire vaut \(1\times 1+(-1)\times 1=0\) : ils sont orthogonaux, comme le sont toujours les vecteurs propres d'une matrice symétrique associés à des valeurs propres distinctes. Chacun a pour norme \(\sqrt{1+1}=\sqrt{2}\) ; en les divisant par \(\sqrt{2}\), on obtient une base orthonormée de vecteurs propres.

(b) On place les vecteurs propres normés en colonnes dans \(\textbf{P}\), dans l'ordre des valeurs propres de \(\textbf{D}\) :
\[\textbf{P}=\dfrac{1}{\sqrt{2}}\begin{pmatrix}1&1\\-1&1\end{pmatrix}\qquad\textbf{D}=\begin{pmatrix}1&0\\0&3\end{pmatrix}\]
Le produit \(\textbf{P}^T\textbf{P}\) a pour termes les produits scalaires des colonnes de \(\textbf{P}\) : 1 sur la diagonale, puisque chaque colonne est de norme 1, et 0 ailleurs, puisque les colonnes sont orthogonales. On a donc \(\textbf{P}^T\textbf{P}=\textbf{I}_2\), c'est-à-dire \(\textbf{P}^{-1}=\textbf{P}^T\), et \(\textbf{A}=\textbf{PDP}^{-1}=\textbf{PDP}^T\). Toute matrice symétrique réelle se diagonalise ainsi dans une base orthonormée : c'est le cas de la matrice \(\textbf{X}^T\textbf{X}\) utilisée en régression.""",
   r"""(a) The matrix \(\textbf{A}-\lambda\textbf{I}_2\) has diagonal entries \(2-\lambda\) and other entries 1. Using the identity \(a^2-b^2=(a-b)(a+b)\), we get:
\[\chi(\lambda)=(2-\lambda)^2-1=(2-\lambda-1)(2-\lambda+1)=(1-\lambda)(3-\lambda)\]
The eigenvalues are therefore 1 and 3. For \(\lambda=1\), the system \((\textbf{A}-\textbf{I}_2)\textbf{X}=\textbf{0}\) reduces to \(x+y=0\): the vector \((1,-1)^T\) works. For \(\lambda=3\), it reduces to \(-x+y=0\): the vector \((1,1)^T\) works. Their dot product is \(1\times 1+(-1)\times 1=0\): they are orthogonal, as are always the eigenvectors of a symmetric matrix associated with distinct eigenvalues. Each has norm \(\sqrt{1+1}=\sqrt{2}\); dividing them by \(\sqrt{2}\) gives an orthonormal basis of eigenvectors.

(b) The normalised eigenvectors are placed as columns of \(\textbf{P}\), in the order of the eigenvalues of \(\textbf{D}\):
\[\textbf{P}=\dfrac{1}{\sqrt{2}}\begin{pmatrix}1&1\\-1&1\end{pmatrix}\qquad\textbf{D}=\begin{pmatrix}1&0\\0&3\end{pmatrix}\]
The entries of \(\textbf{P}^T\textbf{P}\) are the dot products of the columns of \(\textbf{P}\): 1 on the diagonal, since each column has norm 1, and 0 elsewhere, since the columns are orthogonal. Hence \(\textbf{P}^T\textbf{P}=\textbf{I}_2\), that is \(\textbf{P}^{-1}=\textbf{P}^T\), and \(\textbf{A}=\textbf{PDP}^{-1}=\textbf{PDP}^T\). Every real symmetric matrix is diagonalised in this way in an orthonormal basis: this is the case of the matrix \(\textbf{X}^T\textbf{X}\) used in regression.""")

cr('1.3.1', 0, '(a) On remarque',
   r"""(a) Une fraction n'a de sens que si son dénominateur est non nul. Ici, \(x-2=0\) équivaut à \(x=2\) : la fonction \(f\) est définie sur \(\mathbb{R}\setminus\{2\}\), c'est-à-dire pour tout réel différent de 2. L'image de 0 s'obtient en remplaçant \(x\) par 0 : \(f(0)=\frac{1}{0-2}=-\frac{1}{2}\).

(b) Chercher un antécédent de 1, c'est résoudre l'équation \(f(x)=1\), soit \(\frac{1}{x-2}=1\). En multipliant les deux membres par \(x-2\), qui est non nul, on obtient \(1=x-2\), soit \(x=3\). On vérifie que \(f(3)=\frac{1}{1}=1\) : l'antécédent de 1 est 3. En revanche, l'équation \(f(x)=0\) n'a pas de solution, car une fraction de numérateur 1 ne s'annule jamais. Le réel 0 n'a donc pas d'antécédent, et \(f\) n'est pas surjective de \(\mathbb{R}\setminus\{2\}\) dans \(\mathbb{R}\).""",
   r"""(a) A fraction only makes sense if its denominator is nonzero. Here, \(x-2=0\) is equivalent to \(x=2\): the function \(f\) is defined on \(\mathbb{R}\setminus\{2\}\), that is, for every real number other than 2. The image of 0 is obtained by replacing \(x\) with 0: \(f(0)=\frac{1}{0-2}=-\frac{1}{2}\).

(b) Looking for a preimage of 1 means solving the equation \(f(x)=1\), that is \(\frac{1}{x-2}=1\). Multiplying both sides by \(x-2\), which is nonzero, gives \(1=x-2\), that is \(x=3\). One checks that \(f(3)=\frac{1}{1}=1\): the preimage of 1 is 3. On the other hand, the equation \(f(x)=0\) has no solution, since a fraction with numerator 1 never vanishes. The real number 0 therefore has no preimage, and \(f\) is not surjective from \(\mathbb{R}\setminus\{2\}\) to \(\mathbb{R}\).""")

cr('1.3.1', 1, '(a) On a',
   r"""(a) Une fonction est injective si deux réels distincts ont toujours des images distinctes. Or \(g(-1)=(-1)^2=1\) et \(g(1)=1^2=1\) : les réels distincts \(-1\) et 1 ont la même image, donc \(g\) n'est pas injective. Une fonction est surjective si tout réel de l'ensemble d'arrivée a au moins un antécédent. Un carré est toujours positif ou nul : l'équation \(x^2=-1\) n'a pas de solution réelle, donc le réel \(-1\) n'a aucun antécédent, et \(g\) n'est pas surjective.

(b) En restreignant les ensembles de départ et d'arrivée, les deux obstacles disparaissent. Soit \(y\) un réel positif : l'équation \(x^2=y\) a deux solutions réelles, \(\sqrt{y}\) et \(-\sqrt{y}\), mais une seule est positive, \(\sqrt{y}\). Tout réel positif a donc exactement un antécédent dans \(\mathbb{R}_+\) : \(g\) est bijective de \(\mathbb{R}_+\) dans \(\mathbb{R}_+\). Sa réciproque associe à \(y\) cet unique antécédent : c'est la fonction racine carrée, \(y\mapsto\sqrt{y}\).""",
   r"""(a) A function is injective if two distinct real numbers always have distinct images. Now \(g(-1)=(-1)^2=1\) and \(g(1)=1^2=1\): the distinct real numbers \(-1\) and 1 have the same image, so \(g\) is not injective. A function is surjective if every real number of the codomain has at least one preimage. A square is always nonnegative: the equation \(x^2=-1\) has no real solution, so the real number \(-1\) has no preimage, and \(g\) is not surjective.

(b) By restricting the domain and the codomain, both obstacles disappear. Let \(y\) be a nonnegative real number: the equation \(x^2=y\) has two real solutions, \(\sqrt{y}\) and \(-\sqrt{y}\), but only one is nonnegative, \(\sqrt{y}\). Every nonnegative real number therefore has exactly one preimage in \(\mathbb{R}_+\): \(g\) is bijective from \(\mathbb{R}_+\) to \(\mathbb{R}_+\). Its inverse maps \(y\) to this unique preimage: it is the square root function, \(y\mapsto\sqrt{y}\).""")

cr('1.3.1', 2, '(a) La pente',
   r"""(a) Les deux conditions s'écrivent \(a+b=5\) et \(a+3b=9\). En retranchant la première équation de la seconde, la constante \(a\) disparaît : \(2b=4\), soit \(b=2\). C'est la pente de la droite, rapport de la variation de \(f\) à la variation de \(x\) : \(\frac{9-5}{3-1}=2\). En reportant dans la première équation, \(a=5-2=3\). Donc \(f(x)=3+2x\), et l'on vérifie que \(f(3)=3+6=9\).

(b) Quand \(x\) augmente d'une unité, \(f(x)\) augmente de \(b=2\) unités, quel que soit le point de départ : par exemple, \(f(1)=5\) et \(f(2)=7\). C'est exactement ainsi qu'on lira la pente d'une droite de régression. Enfin, \(f(x)=0\) équivaut à \(3+2x=0\), soit \(2x=-3\), d'où \(x=-\frac{3}{2}\).""",
   r"""(a) The two conditions read \(a+b=5\) and \(a+3b=9\). Subtracting the first equation from the second, the constant \(a\) disappears: \(2b=4\), that is \(b=2\). This is the slope of the line, the ratio of the change in \(f\) to the change in \(x\): \(\frac{9-5}{3-1}=2\). Substituting into the first equation, \(a=5-2=3\). Hence \(f(x)=3+2x\), and one checks that \(f(3)=3+6=9\).

(b) When \(x\) increases by one unit, \(f(x)\) increases by \(b=2\) units, whatever the starting point: for instance, \(f(1)=5\) and \(f(2)=7\). This is exactly how the slope of a regression line will be read. Finally, \(f(x)=0\) is equivalent to \(3+2x=0\), that is \(2x=-3\), hence \(x=-\frac{3}{2}\).""")

cr('1.3.1', 3, '(a) On a',
   r"""(a) Pour un trinôme \(ax^2+bx+c\), le discriminant vaut \(\Delta=b^2-4ac\). Ici, \(a=2\), \(b=-4\) et \(c=-6\), d'où \(\Delta=16+48=64\). Il est strictement positif, et \(\sqrt{\Delta}=8\) : le trinôme a deux racines, données par la formule \(\frac{-b\pm\sqrt{\Delta}}{2a}\) :
\[x_1=\dfrac{4+8}{4}=3\qquad x_2=\dfrac{4-8}{4}=-1\]
On vérifie que \(P(3)=18-12-6=0\). La forme factorisée s'écrit \(a(x-x_1)(x-x_2)\), soit \(P(x)=2(x-3)(x+1)\).

(b) Un trinôme a le signe de son coefficient dominant \(a\) à l'extérieur de ses racines, et le signe contraire entre elles. Ici, \(a=2>0\) : \(P\) est positif sur \(]-\infty,-1]\cup[3,+\infty[\) et négatif sur \([-1,3]\). Comme \(a>0\), la parabole est tournée vers le haut, et son minimum est atteint au milieu des racines, en \(x=-\frac{b}{2a}=\frac{4}{4}=1\). Il vaut \(P(1)=2-4-6=-8\).""",
   r"""(a) For a quadratic \(ax^2+bx+c\), the discriminant is \(\Delta=b^2-4ac\). Here, \(a=2\), \(b=-4\) and \(c=-6\), hence \(\Delta=16+48=64\). It is strictly positive, and \(\sqrt{\Delta}=8\): the quadratic has two roots, given by the formula \(\frac{-b\pm\sqrt{\Delta}}{2a}\):
\[x_1=\dfrac{4+8}{4}=3\qquad x_2=\dfrac{4-8}{4}=-1\]
One checks that \(P(3)=18-12-6=0\). The factored form reads \(a(x-x_1)(x-x_2)\), that is \(P(x)=2(x-3)(x+1)\).

(b) A quadratic has the sign of its leading coefficient \(a\) outside its roots, and the opposite sign between them. Here, \(a=2>0\): \(P\) is nonnegative on \(]-\infty,-1]\cup[3,+\infty[\) and nonpositive on \([-1,3]\). Since \(a>0\), the parabola opens upwards, and its minimum is reached midway between the roots, at \(x=-\frac{b}{2a}=\frac{4}{4}=1\). It equals \(P(1)=2-4-6=-8\).""")

cr('1.3.1', 4, '(a) On a',
   r"""(a) On utilise les règles \(\mathrm{e}^a\times\mathrm{e}^b=\mathrm{e}^{a+b}\) et \(\ln(\mathrm{e}^c)=c\) : \(\mathrm{e}^3\times\mathrm{e}^{-1}=\mathrm{e}^{3-1}=\mathrm{e}^2\), donc \(\ln(\mathrm{e}^3\times\mathrm{e}^{-1})=2\). Pour résoudre \(\mathrm{e}^{2x}=5\), on applique le logarithme aux deux membres, ce qui est permis puisqu'ils sont strictement positifs : \(2x=\ln 5\), soit \(x=\frac{\ln 5}{2}\approx\frac{1{,}609}{2}\approx 0{,}805\).

(b) La fonction \(h\) est la composée de \(u:x\mapsto 1+x^2\), suivie du logarithme. La dérivée de \(\ln(u)\) est \(\frac{u'}{u}\), avec ici \(u'(x)=2x\) :
\[h'(x)=\dfrac{2x}{1+x^2}\]
Elle est négative pour \(x<0\) et positive pour \(x>0\) : \(h\) atteint son minimum, \(\ln(1)=0\), en \(x=0\).

(c) On a \(\ln(1{,}03)\approx 0{,}0296\), très proche de \(0{,}03\). C'est un cas de l'approximation \(\ln(1+t)\approx t\) pour \(t\) petit, qui vient de ce que la tangente à la courbe du logarithme au point d'abscisse 1 a pour équation \(y=x-1\). L'erreur reste faible tant que \(t\) ne dépasse pas quelques centièmes : pour \(t=0{,}3\), \(\ln(1{,}3)\approx 0{,}262\), nettement inférieur à \(0{,}3\). Dans un modèle en logarithme, une hausse de \(0{,}03\) de \(\ln(Y)\) se lit donc comme une hausse d'environ 3 % de \(Y\).""",
   r"""(a) The rules \(\mathrm{e}^a\times\mathrm{e}^b=\mathrm{e}^{a+b}\) and \(\ln(\mathrm{e}^c)=c\) are used: \(\mathrm{e}^3\times\mathrm{e}^{-1}=\mathrm{e}^{3-1}=\mathrm{e}^2\), hence \(\ln(\mathrm{e}^3\times\mathrm{e}^{-1})=2\). To solve \(\mathrm{e}^{2x}=5\), the logarithm is applied to both sides, which is allowed since they are strictly positive: \(2x=\ln 5\), that is \(x=\frac{\ln 5}{2}\approx\frac{1{,}609}{2}\approx 0{,}805\).

(b) The function \(h\) is the composition of \(u:x\mapsto 1+x^2\), followed by the logarithm. The derivative of \(\ln(u)\) is \(\frac{u'}{u}\), with here \(u'(x)=2x\):
\[h'(x)=\dfrac{2x}{1+x^2}\]
It is negative for \(x<0\) and positive for \(x>0\): \(h\) reaches its minimum, \(\ln(1)=0\), at \(x=0\).

(c) We have \(\ln(1{,}03)\approx 0{,}0296\), very close to \(0{,}03\). This is a case of the approximation \(\ln(1+t)\approx t\) for small \(t\), which comes from the fact that the tangent to the logarithm curve at the point with abscissa 1 has equation \(y=x-1\). The error remains small as long as \(t\) does not exceed a few hundredths: for \(t=0{,}3\), \(\ln(1{,}3)\approx 0{,}262\), clearly below \(0{,}3\). In a log model, a rise of \(0{,}03\) in \(\ln(Y)\) is therefore read as a rise of about 3% in \(Y\).""")

cr('1.3.2', 0, '(a) On a',
   r"""(a) Avec \(\alpha=\frac{1}{2}\), on a \(f(K,L)=K^{1/2}L^{1/2}=\sqrt{K}\sqrt{L}\), puisque élever à la puissance \(\frac{1}{2}\) revient à prendre la racine carrée. Donc \(f(4,9)=\sqrt{4}\times\sqrt{9}=2\times 3=6\).

(b) On remplace \(K\) par \(\lambda K\) et \(L\) par \(\lambda L\), puis on utilise les règles \((ab)^c=a^cb^c\) et \(a^ca^d=a^{c+d}\) :
\[f(\lambda K,\lambda L)=(\lambda K)^{\alpha}(\lambda L)^{1-\alpha}=\lambda^{\alpha}\lambda^{1-\alpha}K^{\alpha}L^{1-\alpha}=\lambda^{\alpha+1-\alpha}f(K,L)=\lambda f(K,L)\]
Multiplier les deux facteurs de production par \(\lambda\) multiplie la production par \(\lambda\) : par exemple, avec \(\alpha=\frac{1}{2}\), \(f(8,18)=\sqrt{144}=12=2\times f(4,9)\). On dit que les rendements d'échelle sont constants, ce qui tient à ce que les deux exposants ont pour somme 1 ; si leur somme dépassait 1, les rendements seraient croissants.""",
   r"""(a) With \(\alpha=\frac{1}{2}\), we have \(f(K,L)=K^{1/2}L^{1/2}=\sqrt{K}\sqrt{L}\), since raising to the power \(\frac{1}{2}\) amounts to taking the square root. Hence \(f(4,9)=\sqrt{4}\times\sqrt{9}=2\times 3=6\).

(b) We replace \(K\) with \(\lambda K\) and \(L\) with \(\lambda L\), then use the rules \((ab)^c=a^cb^c\) and \(a^ca^d=a^{c+d}\):
\[f(\lambda K,\lambda L)=(\lambda K)^{\alpha}(\lambda L)^{1-\alpha}=\lambda^{\alpha}\lambda^{1-\alpha}K^{\alpha}L^{1-\alpha}=\lambda^{\alpha+1-\alpha}f(K,L)=\lambda f(K,L)\]
Multiplying both production factors by \(\lambda\) multiplies production by \(\lambda\): for instance, with \(\alpha=\frac{1}{2}\), \(f(8,18)=\sqrt{144}=12=2\times f(4,9)\). Returns to scale are said to be constant, which is due to the two exponents adding up to 1; if their sum exceeded 1, returns would be increasing.""")

cr('1.3.2', 1, '(a) On dérive',
   r"""(a) Pour calculer \(\frac{\partial f}{\partial x}\), on dérive par rapport à \(x\) en traitant \(y\) comme une constante. Le terme \(x^2y\) a pour dérivée \(2x\times y\), le terme \(3xy^2\) a pour dérivée \(3y^2\), et le terme \(-y\), qui ne dépend pas de \(x\), a une dérivée nulle. De même, pour \(\frac{\partial f}{\partial y}\), on traite \(x\) comme une constante : \(x^2y\) a pour dérivée \(x^2\), \(3xy^2\) a pour dérivée \(3x\times 2y=6xy\), et \(-y\) a pour dérivée \(-1\). On obtient :
\[\dfrac{\partial f}{\partial x}(x,y)=2xy+3y^2\qquad\dfrac{\partial f}{\partial y}(x,y)=x^2+6xy-1\]
(b) On remplace \(x\) par 1 et \(y\) par 2 : \(\frac{\partial f}{\partial x}(1,2)=2\times 1\times 2+3\times 2^2=4+12=16\) et \(\frac{\partial f}{\partial y}(1,2)=1^2+6\times 1\times 2-1=1+12-1=12\). Au voisinage de \((1,2)\), une petite hausse \(h\) de \(x\) augmente donc \(f\) d'environ \(16h\), et une petite hausse \(h\) de \(y\) l'augmente d'environ \(12h\).""",
   r"""(a) To compute \(\frac{\partial f}{\partial x}\), we differentiate with respect to \(x\) treating \(y\) as a constant. The term \(x^2y\) has derivative \(2x\times y\), the term \(3xy^2\) has derivative \(3y^2\), and the term \(-y\), which does not depend on \(x\), has zero derivative. Likewise, for \(\frac{\partial f}{\partial y}\), \(x\) is treated as a constant: \(x^2y\) has derivative \(x^2\), \(3xy^2\) has derivative \(3x\times 2y=6xy\), and \(-y\) has derivative \(-1\). We get:
\[\dfrac{\partial f}{\partial x}(x,y)=2xy+3y^2\qquad\dfrac{\partial f}{\partial y}(x,y)=x^2+6xy-1\]
(b) We replace \(x\) with 1 and \(y\) with 2: \(\frac{\partial f}{\partial x}(1,2)=2\times 1\times 2+3\times 2^2=4+12=16\) and \(\frac{\partial f}{\partial y}(1,2)=1^2+6\times 1\times 2-1=1+12-1=12\). Near \((1,2)\), a small rise \(h\) in \(x\) therefore increases \(f\) by about \(16h\), and a small rise \(h\) in \(y\) increases it by about \(12h\).""")

cr('1.3.2', 2, 'On a',
   r"""Les dérivées partielles secondes s'obtiennent en dérivant à nouveau les dérivées premières de l'exercice précédent, \(\frac{\partial f}{\partial x}=2xy+3y^2\) et \(\frac{\partial f}{\partial y}=x^2+6xy-1\). En dérivant \(\frac{\partial f}{\partial x}\) par rapport à \(x\), on obtient \(\frac{\partial^2 f}{\partial x^2}=2y\) ; en la dérivant par rapport à \(y\), on obtient la dérivée croisée \(\frac{\partial^2 f}{\partial y\,\partial x}=2x+6y\). En dérivant \(\frac{\partial f}{\partial y}\) par rapport à \(y\), on obtient \(\frac{\partial^2 f}{\partial y^2}=6x\) ; en la dérivant par rapport à \(x\), on obtient \(\frac{\partial^2 f}{\partial x\,\partial y}=2x+6y\). Les deux dérivées croisées sont égales, comme le garantit le théorème de Schwarz pour une fonction suffisamment régulière.

La matrice hessienne range ces dérivées secondes : les dérivées par rapport à une même variable sur la diagonale, les dérivées croisées en dehors. Au point \((1,2)\), on a \(2y=4\), \(6x=6\) et \(2x+6y=2+12=14\), d'où :
\[\textbf{H}_f(1,2)=\begin{pmatrix}4&14\\14&6\end{pmatrix}\]
Cette matrice est symétrique. Elle décrit la courbure de \(f\) au voisinage du point, et servira à déterminer la nature des points critiques.""",
   r"""The second-order partial derivatives are obtained by differentiating again the first-order derivatives of the previous exercise, \(\frac{\partial f}{\partial x}=2xy+3y^2\) and \(\frac{\partial f}{\partial y}=x^2+6xy-1\). Differentiating \(\frac{\partial f}{\partial x}\) with respect to \(x\) gives \(\frac{\partial^2 f}{\partial x^2}=2y\); differentiating it with respect to \(y\) gives the cross derivative \(\frac{\partial^2 f}{\partial y\,\partial x}=2x+6y\). Differentiating \(\frac{\partial f}{\partial y}\) with respect to \(y\) gives \(\frac{\partial^2 f}{\partial y^2}=6x\); differentiating it with respect to \(x\) gives \(\frac{\partial^2 f}{\partial x\,\partial y}=2x+6y\). The two cross derivatives are equal, as guaranteed by Schwarz's theorem for a sufficiently smooth function.

The Hessian matrix arranges these second derivatives: the derivatives with respect to the same variable on the diagonal, the cross derivatives elsewhere. At the point \((1,2)\), we have \(2y=4\), \(6x=6\) and \(2x+6y=2+12=14\), hence:
\[\textbf{H}_f(1,2)=\begin{pmatrix}4&14\\14&6\end{pmatrix}\]
This matrix is symmetric. It describes the curvature of \(f\) near the point, and will be used to determine the nature of critical points.""")

cr('1.3.2', 3, '(a) Pour tous',
   r"""(a) Une fonction est convexe si, pour tous réels \(x\) et \(x'\) et tout \(\lambda\) de \([0,1]\), on a \(f(\lambda x+(1-\lambda)x')\leq\lambda f(x)+(1-\lambda)f(x')\) : la courbe reste sous ses cordes. On étudie donc la différence entre le membre de droite et le membre de gauche. En développant \(\big(\lambda x+(1-\lambda)x'\big)^2=\lambda^2x^2+2\lambda(1-\lambda)xx'+(1-\lambda)^2x'^2\), puis en utilisant \(\lambda-\lambda^2=\lambda(1-\lambda)\) et \((1-\lambda)-(1-\lambda)^2=\lambda(1-\lambda)\), il vient :
\[\lambda x^2+(1-\lambda)x'^2-\big(\lambda x+(1-\lambda)x'\big)^2=\lambda(1-\lambda)\left(x^2-2xx'+x'^2\right)=\lambda(1-\lambda)(x-x')^2\]
Cette quantité est positive ou nulle, comme produit de \(\lambda\geq 0\), de \(1-\lambda\geq 0\) et d'un carré : l'inégalité de convexité est vérifiée, et \(f\) est convexe.

(b) Une fonction deux fois dérivable est convexe si sa dérivée seconde est positive, concave si elle est négative. On a \(\ln'(x)=\frac{1}{x}\), puis \(\ln''(x)=-\frac{1}{x^2}\), strictement négative sur \(]0,+\infty[\) : la fonction logarithme est concave. Sa pente \(\frac{1}{x}\) diminue quand \(x\) augmente : chaque unité supplémentaire rapporte moins que la précédente. C'est pourquoi on l'utilise pour représenter des rendements décroissants, comme une utilité ou une production.""",
   r"""(a) A function is convex if, for all real numbers \(x\) and \(x'\) and every \(\lambda\) in \([0,1]\), \(f(\lambda x+(1-\lambda)x')\leq\lambda f(x)+(1-\lambda)f(x')\): the curve stays below its chords. We therefore study the difference between the right-hand side and the left-hand side. Expanding \(\big(\lambda x+(1-\lambda)x'\big)^2=\lambda^2x^2+2\lambda(1-\lambda)xx'+(1-\lambda)^2x'^2\), then using \(\lambda-\lambda^2=\lambda(1-\lambda)\) and \((1-\lambda)-(1-\lambda)^2=\lambda(1-\lambda)\), we get:
\[\lambda x^2+(1-\lambda)x'^2-\big(\lambda x+(1-\lambda)x'\big)^2=\lambda(1-\lambda)\left(x^2-2xx'+x'^2\right)=\lambda(1-\lambda)(x-x')^2\]
This quantity is nonnegative, as the product of \(\lambda\geq 0\), of \(1-\lambda\geq 0\) and of a square: the convexity inequality holds, and \(f\) is convex.

(b) A twice differentiable function is convex if its second derivative is nonnegative, concave if it is nonpositive. We have \(\ln'(x)=\frac{1}{x}\), then \(\ln''(x)=-\frac{1}{x^2}\), strictly negative on \(]0,+\infty[\): the logarithm is concave. Its slope \(\frac{1}{x}\) decreases as \(x\) increases: each additional unit brings in less than the previous one. This is why it is used to represent diminishing returns, such as a utility or a production.""")

co('1.3.2a', 0, '(a) On a',
   r"""(a) On calcule d'abord la production. Avec les logarithmes, \(\ln Y=0{,}3\ln 100+0{,}7\ln 50\approx 0{,}3\times 4{,}605+0{,}7\times 3{,}912\approx 4{,}120\), d'où \(Y\approx\mathrm{e}^{4{,}120}\approx 61{,}56\). Pour dériver par rapport à \(K\), on traite \(L\) comme une constante : \(\partial F/\partial K=0{,}3\,K^{-0{,}7}L^{0{,}7}=0{,}3\,K^{0{,}3}L^{0{,}7}/K=0{,}3\,Y/K\). De même, \(\partial F/\partial L=0{,}7\,Y/L\). Au point considéré :
\[\dfrac{\partial F}{\partial K}\approx\dfrac{0{,}3\times 61{,}56}{100}\approx 0{,}185\qquad\dfrac{\partial F}{\partial L}\approx\dfrac{0{,}7\times 61{,}56}{50}\approx 0{,}862\]
Une unité de capital supplémentaire augmente la production d'environ \(0{,}185\) ; une unité de travail supplémentaire, d'environ \(0{,}862\).

(b) La différentielle totale additionne les effets des variations de chaque facteur, chacun pondéré par sa productivité marginale :
\[\mathrm{d}Y=\dfrac{\partial F}{\partial K}\,\mathrm{d}K+\dfrac{\partial F}{\partial L}\,\mathrm{d}L\]
Avec \(\mathrm{d}K=2\) et \(\mathrm{d}L=-1\), on obtient \(\mathrm{d}Y\approx 0{,}185\times 2+0{,}862\times(-1)=0{,}370-0{,}862\approx -0{,}49\) : la production baisse d'environ \(0{,}49\) unité. Le gain dû au capital ne compense pas la perte due au travail.

(c) Pour que la production ne varie pas au premier ordre, il faut \(\mathrm{d}Y=0\), soit \(\frac{\partial F}{\partial K}\,\mathrm{d}K=-\frac{\partial F}{\partial L}\,\mathrm{d}L\). Avec \(\mathrm{d}L=-1\), il vient \(\mathrm{d}K=0{,}862/0{,}185\approx 4{,}67\). Ce rapport des productivités marginales est le taux marginal de substitution technique : il faut environ \(4{,}67\) unités de capital pour remplacer une unité de travail. Pour une fonction de Cobb-Douglas, il vaut \(\frac{0{,}7\,Y/L}{0{,}3\,Y/K}=\frac{0{,}7}{0{,}3}\times\frac{K}{L}=\frac{7}{3}\times 2\approx 4{,}67\).""",
   r"""(a) Production is computed first. With logarithms, \(\ln Y=0{,}3\ln 100+0{,}7\ln 50\approx 0{,}3\times 4{,}605+0{,}7\times 3{,}912\approx 4{,}120\), hence \(Y\approx\mathrm{e}^{4{,}120}\approx 61{,}56\). To differentiate with respect to \(K\), \(L\) is treated as a constant: \(\partial F/\partial K=0{,}3\,K^{-0{,}7}L^{0{,}7}=0{,}3\,K^{0{,}3}L^{0{,}7}/K=0{,}3\,Y/K\). Likewise, \(\partial F/\partial L=0{,}7\,Y/L\). At the point considered:
\[\dfrac{\partial F}{\partial K}\approx\dfrac{0{,}3\times 61{,}56}{100}\approx 0{,}185\qquad\dfrac{\partial F}{\partial L}\approx\dfrac{0{,}7\times 61{,}56}{50}\approx 0{,}862\]
One more unit of capital increases production by about \(0{,}185\); one more unit of labour, by about \(0{,}862\).

(b) The total differential adds up the effects of the changes in each factor, each weighted by its marginal productivity:
\[\mathrm{d}Y=\dfrac{\partial F}{\partial K}\,\mathrm{d}K+\dfrac{\partial F}{\partial L}\,\mathrm{d}L\]
With \(\mathrm{d}K=2\) and \(\mathrm{d}L=-1\), we get \(\mathrm{d}Y\approx 0{,}185\times 2+0{,}862\times(-1)=0{,}370-0{,}862\approx -0{,}49\): production falls by about \(0{,}49\) unit. The gain due to capital does not make up for the loss due to labour.

(c) For production not to change to first order, we need \(\mathrm{d}Y=0\), that is \(\frac{\partial F}{\partial K}\,\mathrm{d}K=-\frac{\partial F}{\partial L}\,\mathrm{d}L\). With \(\mathrm{d}L=-1\), we get \(\mathrm{d}K=0{,}862/0{,}185\approx 4{,}67\). This ratio of marginal productivities is the marginal rate of technical substitution: about \(4{,}67\) units of capital are needed to replace one unit of labour. For a Cobb-Douglas function, it equals \(\frac{0{,}7\,Y/L}{0{,}3\,Y/K}=\frac{0{,}7}{0{,}3}\times\frac{K}{L}=\frac{7}{3}\times 2\approx 4{,}67\).""")

cr('1.3.3', 0, 'La distance',
   r"""La boule fermée de centre \((0,0)\) et de rayon \(\sqrt{2}\) contient les points dont la distance au centre est inférieure ou égale à \(\sqrt{2}\) ; la boule ouverte, ceux dont la distance est strictement inférieure. Il suffit donc de calculer la distance euclidienne de chaque point à l'origine, racine carrée de la somme des carrés des coordonnées.

Pour \((1,1)\), elle vaut \(\sqrt{1^2+1^2}=\sqrt{2}\) : le point est exactement sur le bord. Il appartient à la boule fermée, puisque \(\sqrt{2}\leq\sqrt{2}\), mais pas à la boule ouverte, puisque l'inégalité stricte \(\sqrt{2}<\sqrt{2}\) est fausse. Pour \((0{,}5\,;0{,}5)\), elle vaut \(\sqrt{0{,}25+0{,}25}=\sqrt{0{,}5}\approx 0{,}71\), strictement inférieure à \(\sqrt{2}\approx 1{,}41\) : le point appartient aux deux boules. La boule ouverte est la boule fermée privée de son bord, le cercle de rayon \(\sqrt{2}\).""",
   r"""The closed ball with centre \((0,0)\) and radius \(\sqrt{2}\) contains the points whose distance to the centre is less than or equal to \(\sqrt{2}\); the open ball, those whose distance is strictly less. It is therefore enough to compute the Euclidean distance of each point to the origin, the square root of the sum of the squares of the coordinates.

For \((1,1)\), it is \(\sqrt{1^2+1^2}=\sqrt{2}\): the point lies exactly on the boundary. It belongs to the closed ball, since \(\sqrt{2}\leq\sqrt{2}\), but not to the open ball, since the strict inequality \(\sqrt{2}<\sqrt{2}\) is false. For \((0{,}5\,;0{,}5)\), it is \(\sqrt{0{,}25+0{,}25}=\sqrt{0{,}5}\approx 0{,}71\), strictly less than \(\sqrt{2}\approx 1{,}41\): the point belongs to both balls. The open ball is the closed ball without its boundary, the circle of radius \(\sqrt{2}\).""")

cr('1.3.3', 2, 'On a',
   r"""La forme quadratique associée à une matrice symétrique \(\textbf{M}\) d'ordre 2 s'écrit \(q_{\textbf{M}}(x_1,x_2)=m_{1,1}x_1^2+2m_{1,2}x_1x_2+m_{2,2}x_2^2\) : le terme croisé apparaît deux fois, une fois pour chaque terme hors de la diagonale. Pour \(\textbf{A}\), on obtient \(q_{\textbf{A}}(x_1,x_2)=2x_1^2-2x_1x_2+2x_2^2\). Pour en voir le signe, on fait apparaître un carré : comme \((x_1-x_2)^2=x_1^2-2x_1x_2+x_2^2\), on a :
\[q_{\textbf{A}}(x_1,x_2)=x_1^2+x_2^2+(x_1-x_2)^2\]
Une somme de trois carrés est positive, et elle n'est nulle que si \(x_1=0\) et \(x_2=0\) : la matrice \(\textbf{A}\) est définie-positive.

Pour \(\textbf{B}\), on obtient \(q_{\textbf{B}}(x_1,x_2)=x_1^2+4x_1x_2+x_2^2\). Il suffit d'essayer quelques points : \(q_{\textbf{B}}(1,0)=1>0\), mais \(q_{\textbf{B}}(1,-1)=1-4+1=-2<0\). La forme change de signe : \(\textbf{B}\) n'est ni définie-positive ni définie-négative. On retrouve ces résultats avec les valeurs propres : celles de \(\textbf{A}\), racines de \((2-\lambda)^2-1\), sont 1 et 3, toutes deux positives ; celles de \(\textbf{B}\), racines de \((1-\lambda)^2-4\), sont \(-1\) et 3, de signes opposés.""",
   r"""The quadratic form associated with a symmetric matrix \(\textbf{M}\) of order 2 reads \(q_{\textbf{M}}(x_1,x_2)=m_{1,1}x_1^2+2m_{1,2}x_1x_2+m_{2,2}x_2^2\): the cross term appears twice, once for each off-diagonal entry. For \(\textbf{A}\), we get \(q_{\textbf{A}}(x_1,x_2)=2x_1^2-2x_1x_2+2x_2^2\). To see its sign, a square is brought out: since \((x_1-x_2)^2=x_1^2-2x_1x_2+x_2^2\), we have:
\[q_{\textbf{A}}(x_1,x_2)=x_1^2+x_2^2+(x_1-x_2)^2\]
A sum of three squares is nonnegative, and it is zero only if \(x_1=0\) and \(x_2=0\): the matrix \(\textbf{A}\) is positive definite.

For \(\textbf{B}\), we get \(q_{\textbf{B}}(x_1,x_2)=x_1^2+4x_1x_2+x_2^2\). Trying a few points is enough: \(q_{\textbf{B}}(1,0)=1>0\), but \(q_{\textbf{B}}(1,-1)=1-4+1=-2<0\). The form changes sign: \(\textbf{B}\) is neither positive definite nor negative definite. These results are recovered with the eigenvalues: those of \(\textbf{A}\), roots of \((2-\lambda)^2-1\), are 1 and 3, both positive; those of \(\textbf{B}\), roots of \((1-\lambda)^2-4\), are \(-1\) and 3, of opposite signs.""")

cr('1.3.3', 3, 'Le gradient',
   r"""Un point critique est un point où toutes les dérivées partielles premières s'annulent. On a \(\frac{\partial f}{\partial x}=2x-2\), \(\frac{\partial f}{\partial y}=2y\) et \(\frac{\partial f}{\partial z}=2z+4\). Le système formé par \(2x-2=0\), \(2y=0\) et \(2z+4=0\) a une seule solution, \((1,0,-2)\) : c'est l'unique point critique.

Pour en déterminer la nature, on calcule les dérivées secondes : \(\frac{\partial^2 f}{\partial x^2}=\frac{\partial^2 f}{\partial y^2}=\frac{\partial^2 f}{\partial z^2}=2\), et toutes les dérivées croisées sont nulles, puisque chaque dérivée première ne dépend que d'une variable. La matrice hessienne vaut donc \(2\textbf{I}_3\) en tout point ; ses valeurs propres valent toutes 2 : elle est définie-positive, et le point critique est un minimum local. Il vaut \(f(1,0,-2)=1+0+4-2-8=-5\).

En complétant les carrés, \(x^2-2x=(x-1)^2-1\) et \(z^2+4z=(z+2)^2-4\), on obtient :
\[f(x,y,z)=(x-1)^2+y^2+(z+2)^2-5\]
Une somme de carrés étant positive, \(f\) est partout supérieure ou égale à \(-5\) : le minimum est même global.""",
   r"""A critical point is a point where all first-order partial derivatives vanish. We have \(\frac{\partial f}{\partial x}=2x-2\), \(\frac{\partial f}{\partial y}=2y\) and \(\frac{\partial f}{\partial z}=2z+4\). The system made of \(2x-2=0\), \(2y=0\) and \(2z+4=0\) has a single solution, \((1,0,-2)\): it is the unique critical point.

To determine its nature, the second derivatives are computed: \(\frac{\partial^2 f}{\partial x^2}=\frac{\partial^2 f}{\partial y^2}=\frac{\partial^2 f}{\partial z^2}=2\), and all cross derivatives are zero, since each first derivative depends on only one variable. The Hessian matrix therefore equals \(2\textbf{I}_3\) at every point; its eigenvalues all equal 2: it is positive definite, and the critical point is a local minimum. It equals \(f(1,0,-2)=1+0+4-2-8=-5\).

Completing the squares, \(x^2-2x=(x-1)^2-1\) and \(z^2+4z=(z+2)^2-4\), we get:
\[f(x,y,z)=(x-1)^2+y^2+(z+2)^2-5\]
A sum of squares being nonnegative, \(f\) is everywhere greater than or equal to \(-5\): the minimum is even global.""")

cr('1.3.3', 4, 'Le gradient',
   r"""On a \(\frac{\partial f}{\partial x}=3x^2-3\) et \(\frac{\partial f}{\partial y}=2y\). La seconde s'annule pour \(y=0\) ; la première pour \(x^2=1\), soit \(x=1\) ou \(x=-1\). Les points critiques sont donc \((1,0)\) et \((-1,0)\). Les dérivées secondes valent \(\frac{\partial^2 f}{\partial x^2}=6x\), \(\frac{\partial^2 f}{\partial y^2}=2\) et \(\frac{\partial^2 f}{\partial x\,\partial y}=0\), d'où la matrice hessienne :
\[\textbf{H}_f(x,y)=\begin{pmatrix}6x&0\\0&2\end{pmatrix}\]
Pour une fonction de deux variables, on examine le déterminant de la hessienne en chaque point critique : s'il est strictement positif, le point est un extremum local, un minimum si \(\frac{\partial^2 f}{\partial x^2}>0\) et un maximum sinon ; s'il est strictement négatif, c'est un point-selle.

En \((1,0)\), le déterminant vaut \(6\times 2-0=12>0\) et \(\frac{\partial^2 f}{\partial x^2}=6>0\) : c'est un minimum local, égal à \(f(1,0)=1-3+0=-2\). En \((-1,0)\), le déterminant vaut \(-6\times 2=-12<0\) : c'est un point-selle, ou point col. En effet, en se déplaçant selon \(y\), \(f(-1,y)=2+y^2\) augmente, alors qu'en se déplaçant selon \(x\), la fonction \(x\mapsto f(x,0)=x^3-3x\) atteint en \(x=-1\) un maximum local, égal à 2.""",
   r"""We have \(\frac{\partial f}{\partial x}=3x^2-3\) and \(\frac{\partial f}{\partial y}=2y\). The second vanishes for \(y=0\); the first for \(x^2=1\), that is \(x=1\) or \(x=-1\). The critical points are therefore \((1,0)\) and \((-1,0)\). The second derivatives are \(\frac{\partial^2 f}{\partial x^2}=6x\), \(\frac{\partial^2 f}{\partial y^2}=2\) and \(\frac{\partial^2 f}{\partial x\,\partial y}=0\), hence the Hessian matrix:
\[\textbf{H}_f(x,y)=\begin{pmatrix}6x&0\\0&2\end{pmatrix}\]
For a function of two variables, the determinant of the Hessian is examined at each critical point: if it is strictly positive, the point is a local extremum, a minimum if \(\frac{\partial^2 f}{\partial x^2}>0\) and a maximum otherwise; if it is strictly negative, it is a saddle point.

At \((1,0)\), the determinant is \(6\times 2-0=12>0\) and \(\frac{\partial^2 f}{\partial x^2}=6>0\): it is a local minimum, equal to \(f(1,0)=1-3+0=-2\). At \((-1,0)\), the determinant is \(-6\times 2=-12<0\): it is a saddle point. Indeed, moving along \(y\), \(f(-1,y)=2+y^2\) increases, whereas moving along \(x\), the function \(x\mapsto f(x,0)=x^3-3x\) reaches at \(x=-1\) a local maximum, equal to 2.""")

cr('1.3.3', 5, 'On pose',
   r"""On introduit un multiplicateur \(\lambda\) associé à la contrainte, et l'on pose \(\mathcal L(x,y,\lambda):=xy-\lambda(x+y-10)\). Les conditions du premier ordre annulent les trois dérivées partielles du lagrangien :
\[\dfrac{\partial\mathcal L}{\partial x}=y-\lambda=0\qquad\dfrac{\partial\mathcal L}{\partial y}=x-\lambda=0\qquad\dfrac{\partial\mathcal L}{\partial\lambda}=-(x+y-10)=0\]
Les deux premières donnent \(x=y=\lambda\) ; en reportant dans la contrainte, \(2\lambda=10\), d'où \(x=y=\lambda=5\).

Pour vérifier qu'il s'agit d'un maximum, on remplace \(y\) par \(10-x\) : la fonction \(x\mapsto f(x,10-x)=10x-x^2\) est un trinôme de coefficient dominant négatif, donc concave, dont le maximum est atteint en \(x=5\). Le maximum vaut \(f(5,5)=25\). Le multiplicateur \(\lambda=5\) mesure le gain marginal d'un relâchement de la contrainte : avec \(x+y=10{,}1\), le maximum serait \(5{,}05^2\approx 25{,}50\), soit environ \(25+5\times 0{,}1\).""",
   r"""A multiplier \(\lambda\) associated with the constraint is introduced, and we set \(\mathcal L(x,y,\lambda):=xy-\lambda(x+y-10)\). The first-order conditions set the three partial derivatives of the Lagrangian to zero:
\[\dfrac{\partial\mathcal L}{\partial x}=y-\lambda=0\qquad\dfrac{\partial\mathcal L}{\partial y}=x-\lambda=0\qquad\dfrac{\partial\mathcal L}{\partial\lambda}=-(x+y-10)=0\]
The first two give \(x=y=\lambda\); substituting into the constraint, \(2\lambda=10\), hence \(x=y=\lambda=5\).

To check that this is a maximum, \(y\) is replaced with \(10-x\): the function \(x\mapsto f(x,10-x)=10x-x^2\) is a quadratic with negative leading coefficient, hence concave, whose maximum is reached at \(x=5\). The maximum is \(f(5,5)=25\). The multiplier \(\lambda=5\) measures the marginal gain from relaxing the constraint: with \(x+y=10{,}1\), the maximum would be \(5{,}05^2\approx 25{,}50\), that is about \(25+5\times 0{,}1\).""")

cr('1.3.4', 0, 'On pose',
   r"""On pose \(\mathcal L:=x^2+y^2+z^2-\lambda(x+2y+2z-9)\). Les conditions du premier ordre s'écrivent \(\frac{\partial\mathcal L}{\partial x}=2x-\lambda=0\), \(\frac{\partial\mathcal L}{\partial y}=2y-2\lambda=0\) et \(\frac{\partial\mathcal L}{\partial z}=2z-2\lambda=0\), soit \(x=\frac{\lambda}{2}\) et \(y=z=\lambda\). En reportant dans la contrainte :
\[\dfrac{\lambda}{2}+2\lambda+2\lambda=\dfrac{9\lambda}{2}=9\]
On en déduit \(\lambda=2\), puis le point \((1,2,2)\), qui vérifie bien la contrainte, \(1+4+4=9\). La fonction y vaut \(f(1,2,2)=1+4+4=9\). C'est bien un minimum, puisque \(f\), somme de carrés, est convexe et que la contrainte est linéaire.

Géométriquement, \(f\) est le carré de la distance à l'origine : le minimum 9 est le carré de la distance de l'origine au plan d'équation \(x+2y+2z=9\), qui vaut donc 3. Le point \((1,2,2)\) est la projection orthogonale de l'origine sur ce plan : il est colinéaire au vecteur \((1,2,2)\), normal au plan.""",
   r"""We set \(\mathcal L:=x^2+y^2+z^2-\lambda(x+2y+2z-9)\). The first-order conditions read \(\frac{\partial\mathcal L}{\partial x}=2x-\lambda=0\), \(\frac{\partial\mathcal L}{\partial y}=2y-2\lambda=0\) and \(\frac{\partial\mathcal L}{\partial z}=2z-2\lambda=0\), that is \(x=\frac{\lambda}{2}\) and \(y=z=\lambda\). Substituting into the constraint:
\[\dfrac{\lambda}{2}+2\lambda+2\lambda=\dfrac{9\lambda}{2}=9\]
We deduce \(\lambda=2\), then the point \((1,2,2)\), which does satisfy the constraint, \(1+4+4=9\). The function equals \(f(1,2,2)=1+4+4=9\) there. It is indeed a minimum, since \(f\), a sum of squares, is convex and the constraint is linear.

Geometrically, \(f\) is the squared distance to the origin: the minimum 9 is the square of the distance from the origin to the plane with equation \(x+2y+2z=9\), which is therefore 3. The point \((1,2,2)\) is the orthogonal projection of the origin onto this plane: it is collinear with the vector \((1,2,2)\), normal to the plane.""")

cr('1.3.4', 1, 'On pose',
   r"""On associe un multiplicateur à chaque contrainte : \(\mathcal L:=x^2+y^2+z^2-\lambda_1(x+y+z-3)-\lambda_2(x-y-1)\). En annulant les dérivées par rapport à \(x\), à \(y\) et à \(z\), on obtient :
\[2x=\lambda_1+\lambda_2\qquad 2y=\lambda_1-\lambda_2\qquad 2z=\lambda_1\]
On exprime ensuite les contraintes à l'aide des multiplicateurs. En additionnant les trois égalités, \(2(x+y+z)=3\lambda_1\), et la première contrainte donne \(6=3\lambda_1\), d'où \(\lambda_1=2\). En retranchant la deuxième égalité de la première, \(2(x-y)=2\lambda_2\), et la seconde contrainte donne \(\lambda_2=1\). On en déduit \(x=\frac{3}{2}\), \(y=\frac{1}{2}\) et \(z=1\).

On vérifie les deux contraintes : \(1{,}5+0{,}5+1=3\) et \(1{,}5-0{,}5=1\). La fonction vaut \(f(1{,}5\,;0{,}5\,;1)=2{,}25+0{,}25+1=3{,}5\). Comme dans l'exercice précédent, une fonction convexe minimisée sous des contraintes linéaires atteint son minimum au point critique du lagrangien.""",
   r"""A multiplier is associated with each constraint: \(\mathcal L:=x^2+y^2+z^2-\lambda_1(x+y+z-3)-\lambda_2(x-y-1)\). Setting the derivatives with respect to \(x\), \(y\) and \(z\) to zero, we get:
\[2x=\lambda_1+\lambda_2\qquad 2y=\lambda_1-\lambda_2\qquad 2z=\lambda_1\]
The constraints are then expressed in terms of the multipliers. Adding the three equalities, \(2(x+y+z)=3\lambda_1\), and the first constraint gives \(6=3\lambda_1\), hence \(\lambda_1=2\). Subtracting the second equality from the first, \(2(x-y)=2\lambda_2\), and the second constraint gives \(\lambda_2=1\). We deduce \(x=\frac{3}{2}\), \(y=\frac{1}{2}\) and \(z=1\).

Both constraints are checked: \(1{,}5+0{,}5+1=3\) and \(1{,}5-0{,}5=1\). The function equals \(f(1{,}5\,;0{,}5\,;1)=2{,}25+0{,}25+1=3{,}5\). As in the previous exercise, a convex function minimised under linear constraints reaches its minimum at the critical point of the Lagrangian.""")

cr('1.4.1', 0, '(a) En notant',
   r"""(a) Une issue de l'expérience est le couple des résultats des deux lancers. En notant P pour pile et F pour face, les quatre issues sont \(\Omega=\{PP,PF,FP,FF\}\), où PF signifie pile au premier lancer et face au second. L'événement \(A\) regroupe les issues qui contiennent au moins un F : \(A=\{PF,FP,FF\}\).

(b) Il est plus simple de dénombrer l'événement contraire, « n'obtenir aucune fois face », qui ne contient qu'une issue : \(\overline{A}=\{PP\}\). La pièce étant équilibrée et les lancers indépendants, les quatre issues sont équiprobables, de probabilité \(\frac{1}{2}\times\frac{1}{2}=\frac{1}{4}\). Donc \(\mathbb{P}(A)=1-\mathbb{P}(\overline{A})=1-\frac{1}{4}=\frac{3}{4}\). On retrouve ce résultat en comptant directement les trois issues favorables parmi les quatre.""",
   r"""(a) An outcome of the experiment is the pair of results of the two tosses. Writing P for heads and F for tails, the four outcomes are \(\Omega=\{PP,PF,FP,FF\}\), where PF means heads on the first toss and tails on the second. The event \(A\) gathers the outcomes that contain at least one F: \(A=\{PF,FP,FF\}\).

(b) It is simpler to count the complementary event, “never getting tails”, which contains only one outcome: \(\overline{A}=\{PP\}\). The coin being fair and the tosses independent, the four outcomes are equally likely, with probability \(\frac{1}{2}\times\frac{1}{2}=\frac{1}{4}\). Hence \(\mathbb{P}(A)=1-\mathbb{P}(\overline{A})=1-\frac{1}{4}=\frac{3}{4}\). This result is recovered by directly counting the three favourable outcomes out of four.""")

cr('1.4.1', 1, 'On remarque',
   r"""Une variable aléatoire réelle est une fonction qui associe un nombre réel à chaque issue de l'univers. Ici, on compte le nombre de F dans chaque issue : \(X(PP)=0\), \(X(PF)=1\), \(X(FP)=1\) et \(X(FF)=2\). La variable \(X\) est donc une fonction de \(\Omega\) dans \(\mathbb{R}\) : c'est une variable aléatoire réelle. Son support est l'ensemble des valeurs qu'elle peut prendre, \(X(\Omega)=\{0,1,2\}\). Il est fini : \(X\) est une variable discrète. Deux issues différentes, PF et FP, donnent la même valeur : une variable aléatoire résume l'issue, et peut perdre une partie de l'information qu'elle contient.""",
   r"""A real random variable is a function that associates a real number with each outcome of the sample space. Here, the number of F in each outcome is counted: \(X(PP)=0\), \(X(PF)=1\), \(X(FP)=1\) and \(X(FF)=2\). The variable \(X\) is therefore a function from \(\Omega\) to \(\mathbb{R}\): it is a real random variable. Its support is the set of values it can take, \(X(\Omega)=\{0,1,2\}\). It is finite: \(X\) is a discrete variable. Two different outcomes, PF and FP, give the same value: a random variable summarises the outcome, and may lose part of the information it contains.""")

cr('1.4.1', 2, '(a) On a',
   r"""(a) Pour chaque valeur du support, on additionne les probabilités des issues qui la donnent, chacune valant \(\frac{1}{4}\) : \([X=0]=\{PP\}\), \([X=1]=\{PF,FP\}\) et \([X=2]=\{FF\}\). D'où :
\[\mathbb{P}([X=0])=\dfrac{1}{4}\qquad\mathbb{P}([X=1])=\dfrac{2}{4}=\dfrac{1}{2}\qquad\mathbb{P}([X=2])=\dfrac{1}{4}\]
La somme vaut \(\frac{1}{4}+\frac{1}{2}+\frac{1}{4}=1\) : on a bien une loi de probabilité. C'est la loi binomiale de paramètres 2 et \(\frac{1}{2}\).

(b) Une densité est une fonction positive dont l'intégrale sur \(\mathbb{R}\) vaut 1. La fonction \(f\) est positive sur \([0,1]\) et nulle ailleurs ; une primitive de \(2y\) est \(y^2\), d'où \(\int_0^1 2y\,\mathrm{d}y=1^2-0^2=1\) : \(f\) est bien une densité. La probabilité d'un intervalle est l'intégrale de la densité sur cet intervalle :
\[\mathbb{P}\left(\left[Y\leq\dfrac{1}{2}\right]\right)=\int_0^{1/2}2y\,\mathrm{d}y=\left(\dfrac{1}{2}\right)^2-0^2=\dfrac{1}{4}\]
La densité étant croissante, les valeurs proches de 1 sont plus probables : la moitié inférieure de l'intervalle ne reçoit qu'un quart de la probabilité. Pour une variable à densité, \(\mathbb{P}([Y=\frac{1}{2}])=0\) : seules les probabilités d'intervalles ont un sens.""",
   r"""(a) For each value of the support, the probabilities of the outcomes giving it are added up, each equal to \(\frac{1}{4}\): \([X=0]=\{PP\}\), \([X=1]=\{PF,FP\}\) and \([X=2]=\{FF\}\). Hence:
\[\mathbb{P}([X=0])=\dfrac{1}{4}\qquad\mathbb{P}([X=1])=\dfrac{2}{4}=\dfrac{1}{2}\qquad\mathbb{P}([X=2])=\dfrac{1}{4}\]
The sum is \(\frac{1}{4}+\frac{1}{2}+\frac{1}{4}=1\): this is indeed a probability distribution. It is the binomial distribution with parameters 2 and \(\frac{1}{2}\).

(b) A density is a nonnegative function whose integral over \(\mathbb{R}\) equals 1. The function \(f\) is nonnegative on \([0,1]\) and zero elsewhere; an antiderivative of \(2y\) is \(y^2\), hence \(\int_0^1 2y\,\mathrm{d}y=1^2-0^2=1\): \(f\) is indeed a density. The probability of an interval is the integral of the density over this interval:
\[\mathbb{P}\left(\left[Y\leq\dfrac{1}{2}\right]\right)=\int_0^{1/2}2y\,\mathrm{d}y=\left(\dfrac{1}{2}\right)^2-0^2=\dfrac{1}{4}\]
The density being increasing, values close to 1 are more likely: the lower half of the interval receives only a quarter of the probability. For a continuous variable, \(\mathbb{P}([Y=\frac{1}{2}])=0\): only probabilities of intervals make sense.""")

cr('1.4.1', 3, 'On a',
   r"""Deux événements sont indépendants si la probabilité de leur intersection est égale au produit de leurs probabilités. Le dé étant équilibré, la probabilité d'un événement est le nombre de ses issues divisé par 6. On a \(A=\{2,4,6\}\), \(B=\{1,2\}\) et \(C=\{1,2,3\}\), d'où \(\mathbb{P}(A)=\frac{3}{6}=\frac{1}{2}\), \(\mathbb{P}(B)=\frac{2}{6}=\frac{1}{3}\) et \(\mathbb{P}(C)=\frac{3}{6}=\frac{1}{2}\).

Pour \(A\) et \(B\), l'intersection ne contient que 2 : \(\mathbb{P}(A\cap B)=\frac{1}{6}\), et \(\mathbb{P}(A)\,\mathbb{P}(B)=\frac{1}{2}\times\frac{1}{3}=\frac{1}{6}\). Les deux valeurs sont égales : \(A\) et \(B\) sont indépendants. Autrement dit, savoir que le résultat est au plus 2 ne change pas la probabilité qu'il soit pair : parmi les issues 1 et 2, une sur deux est paire, comme parmi les six issues.

Pour \(A\) et \(C\), l'intersection ne contient encore que 2 : \(\mathbb{P}(A\cap C)=\frac{1}{6}\), alors que \(\mathbb{P}(A)\,\mathbb{P}(C)=\frac{1}{2}\times\frac{1}{2}=\frac{1}{4}\). Les deux valeurs diffèrent : \(A\) et \(C\) ne sont pas indépendants. Parmi les issues 1, 2 et 3, une seule sur trois est paire : savoir que le résultat est au plus 3 rend un résultat pair moins probable.""",
   r"""Two events are independent if the probability of their intersection equals the product of their probabilities. The die being fair, the probability of an event is its number of outcomes divided by 6. We have \(A=\{2,4,6\}\), \(B=\{1,2\}\) and \(C=\{1,2,3\}\), hence \(\mathbb{P}(A)=\frac{3}{6}=\frac{1}{2}\), \(\mathbb{P}(B)=\frac{2}{6}=\frac{1}{3}\) and \(\mathbb{P}(C)=\frac{3}{6}=\frac{1}{2}\).

For \(A\) and \(B\), the intersection contains only 2: \(\mathbb{P}(A\cap B)=\frac{1}{6}\), and \(\mathbb{P}(A)\,\mathbb{P}(B)=\frac{1}{2}\times\frac{1}{3}=\frac{1}{6}\). The two values are equal: \(A\) and \(B\) are independent. In other words, knowing that the result is at most 2 does not change the probability that it is even: among the outcomes 1 and 2, one in two is even, as among the six outcomes.

For \(A\) and \(C\), the intersection again contains only 2: \(\mathbb{P}(A\cap C)=\frac{1}{6}\), whereas \(\mathbb{P}(A)\,\mathbb{P}(C)=\frac{1}{2}\times\frac{1}{2}=\frac{1}{4}\). The two values differ: \(A\) and \(C\) are not independent. Among the outcomes 1, 2 and 3, only one in three is even: knowing that the result is at most 3 makes an even result less likely.""")

cr('1.4.1', 4, 'Les événements',
   r"""On note \(D\) l'événement « la pièce est défectueuse ». Les événements « la pièce vient de \(M_1\) » et « la pièce vient de \(M_2\) » forment un système complet d'événements : toute pièce vient de l'une et d'une seule des deux machines. La formule des probabilités totales décompose \(D\) selon la machine d'origine, puis exprime chaque intersection à l'aide d'une probabilité conditionnelle, \(\mathbb{P}(D\cap M_i)=\mathbb{P}(M_i)\,\mathbb{P}(D\,|\,M_i)\) :
\[\begin{aligned}\mathbb{P}(D)&=\mathbb{P}(M_1)\,\mathbb{P}(D\,|\,M_1)+\mathbb{P}(M_2)\,\mathbb{P}(D\,|\,M_2)\\&=0{,}6\times 0{,}02+0{,}4\times 0{,}05=0{,}012+0{,}020=0{,}032\end{aligned}\]
Une pièce prise au hasard est défectueuse avec une probabilité de \(3{,}2\) %. Ce taux est la moyenne des taux des deux machines, pondérée par leurs parts de la production : il est plus proche de 2 % que de 5 %, puisque \(M_1\) produit davantage. La formule de Bayes en déduirait que, parmi les pièces défectueuses, la proportion venant de \(M_2\) vaut \(0{,}020/0{,}032=62{,}5\) %.""",
   r"""Let \(D\) be the event “the part is defective”. The events “the part comes from \(M_1\)” and “the part comes from \(M_2\)” form a complete system of events: every part comes from one and only one of the two machines. The law of total probability splits \(D\) according to the machine of origin, then expresses each intersection with a conditional probability, \(\mathbb{P}(D\cap M_i)=\mathbb{P}(M_i)\,\mathbb{P}(D\,|\,M_i)\):
\[\begin{aligned}\mathbb{P}(D)&=\mathbb{P}(M_1)\,\mathbb{P}(D\,|\,M_1)+\mathbb{P}(M_2)\,\mathbb{P}(D\,|\,M_2)\\&=0{,}6\times 0{,}02+0{,}4\times 0{,}05=0{,}012+0{,}020=0{,}032\end{aligned}\]
A part taken at random is defective with a probability of \(3{,}2\)%. This rate is the average of the rates of the two machines, weighted by their shares of production: it is closer to 2% than to 5%, since \(M_1\) produces more. Bayes' formula would deduce that, among defective parts, the proportion coming from \(M_2\) is \(0{,}020/0{,}032=62{,}5\)%.""")

cr('1.4.2', 0, '\\(\\mathbb{E}',
   r"""On vérifie d'abord que les probabilités somment à 1 : \(0{,}2+0{,}5+0{,}3=1\). L'espérance d'une variable discrète est la moyenne de ses valeurs, pondérée par leurs probabilités :
\[\mathbb{E}[X]=0\times 0{,}2+1\times 0{,}5+4\times 0{,}3=0+0{,}5+1{,}2=1{,}7\]
Pour \(\mathbb{E}[3X-2]\), on peut écrire la loi de \(3X-2\), qui prend les valeurs \(-2\), 1 et 10 avec les mêmes probabilités : \(-2\times 0{,}2+1\times 0{,}5+10\times 0{,}3=-0{,}4+0{,}5+3=3{,}1\). La linéarité de l'espérance donne le même résultat sans ce calcul : \(\mathbb{E}[3X-2]=3\,\mathbb{E}[X]-2=5{,}1-2=3{,}1\).""",
   r"""One first checks that the probabilities add up to 1: \(0{,}2+0{,}5+0{,}3=1\). The expectation of a discrete variable is the mean of its values, weighted by their probabilities:
\[\mathbb{E}[X]=0\times 0{,}2+1\times 0{,}5+4\times 0{,}3=0+0{,}5+1{,}2=1{,}7\]
For \(\mathbb{E}[3X-2]\), one can write the distribution of \(3X-2\), which takes the values \(-2\), 1 and 10 with the same probabilities: \(-2\times 0{,}2+1\times 0{,}5+10\times 0{,}3=-0{,}4+0{,}5+3=3{,}1\). The linearity of expectation gives the same result without this computation: \(\mathbb{E}[3X-2]=3\,\mathbb{E}[X]-2=5{,}1-2=3{,}1\).""")

cr('1.4.2', 1, 'On a',
   r"""On calcule d'abord le moment d'ordre 2, en pondérant les carrés des valeurs, 0, 1 et 16, par leurs probabilités : \(\mathbb{E}[X^2]=0\times 0{,}2+1\times 0{,}5+16\times 0{,}3=0{,}5+4{,}8=5{,}3\). La formule de Kœnig-Huygens donne alors :
\[\textbf{Var}(X)=\mathbb{E}[X^2]-\mathbb{E}[X]^2=5{,}3-1{,}7^2=5{,}3-2{,}89=2{,}41\]
On peut le vérifier avec la définition, moyenne pondérée des carrés des écarts à l'espérance : \((0-1{,}7)^2\times 0{,}2+(1-1{,}7)^2\times 0{,}5+(4-1{,}7)^2\times 0{,}3=0{,}578+0{,}245+1{,}587=2{,}41\).

Pour une transformation affine, \(\textbf{Var}(aX+b)=a^2\,\textbf{Var}(X)\) : la constante \(b\) décale toutes les valeurs sans changer leurs écarts, et le facteur \(a\) multiplie chaque écart par \(a\), donc chaque carré d'écart par \(a^2\). D'où \(\textbf{Var}(3X-2)=9\times 2{,}41=21{,}69\).""",
   r"""The second moment is computed first, by weighting the squares of the values, 0, 1 and 16, by their probabilities: \(\mathbb{E}[X^2]=0\times 0{,}2+1\times 0{,}5+16\times 0{,}3=0{,}5+4{,}8=5{,}3\). The König-Huygens formula then gives:
\[\textbf{Var}(X)=\mathbb{E}[X^2]-\mathbb{E}[X]^2=5{,}3-1{,}7^2=5{,}3-2{,}89=2{,}41\]
This can be checked with the definition, the weighted mean of the squared deviations from the expectation: \((0-1{,}7)^2\times 0{,}2+(1-1{,}7)^2\times 0{,}5+(4-1{,}7)^2\times 0{,}3=0{,}578+0{,}245+1{,}587=2{,}41\).

For an affine transformation, \(\textbf{Var}(aX+b)=a^2\,\textbf{Var}(X)\): the constant \(b\) shifts all values without changing their gaps, and the factor \(a\) multiplies each gap by \(a\), hence each squared gap by \(a^2\). Hence \(\textbf{Var}(3X-2)=9\times 2{,}41=21{,}69\).""")

cr('1.4.2', 2, '\\(\\mathbb{P}',
   r"""La probabilité de \(A\) sachant \(B\) vaut \(\mathbb{P}(A\cap B)/\mathbb{P}(B)\) : on se restreint aux issues de \(B\), et l'on mesure la part de \(A\) parmi elles. Pour la première, l'événement \([X=6]\) est inclus dans \([X\text{ pair}]\), si bien que leur intersection est \([X=6]\) :
\[\mathbb{P}([X=6]\,|\,[X\text{ pair}])=\dfrac{\mathbb{P}([X=6])}{\mathbb{P}([X\text{ pair}])}=\dfrac{1/6}{3/6}=\dfrac{1}{3}\]
Savoir que le résultat est pair laisse trois issues équiprobables, 2, 4 et 6, dont une seule est 6. Pour la seconde, \([X\geq 5]=\{5,6\}\) est inclus dans \([X\geq 3]=\{3,4,5,6\}\) :
\[\mathbb{P}([X\geq 5]\,|\,[X\geq 3])=\dfrac{2/6}{4/6}=\dfrac{2}{4}=\dfrac{1}{2}\]
L'information « au moins 3 » fait passer la probabilité d'obtenir au moins 5 de \(\frac{1}{3}\) à \(\frac{1}{2}\).""",
   r"""The probability of \(A\) given \(B\) is \(\mathbb{P}(A\cap B)/\mathbb{P}(B)\): one restricts attention to the outcomes of \(B\), and measures the share of \(A\) among them. For the first, the event \([X=6]\) is included in \([X\text{ pair}]\), so that their intersection is \([X=6]\):
\[\mathbb{P}([X=6]\,|\,[X\text{ pair}])=\dfrac{\mathbb{P}([X=6])}{\mathbb{P}([X\text{ pair}])}=\dfrac{1/6}{3/6}=\dfrac{1}{3}\]
Knowing that the result is even leaves three equally likely outcomes, 2, 4 and 6, of which only one is 6. For the second, \([X\geq 5]=\{5,6\}\) is included in \([X\geq 3]=\{3,4,5,6\}\):
\[\mathbb{P}([X\geq 5]\,|\,[X\geq 3])=\dfrac{2/6}{4/6}=\dfrac{2}{4}=\dfrac{1}{2}\]
The information “at least 3” raises the probability of getting at least 5 from \(\frac{1}{3}\) to \(\frac{1}{2}\).""")

cr('1.4.2', 3, '(a) On a',
   r"""(a) On calcule les espérances nécessaires. Par symétrie des valeurs \(-1\), 0 et 1, \(\mathbb{E}[X]=\frac{-1+0+1}{3}=0\). La variable \(Y=X^2\) vaut 1 si \(X=\pm 1\) et 0 si \(X=0\), d'où \(\mathbb{E}[Y]=\frac{2}{3}\). Enfin \(XY=X^3\), qui prend les valeurs \(-1\), 0 et 1 avec probabilité \(\frac{1}{3}\) chacune : \(\mathbb{E}[XY]=0\). Il vient :
\[\textbf{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\,\mathbb{E}[Y]=0-0\times\dfrac{2}{3}=0\]
Les variables sont donc non corrélées.

(b) Pour montrer qu'elles ne sont pas indépendantes, il suffit de trouver un couple de valeurs pour lequel la probabilité jointe diffère du produit des probabilités. Si \(X=0\), alors \(Y=0\) : l'événement \([X=0]\cap[Y=1]\) est impossible, de probabilité 0, alors que \(\mathbb{P}([X=0])\,\mathbb{P}([Y=1])=\frac{1}{3}\times\frac{2}{3}=\frac{2}{9}\neq 0\). Les variables ne sont donc pas indépendantes : \(Y\) est même entièrement déterminée par \(X\). Une covariance nulle n'implique pas l'indépendance, car la covariance ne mesure que le lien linéaire, et le lien entre \(X\) et \(X^2\) n'est pas linéaire.""",
   r"""(a) The required expectations are computed. By symmetry of the values \(-1\), 0 and 1, \(\mathbb{E}[X]=\frac{-1+0+1}{3}=0\). The variable \(Y=X^2\) equals 1 if \(X=\pm 1\) and 0 if \(X=0\), hence \(\mathbb{E}[Y]=\frac{2}{3}\). Finally \(XY=X^3\), which takes the values \(-1\), 0 and 1 with probability \(\frac{1}{3}\) each: \(\mathbb{E}[XY]=0\). We get:
\[\textbf{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\,\mathbb{E}[Y]=0-0\times\dfrac{2}{3}=0\]
The variables are therefore uncorrelated.

(b) To show that they are not independent, it is enough to find a pair of values for which the joint probability differs from the product of the probabilities. If \(X=0\), then \(Y=0\): the event \([X=0]\cap[Y=1]\) is impossible, with probability 0, whereas \(\mathbb{P}([X=0])\,\mathbb{P}([Y=1])=\frac{1}{3}\times\frac{2}{3}=\frac{2}{9}\neq 0\). The variables are therefore not independent: \(Y\) is even entirely determined by \(X\). A zero covariance does not imply independence, because covariance only measures the linear link, and the link between \(X\) and \(X^2\) is not linear.""")

cr('1.4.2', 4, '(a) On a',
   r"""(a) La matrice de variances-covariances porte les variances sur la diagonale et les covariances en dehors ; elle est symétrique, car \(\textbf{Cov}(X_1,X_2)=\textbf{Cov}(X_2,X_1)\). Le coefficient de corrélation divise la covariance par le produit des écarts-types, \(\sqrt{4}=2\) et \(\sqrt{9}=3\) :
\[\textbf{Var}(\textbf{X})=\begin{pmatrix}4&3\\3&9\end{pmatrix}\qquad\rho=\dfrac{3}{2\times 3}=0{,}5\]
La corrélation est positive et moyenne : \(X_1\) et \(X_2\) tendent à varier dans le même sens.

(b) La variance d'une somme est la somme des variances, augmentée de deux fois la covariance, car le carré \((X_1+X_2)^2\) contient deux fois le produit croisé :
\[\textbf{Var}(X_1+X_2)=\textbf{Var}(X_1)+\textbf{Var}(X_2)+2\,\textbf{Cov}(X_1,X_2)=4+9+2\times 3=19\]
C'est aussi \(\textbf{a}^T\textbf{Var}(\textbf{X})\textbf{a}\) avec \(\textbf{a}=(1,1)^T\), c'est-à-dire la somme de tous les termes de la matrice, \(4+3+3+9=19\). Cette écriture matricielle donnera la variance d'une combinaison linéaire d'estimateurs.""",
   r"""(a) The variance-covariance matrix carries the variances on the diagonal and the covariances elsewhere; it is symmetric, since \(\textbf{Cov}(X_1,X_2)=\textbf{Cov}(X_2,X_1)\). The correlation coefficient divides the covariance by the product of the standard deviations, \(\sqrt{4}=2\) and \(\sqrt{9}=3\):
\[\textbf{Var}(\textbf{X})=\begin{pmatrix}4&3\\3&9\end{pmatrix}\qquad\rho=\dfrac{3}{2\times 3}=0{,}5\]
The correlation is positive and moderate: \(X_1\) and \(X_2\) tend to move in the same direction.

(b) The variance of a sum is the sum of the variances, plus twice the covariance, since the square \((X_1+X_2)^2\) contains the cross product twice:
\[\textbf{Var}(X_1+X_2)=\textbf{Var}(X_1)+\textbf{Var}(X_2)+2\,\textbf{Cov}(X_1,X_2)=4+9+2\times 3=19\]
It is also \(\textbf{a}^T\textbf{Var}(\textbf{X})\textbf{a}\) with \(\textbf{a}=(1,1)^T\), that is, the sum of all entries of the matrix, \(4+3+3+9=19\). This matrix notation will give the variance of a linear combination of estimators.""")

co('1.4.2a', 0, '(a) On remarque',
   r"""(a) Chaque pièce prélevée est défectueuse ou non, avec la même probabilité \(p=0{,}02\), indépendamment des autres : \(X\) compte les succès de \(n=50\) épreuves de Bernoulli indépendantes, et suit donc la loi binomiale \(\mathcal B(50\,;\,0{,}02)\). Son espérance vaut \(np=50\times 0{,}02=1\) et sa variance \(np(1-p)=50\times 0{,}02\times 0{,}98=0{,}98\).

(b) La loi binomiale donne \(\P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}\). Pour \(k=0\), \(\P(X=0)=0{,}98^{50}\approx 0{,}364\) ; pour \(k=1\), \(\binom{50}{1}=50\) et \(\P(X=1)=50\times 0{,}02\times 0{,}98^{49}\approx 0{,}372\). D'où \(\P(X\leq 1)\approx 0{,}364+0{,}372=0{,}736\). La loi de Poisson approchante a pour paramètre l'espérance, \(\lambda=np=1\), et donne \(\P(X=k)\approx\mathrm{e}^{-\lambda}\lambda^k/k!\) : \(\P(X=0)\approx\mathrm{e}^{-1}\approx 0{,}368\) et \(\P(X=1)\approx\mathrm{e}^{-1}\approx 0{,}368\), d'où \(\P(X\leq 1)\approx 2\,\mathrm{e}^{-1}\approx 0{,}736\). L'approximation est excellente, car \(n\) est grand et \(p\) petit.

(c) On se ramène à la loi normale centrée réduite en retranchant l'espérance et en divisant par l'écart-type : \(Z:=(W-200)/4\) suit la loi \(\mathcal N(0,1)\). L'événement \([W>208]\) équivaut à \([Z>(208-200)/4]=[Z>2]\), d'où :
\[\P(W>208)=\P(Z>2)=1-\Phi(2)\approx 1-0{,}977=0{,}023\]
Environ \(2{,}3\) % des pièces pèsent plus de 208 g, soit plus de deux écarts-types au-dessus de la moyenne.""",
   r"""(a) Each sampled part is defective or not, with the same probability \(p=0{,}02\), independently of the others: \(X\) counts the successes of \(n=50\) independent Bernoulli trials, and therefore follows the binomial distribution \(\mathcal B(50\,;\,0{,}02)\). Its expectation is \(np=50\times 0{,}02=1\) and its variance \(np(1-p)=50\times 0{,}02\times 0{,}98=0{,}98\).

(b) The binomial distribution gives \(\P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}\). For \(k=0\), \(\P(X=0)=0{,}98^{50}\approx 0{,}364\); for \(k=1\), \(\binom{50}{1}=50\) and \(\P(X=1)=50\times 0{,}02\times 0{,}98^{49}\approx 0{,}372\). Hence \(\P(X\leq 1)\approx 0{,}364+0{,}372=0{,}736\). The approximating Poisson distribution has the expectation as parameter, \(\lambda=np=1\), and gives \(\P(X=k)\approx\mathrm{e}^{-\lambda}\lambda^k/k!\): \(\P(X=0)\approx\mathrm{e}^{-1}\approx 0{,}368\) and \(\P(X=1)\approx\mathrm{e}^{-1}\approx 0{,}368\), hence \(\P(X\leq 1)\approx 2\,\mathrm{e}^{-1}\approx 0{,}736\). The approximation is excellent, because \(n\) is large and \(p\) small.

(c) We reduce to the standard normal distribution by subtracting the expectation and dividing by the standard deviation: \(Z:=(W-200)/4\) follows the \(\mathcal N(0,1)\) distribution. The event \([W>208]\) is equivalent to \([Z>(208-200)/4]=[Z>2]\), hence:
\[\P(W>208)=\P(Z>2)=1-\Phi(2)\approx 1-0{,}977=0{,}023\]
About \(2{,}3\)% of the parts weigh more than 208 g, that is, more than two standard deviations above the mean.""")

cr('1.4.3', 0, 'Par linéarité',
   r"""On calcule d'abord l'espérance et la variance de la moyenne empirique. Par linéarité de l'espérance :
\[\mathbb{E}[\overline{\textbf{X}}_n]=\dfrac{1}{n}\left(\mathbb{E}[X_1]+\cdots+\mathbb{E}[X_n]\right)=\dfrac{1}{n}\times n\mu=\mu\]
Pour la variance, on utilise \(\textbf{Var}(aZ)=a^2\,\textbf{Var}(Z)\) avec \(a=\frac{1}{n}\), puis le fait que la variance d'une somme de variables indépendantes est la somme de leurs variances :
\[\textbf{Var}(\overline{\textbf{X}}_n)=\dfrac{1}{n^2}\left(\textbf{Var}(X_1)+\cdots+\textbf{Var}(X_n)\right)=\dfrac{n\sigma^2}{n^2}=\dfrac{\sigma^2}{n}\]
Soit \(\varepsilon>0\). L'inégalité de Bienaymé-Tchebychev, appliquée à \(Z=\overline{\textbf{X}}_n\), donne :
\[\mathbb{P}\big([|\overline{\textbf{X}}_n-\mu|\geq\varepsilon]\big)\leq\dfrac{\sigma^2}{n\varepsilon^2}\]
Le membre de droite tend vers 0 quand \(n\) tend vers l'infini, et une probabilité est positive : la probabilité de gauche tend donc vers 0. C'est la définition de la convergence en probabilité de \(\overline{\textbf{X}}_n\) vers \(\mu\), et ce résultat est la loi faible des grands nombres. Avec \(\sigma=1\) et \(\varepsilon=0{,}1\), par exemple, la borne vaut \(100/n\) : elle garantit un écart inférieur à \(0{,}1\) avec une probabilité d'au moins 99 % dès que \(n\geq 10\,000\).""",
   r"""The expectation and variance of the sample mean are computed first. By linearity of expectation:
\[\mathbb{E}[\overline{\textbf{X}}_n]=\dfrac{1}{n}\left(\mathbb{E}[X_1]+\cdots+\mathbb{E}[X_n]\right)=\dfrac{1}{n}\times n\mu=\mu\]
For the variance, \(\textbf{Var}(aZ)=a^2\,\textbf{Var}(Z)\) is used with \(a=\frac{1}{n}\), then the fact that the variance of a sum of independent variables is the sum of their variances:
\[\textbf{Var}(\overline{\textbf{X}}_n)=\dfrac{1}{n^2}\left(\textbf{Var}(X_1)+\cdots+\textbf{Var}(X_n)\right)=\dfrac{n\sigma^2}{n^2}=\dfrac{\sigma^2}{n}\]
Let \(\varepsilon>0\). The Bienaymé-Chebyshev inequality, applied to \(Z=\overline{\textbf{X}}_n\), gives:
\[\mathbb{P}\big([|\overline{\textbf{X}}_n-\mu|\geq\varepsilon]\big)\leq\dfrac{\sigma^2}{n\varepsilon^2}\]
The right-hand side tends to 0 as \(n\) tends to infinity, and a probability is nonnegative: the probability on the left therefore tends to 0. This is the definition of convergence in probability of \(\overline{\textbf{X}}_n\) to \(\mu\), and this result is the weak law of large numbers. With \(\sigma=1\) and \(\varepsilon=0{,}1\), for instance, the bound is \(100/n\): it guarantees a gap below \(0{,}1\) with a probability of at least 99% as soon as \(n\geq 10\,000\).""")

cr('1.4.3', 1, 'Pour \\(x\\)',
   r"""Il s'agit de montrer que la fonction de répartition de \(X_n\) converge vers celle de \(U\) en tout point. Celle de \(U\) vaut 0 pour \(x<0\), \(x\) pour \(x\) dans \([0,1]\) et 1 pour \(x>1\).

Soit \(x\) dans \([0,1]\). La variable \(X_n\) prend chacune des \(n\) valeurs \(\frac{k}{n}\) avec probabilité \(\frac{1}{n}\) : \(\mathbb{P}([X_n\leq x])\) est donc la proportion de ces valeurs inférieures ou égales à \(x\). Or \(\frac{k}{n}\leq x\) équivaut à \(k\leq nx\) : il y en a \(\lfloor nx\rfloor\), partie entière de \(nx\). D'où \(\mathbb{P}([X_n\leq x])=\frac{\lfloor nx\rfloor}{n}\). Par définition de la partie entière, \(nx-1<\lfloor nx\rfloor\leq nx\) ; en divisant par \(n\), on obtient :
\[x-\dfrac{1}{n}<\mathbb{P}([X_n\leq x])\leq x\]
Les deux bornes tendent vers \(x\) : par encadrement, \(\mathbb{P}([X_n\leq x])\) tend vers \(x=\mathbb{P}([U\leq x])\). Par exemple, pour \(x=0{,}5\) et \(n=3\), on obtient \(\lfloor 1{,}5\rfloor/3=\frac{1}{3}\) ; pour \(n=100\), on obtient exactement \(0{,}5\).

Pour \(x<0\), aucune valeur de \(X_n\) n'est inférieure ou égale à \(x\), et les deux fonctions de répartition valent 0 ; pour \(x>1\), toutes le sont, et elles valent 1. La convergence a donc lieu en tout point : \((X_n)\) converge en loi vers \(U\).""",
   r"""We must show that the distribution function of \(X_n\) converges to that of \(U\) at every point. That of \(U\) equals 0 for \(x<0\), \(x\) for \(x\) in \([0,1]\) and 1 for \(x>1\).

Let \(x\) be in \([0,1]\). The variable \(X_n\) takes each of the \(n\) values \(\frac{k}{n}\) with probability \(\frac{1}{n}\): \(\mathbb{P}([X_n\leq x])\) is therefore the proportion of these values less than or equal to \(x\). Now \(\frac{k}{n}\leq x\) is equivalent to \(k\leq nx\): there are \(\lfloor nx\rfloor\) of them, the integer part of \(nx\). Hence \(\mathbb{P}([X_n\leq x])=\frac{\lfloor nx\rfloor}{n}\). By definition of the integer part, \(nx-1<\lfloor nx\rfloor\leq nx\); dividing by \(n\), we get:
\[x-\dfrac{1}{n}<\mathbb{P}([X_n\leq x])\leq x\]
Both bounds tend to \(x\): by squeezing, \(\mathbb{P}([X_n\leq x])\) tends to \(x=\mathbb{P}([U\leq x])\). For instance, for \(x=0{,}5\) and \(n=3\), we get \(\lfloor 1{,}5\rfloor/3=\frac{1}{3}\); for \(n=100\), we get exactly \(0{,}5\).

For \(x<0\), no value of \(X_n\) is less than or equal to \(x\), and both distribution functions equal 0; for \(x>1\), all are, and they equal 1. Convergence therefore holds at every point: \((X_n)\) converges in distribution to \(U\).""")

# ---------------------------------------------------------------------------- chapitres 2 à 4
co('2.2.1', 0, '(a) On a',
   r"""(a) La moyenne empirique est la somme des observations divisée par leur nombre : \(\sum X_i=1+2+3+4+5=15\) et \(\sum Y_i=3+5+4+7+6=25\), d'où \(\overline{\textbf{X}}=15/5=3\) et \(\overline{\textbf{Y}}=25/5=5\).

(b) Par la définition, on calcule les écarts à la moyenne, \(X_i-3=(-2,-1,0,1,2)\), puis la moyenne de leurs carrés :
\[\widetilde{\textbf{Var}}(\textbf{X})=\dfrac{(-2)^2+(-1)^2+0^2+1^2+2^2}{5}=\dfrac{4+1+0+1+4}{5}=2\]
Par la formule de Kœnig-Huygens, la variance est la moyenne des carrés diminuée du carré de la moyenne : \(\overline{\textbf{X}^2}=\frac{1+4+9+16+25}{5}=11\), et \(11-3^2=2\). Les deux méthodes donnent bien le même résultat ; la seconde évite de calculer les écarts.

(c) Par la définition, la covariance est la moyenne des produits des écarts à la moyenne. Les écarts de \(\textbf{Y}\) valent \(Y_i-5=(-2,0,-1,2,1)\), d'où :
\[\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})=\dfrac{(-2)(-2)+(-1)\times 0+0\times(-1)+1\times 2+2\times 1}{5}=\dfrac{4+0+0+2+2}{5}=1{,}6\]
Par Kœnig-Huygens, c'est la moyenne des produits diminuée du produit des moyennes : \(\overline{\textbf{XY}}=\frac{3+10+12+28+30}{5}=\frac{83}{5}=16{,}6\), et \(16{,}6-3\times 5=1{,}6\). La covariance est positive : \(X\) et \(Y\) tendent à être ensemble au-dessus, ou ensemble au-dessous, de leurs moyennes.""",
   r"""(a) The sample mean is the sum of the observations divided by their number: \(\sum X_i=1+2+3+4+5=15\) and \(\sum Y_i=3+5+4+7+6=25\), hence \(\overline{\textbf{X}}=15/5=3\) and \(\overline{\textbf{Y}}=25/5=5\).

(b) By the definition, the deviations from the mean are computed, \(X_i-3=(-2,-1,0,1,2)\), then the mean of their squares:
\[\widetilde{\textbf{Var}}(\textbf{X})=\dfrac{(-2)^2+(-1)^2+0^2+1^2+2^2}{5}=\dfrac{4+1+0+1+4}{5}=2\]
By the König-Huygens formula, the variance is the mean of the squares minus the square of the mean: \(\overline{\textbf{X}^2}=\frac{1+4+9+16+25}{5}=11\), and \(11-3^2=2\). Both methods give the same result; the second avoids computing the deviations.

(c) By the definition, the covariance is the mean of the products of the deviations from the mean. The deviations of \(\textbf{Y}\) are \(Y_i-5=(-2,0,-1,2,1)\), hence:
\[\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})=\dfrac{(-2)(-2)+(-1)\times 0+0\times(-1)+1\times 2+2\times 1}{5}=\dfrac{4+0+0+2+2}{5}=1{,}6\]
By König-Huygens, it is the mean of the products minus the product of the means: \(\overline{\textbf{XY}}=\frac{3+10+12+28+30}{5}=\frac{83}{5}=16{,}6\), and \(16{,}6-3\times 5=1{,}6\). The covariance is positive: \(X\) and \(Y\) tend to be together above, or together below, their means.""")

co('2.2.2', 0, '(a) Avec les',
   r"""(a) Les estimateurs des moindres carrés ordinaires s'expriment avec les moyennes, la variance et la covariance empiriques calculées à la page précédente : \(\overline{\textbf{X}}=3\), \(\overline{\textbf{Y}}=5\), \(\widetilde{\textbf{Var}}(\textbf{X})=2\) et \(\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})=1{,}6\). La pente est le rapport de la covariance à la variance, puis la constante s'obtient en écrivant que la droite passe par le point moyen :
\[\widehat{b}=\dfrac{\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})}{\widetilde{\textbf{Var}}(\textbf{X})}=\dfrac{1{,}6}{2}=0{,}8\qquad\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}=5-0{,}8\times 3=2{,}6\]
(b) La pente se lit comme un effet moyen : quand \(X\) augmente d'une unité, \(Y\) augmente en moyenne de \(0{,}8\) unité. La constante \(2{,}6\) est la valeur prévue de \(Y\) pour \(X=0\), en dehors des données observées : on l'interprète avec prudence. Pour \(X=6\), on remplace \(X\) par 6 dans l'équation estimée : \(\widehat{Y}=2{,}6+0{,}8\times 6=2{,}6+4{,}8=7{,}4\). Cette prévision extrapole légèrement au-delà des valeurs observées de \(X\), qui vont de 1 à 5.""",
   r"""(a) The ordinary least squares estimators are expressed with the sample means, variance and covariance computed on the previous page: \(\overline{\textbf{X}}=3\), \(\overline{\textbf{Y}}=5\), \(\widetilde{\textbf{Var}}(\textbf{X})=2\) and \(\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})=1{,}6\). The slope is the ratio of the covariance to the variance, then the constant is obtained by writing that the line goes through the mean point:
\[\widehat{b}=\dfrac{\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})}{\widetilde{\textbf{Var}}(\textbf{X})}=\dfrac{1{,}6}{2}=0{,}8\qquad\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}=5-0{,}8\times 3=2{,}6\]
(b) The slope reads as an average effect: when \(X\) increases by one unit, \(Y\) increases on average by \(0{,}8\) unit. The constant \(2{,}6\) is the predicted value of \(Y\) for \(X=0\), outside the observed data: it is interpreted with caution. For \(X=6\), \(X\) is replaced with 6 in the estimated equation: \(\widehat{Y}=2{,}6+0{,}8\times 6=2{,}6+4{,}8=7{,}4\). This forecast extrapolates slightly beyond the observed values of \(X\), which range from 1 to 5.""")

co('2.2.3', 0, '(a) On a',
   r"""(a) La droite de régression a pour équation \(Y=2{,}6+0{,}8X\), et le point moyen du nuage est \((\overline{\textbf{X}},\overline{\textbf{Y}})=(3,5)\). En \(X=3\), la droite donne \(2{,}6+0{,}8\times 3=2{,}6+2{,}4=5=\overline{\textbf{Y}}\) : le point moyen est bien sur la droite. Ce n'est pas un hasard : la formule \(\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}\) l'impose.

(b) On part de \(\widehat{b}=\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})/\widetilde{\textbf{Var}}(\textbf{X})\), en multipliant le numérateur et le dénominateur par \(n\) : \(\widehat{b}=\sum(X_i-\overline{\textbf{X}})(Y_i-\overline{\textbf{Y}})/\sum(X_j-\overline{\textbf{X}})^2\). Comme \(\sum(X_i-\overline{\textbf{X}})\,\overline{\textbf{Y}}=\overline{\textbf{Y}}\sum(X_i-\overline{\textbf{X}})=0\), on peut remplacer \(Y_i-\overline{\textbf{Y}}\) par \(Y_i\) au numérateur, ce qui donne \(\widehat{b}=\sum w_iY_i\) avec, pour tout \(i\) :
\[w_i=\dfrac{X_i-\overline{\textbf{X}}}{\sum_j(X_j-\overline{\textbf{X}})^2}=\dfrac{X_i-3}{10}\]
Les poids ne dépendent que de \(\textbf{X}\) : \(w=(-0{,}2\,;-0{,}1\,;0\,;0{,}1\,;0{,}2)\). On vérifie que \(\sum w_iY_i=-0{,}2\times 3-0{,}1\times 5+0\times 4+0{,}1\times 7+0{,}2\times 6=-0{,}6-0{,}5+0+0{,}7+1{,}2=0{,}8\), puis que \(\sum w_i=-0{,}2-0{,}1+0+0{,}1+0{,}2=0\) et \(\sum w_iX_i=-0{,}2-0{,}2+0+0{,}4+1=1\). Les points extrêmes reçoivent les poids les plus forts, et le point central un poids nul : il ne joue aucun rôle dans la pente. Ces deux propriétés des poids sont celles qui serviront à montrer que \(\widehat{b}\) est sans biais.""",
   r"""(a) The regression line has equation \(Y=2{,}6+0{,}8X\), and the mean point of the scatter plot is \((\overline{\textbf{X}},\overline{\textbf{Y}})=(3,5)\). At \(X=3\), the line gives \(2{,}6+0{,}8\times 3=2{,}6+2{,}4=5=\overline{\textbf{Y}}\): the mean point is indeed on the line. This is no coincidence: the formula \(\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}\) imposes it.

(b) We start from \(\widehat{b}=\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})/\widetilde{\textbf{Var}}(\textbf{X})\), multiplying the numerator and the denominator by \(n\): \(\widehat{b}=\sum(X_i-\overline{\textbf{X}})(Y_i-\overline{\textbf{Y}})/\sum(X_j-\overline{\textbf{X}})^2\). Since \(\sum(X_i-\overline{\textbf{X}})\,\overline{\textbf{Y}}=\overline{\textbf{Y}}\sum(X_i-\overline{\textbf{X}})=0\), \(Y_i-\overline{\textbf{Y}}\) can be replaced with \(Y_i\) in the numerator, which gives \(\widehat{b}=\sum w_iY_i\) with, for every \(i\):
\[w_i=\dfrac{X_i-\overline{\textbf{X}}}{\sum_j(X_j-\overline{\textbf{X}})^2}=\dfrac{X_i-3}{10}\]
The weights depend only on \(\textbf{X}\): \(w=(-0{,}2\,;-0{,}1\,;0\,;0{,}1\,;0{,}2)\). One checks that \(\sum w_iY_i=-0{,}2\times 3-0{,}1\times 5+0\times 4+0{,}1\times 7+0{,}2\times 6=-0{,}6-0{,}5+0+0{,}7+1{,}2=0{,}8\), then that \(\sum w_i=-0{,}2-0{,}1+0+0{,}1+0{,}2=0\) and \(\sum w_iX_i=-0{,}2-0{,}2+0+0{,}4+1=1\). The extreme points receive the largest weights, and the central point a zero weight: it plays no role in the slope. These two properties of the weights are the ones that will be used to show that \(\widehat{b}\) is unbiased.""")

co('2.3.1', 0, '(a) On a',
   r"""(a) Les valeurs ajustées se lisent sur la droite estimée : \(\widehat{Y}_i=2{,}6+0{,}8X_i\). Pour \(X_1=1\), \(\widehat{Y}_1=2{,}6+0{,}8=3{,}4\) ; chaque unité supplémentaire de \(X\) ajoute \(0{,}8\), d'où \(\widehat{\textbf{Y}}=(3{,}4\,;4{,}2\,;5\,;5{,}8\,;6{,}6)\). Les résidus sont les écarts entre les valeurs observées et les valeurs ajustées : \(3-3{,}4=-0{,}4\), \(5-4{,}2=0{,}8\), \(4-5=-1\), \(7-5{,}8=1{,}2\) et \(6-6{,}6=-0{,}6\). Donc \(\widehat{\textbf{u}}=(-0{,}4\,;0{,}8\,;-1\,;1{,}2\,;-0{,}6)\).

(b) Le produit scalaire avec \(\textbf{1}\) est la somme des résidus, et le produit scalaire avec \(\textbf{X}\) la somme des résidus multipliés par les \(X_i\) :
\[\begin{aligned}\left<\widehat{\textbf{u}},\textbf{1}\right>&=-0{,}4+0{,}8-1+1{,}2-0{,}6=0\\\left<\widehat{\textbf{u}},\textbf{X}\right>&=-0{,}4\times 1+0{,}8\times 2-1\times 3+1{,}2\times 4-0{,}6\times 5=-0{,}4+1{,}6-3+4{,}8-3=0\end{aligned}\]
Les deux produits scalaires sont nuls : \(\widehat{\textbf{u}}\) est orthogonal à \(\textbf{1}\) et à \(\textbf{X}\), donc à tout le plan \(\text{Vect}(\textbf{1},\textbf{X})\) qu'ils engendrent. Or \(\widehat{\textbf{Y}}\) appartient à ce plan, et \(\textbf{Y}=\widehat{\textbf{Y}}+\widehat{\textbf{u}}\) : \(\widehat{\textbf{Y}}\) est le projeté orthogonal de \(\textbf{Y}\) sur ce plan. Minimiser la somme des carrés des résidus, c'est chercher le point du plan le plus proche de \(\textbf{Y}\), et ce point est la projection orthogonale.""",
   r"""(a) The fitted values are read on the estimated line: \(\widehat{Y}_i=2{,}6+0{,}8X_i\). For \(X_1=1\), \(\widehat{Y}_1=2{,}6+0{,}8=3{,}4\); each additional unit of \(X\) adds \(0{,}8\), hence \(\widehat{\textbf{Y}}=(3{,}4\,;4{,}2\,;5\,;5{,}8\,;6{,}6)\). The residuals are the gaps between the observed values and the fitted values: \(3-3{,}4=-0{,}4\), \(5-4{,}2=0{,}8\), \(4-5=-1\), \(7-5{,}8=1{,}2\) and \(6-6{,}6=-0{,}6\). Hence \(\widehat{\textbf{u}}=(-0{,}4\,;0{,}8\,;-1\,;1{,}2\,;-0{,}6)\).

(b) The dot product with \(\textbf{1}\) is the sum of the residuals, and the dot product with \(\textbf{X}\) the sum of the residuals multiplied by the \(X_i\):
\[\begin{aligned}\left<\widehat{\textbf{u}},\textbf{1}\right>&=-0{,}4+0{,}8-1+1{,}2-0{,}6=0\\\left<\widehat{\textbf{u}},\textbf{X}\right>&=-0{,}4\times 1+0{,}8\times 2-1\times 3+1{,}2\times 4-0{,}6\times 5=-0{,}4+1{,}6-3+4{,}8-3=0\end{aligned}\]
Both dot products are zero: \(\widehat{\textbf{u}}\) is orthogonal to \(\textbf{1}\) and to \(\textbf{X}\), hence to the whole plane \(\text{Vect}(\textbf{1},\textbf{X})\) they span. Now \(\widehat{\textbf{Y}}\) belongs to this plane, and \(\textbf{Y}=\widehat{\textbf{Y}}+\widehat{\textbf{u}}\): \(\widehat{\textbf{Y}}\) is the orthogonal projection of \(\textbf{Y}\) onto this plane. Minimising the sum of squared residuals means looking for the point of the plane closest to \(\textbf{Y}\), and this point is the orthogonal projection.""")

co('2.3.3', 0, '(a) Avec',
   r"""(a) Le coefficient de corrélation linéaire est la covariance divisée par le produit des écarts-types. On connaît \(\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})=1{,}6\) et \(\widetilde{\textbf{Var}}(\textbf{X})=2\). Pour \(\textbf{Y}\), les écarts à la moyenne valent \((-2,0,-1,2,1)\), d'où \(\widetilde{\textbf{Var}}(\textbf{Y})=\frac{4+0+1+4+1}{5}=2\). Il vient :
\[r=\dfrac{\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})}{\sqrt{\widetilde{\textbf{Var}}(\textbf{X})\,\widetilde{\textbf{Var}}(\textbf{Y})}}=\dfrac{1{,}6}{\sqrt{2\times 2}}=\dfrac{1{,}6}{2}=0{,}8\]
La corrélation est positive et forte.

(b) On a \(r^2=0{,}8^2=0{,}64\). Le \(R^2\) de la régression vaut \(1-\text{SCR}/\text{SCT}=1-3{,}6/10=0{,}64\) : on retrouve la même valeur. Dans le modèle simple avec constante, le coefficient de détermination est le carré du coefficient de corrélation entre la variable expliquée et le régresseur.

(c) Pas sous cette forme : avec plusieurs régresseurs, il n'y a pas un coefficient de corrélation unique entre \(Y\) et « le » régresseur. Le lien se généralise autrement : le \(R^2\) est le carré du coefficient de corrélation entre \(Y\) et ses valeurs ajustées \(\widehat{Y}\), qui résument l'ensemble des régresseurs. Dans le modèle simple, \(\widehat{Y}\) est une fonction affine de \(X\), si bien que les deux corrélations ont le même carré.""",
   r"""(a) The linear correlation coefficient is the covariance divided by the product of the standard deviations. We know \(\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})=1{,}6\) and \(\widetilde{\textbf{Var}}(\textbf{X})=2\). For \(\textbf{Y}\), the deviations from the mean are \((-2,0,-1,2,1)\), hence \(\widetilde{\textbf{Var}}(\textbf{Y})=\frac{4+0+1+4+1}{5}=2\). We get:
\[r=\dfrac{\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})}{\sqrt{\widetilde{\textbf{Var}}(\textbf{X})\,\widetilde{\textbf{Var}}(\textbf{Y})}}=\dfrac{1{,}6}{\sqrt{2\times 2}}=\dfrac{1{,}6}{2}=0{,}8\]
The correlation is positive and strong.

(b) We have \(r^2=0{,}8^2=0{,}64\). The \(R^2\) of the regression is \(1-\text{SCR}/\text{SCT}=1-3{,}6/10=0{,}64\): the same value is recovered. In the simple model with a constant, the coefficient of determination is the square of the correlation coefficient between the explained variable and the regressor.

(c) Not in this form: with several regressors, there is no single correlation coefficient between \(Y\) and “the” regressor. The link generalises differently: the \(R^2\) is the square of the correlation coefficient between \(Y\) and its fitted values \(\widehat{Y}\), which sum up all the regressors. In the simple model, \(\widehat{Y}\) is an affine function of \(X\), so that the two correlations have the same square.""")

co('2.4.1', 0, '(a) On remarque',
   r"""(a) Les deux propriétés viennent de ce que les écarts à la moyenne ont une somme nulle : \(\sum(X_i-\overline{\textbf{X}})=\sum X_i-n\overline{\textbf{X}}=0\). Le dénominateur des \(w_i\) étant le même pour tous, on a donc \(\sum w_i=0\). Pour la seconde, on écrit \(X_i=(X_i-\overline{\textbf{X}})+\overline{\textbf{X}}\) :
\[\sum_{i=1}^n(X_i-\overline{\textbf{X}})X_i=\sum_{i=1}^n(X_i-\overline{\textbf{X}})^2+\overline{\textbf{X}}\sum_{i=1}^n(X_i-\overline{\textbf{X}})=\sum_{i=1}^n(X_i-\overline{\textbf{X}})^2\]
En divisant par \(\sum_j(X_j-\overline{\textbf{X}})^2\), on obtient \(\sum w_iX_i=1\).

(b) En remplaçant \(Y_i\) par \(a+bX_i+u_i\) dans \(\widehat{b}=\sum w_iY_i\), puis en utilisant les deux propriétés précédentes, on obtient :
\[\widehat{b}=a\sum_{i=1}^nw_i+b\sum_{i=1}^nw_iX_i+\sum_{i=1}^nw_iu_i=a\times 0+b\times 1+\sum_{i=1}^nw_iu_i=b+\sum_{i=1}^nw_iu_i\]
L'estimateur est égal à la vraie pente augmentée d'une combinaison des perturbations. Les \(w_i\) ne dépendent que des \(X_i\), non aléatoires : par linéarité de l'espérance, \(\mathbb{E}[\widehat{b}]=b+\sum w_i\,\mathbb{E}[u_i]=b\). On a seulement utilisé la première hypothèse de Gauss-Markov, l'absence d'erreur en moyenne, \(\mathbb{E}[u_i]=0\) ; l'absence de corrélation entre les erreurs et l'homoscédasticité ne servent que pour la variance.""",
   r"""(a) Both properties come from the fact that the deviations from the mean add up to zero: \(\sum(X_i-\overline{\textbf{X}})=\sum X_i-n\overline{\textbf{X}}=0\). The denominator of the \(w_i\) being the same for all, we therefore have \(\sum w_i=0\). For the second, we write \(X_i=(X_i-\overline{\textbf{X}})+\overline{\textbf{X}}\):
\[\sum_{i=1}^n(X_i-\overline{\textbf{X}})X_i=\sum_{i=1}^n(X_i-\overline{\textbf{X}})^2+\overline{\textbf{X}}\sum_{i=1}^n(X_i-\overline{\textbf{X}})=\sum_{i=1}^n(X_i-\overline{\textbf{X}})^2\]
Dividing by \(\sum_j(X_j-\overline{\textbf{X}})^2\), we get \(\sum w_iX_i=1\).

(b) Replacing \(Y_i\) with \(a+bX_i+u_i\) in \(\widehat{b}=\sum w_iY_i\), then using the two previous properties, we get:
\[\widehat{b}=a\sum_{i=1}^nw_i+b\sum_{i=1}^nw_iX_i+\sum_{i=1}^nw_iu_i=a\times 0+b\times 1+\sum_{i=1}^nw_iu_i=b+\sum_{i=1}^nw_iu_i\]
The estimator equals the true slope plus a combination of the disturbances. The \(w_i\) depend only on the \(X_i\), which are non-random: by linearity of expectation, \(\mathbb{E}[\widehat{b}]=b+\sum w_i\,\mathbb{E}[u_i]=b\). Only the first Gauss-Markov assumption has been used, zero mean error, \(\mathbb{E}[u_i]=0\); the absence of correlation between errors and homoscedasticity are only needed for the variance.""")

co('2.4.2', 0, '(a) On a',
   r"""(a) Les variances des estimateurs dépendent de \(\sigma^2\) et de la dispersion du régresseur. Les écarts \(X_i-3\) valent \((-2,-1,0,1,2)\), d'où \(n\,\widetilde{\textbf{Var}}(\textbf{X})=\sum(X_i-3)^2=4+1+0+1+4=10\) ; la moyenne des carrés vaut \(\overline{\textbf{X}^2}=\frac{1+4+9+16+25}{5}=11\). Les formules du cours donnent alors :
\[\textbf{Var}(\widehat{b})=\dfrac{\sigma^2}{10}=0{,}1\,\sigma^2\qquad\textbf{Var}(\widehat{a})=\dfrac{\sigma^2\times 11}{10}=1{,}1\,\sigma^2\]
La constante est onze fois plus variable que la pente : elle correspond à la valeur prévue en \(X=0\), loin du centre des données.

(b) Avec les sept valeurs \(0,1,\ldots,6\), la moyenne reste \(21/7=3\), et les écarts valent \((-3,-2,-1,0,1,2,3)\), d'où \(\sum(X_i-3)^2=9+4+1+0+1+4+9=28\). La variance de \(\widehat{b}\) tombe à \(\sigma^2/28\approx 0{,}036\,\sigma^2\), presque trois fois moins qu'avec les cinq points initiaux. Les deux points ajoutés, situés aux extrémités, comptent beaucoup : à eux seuls, ils apportent 18 des 28 unités de la somme des carrés des écarts. Pour estimer précisément une pente, il faut des observations nombreuses et étalées.""",
   r"""(a) The variances of the estimators depend on \(\sigma^2\) and on the dispersion of the regressor. The deviations \(X_i-3\) are \((-2,-1,0,1,2)\), hence \(n\,\widetilde{\textbf{Var}}(\textbf{X})=\sum(X_i-3)^2=4+1+0+1+4=10\); the mean of the squares is \(\overline{\textbf{X}^2}=\frac{1+4+9+16+25}{5}=11\). The formulas of the course then give:
\[\textbf{Var}(\widehat{b})=\dfrac{\sigma^2}{10}=0{,}1\,\sigma^2\qquad\textbf{Var}(\widehat{a})=\dfrac{\sigma^2\times 11}{10}=1{,}1\,\sigma^2\]
The constant is eleven times more variable than the slope: it corresponds to the predicted value at \(X=0\), far from the centre of the data.

(b) With the seven values \(0,1,\ldots,6\), the mean remains \(21/7=3\), and the deviations are \((-3,-2,-1,0,1,2,3)\), hence \(\sum(X_i-3)^2=9+4+1+0+1+4+9=28\). The variance of \(\widehat{b}\) falls to \(\sigma^2/28\approx 0{,}036\,\sigma^2\), almost three times less than with the five initial points. The two added points, located at the extremes, count a lot: on their own, they bring 18 of the 28 units of the sum of squared deviations. To estimate a slope precisely, numerous and spread-out observations are needed.""")

co('2.4.3', 0, '(a) Ici,',
   r"""(a) Avec \(X_5-X_1=5-1=4\), on a \(\widetilde{b}=\frac{1}{4}Y_5-\frac{1}{4}Y_1\) : c'est une combinaison linéaire des \(Y_i\), de poids \(-\frac{1}{4}\) pour \(Y_1\), \(\frac{1}{4}\) pour \(Y_5\) et 0 pour les autres. L'estimateur est donc linéaire en \(Y\). En remplaçant \(Y_5\) par \(a+5b+u_5\) et \(Y_1\) par \(a+b+u_1\), la constante disparaît :
\[\widetilde{b}=\dfrac{(a+5b+u_5)-(a+b+u_1)}{4}=\dfrac{4b+u_5-u_1}{4}=b+\dfrac{u_5-u_1}{4}\]
Par linéarité de l'espérance, et puisque \(\mathbb{E}[u_1]=\mathbb{E}[u_5]=0\), il vient \(\mathbb{E}[\widetilde{b}]=b\) : l'estimateur est sans biais.

(b) Les perturbations étant non corrélées et de même variance \(\sigma^2\), la variance d'une différence est la somme des variances :
\[\textbf{Var}(\widetilde{b})=\dfrac{\textbf{Var}(u_5)+\textbf{Var}(u_1)}{16}=\dfrac{2\sigma^2}{16}=0{,}125\,\sigma^2\]
Elle dépasse de 25 % celle de \(\widehat{b}\), \(\textbf{Var}(\widehat{b})=0{,}1\,\sigma^2\). C'était prévisible : d'après le théorème de Gauss-Markov, \(\widehat{b}\) a la plus petite variance parmi tous les estimateurs linéaires sans biais, dont \(\widetilde{b}\) fait partie. L'estimateur naïf gaspille l'information des trois points centraux. Sur cet échantillon, il vaut d'ailleurs \(\frac{6-3}{4}=0{,}75\), contre \(0{,}8\) pour \(\widehat{b}\).""",
   r"""(a) With \(X_5-X_1=5-1=4\), we have \(\widetilde{b}=\frac{1}{4}Y_5-\frac{1}{4}Y_1\): it is a linear combination of the \(Y_i\), with weight \(-\frac{1}{4}\) for \(Y_1\), \(\frac{1}{4}\) for \(Y_5\) and 0 for the others. The estimator is therefore linear in \(Y\). Replacing \(Y_5\) with \(a+5b+u_5\) and \(Y_1\) with \(a+b+u_1\), the constant disappears:
\[\widetilde{b}=\dfrac{(a+5b+u_5)-(a+b+u_1)}{4}=\dfrac{4b+u_5-u_1}{4}=b+\dfrac{u_5-u_1}{4}\]
By linearity of expectation, and since \(\mathbb{E}[u_1]=\mathbb{E}[u_5]=0\), we get \(\mathbb{E}[\widetilde{b}]=b\): the estimator is unbiased.

(b) The disturbances being uncorrelated and with the same variance \(\sigma^2\), the variance of a difference is the sum of the variances:
\[\textbf{Var}(\widetilde{b})=\dfrac{\textbf{Var}(u_5)+\textbf{Var}(u_1)}{16}=\dfrac{2\sigma^2}{16}=0{,}125\,\sigma^2\]
It exceeds that of \(\widehat{b}\), \(\textbf{Var}(\widehat{b})=0{,}1\,\sigma^2\), by 25%. This was predictable: according to the Gauss-Markov theorem, \(\widehat{b}\) has the smallest variance among all linear unbiased estimators, of which \(\widetilde{b}\) is one. The naive estimator wastes the information of the three central points. On this sample, it equals \(\frac{6-3}{4}=0{,}75\), against \(0{,}8\) for \(\widehat{b}\).""")

co('2.5.1', 0, '(a) On a',
   r"""(a) La somme des carrés des résidus vaut \(\text{SCR}=(-0{,}4)^2+0{,}8^2+(-1)^2+1{,}2^2+(-0{,}6)^2=0{,}16+0{,}64+1+1{,}44+0{,}36=3{,}6\). L'estimateur sans biais divise cette somme par le nombre de degrés de liberté, \(n-2=3\) :
\[\widehat{\sigma^2}=\dfrac{\text{SCR}}{n-2}=\dfrac{3{,}6}{3}=1{,}2\]
(b) On a estimé deux paramètres, \(a\) et \(b\), à partir des mêmes données. Les résidus vérifient donc deux relations : leur somme est nulle, et ils sont orthogonaux à \(\textbf{X}\). Connaissant trois résidus, on retrouverait les deux autres : il ne reste que \(n-2\) résidus « libres », ou degrés de liberté. Les résidus sont en moyenne plus petits que les perturbations, puisque la droite estimée s'ajuste aux données, et l'on montre que \(\mathbb{E}[\text{SCR}]=(n-2)\,\sigma^2\). Diviser par \(n\) sous-estimerait donc \(\sigma^2\) en moyenne, d'un facteur \(\frac{n-2}{n}=\frac{3}{5}\) ici : on obtiendrait \(3{,}6/5=0{,}72\) au lieu de \(1{,}2\).""",
   r"""(a) The residual sum of squares is \(\text{SCR}=(-0{,}4)^2+0{,}8^2+(-1)^2+1{,}2^2+(-0{,}6)^2=0{,}16+0{,}64+1+1{,}44+0{,}36=3{,}6\). The unbiased estimator divides this sum by the number of degrees of freedom, \(n-2=3\):
\[\widehat{\sigma^2}=\dfrac{\text{SCR}}{n-2}=\dfrac{3{,}6}{3}=1{,}2\]
(b) Two parameters, \(a\) and \(b\), have been estimated from the same data. The residuals therefore satisfy two relations: their sum is zero, and they are orthogonal to \(\textbf{X}\). Knowing three residuals, the other two could be recovered: only \(n-2\) “free” residuals, or degrees of freedom, remain. Residuals are on average smaller than disturbances, since the estimated line fits the data, and one shows that \(\mathbb{E}[\text{SCR}]=(n-2)\,\sigma^2\). Dividing by \(n\) would therefore underestimate \(\sigma^2\) on average, by a factor \(\frac{n-2}{n}=\frac{3}{5}\) here: we would get \(3{,}6/5=0{,}72\) instead of \(1{,}2\).""")

co('2.5.2', 0, '(a) On a',
   r"""(a) On remplace \(\sigma^2\) par son estimation \(\widehat{\sigma^2}=1{,}2\) dans les formules de variance des estimateurs, avec \(\sum(X_i-3)^2=10\) et \(\overline{\textbf{X}^2}=11\) :
\[\widehat{\textbf{Var}}(\widehat{b})=\dfrac{1{,}2}{10}=0{,}12\qquad\widehat{\textbf{Var}}(\widehat{a})=\dfrac{1{,}2\times 11}{10}=1{,}32\]
L'erreur-type est la racine carrée de la variance estimée : \(\sqrt{0{,}12}\approx 0{,}346\) pour la pente et \(\sqrt{1{,}32}\approx 1{,}149\) pour la constante.

(b) Le rapport de l'estimation à son erreur-type vaut \(0{,}8/0{,}346\approx 2{,}31\) : la pente estimée ne représente qu'un peu plus de deux erreurs-types. Avec seulement cinq observations, l'effet de \(X\) est estimé de façon imprécise, et une pente nulle n'est pas très éloignée de l'estimation, à l'échelle de l'erreur-type. Le chapitre 5 dira si elle est significativement différente de 0, en comparant ce rapport à un quantile de la loi de Student.""",
   r"""(a) The variance \(\sigma^2\) is replaced with its estimate \(\widehat{\sigma^2}=1{,}2\) in the variance formulas of the estimators, with \(\sum(X_i-3)^2=10\) and \(\overline{\textbf{X}^2}=11\):
\[\widehat{\textbf{Var}}(\widehat{b})=\dfrac{1{,}2}{10}=0{,}12\qquad\widehat{\textbf{Var}}(\widehat{a})=\dfrac{1{,}2\times 11}{10}=1{,}32\]
The standard error is the square root of the estimated variance: \(\sqrt{0{,}12}\approx 0{,}346\) for the slope and \(\sqrt{1{,}32}\approx 1{,}149\) for the constant.

(b) The ratio of the estimate to its standard error is \(0{,}8/0{,}346\approx 2{,}31\): the estimated slope represents only a little more than two standard errors. With only five observations, the effect of \(X\) is estimated imprecisely, and a zero slope is not very far from the estimate, on the scale of the standard error. Chapter 5 will say whether it is significantly different from 0, by comparing this ratio with a quantile of the Student distribution.""")

co('2.6.3', 0, '(a) Modèle',
   r"""(a) Dans un modèle log-niveau, une hausse d'une unité de \(X\) fait varier \(\ln(Y)\) de \(0{,}05\). Comme \(\ln(Y')-\ln(Y)=\ln(Y'/Y)\) et que \(\ln(1+t)\approx t\) pour \(t\) petit, la variation relative de \(Y\) est d'environ \(0{,}05\), soit 5 %. Une année d'études supplémentaire s'accompagne donc d'un salaire plus élevé d'environ 5 %. Le calcul exact donne \(\mathrm{e}^{0{,}05}-1\approx 5{,}1\) %.

(b) Dans un modèle niveau-log, une hausse de 1 % de \(X\) fait varier \(\ln(X)\) d'environ \(0{,}01\), donc \(Y\) d'environ \(4\times 0{,}01=0{,}04\) point. Un doublement du revenu, qui augmente \(\ln(X)\) de \(\ln 2\approx 0{,}69\), augmenterait le score d'environ \(4\times 0{,}69\approx 2{,}8\) points : l'effet d'un même gain de revenu en euros est d'autant plus faible que le revenu est élevé.

(c) Dans un modèle log-log, la pente est une élasticité : elle rapporte une variation relative de \(Y\) à une variation relative de \(X\). Une hausse de 1 % des heures travaillées s'accompagne d'une hausse d'environ \(0{,}8\) % de la production. L'élasticité étant inférieure à 1, la production par heure diminue quand les heures augmentent : les rendements du travail sont décroissants.""",
   r"""(a) In a log-level model, a one-unit rise in \(X\) changes \(\ln(Y)\) by \(0{,}05\). Since \(\ln(Y')-\ln(Y)=\ln(Y'/Y)\) and \(\ln(1+t)\approx t\) for small \(t\), the relative change in \(Y\) is about \(0{,}05\), that is 5%. One more year of education therefore goes with a wage about 5% higher. The exact computation gives \(\mathrm{e}^{0{,}05}-1\approx 5{,}1\)%.

(b) In a level-log model, a 1% rise in \(X\) changes \(\ln(X)\) by about \(0{,}01\), hence \(Y\) by about \(4\times 0{,}01=0{,}04\) point. A doubling of income, which increases \(\ln(X)\) by \(\ln 2\approx 0{,}69\), would increase the score by about \(4\times 0{,}69\approx 2{,}8\) points: the effect of the same income gain in euros is all the smaller as income is high.

(c) In a log-log model, the slope is an elasticity: it relates a relative change in \(Y\) to a relative change in \(X\). A 1% rise in hours worked goes with a rise of about \(0{,}8\)% in production. The elasticity being below 1, output per hour decreases as hours increase: returns to labour are diminishing.""")

co('2.6.4', 1, '(a) On a',
   r"""(a) La courbe logistique s'écrit \(y(t)=\dfrac{a}{1+\mathrm{e}^{-(b+ct)}}\). En isolant l'exponentielle, \(1+\mathrm{e}^{-(b+ct)}=\frac{a}{y(t)}\), d'où \(\mathrm{e}^{-(b+ct)}=\frac{a-y(t)}{y(t)}\), puis, en passant au logarithme et en changeant de signe :
\[z(t)=\ln\left(\dfrac{y(t)}{a-y(t)}\right)=b+ct\]
La variable transformée \(z\) est une fonction affine du temps : on peut estimer \(b\) et \(c\) par les moindres carrés ordinaires en régressant \(z\) sur \(t\).

(b) Avec deux observations, la droite passe exactement par les deux points. En \(t=0\), \(z(0)=\ln\frac{10}{90}=-\ln 9\approx -2{,}197\), et \(z(0)=b\), d'où \(b\approx -2{,}197\). En \(t=10\), \(z(10)=\ln\frac{50}{50}=\ln 1=0\), et \(z(10)=b+10c\), d'où \(c=-\frac{b}{10}=\frac{\ln 9}{10}\approx 0{,}220\). En \(t=20\), \(z(20)=b+20c=-\ln 9+2\ln 9=\ln 9\). On revient au taux d'équipement en inversant la transformation, \(y=\frac{a}{1+\mathrm{e}^{-z}}\) :
\[y(20)=\dfrac{100}{1+\mathrm{e}^{-\ln 9}}=\dfrac{100}{1+1/9}=\dfrac{100}{10/9}=90\]
Le taux d'équipement atteindrait 90 %. La courbe est symétrique autour de \(t=10\), où le taux vaut la moitié du niveau de saturation : 10 % dix ans avant ce point correspond à 90 % dix ans après.""",
   r"""(a) The logistic curve reads \(y(t)=\dfrac{a}{1+\mathrm{e}^{-(b+ct)}}\). Isolating the exponential, \(1+\mathrm{e}^{-(b+ct)}=\frac{a}{y(t)}\), hence \(\mathrm{e}^{-(b+ct)}=\frac{a-y(t)}{y(t)}\), then, taking logarithms and changing sign:
\[z(t)=\ln\left(\dfrac{y(t)}{a-y(t)}\right)=b+ct\]
The transformed variable \(z\) is an affine function of time: \(b\) and \(c\) can be estimated by ordinary least squares by regressing \(z\) on \(t\).

(b) With two observations, the line goes exactly through both points. At \(t=0\), \(z(0)=\ln\frac{10}{90}=-\ln 9\approx -2{,}197\), and \(z(0)=b\), hence \(b\approx -2{,}197\). At \(t=10\), \(z(10)=\ln\frac{50}{50}=\ln 1=0\), and \(z(10)=b+10c\), hence \(c=-\frac{b}{10}=\frac{\ln 9}{10}\approx 0{,}220\). At \(t=20\), \(z(20)=b+20c=-\ln 9+2\ln 9=\ln 9\). We return to the equipment rate by inverting the transformation, \(y=\frac{a}{1+\mathrm{e}^{-z}}\):
\[y(20)=\dfrac{100}{1+\mathrm{e}^{-\ln 9}}=\dfrac{100}{1+1/9}=\dfrac{100}{10/9}=90\]
The equipment rate would reach 90%. The curve is symmetric around \(t=10\), where the rate is half the saturation level: 10% ten years before this point corresponds to 90% ten years after.""")

co('3.1.2', 0, '(a) Le modèle',
   r"""(a) On empile les quatre équations \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) les unes sous les autres. Chaque ligne de \(\textbf{X}\) contient les régresseurs d'une observation, précédés d'un 1 qui multiplie la constante :
\[\begin{pmatrix}1\\3\\4\\8\end{pmatrix}=\begin{pmatrix}1&-1&-1\\1&1&-1\\1&-1&1\\1&1&1\end{pmatrix}\begin{pmatrix}b_0\\b_1\\b_2\end{pmatrix}+\begin{pmatrix}u_1\\u_2\\u_3\\u_4\end{pmatrix}\]
Le modèle s'écrit donc \(\textbf{Y}=\textbf{Xb}+\textbf{u}\), avec \(\textbf{X}\) de dimension \((4,3)\), quatre observations et trois coefficients, \(\textbf{b}=(b_0,b_1,b_2)^T\) de dimension \((3,1)\) et \(\textbf{u}\) de dimension \((4,1)\). Le produit \(\textbf{Xb}\) est bien de dimension \((4,1)\), comme \(\textbf{Y}\).

(b) L'espérance d'un vecteur aléatoire est le vecteur des espérances : l'absence d'erreur en moyenne, \(\mathbb{E}[u_i]=0\) pour tout \(i\), s'écrit \(\mathbb{E}[\textbf{u}]=\textbf{0}\). La matrice \(\textbf{Var}(\textbf{u})\) porte les variances \(\textbf{Var}(u_i)\) sur sa diagonale et les covariances \(\textbf{Cov}(u_i,u_j)\) en dehors. L'homoscédasticité impose que tous les termes diagonaux soient égaux à \(\sigma^2\) ; l'absence de corrélation entre les erreurs impose que tous les termes hors de la diagonale soient nuls. Les deux hypothèses se résument donc en une seule égalité :
\[\textbf{Var}(\textbf{u})=\sigma^2\textbf{I}_4=\begin{pmatrix}\sigma^2&0&0&0\\0&\sigma^2&0&0\\0&0&\sigma^2&0\\0&0&0&\sigma^2\end{pmatrix}\]""",
   r"""(a) The four equations \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) are stacked one under the other. Each row of \(\textbf{X}\) contains the regressors of one observation, preceded by a 1 that multiplies the constant:
\[\begin{pmatrix}1\\3\\4\\8\end{pmatrix}=\begin{pmatrix}1&-1&-1\\1&1&-1\\1&-1&1\\1&1&1\end{pmatrix}\begin{pmatrix}b_0\\b_1\\b_2\end{pmatrix}+\begin{pmatrix}u_1\\u_2\\u_3\\u_4\end{pmatrix}\]
The model therefore reads \(\textbf{Y}=\textbf{Xb}+\textbf{u}\), with \(\textbf{X}\) of dimension \((4,3)\), four observations and three coefficients, \(\textbf{b}=(b_0,b_1,b_2)^T\) of dimension \((3,1)\) and \(\textbf{u}\) of dimension \((4,1)\). The product \(\textbf{Xb}\) is indeed of dimension \((4,1)\), like \(\textbf{Y}\).

(b) The expectation of a random vector is the vector of expectations: zero mean error, \(\mathbb{E}[u_i]=0\) for every \(i\), reads \(\mathbb{E}[\textbf{u}]=\textbf{0}\). The matrix \(\textbf{Var}(\textbf{u})\) carries the variances \(\textbf{Var}(u_i)\) on its diagonal and the covariances \(\textbf{Cov}(u_i,u_j)\) elsewhere. Homoscedasticity requires all diagonal entries to equal \(\sigma^2\); the absence of correlation between errors requires all off-diagonal entries to be zero. The two assumptions therefore sum up in a single equality:
\[\textbf{Var}(\textbf{u})=\sigma^2\textbf{I}_4=\begin{pmatrix}\sigma^2&0&0&0\\0&\sigma^2&0&0\\0&0&\sigma^2&0\\0&0&0&\sigma^2\end{pmatrix}\]""")

co('3.3.1', 0, '(a) La matrice',
   r"""(a) La matrice \(\textbf{X}\) étant non aléatoire, la matrice \((\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\) l'est aussi : elle sort de l'espérance, comme une constante. Par linéarité de l'espérance :
\[\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\,\mathbb{E}[\textbf{u}]=\textbf{b}+(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{0}=\textbf{b}\]
L'estimateur est sans biais : chacun de ses coefficients a pour espérance le vrai coefficient correspondant.

(b) Si \(\mathbb{E}[u_i]=c\) pour tout \(i\), alors \(\mathbb{E}[\textbf{u}]=c\,\textbf{1}\). Le modèle ayant une constante, \(\textbf{1}\) est la première colonne de \(\textbf{X}\) : \(\textbf{1}=\textbf{X}\textbf{e}_1\), avec \(\textbf{e}_1=(1,0,\ldots,0)^T\), puisque multiplier une matrice par \(\textbf{e}_1\) en extrait la première colonne. Il vient :
\[\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+c\,(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{X}\textbf{e}_1=\textbf{b}+c\,\textbf{e}_1\]
Seule la première coordonnée est modifiée : \(\mathbb{E}[\widehat{b}_0]=b_0+c\), et les pentes restent sans biais. Une erreur moyenne constante est absorbée par la constante, qui devient \(b_0+c\) : c'est pourquoi l'hypothèse \(\mathbb{E}[u_i]=0\) n'est pas restrictive dans un modèle avec constante, du moment que l'on n'interprète pas celle-ci.""",
   r"""(a) The matrix \(\textbf{X}\) being non-random, so is the matrix \((\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\): it comes out of the expectation, like a constant. By linearity of expectation:
\[\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\,\mathbb{E}[\textbf{u}]=\textbf{b}+(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{0}=\textbf{b}\]
The estimator is unbiased: each of its coefficients has the corresponding true coefficient as expectation.

(b) If \(\mathbb{E}[u_i]=c\) for every \(i\), then \(\mathbb{E}[\textbf{u}]=c\,\textbf{1}\). The model having a constant, \(\textbf{1}\) is the first column of \(\textbf{X}\): \(\textbf{1}=\textbf{X}\textbf{e}_1\), with \(\textbf{e}_1=(1,0,\ldots,0)^T\), since multiplying a matrix by \(\textbf{e}_1\) extracts its first column. We get:
\[\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+c\,(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{X}\textbf{e}_1=\textbf{b}+c\,\textbf{e}_1\]
Only the first coordinate is changed: \(\mathbb{E}[\widehat{b}_0]=b_0+c\), and the slopes remain unbiased. A constant mean error is absorbed by the constant, which becomes \(b_0+c\): this is why the assumption \(\mathbb{E}[u_i]=0\) is not restrictive in a model with a constant, as long as the latter is not interpreted.""")

co('3.5.1', 0, '(a) On a',
   r"""(a) Les perturbations étant non corrélées, la matrice \(\textbf{Var}(\textbf{u})\) est diagonale, et son \(i\)-ème terme diagonal vaut \(\textbf{Var}(u_i)=\sigma^2X_i^2\). En mettant \(\sigma^2\) en facteur, on obtient \(\boldsymbol{\Omega}=\text{diag}(X_1^2,\ldots,X_n^2)\), matrice diagonale dont les termes diagonaux sont les carrés des \(X_i\).

(b) Les \(X_i\) étant strictement positifs, on peut diviser l'équation par \(X_i\) :
\[\dfrac{Y_i}{X_i}=b+\dfrac{u_i}{X_i}\]
La nouvelle perturbation \(u_i/X_i\) est centrée, et sa variance vaut \(\textbf{Var}(u_i)/X_i^2=\sigma^2X_i^2/X_i^2=\sigma^2\), la même pour toutes les observations ; les nouvelles perturbations restent non corrélées. Le modèle transformé vérifie donc les hypothèses de Gauss-Markov, avec pour variable expliquée \(Y_i/X_i\) et pour seul paramètre la constante \(b\). Or l'estimateur des moindres carrés d'une constante seule est la moyenne de la variable expliquée, qui minimise la somme des carrés des écarts :
\[\widehat{b}_{\text{MCG}}=\dfrac{1}{n}\sum_{i=1}^{n}\dfrac{Y_i}{X_i}\]
C'est l'estimateur des moindres carrés généralisés. Diviser par \(X_i\) revient à pondérer chaque observation par \(1/X_i^2\) dans la somme des carrés : les observations les plus bruitées, celles où \(X_i\) est grand, reçoivent le moins de poids.""",
   r"""(a) The disturbances being uncorrelated, the matrix \(\textbf{Var}(\textbf{u})\) is diagonal, and its \(i\)-th diagonal entry is \(\textbf{Var}(u_i)=\sigma^2X_i^2\). Factoring out \(\sigma^2\), we get \(\boldsymbol{\Omega}=\text{diag}(X_1^2,\ldots,X_n^2)\), the diagonal matrix whose diagonal entries are the squares of the \(X_i\).

(b) The \(X_i\) being strictly positive, the equation can be divided by \(X_i\):
\[\dfrac{Y_i}{X_i}=b+\dfrac{u_i}{X_i}\]
The new disturbance \(u_i/X_i\) has zero mean, and its variance is \(\textbf{Var}(u_i)/X_i^2=\sigma^2X_i^2/X_i^2=\sigma^2\), the same for all observations; the new disturbances remain uncorrelated. The transformed model therefore satisfies the Gauss-Markov assumptions, with \(Y_i/X_i\) as explained variable and the constant \(b\) as only parameter. Now the least squares estimator of a constant alone is the mean of the explained variable, which minimises the sum of squared deviations:
\[\widehat{b}_{\text{MCG}}=\dfrac{1}{n}\sum_{i=1}^{n}\dfrac{Y_i}{X_i}\]
This is the generalised least squares estimator. Dividing by \(X_i\) amounts to weighting each observation by \(1/X_i^2\) in the sum of squares: the noisiest observations, those where \(X_i\) is large, receive the least weight.""")

co('3.5.3', 0, '(a) On a',
   r"""(a) Le processus étant stationnaire, \(u_t\) et \(u_{t-1}\) ont la même variance, notée \(\gamma_0\). Comme \(v_t\) est non corrélé à \(u_{t-1}\), qui ne dépend que des chocs passés, la variance de \(u_t=0{,}5\,u_{t-1}+v_t\) est la somme des variances des deux termes :
\[\gamma_0=0{,}5^2\,\gamma_0+0{,}75\qquad\text{d'où}\qquad\gamma_0=\dfrac{0{,}75}{1-0{,}25}=1\]
Pour la covariance d'ordre 1, on remplace \(u_t\) par son expression : \(\textbf{Cov}(u_t,u_{t-1})=\textbf{Cov}(0{,}5\,u_{t-1}+v_t,u_{t-1})=0{,}5\,\textbf{Var}(u_{t-1})+0=0{,}5\). De même, \(\textbf{Cov}(u_t,u_{t-2})=0{,}5\,\textbf{Cov}(u_{t-1},u_{t-2})=0{,}5\times 0{,}5=0{,}25\). Plus généralement, \(\textbf{Cov}(u_t,u_{t-j})=0{,}5^j\) : la dépendance décroît géométriquement avec l'écart entre les dates.

(b) Le terme de la ligne \(i\) et de la colonne \(j\) est \(\textbf{Cov}(u_i,u_j)=0{,}5^{|i-j|}\), d'où :
\[\textbf{Var}\begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}=\begin{pmatrix}1&0{,}5&0{,}25\\0{,}5&1&0{,}5\\0{,}25&0{,}5&1\end{pmatrix}\]
Les termes diagonaux sont tous égaux à 1 : les perturbations restent homoscédastiques. Mais les termes hors de la diagonale sont non nuls : l'hypothèse d'absence de corrélation entre les erreurs est violée. Les MCO restent sans biais, mais leurs erreurs-types usuelles sont fausses, et les moindres carrés généralisés sont plus efficaces.""",
   r"""(a) The process being stationary, \(u_t\) and \(u_{t-1}\) have the same variance, denoted \(\gamma_0\). Since \(v_t\) is uncorrelated with \(u_{t-1}\), which depends only on past shocks, the variance of \(u_t=0{,}5\,u_{t-1}+v_t\) is the sum of the variances of the two terms:
\[\gamma_0=0{,}5^2\,\gamma_0+0{,}75\qquad\text{d'où}\qquad\gamma_0=\dfrac{0{,}75}{1-0{,}25}=1\]
For the first-order covariance, \(u_t\) is replaced with its expression: \(\textbf{Cov}(u_t,u_{t-1})=\textbf{Cov}(0{,}5\,u_{t-1}+v_t,u_{t-1})=0{,}5\,\textbf{Var}(u_{t-1})+0=0{,}5\). Likewise, \(\textbf{Cov}(u_t,u_{t-2})=0{,}5\,\textbf{Cov}(u_{t-1},u_{t-2})=0{,}5\times 0{,}5=0{,}25\). More generally, \(\textbf{Cov}(u_t,u_{t-j})=0{,}5^j\): dependence decreases geometrically with the gap between dates.

(b) The entry in row \(i\) and column \(j\) is \(\textbf{Cov}(u_i,u_j)=0{,}5^{|i-j|}\), hence:
\[\textbf{Var}\begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}=\begin{pmatrix}1&0{,}5&0{,}25\\0{,}5&1&0{,}5\\0{,}25&0{,}5&1\end{pmatrix}\]
The diagonal entries all equal 1: the disturbances remain homoscedastic. But the off-diagonal entries are nonzero: the assumption of no correlation between errors is violated. OLS remain unbiased, but their usual standard errors are wrong, and generalised least squares are more efficient.""")

co('3.6.2', 0, '(a) La contrainte',
   r"""(a) Les rendements d'échelle sont constants lorsque multiplier \(K\) et \(L\) par \(\lambda\) multiplie \(Y\) par \(\lambda\). Dans le modèle en logarithmes, multiplier \(K\) et \(L\) par \(\lambda\) ajoute \((b_1+b_2)\ln\lambda\) à \(\ln(Y)\), qui doit augmenter de \(\ln\lambda\) : la condition est \(b_1+b_2=1\). Avec \(\textbf{b}=(b_0,b_1,b_2)^T\), la contrainte s'écrit \(0\times b_0+1\times b_1+1\times b_2=1\), soit \(\textbf{R}=(0,1,1)\) et \(\textbf{r}=1\) : il y a une seule contrainte, \(p=1\).

(b) On utilise la contrainte pour éliminer un paramètre, \(b_2=1-b_1\). En remplaçant dans le modèle :
\[\ln(Y_i)=b_0+b_1\ln(K_i)+(1-b_1)\ln(L_i)+u_i\]
On fait passer \(\ln(L_i)\) dans le membre de gauche, et l'on regroupe les termes en \(b_1\) :
\[\ln\left(\dfrac{Y_i}{L_i}\right)=b_0+b_1\ln\left(\dfrac{K_i}{L_i}\right)+u_i\]
C'est un modèle linéaire simple, sans contrainte, que l'on estime par les MCO : on régresse le logarithme de la productivité du travail sur celui de l'intensité capitalistique. On en déduit \(\widehat{b}_2=1-\widehat{b}_1\), et la contrainte est vérifiée par construction. Le résultat coïncide avec l'estimateur des moindres carrés contraints : minimiser la somme des carrés des résidus sous la contrainte, ou minimiser la même somme après avoir éliminé \(b_2\), c'est le même problème.""",
   r"""(a) Returns to scale are constant when multiplying \(K\) and \(L\) by \(\lambda\) multiplies \(Y\) by \(\lambda\). In the log model, multiplying \(K\) and \(L\) by \(\lambda\) adds \((b_1+b_2)\ln\lambda\) to \(\ln(Y)\), which must increase by \(\ln\lambda\): the condition is \(b_1+b_2=1\). With \(\textbf{b}=(b_0,b_1,b_2)^T\), the restriction reads \(0\times b_0+1\times b_1+1\times b_2=1\), that is \(\textbf{R}=(0,1,1)\) and \(\textbf{r}=1\): there is a single restriction, \(p=1\).

(b) The restriction is used to eliminate one parameter, \(b_2=1-b_1\). Substituting into the model:
\[\ln(Y_i)=b_0+b_1\ln(K_i)+(1-b_1)\ln(L_i)+u_i\]
The term \(\ln(L_i)\) is moved to the left-hand side, and the terms in \(b_1\) are grouped:
\[\ln\left(\dfrac{Y_i}{L_i}\right)=b_0+b_1\ln\left(\dfrac{K_i}{L_i}\right)+u_i\]
This is a simple linear model, without restriction, estimated by OLS: the log of labour productivity is regressed on that of capital intensity. We deduce \(\widehat{b}_2=1-\widehat{b}_1\), and the restriction holds by construction. The result coincides with the restricted least squares estimator: minimising the residual sum of squares under the restriction, or minimising the same sum after eliminating \(b_2\), is the same problem.""")

co('3.7.4', 0, '(a) Avec',
   r"""(a) Les deux critères partent du même terme d'ajustement, \(n\ln(\text{SCR}/n)\), auquel ils ajoutent une pénalité qui croît avec le nombre de paramètres. Pour le modèle A, \(\text{SCR}/n=200/50=4\) et \(50\ln 4\approx 50\times 1{,}386=69{,}3\) ; pour le modèle B, \(\text{SCR}/n=190/50=3{,}8\) et \(50\ln 3{,}8\approx 50\times 1{,}335=66{,}8\). L'AIC ajoute \(2K\), le BIC ajoute \(K\ln(n)\), avec \(\ln 50\approx 3{,}91\) :
\[\begin{aligned}\text{AIC}_A&\approx 69{,}3+6=75{,}3&\qquad\text{AIC}_B&\approx 66{,}8+10=76{,}8\\\text{BIC}_A&\approx 69{,}3+3\times 3{,}91=81{,}1&\qquad\text{BIC}_B&\approx 66{,}8+5\times 3{,}91=86{,}3\end{aligned}\]
(b) On retient le modèle dont le critère est le plus faible : les deux critères désignent le modèle A. Les deux paramètres supplémentaires de B réduisent le terme d'ajustement d'environ \(2{,}6\), mais coûtent 4 points de pénalité pour l'AIC et environ \(7{,}8\) pour le BIC. Le BIC, qui pénalise davantage chaque paramètre dès que \(\ln(n)>2\), c'est-à-dire dès que \(n\geq 8\), favorise plus nettement encore le modèle le plus simple.""",
   r"""(a) Both criteria start from the same fit term, \(n\ln(\text{SCR}/n)\), to which they add a penalty that grows with the number of parameters. For model A, \(\text{SCR}/n=200/50=4\) and \(50\ln 4\approx 50\times 1{,}386=69{,}3\); for model B, \(\text{SCR}/n=190/50=3{,}8\) and \(50\ln 3{,}8\approx 50\times 1{,}335=66{,}8\). The AIC adds \(2K\), the BIC adds \(K\ln(n)\), with \(\ln 50\approx 3{,}91\):
\[\begin{aligned}\text{AIC}_A&\approx 69{,}3+6=75{,}3&\qquad\text{AIC}_B&\approx 66{,}8+10=76{,}8\\\text{BIC}_A&\approx 69{,}3+3\times 3{,}91=81{,}1&\qquad\text{BIC}_B&\approx 66{,}8+5\times 3{,}91=86{,}3\end{aligned}\]
(b) The model with the lowest criterion is retained: both criteria point to model A. The two additional parameters of B reduce the fit term by about \(2{,}6\), but cost 4 points of penalty for the AIC and about \(7{,}8\) for the BIC. The BIC, which penalises each parameter more as soon as \(\ln(n)>2\), that is as soon as \(n\geq 8\), favours the simplest model even more clearly.""")

co('3.8.1', 0, '(a) Pour les',
   r"""(a) On remplace l'indicatrice par ses deux valeurs possibles. Pour les femmes, \(H=0\) : les termes \(200H\) et \(20E\times H\) s'annulent, d'où \(\widehat{Y}=1\,200+50E\). Pour les hommes, \(H=1\) : on ajoute 200 à la constante et 20 à la pente, d'où \(\widehat{Y}=(1\,200+200)+(50+20)E=1\,400+70E\). L'indicatrice décale la constante, et le terme d'interaction modifie la pente : chaque année d'expérience rapporte 50 euros aux femmes et 70 euros aux hommes, soit 20 euros de plus.

(b) Avec \(E=10\), le salaire estimé vaut \(1\,200+50\times 10=1\,700\) euros pour une femme et \(1\,400+70\times 10=2\,100\) euros pour un homme. L'écart vaut \(2\,100-1\,700=400\) euros par mois, soit \(200+20\times 10\) : 200 euros d'écart au départ, et 20 euros de plus par année d'expérience. L'écart n'est donc pas constant : il vaut 200 euros pour un débutant et 600 euros après vingt ans d'expérience.""",
   r"""(a) The indicator is replaced by its two possible values. For women, \(H=0\): the terms \(200H\) and \(20E\times H\) vanish, hence \(\widehat{Y}=1\,200+50E\). For men, \(H=1\): 200 is added to the constant and 20 to the slope, hence \(\widehat{Y}=(1\,200+200)+(50+20)E=1\,400+70E\). The indicator shifts the constant, and the interaction term changes the slope: each year of experience brings 50 euros to women and 70 euros to men, that is 20 euros more.

(b) With \(E=10\), the estimated wage is \(1\,200+50\times 10=1\,700\) euros for a woman and \(1\,400+70\times 10=2\,100\) euros for a man. The gap is \(2\,100-1\,700=400\) euros per month, that is \(200+20\times 10\): a 200-euro gap at the start, and 20 euros more per year of experience. The gap is therefore not constant: it is 200 euros for a beginner and 600 euros after twenty years of experience.""")

co('3.8.2', 0, '(a) On a',
   r"""(a) On calcule l'évolution du taux d'emploi dans chaque région : \(66-60=6\) points dans la région traitée, \(61-58=3\) points dans la région témoin. La région témoin indique l'évolution qu'aurait connue la région traitée sans la politique ; l'effet de la politique est l'écart entre les deux évolutions, \((66-60)-(61-58)=6-3=3\) points de pourcentage. Une simple comparaison avant-après dans la région traitée, 6 points, attribuerait à la politique l'amélioration générale de la conjoncture, mesurée par les 3 points de la région témoin.

(b) On régresse le taux d'emploi sur l'indicatrice \(T_i\) du groupe traité, l'indicatrice \(P_t\) de la période d'après la réforme et leur produit :
\[Y_{i,t}=b_0+b_1T_i+b_2P_t+b_3T_iP_t+u_{i,t}\]
Les quatre moyennes se lisent sur les coefficients : \(b_0=58\) pour le témoin avant, \(b_0+b_2=61\) pour le témoin après, \(b_0+b_1=60\) pour le traité avant, et \(b_0+b_1+b_2+b_3=66\) pour le traité après. On en déduit \(b_2=3\), \(b_1=2\) et \(b_3=66-58-2-3=3\) : le coefficient de l'interaction est l'estimateur en double différence. L'hypothèse identifiante est celle des tendances parallèles : sans la politique, l'emploi aurait évolué de la même façon dans les deux régions.""",
   r"""(a) The change in the employment rate is computed in each region: \(66-60=6\) points in the treated region, \(61-58=3\) points in the control region. The control region indicates the change the treated region would have experienced without the policy; the effect of the policy is the gap between the two changes, \((66-60)-(61-58)=6-3=3\) percentage points. A simple before-after comparison in the treated region, 6 points, would attribute to the policy the general improvement in economic conditions, measured by the 3 points of the control region.

(b) The employment rate is regressed on the indicator \(T_i\) of the treated group, the indicator \(P_t\) of the post-reform period and their product:
\[Y_{i,t}=b_0+b_1T_i+b_2P_t+b_3T_iP_t+u_{i,t}\]
The four means are read from the coefficients: \(b_0=58\) for the control before, \(b_0+b_2=61\) for the control after, \(b_0+b_1=60\) for the treated before, and \(b_0+b_1+b_2+b_3=66\) for the treated after. We deduce \(b_2=3\), \(b_1=2\) and \(b_3=66-58-2-3=3\): the coefficient of the interaction is the difference-in-differences estimator. The identifying assumption is that of parallel trends: without the policy, employment would have evolved in the same way in both regions.""")

co('3.8.4', 0, '(a) On a',
   r"""(a) L'événement \([Y_i=1]\) est l'événement \([Y_i^*>0]\), c'est-à-dire \([\textbf{x}_i^T\textbf{b}+u_i>0]=[u_i>-\textbf{x}_i^T\textbf{b}]\). La probabilité qu'une variable dépasse un seuil est le complément à 1 de sa fonction de répartition en ce seuil :
\[\mathbb{P}(Y_i=1)=\mathbb{P}(u_i>-\textbf{x}_i^T\textbf{b})=1-F(-\textbf{x}_i^T\textbf{b})\]
La loi de \(u_i\) étant symétrique, \(\mathbb{P}(u_i>-z)=\mathbb{P}(u_i<z)\) pour tout réel \(z\), soit \(1-F(-z)=F(z)\). Avec \(z=\textbf{x}_i^T\textbf{b}\), on obtient \(\mathbb{P}(Y_i=1)=F(\textbf{x}_i^T\textbf{b})\).

(b) Le principal défaut du modèle de probabilité linéaire est de prédire des probabilités \(\textbf{x}_i^T\widehat{\textbf{b}}\) qui peuvent sortir de \([0,1]\). Ici, la probabilité prédite est \(F(\textbf{x}_i^T\widehat{\textbf{b}})\), et une fonction de répartition prend ses valeurs dans \([0,1]\) : les probabilités prédites sont toujours comprises entre 0 et 1, quel que soit \(\textbf{x}_i\). Avec \(F=\Lambda\), fonction de répartition de la loi logistique, on obtient le logit ; avec \(F=\Phi\), celle de la loi normale centrée réduite, le probit.""",
   r"""(a) The event \([Y_i=1]\) is the event \([Y_i^*>0]\), that is \([\textbf{x}_i^T\textbf{b}+u_i>0]=[u_i>-\textbf{x}_i^T\textbf{b}]\). The probability that a variable exceeds a threshold is one minus its distribution function at this threshold:
\[\mathbb{P}(Y_i=1)=\mathbb{P}(u_i>-\textbf{x}_i^T\textbf{b})=1-F(-\textbf{x}_i^T\textbf{b})\]
The distribution of \(u_i\) being symmetric, \(\mathbb{P}(u_i>-z)=\mathbb{P}(u_i<z)\) for every real \(z\), that is \(1-F(-z)=F(z)\). With \(z=\textbf{x}_i^T\textbf{b}\), we get \(\mathbb{P}(Y_i=1)=F(\textbf{x}_i^T\textbf{b})\).

(b) The main flaw of the linear probability model is to predict probabilities \(\textbf{x}_i^T\widehat{\textbf{b}}\) that can fall outside \([0,1]\). Here, the predicted probability is \(F(\textbf{x}_i^T\widehat{\textbf{b}})\), and a distribution function takes its values in \([0,1]\): predicted probabilities always lie between 0 and 1, whatever \(\textbf{x}_i\). With \(F=\Lambda\), the distribution function of the logistic distribution, we get the logit; with \(F=\Phi\), that of the standard normal distribution, the probit.""")

co('3.9.1', 0, '(a) Pour',
   r"""(a) On calcule d'abord l'indice, puis on lui applique la fonction logistique. Pour \(X=2\), l'indice vaut \(-1+0{,}5\times 2=0\), et \(\Lambda(0)=\frac{1}{1+\mathrm{e}^{0}}=\frac{1}{2}=0{,}5\). Pour \(X=4\), l'indice vaut \(-1+0{,}5\times 4=1\), et \(\Lambda(1)=\frac{1}{1+\mathrm{e}^{-1}}\approx\frac{1}{1+0{,}368}\approx 0{,}731\). Passer de \(X=2\) à \(X=4\) augmente la probabilité d'environ 23 points.

(b) La cote est le rapport \(\frac{p}{1-p}\) de la probabilité de l'événement à celle de son contraire. Dans un logit, \(p=\frac{1}{1+\mathrm{e}^{-z}}\) et \(1-p=\frac{\mathrm{e}^{-z}}{1+\mathrm{e}^{-z}}\), d'où \(\frac{p}{1-p}=\mathrm{e}^{z}\) et \(\ln\frac{p}{1-p}=z=-1+0{,}5X\). Une unité supplémentaire de \(X\) ajoute \(0{,}5\) au logarithme de la cote, donc multiplie la cote par \(\mathrm{e}^{0{,}5}\approx 1{,}65\) : c'est le rapport de cotes, qui correspond à une hausse de 65 % de la cote. On le vérifie sur la question (a) : la cote vaut \(0{,}5/0{,}5=1\) pour \(X=2\) et \(0{,}731/0{,}269\approx 2{,}72=\mathrm{e}^{1}\) pour \(X=4\), soit deux multiplications par \(1{,}65\). Le coefficient ne se lit pas directement comme un effet sur la probabilité, qui dépend du point de départ.""",
   r"""(a) The index is computed first, then the logistic function is applied to it. For \(X=2\), the index is \(-1+0{,}5\times 2=0\), and \(\Lambda(0)=\frac{1}{1+\mathrm{e}^{0}}=\frac{1}{2}=0{,}5\). For \(X=4\), the index is \(-1+0{,}5\times 4=1\), and \(\Lambda(1)=\frac{1}{1+\mathrm{e}^{-1}}\approx\frac{1}{1+0{,}368}\approx 0{,}731\). Moving from \(X=2\) to \(X=4\) increases the probability by about 23 points.

(b) The odds are the ratio \(\frac{p}{1-p}\) of the probability of the event to that of its complement. In a logit, \(p=\frac{1}{1+\mathrm{e}^{-z}}\) and \(1-p=\frac{\mathrm{e}^{-z}}{1+\mathrm{e}^{-z}}\), hence \(\frac{p}{1-p}=\mathrm{e}^{z}\) and \(\ln\frac{p}{1-p}=z=-1+0{,}5X\). One more unit of \(X\) adds \(0{,}5\) to the log-odds, hence multiplies the odds by \(\mathrm{e}^{0{,}5}\approx 1{,}65\): this is the odds ratio, which corresponds to a 65% rise in the odds. This is checked on question (a): the odds are \(0{,}5/0{,}5=1\) for \(X=2\) and \(0{,}731/0{,}269\approx 2{,}72=\mathrm{e}^{1}\) for \(X=4\), that is two multiplications by \(1{,}65\). The coefficient does not read directly as an effect on the probability, which depends on the starting point.""")

co('3.9.2', 0, '(a) Pour',
   r"""(a) Comme pour le logit, on calcule l'indice, puis on lui applique la fonction de répartition \(\Phi\). Pour \(X=2\), l'indice vaut \(-1+0{,}5\times 2=0\), et \(\Phi(0)=0{,}5\) par symétrie de la loi normale. Pour \(X=4\), l'indice vaut \(-1+0{,}5\times 4=1\), et \(\Phi(1)\approx 0{,}841\).

(b) Les deux modèles transforment l'indice par des fonctions de répartition différentes. Pour qu'ils prédisent les mêmes probabilités, les indices doivent être d'échelles différentes. Autour de la probabilité \(0{,}5\), là où se trouvent la plupart des observations, les deux courbes ont des pentes différentes : la densité logistique vaut \(\Lambda'(0)=\frac{1}{4}=0{,}25\) en 0, et la densité normale \(\frac{1}{\sqrt{2\pi}}\approx 0{,}399\). Pour qu'une même variation de \(X\) produise la même variation de probabilité, l'indice du logit doit varier \(0{,}399/0{,}25\approx 1{,}6\) fois plus que celui du probit : ses coefficients sont environ \(1{,}6\) fois plus grands. Les probabilités prédites par les deux modèles, elles, sont très proches.""",
   r"""(a) As for the logit, the index is computed, then the distribution function \(\Phi\) is applied to it. For \(X=2\), the index is \(-1+0{,}5\times 2=0\), and \(\Phi(0)=0{,}5\) by symmetry of the normal distribution. For \(X=4\), the index is \(-1+0{,}5\times 4=1\), and \(\Phi(1)\approx 0{,}841\).

(b) The two models transform the index with different distribution functions. For them to predict the same probabilities, the indices must be on different scales. Around the probability \(0{,}5\), where most observations lie, the two curves have different slopes: the logistic density is \(\Lambda'(0)=\frac{1}{4}=0{,}25\) at 0, and the normal density \(\frac{1}{\sqrt{2\pi}}\approx 0{,}399\). For the same change in \(X\) to produce the same change in probability, the logit index must change \(0{,}399/0{,}25\approx 1{,}6\) times more than the probit index: its coefficients are about \(1{,}6\) times larger. The probabilities predicted by the two models, for their part, are very close.""")

co('4.1.1', 0, '(a) On remarque',
   r"""(a) La variable \(X\) a pour espérance 10 et pour variance 4, donc pour écart-type 2. La variable centrée réduite \(Z:=\frac{X-10}{2}\) suit la loi normale centrée réduite, et chaque événement sur \(X\) se traduit en un événement sur \(Z\) : \(X\leq 12\) équivaut à \(Z\leq\frac{12-10}{2}=1\), d'où \(\mathbb{P}([X\leq 12])=\Phi(1)\approx 0{,}841\). De même, \(8\leq X\leq 12\) équivaut à \(-1\leq Z\leq 1\). Par symétrie, \(\Phi(-1)=1-\Phi(1)\), d'où :
\[\mathbb{P}([8\leq X\leq 12])=\Phi(1)-\Phi(-1)=2\Phi(1)-1\approx 2\times 0{,}841-1\approx 0{,}68\]
Environ 68 % des valeurs se trouvent à moins d'un écart-type de l'espérance.

(b) Une somme de variables normales indépendantes suit une loi normale : les espérances s'ajoutent, \(10+5=15\), et, grâce à l'indépendance, les variances aussi, \(4+9=13\). Donc \(X+Y\sim\mathcal N(15,13)\). Une transformation affine d'une variable normale suit une loi normale, avec \(\mathbb{E}[2X-3]=2\times 10-3=17\) et \(\textbf{Var}(2X-3)=2^2\times 4=16\) : \(2X-3\sim\mathcal N(17,16)\).

(c) Le théorème central limite dit que la moyenne de \(n\) variables indépendantes de même loi, d'espérance \(\mu\) et de variance \(\sigma^2\), suit approximativement la loi \(\mathcal N(\mu,\sigma^2/n)\) lorsque \(n\) est grand, quelle que soit la loi de départ. Ici, \(\overline{\textbf{X}}_{100}\) suit approximativement la loi \(\mathcal N\left(2,\frac{9}{100}\right)\), d'écart-type \(\sqrt{0{,}09}=0{,}3\). L'événement \(\overline{\textbf{X}}_{100}>2{,}6\) équivaut à \(Z>\frac{2{,}6-2}{0{,}3}=2\), d'où \(\mathbb{P}([\overline{\textbf{X}}_{100}>2{,}6])\approx 1-\Phi(2)\approx 1-0{,}977=0{,}023\).""",
   r"""(a) The variable \(X\) has expectation 10 and variance 4, hence standard deviation 2. The standardised variable \(Z:=\frac{X-10}{2}\) follows the standard normal distribution, and each event on \(X\) translates into an event on \(Z\): \(X\leq 12\) is equivalent to \(Z\leq\frac{12-10}{2}=1\), hence \(\mathbb{P}([X\leq 12])=\Phi(1)\approx 0{,}841\). Likewise, \(8\leq X\leq 12\) is equivalent to \(-1\leq Z\leq 1\). By symmetry, \(\Phi(-1)=1-\Phi(1)\), hence:
\[\mathbb{P}([8\leq X\leq 12])=\Phi(1)-\Phi(-1)=2\Phi(1)-1\approx 2\times 0{,}841-1\approx 0{,}68\]
About 68% of the values lie within one standard deviation of the expectation.

(b) A sum of independent normal variables follows a normal distribution: the expectations add up, \(10+5=15\), and, thanks to independence, so do the variances, \(4+9=13\). Hence \(X+Y\sim\mathcal N(15,13)\). An affine transformation of a normal variable follows a normal distribution, with \(\mathbb{E}[2X-3]=2\times 10-3=17\) and \(\textbf{Var}(2X-3)=2^2\times 4=16\): \(2X-3\sim\mathcal N(17,16)\).

(c) The central limit theorem says that the mean of \(n\) independent variables with the same distribution, with expectation \(\mu\) and variance \(\sigma^2\), approximately follows the \(\mathcal N(\mu,\sigma^2/n)\) distribution when \(n\) is large, whatever the initial distribution. Here, \(\overline{\textbf{X}}_{100}\) approximately follows the \(\mathcal N\left(2,\frac{9}{100}\right)\) distribution, with standard deviation \(\sqrt{0{,}09}=0{,}3\). The event \(\overline{\textbf{X}}_{100}>2{,}6\) is equivalent to \(Z>\frac{2{,}6-2}{0{,}3}=2\), hence \(\mathbb{P}([\overline{\textbf{X}}_{100}>2{,}6])\approx 1-\Phi(2)\approx 1-0{,}977=0{,}023\).""")

co('4.2.5', 0, '(a) On a',
   r"""(a) La prévision ponctuelle s'obtient en remplaçant \(X\) par \(X_0=6\) dans l'équation estimée : \(\widehat{Y}_0=\widehat{a}+\widehat{b}X_0=2{,}6+0{,}8\times 6=7{,}4\).

(b) L'erreur de prévision \(Y_0-\widehat{Y}_0\) a deux sources : l'aléa \(u_0\) de la nouvelle observation, de variance \(\sigma^2\), et l'erreur d'estimation de la droite, d'autant plus grande que \(X_0\) est loin de la moyenne. Avec \(n=5\), \(\overline{\textbf{X}}=3\) et \(\sum(X_i-3)^2=10\), on obtient :
\[\textbf{Var}(Y_0-\widehat{Y}_0)=\sigma^2\left(1+\dfrac{1}{n}+\dfrac{(X_0-\overline{\textbf{X}})^2}{\sum(X_i-\overline{\textbf{X}})^2}\right)=\sigma^2\left(1+0{,}2+\dfrac{9}{10}\right)=2{,}1\,\sigma^2\]
En remplaçant \(\sigma^2\) par \(\widehat{\sigma^2}=1{,}2\), la variance estimée vaut \(2{,}1\times 1{,}2=2{,}52\), et l'erreur-type \(\sqrt{2{,}52}\approx 1{,}587\). L'intervalle de prévision à 95 % est la prévision augmentée ou diminuée du quantile de Student à \(n-2=3\) degrés de liberté multiplié par cette erreur-type : \(7{,}4\pm 3{,}182\times 1{,}587\approx 7{,}4\pm 5{,}05\), soit environ \([2{,}35\,;12{,}45]\). Il est très large, pour trois raisons : l'aléa de la nouvelle observation, qui compte pour 1 dans le facteur \(2{,}1\) ; l'extrapolation hors de l'intervalle des \(X\) observés, qui compte pour \(0{,}9\) ; et le petit nombre de degrés de liberté, qui donne un quantile de \(3{,}182\) au lieu de \(1{,}96\).""",
   r"""(a) The point forecast is obtained by replacing \(X\) with \(X_0=6\) in the estimated equation: \(\widehat{Y}_0=\widehat{a}+\widehat{b}X_0=2{,}6+0{,}8\times 6=7{,}4\).

(b) The forecast error \(Y_0-\widehat{Y}_0\) has two sources: the shock \(u_0\) of the new observation, with variance \(\sigma^2\), and the estimation error of the line, all the larger as \(X_0\) is far from the mean. With \(n=5\), \(\overline{\textbf{X}}=3\) and \(\sum(X_i-3)^2=10\), we get:
\[\textbf{Var}(Y_0-\widehat{Y}_0)=\sigma^2\left(1+\dfrac{1}{n}+\dfrac{(X_0-\overline{\textbf{X}})^2}{\sum(X_i-\overline{\textbf{X}})^2}\right)=\sigma^2\left(1+0{,}2+\dfrac{9}{10}\right)=2{,}1\,\sigma^2\]
Replacing \(\sigma^2\) with \(\widehat{\sigma^2}=1{,}2\), the estimated variance is \(2{,}1\times 1{,}2=2{,}52\), and the standard error \(\sqrt{2{,}52}\approx 1{,}587\). The 95% prediction interval is the forecast plus or minus the Student quantile with \(n-2=3\) degrees of freedom multiplied by this standard error: \(7{,}4\pm 3{,}182\times 1{,}587\approx 7{,}4\pm 5{,}05\), that is about \([2{,}35\,;12{,}45]\). It is very wide, for three reasons: the shock of the new observation, which counts for 1 in the factor \(2{,}1\); the extrapolation outside the range of observed \(X\), which counts for \(0{,}9\); and the small number of degrees of freedom, which gives a quantile of \(3{,}182\) instead of \(1{,}96\).""")

co('4.3.1', 0, '(a) On a',
   r"""(a) La règle de décision compare la statistique aux deux bornes de la table. Si \(\text{DW}<d_L\), on rejette l'absence d'autocorrélation en faveur d'une autocorrélation positive ; si \(d_U<\text{DW}<4-d_U\), on ne la rejette pas ; entre \(d_L\) et \(d_U\), le test ne permet pas de conclure. Ici, \(\text{DW}=1{,}072<d_L=1{,}162\) : on rejette l'hypothèse d'absence d'autocorrélation, et l'on conclut à une autocorrélation positive d'ordre 1 des perturbations.

(b) La statistique s'écrit \(\text{DW}=\sum(\widehat{u}_t-\widehat{u}_{t-1})^2/\sum\widehat{u}_t^2\). En développant le carré, le numérateur est voisin de \(2\sum\widehat{u}_t^2-2\sum\widehat{u}_t\widehat{u}_{t-1}\), d'où \(\text{DW}\approx 2(1-\widehat{\rho})\), où \(\widehat{\rho}\) est l'autocorrélation d'ordre 1 des résidus. On en déduit \(\widehat{\rho}\approx 1-\frac{\text{DW}}{2}=1-0{,}536\approx 0{,}46\) : la perturbation d'une année reporte près de la moitié de sa valeur sur l'année suivante.

(c) Lorsque \(Y_{t-1}\) figure parmi les régresseurs, il est corrélé avec \(u_{t-1}\), donc avec \(u_t\) si les perturbations sont autocorrélées. Les MCO attribuent alors à \(Y_{t-1}\) une partie de l'autocorrélation, et les résidus paraissent moins autocorrélés que les perturbations : la statistique est biaisée vers 2, et le test conclut trop souvent à l'absence d'autocorrélation. On utilise dans ce cas le test de Durbin (1970) ou celui de Breusch-Godfrey.""",
   r"""(a) The decision rule compares the statistic with the two bounds of the table. If \(\text{DW}<d_L\), the absence of autocorrelation is rejected in favour of positive autocorrelation; if \(d_U<\text{DW}<4-d_U\), it is not rejected; between \(d_L\) and \(d_U\), the test is inconclusive. Here, \(\text{DW}=1{,}072<d_L=1{,}162\): the hypothesis of no autocorrelation is rejected, and we conclude to a positive first-order autocorrelation of the disturbances.

(b) The statistic reads \(\text{DW}=\sum(\widehat{u}_t-\widehat{u}_{t-1})^2/\sum\widehat{u}_t^2\). Expanding the square, the numerator is close to \(2\sum\widehat{u}_t^2-2\sum\widehat{u}_t\widehat{u}_{t-1}\), hence \(\text{DW}\approx 2(1-\widehat{\rho})\), where \(\widehat{\rho}\) is the first-order autocorrelation of the residuals. We deduce \(\widehat{\rho}\approx 1-\frac{\text{DW}}{2}=1-0{,}536\approx 0{,}46\): the disturbance of one year carries almost half of its value over to the next year.

(c) When \(Y_{t-1}\) is among the regressors, it is correlated with \(u_{t-1}\), hence with \(u_t\) if the disturbances are autocorrelated. OLS then attribute part of the autocorrelation to \(Y_{t-1}\), and the residuals look less autocorrelated than the disturbances: the statistic is biased towards 2, and the test too often concludes that there is no autocorrelation. In this case, Durbin's test (1970) or the Breusch-Godfrey test is used.""")

co('4.3.2', 0, '(a) On a',
   r"""(a) La statistique de Box-Pierce jusqu'à l'ordre \(K\) vaut \(n\) fois la somme des carrés des autocorrélations empiriques ; celle de Ljung-Box pondère chaque terme par \(\frac{n+2}{n-k}\), ce qui corrige sa tendance à être trop faible dans un petit échantillon :
\[\begin{aligned}\widehat{Q}&=n\left(\widehat{\rho}_1^2+\widehat{\rho}_2^2\right)=100\times(0{,}0625+0{,}01)=7{,}25\\\text{LB}&=n(n+2)\left(\dfrac{\widehat{\rho}_1^2}{n-1}+\dfrac{\widehat{\rho}_2^2}{n-2}\right)=100\times 102\times\left(\dfrac{0{,}0625}{99}+\dfrac{0{,}01}{98}\right)\approx 7{,}48\end{aligned}\]
(b) Sous l'hypothèse nulle d'absence d'autocorrélation jusqu'à l'ordre 2, les deux statistiques suivent approximativement une loi du \(\chi^2\) à 2 degrés de liberté, dont le quantile à 95 % vaut \(5{,}99\). Les deux statistiques le dépassent : on rejette l'absence d'autocorrélation jusqu'à l'ordre 2. Comme celui de Durbin-Watson, ces deux tests ne sont pas valables lorsque la variable expliquée retardée figure parmi les régresseurs. Le test de Breusch-Godfrey, fondé sur une régression auxiliaire des résidus sur les régresseurs et sur les résidus retardés, reste valable dans ce cas, puisque la régression auxiliaire tient compte de la présence de \(Y_{t-1}\).""",
   r"""(a) The Box-Pierce statistic up to order \(K\) is \(n\) times the sum of the squared sample autocorrelations; the Ljung-Box statistic weights each term by \(\frac{n+2}{n-k}\), which corrects its tendency to be too small in a small sample:
\[\begin{aligned}\widehat{Q}&=n\left(\widehat{\rho}_1^2+\widehat{\rho}_2^2\right)=100\times(0{,}0625+0{,}01)=7{,}25\\\text{LB}&=n(n+2)\left(\dfrac{\widehat{\rho}_1^2}{n-1}+\dfrac{\widehat{\rho}_2^2}{n-2}\right)=100\times 102\times\left(\dfrac{0{,}0625}{99}+\dfrac{0{,}01}{98}\right)\approx 7{,}48\end{aligned}\]
(b) Under the null hypothesis of no autocorrelation up to order 2, both statistics approximately follow a \(\chi^2\) distribution with 2 degrees of freedom, whose 95% quantile is \(5{,}99\). Both statistics exceed it: the absence of autocorrelation up to order 2 is rejected. Like the Durbin-Watson test, these two tests are not valid when the lagged explained variable is among the regressors. The Breusch-Godfrey test, based on an auxiliary regression of the residuals on the regressors and on the lagged residuals, remains valid in this case, since the auxiliary regression takes the presence of \(Y_{t-1}\) into account.""")

co('4.4.3', 0, '(a) On régresse',
   r"""(a) Le test de White régresse le carré des résidus sur tous les régresseurs, leurs carrés et leurs produits croisés, afin de détecter une variance liée à n'importe laquelle de ces fonctions. Avec deux régresseurs, la régression auxiliaire s'écrit :
\[\widehat{u}_i^2=c_0+c_1X_{1,i}+c_2X_{2,i}+c_3X_{1,i}^2+c_4X_{2,i}^2+c_5X_{1,i}X_{2,i}+e_i\]
Elle compte 5 variables hors constante : \(k=2\) régresseurs, \(k=2\) carrés et \(\frac{k(k-1)}{2}=1\) produit croisé. La statistique a donc 5 degrés de liberté, autant que de coefficients nuls sous l'hypothèse d'homoscédasticité, \(c_1=\cdots=c_5=0\).

(b) La statistique vaut \(n\) fois le \(R^2\) de la régression auxiliaire : \(\text{W}=60\times 0{,}23=13{,}8\). Sous l'hypothèse d'homoscédasticité, elle suit approximativement une loi du \(\chi^2\) à 5 degrés de liberté. Comme \(13{,}8>11{,}07\), on rejette l'homoscédasticité au niveau de confiance 95 % : la variance des perturbations dépend des régresseurs. Les estimateurs des MCO restent sans biais, mais leurs erreurs-types usuelles sont fausses : on utilisera des erreurs-types robustes, ou les moindres carrés pondérés si l'on connaît la forme de l'hétéroscédasticité.""",
   r"""(a) White's test regresses the squared residuals on all the regressors, their squares and their cross products, in order to detect a variance linked to any of these functions. With two regressors, the auxiliary regression reads:
\[\widehat{u}_i^2=c_0+c_1X_{1,i}+c_2X_{2,i}+c_3X_{1,i}^2+c_4X_{2,i}^2+c_5X_{1,i}X_{2,i}+e_i\]
It has 5 variables besides the constant: \(k=2\) regressors, \(k=2\) squares and \(\frac{k(k-1)}{2}=1\) cross product. The statistic therefore has 5 degrees of freedom, as many as coefficients equal to zero under the homoscedasticity hypothesis, \(c_1=\cdots=c_5=0\).

(b) The statistic is \(n\) times the \(R^2\) of the auxiliary regression: \(\text{W}=60\times 0{,}23=13{,}8\). Under the homoscedasticity hypothesis, it approximately follows a \(\chi^2\) distribution with 5 degrees of freedom. As \(13{,}8>11{,}07\), homoscedasticity is rejected at the 95% confidence level: the variance of the disturbances depends on the regressors. The OLS estimators remain unbiased, but their usual standard errors are wrong: robust standard errors will be used, or weighted least squares if the form of the heteroscedasticity is known.""")

co('4.5.2', 0, '(a) On a',
   r"""(a) Avec deux régresseurs, la matrice des corrélations s'écrit \(\begin{pmatrix}1&0{,}6\\0{,}6&1\end{pmatrix}\), et son déterminant vaut \(D=1\times 1-0{,}6\times 0{,}6=1-0{,}36=0{,}64\). Il vaudrait 1 pour des régresseurs non corrélés, et 0 pour des régresseurs parfaitement corrélés.

(b) Avec \(k=2\) et \(n=50\), le facteur vaut \(n-1-\frac{2k+5}{6}=49-\frac{9}{6}=47{,}5\), et \(\ln 0{,}64\approx -0{,}446\). La statistique vaut donc \(-47{,}5\times(-0{,}446)\approx 21{,}2\). Sous l'hypothèse nulle d'orthogonalité des régresseurs, elle suit une loi du \(\chi^2\) à \(\frac{k(k-1)}{2}=1\) degré de liberté, autant que de corrélations distinctes à tester. Comme \(21{,}2>3{,}84\), on rejette l'orthogonalité : la corrélation entre les régresseurs est significative. Ce résultat est attendu avec 50 observations, et il ne suffit pas à conclure à une multicolinéarité gênante : une corrélation de \(0{,}6\) multiplie la variance de chaque coefficient par \(1/(1-0{,}36)\approx 1{,}56\), ce qui reste modéré.""",
   r"""(a) With two regressors, the correlation matrix reads \(\begin{pmatrix}1&0{,}6\\0{,}6&1\end{pmatrix}\), and its determinant is \(D=1\times 1-0{,}6\times 0{,}6=1-0{,}36=0{,}64\). It would equal 1 for uncorrelated regressors, and 0 for perfectly correlated regressors.

(b) With \(k=2\) and \(n=50\), the factor is \(n-1-\frac{2k+5}{6}=49-\frac{9}{6}=47{,}5\), and \(\ln 0{,}64\approx -0{,}446\). The statistic is therefore \(-47{,}5\times(-0{,}446)\approx 21{,}2\). Under the null hypothesis of orthogonal regressors, it follows a \(\chi^2\) distribution with \(\frac{k(k-1)}{2}=1\) degree of freedom, as many as distinct correlations to test. As \(21{,}2>3{,}84\), orthogonality is rejected: the correlation between the regressors is significant. This result is expected with 50 observations, and it is not enough to conclude to a troublesome multicollinearity: a correlation of \(0{,}6\) multiplies the variance of each coefficient by \(1/(1-0{,}36)\approx 1{,}56\), which remains moderate.""")

co('4.5.3', 0, '(a) On a',
   r"""(a) L'indice de conditionnement est la racine carrée du rapport de la plus grande à la plus petite valeur propre :
\[\eta=\sqrt{\dfrac{\lambda_{\max}}{\lambda_{\min}}}=\sqrt{\dfrac{2{,}5}{0{,}01}}=\sqrt{250}\approx 15{,}8\]
Selon Belsley, Kuh et Welsch, un indice inférieur à 10 signale une multicolinéarité faible, un indice compris entre 10 et 30 une multicolinéarité moyenne, et un indice supérieur à 30 une multicolinéarité forte. Ici, l'indice est compris entre 10 et 30 : la multicolinéarité est moyenne. Une valeur propre proche de 0 signale une combinaison linéaire des régresseurs presque nulle, c'est-à-dire une relation presque exacte entre eux.

(b) Si les régresseurs étaient orthogonaux, la matrice des corrélations serait l'identité, et \(\left(\textbf{X}^*\right)^T\textbf{X}^*\), qui lui est proportionnelle, aurait toutes ses valeurs propres égales. Le rapport de la plus grande à la plus petite vaudrait 1, et l'indice aussi : c'est sa valeur minimale, qui correspond à l'absence totale de multicolinéarité.""",
   r"""(a) The condition index is the square root of the ratio of the largest to the smallest eigenvalue:
\[\eta=\sqrt{\dfrac{\lambda_{\max}}{\lambda_{\min}}}=\sqrt{\dfrac{2{,}5}{0{,}01}}=\sqrt{250}\approx 15{,}8\]
According to Belsley, Kuh and Welsch, an index below 10 signals weak multicollinearity, an index between 10 and 30 moderate multicollinearity, and an index above 30 strong multicollinearity. Here, the index lies between 10 and 30: multicollinearity is moderate. An eigenvalue close to 0 signals an almost zero linear combination of the regressors, that is, an almost exact relation between them.

(b) If the regressors were orthogonal, the correlation matrix would be the identity, and \(\left(\textbf{X}^*\right)^T\textbf{X}^*\), which is proportional to it, would have all its eigenvalues equal. The ratio of the largest to the smallest would be 1, and so would the index: this is its minimum value, which corresponds to the total absence of multicollinearity.""")

co('5.1.1', 0, '(a) Il converge',
   r"""(a) On remplace \(X_i^*\) par \(X_i-e_i\) dans le vrai modèle : \(Y_i=bX_i+(u_i-be_i)\). La pente de la régression de \(Y\) sur \(X\) converge vers \(\textbf{Cov}(X,Y)/\textbf{Var}(X)\). L'erreur \(e_i\) étant indépendante de \(X_i^*\) et de \(u_i\), on a \(\textbf{Var}(X)=\textbf{Var}(X^*)+\textbf{Var}(e)=4+1=5\) et \(\textbf{Cov}(X,Y)=\textbf{Cov}(X^*+e,bX^*+u)=b\,\textbf{Var}(X^*)=2\times 4=8\). L'estimateur converge donc vers :
\[\dfrac{\textbf{Cov}(X,Y)}{\textbf{Var}(X)}=b\,\dfrac{\textbf{Var}(X^*)}{\textbf{Var}(X^*)+\textbf{Var}(e)}=2\times\dfrac{4}{5}=1{,}6\]
et non vers la vraie valeur 2.

(b) Le facteur \(\frac{4}{5}\), compris entre 0 et 1, rapproche l'estimation de 0 : c'est pourquoi on parle d'atténuation. Ce facteur est la part de la variance du régresseur observé qui correspond à un vrai signal ; il est d'autant plus petit que la variance de l'erreur de mesure est grande par rapport à celle du vrai régresseur. Dans le modèle réécrit, la perturbation \(u_i-be_i\) contient l'erreur de mesure, qui fait aussi partie de \(X_i\) : \(\textbf{Cov}(X_i,u_i-be_i)=-b\,\textbf{Var}(e)=-2\neq 0\). Le régresseur observé est corrélé à la perturbation : l'hypothèse d'exogénéité est violée, et les MCO ne sont pas convergents.""",
   r"""(a) In the true model, \(X_i^*\) is replaced with \(X_i-e_i\): \(Y_i=bX_i+(u_i-be_i)\). The slope of the regression of \(Y\) on \(X\) converges to \(\textbf{Cov}(X,Y)/\textbf{Var}(X)\). The error \(e_i\) being independent of \(X_i^*\) and of \(u_i\), we have \(\textbf{Var}(X)=\textbf{Var}(X^*)+\textbf{Var}(e)=4+1=5\) and \(\textbf{Cov}(X,Y)=\textbf{Cov}(X^*+e,bX^*+u)=b\,\textbf{Var}(X^*)=2\times 4=8\). The estimator therefore converges to:
\[\dfrac{\textbf{Cov}(X,Y)}{\textbf{Var}(X)}=b\,\dfrac{\textbf{Var}(X^*)}{\textbf{Var}(X^*)+\textbf{Var}(e)}=2\times\dfrac{4}{5}=1{,}6\]
and not to the true value 2.

(b) The factor \(\frac{4}{5}\), between 0 and 1, brings the estimate closer to 0: this is why one speaks of attenuation. This factor is the share of the variance of the observed regressor that corresponds to a true signal; it is all the smaller as the variance of the measurement error is large relative to that of the true regressor. In the rewritten model, the disturbance \(u_i-be_i\) contains the measurement error, which is also part of \(X_i\): \(\textbf{Cov}(X_i,u_i-be_i)=-b\,\textbf{Var}(e)=-2\neq 0\). The observed regressor is correlated with the disturbance: the exogeneity assumption is violated, and OLS are not consistent.""")

co('5.1.3', 0, '(a) On a',
   r"""(a) La loi de l'espérance totale dit que l'espérance de \(X\) est la moyenne des espérances conditionnelles, pondérées par les probabilités des groupes :
\[\mathbb{E}[X]=\mathbb{E}\big[\mathbb{E}[X|G]\big]=0{,}5\times 10+0{,}5\times 14=12\]
(b) La loi de la variance totale décompose la variance en deux termes, \(\textbf{Var}(X)=\mathbb{E}\big[\textbf{Var}(X|G)\big]+\textbf{Var}\big(\mathbb{E}[X|G]\big)\). Le premier est la moyenne des variances au sein des groupes, ou variance intra-groupe : \(0{,}5\times 4+0{,}5\times 9=6{,}5\). Le second est la variance des moyennes des groupes autour de la moyenne générale, ou variance inter-groupes : les moyennes 10 et 14 s'écartent de 2 de la moyenne générale 12, d'où \(0{,}5\times(10-12)^2+0{,}5\times(14-12)^2=4\). On obtient \(\textbf{Var}(X)=6{,}5+4=10{,}5\). La dispersion totale des revenus vient pour \(6{,}5/10{,}5\approx 62\) % des écarts au sein des groupes, et pour 38 % des écarts entre les groupes. C'est la même décomposition que celle de l'analyse de la variance, et le rapport \(4/10{,}5\) est l'analogue d'un coefficient de détermination : la part de la variance expliquée par le groupe.""",
   r"""(a) The law of total expectation says that the expectation of \(X\) is the mean of the conditional expectations, weighted by the probabilities of the groups:
\[\mathbb{E}[X]=\mathbb{E}\big[\mathbb{E}[X|G]\big]=0{,}5\times 10+0{,}5\times 14=12\]
(b) The law of total variance splits the variance into two terms, \(\textbf{Var}(X)=\mathbb{E}\big[\textbf{Var}(X|G)\big]+\textbf{Var}\big(\mathbb{E}[X|G]\big)\). The first is the mean of the variances within the groups, or within-group variance: \(0{,}5\times 4+0{,}5\times 9=6{,}5\). The second is the variance of the group means around the overall mean, or between-group variance: the means 10 and 14 lie 2 away from the overall mean 12, hence \(0{,}5\times(10-12)^2+0{,}5\times(14-12)^2=4\). We get \(\textbf{Var}(X)=6{,}5+4=10{,}5\). The total dispersion of incomes comes for \(6{,}5/10{,}5\approx 62\)% from gaps within the groups, and for 38% from gaps between the groups. This is the same decomposition as in the analysis of variance, and the ratio \(4/10{,}5\) is the analogue of a coefficient of determination: the share of the variance explained by the group.""")

co('5.2.2', 0, '(a) On a',
   r"""(a) L'instrument \(Z\) étant non corrélé à la perturbation, \(\textbf{Cov}(Z,Y)=\textbf{Cov}(Z,a+bX+u)=b\,\textbf{Cov}(Z,X)\). On estime donc \(b\) par le rapport des covariances empiriques :
\[\widehat{b}_{\text{VI}}=\dfrac{\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})}{\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})}=\dfrac{3}{1{,}5}=2\]
L'instrument n'agit sur \(Y\) qu'à travers \(X\) : sa covariance avec \(Y\) est deux fois plus forte que sa covariance avec \(X\), et l'effet de \(X\) sur \(Y\) est estimé à 2.

(b) L'instrument doit être exogène, c'est-à-dire non corrélé à la perturbation, ce qui a permis d'écrire \(\textbf{Cov}(Z,u)=0\) ; et pertinent, c'est-à-dire corrélé au régresseur endogène, pour que le dénominateur ne soit pas nul. Si \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})\) est proche de 0, l'instrument est faible : le dénominateur amplifie la moindre variation du numérateur. Par exemple, avec \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=0{,}1\), une erreur de \(0{,}1\) sur \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})\) déplacerait l'estimation d'une unité entière. L'estimateur devient très imprécis, et un léger défaut d'exogénéité de l'instrument suffit à produire un biais important.""",
   r"""(a) The instrument \(Z\) being uncorrelated with the disturbance, \(\textbf{Cov}(Z,Y)=\textbf{Cov}(Z,a+bX+u)=b\,\textbf{Cov}(Z,X)\). The slope \(b\) is therefore estimated by the ratio of the sample covariances:
\[\widehat{b}_{\text{VI}}=\dfrac{\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})}{\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})}=\dfrac{3}{1{,}5}=2\]
The instrument acts on \(Y\) only through \(X\): its covariance with \(Y\) is twice its covariance with \(X\), and the effect of \(X\) on \(Y\) is estimated at 2.

(b) The instrument must be exogenous, that is, uncorrelated with the disturbance, which allowed writing \(\textbf{Cov}(Z,u)=0\); and relevant, that is, correlated with the endogenous regressor, so that the denominator is not zero. If \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})\) is close to 0, the instrument is weak: the denominator amplifies the slightest change in the numerator. For instance, with \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=0{,}1\), an error of \(0{,}1\) on \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})\) would shift the estimate by a whole unit. The estimator becomes very imprecise, and a slight lack of exogeneity of the instrument is enough to produce a large bias.""")

co('5.3.1', 0, '(a) On a',
   r"""(a) Chaque observation \(Y_i\) vaut 1 avec probabilité \(p\) et 0 avec probabilité \(1-p\), soit \(\mathbb{P}(Y_i=y)=p^y(1-p)^{1-y}\). Les observations étant indépendantes, la vraisemblance est le produit de ces probabilités ; avec 8 succès et 12 échecs, \(L(p)=p^8(1-p)^{12}\). On maximise plutôt la log-vraisemblance, qui atteint son maximum au même point :
\[\ln L(p)=8\ln p+12\ln(1-p)\qquad\dfrac{\mathrm{d}\ln L}{\mathrm{d}p}(p)=\dfrac{8}{p}-\dfrac{12}{1-p}\]
La dérivée s'annule lorsque \(8(1-p)=12p\), soit \(8=20p\), d'où \(p=\frac{8}{20}=0{,}4\). La dérivée seconde, \(-\frac{8}{p^2}-\frac{12}{(1-p)^2}\), est négative : la log-vraisemblance est concave, et ce point est bien un maximum. Donc \(\widehat{p}_{\text{MV}}=0{,}4\) : c'est la fréquence observée des succès, résultat intuitif.

(b) Non. Dans le modèle linéaire gaussien, maximiser la vraisemblance par rapport à \(\textbf{b}\) revient à minimiser la somme des carrés des résidus, d'où la coïncidence avec les MCO. En revanche, l'estimateur du maximum de vraisemblance de \(\sigma^2\) vaut \(\text{SCR}/n\) : il divise par \(n\), alors que l'estimateur sans biais divise par \(n-(k+1)\). Il est donc biaisé vers le bas, d'un facteur \(\frac{n-k-1}{n}\) ; mais ce facteur tend vers 1, si bien que les deux estimateurs sont convergents, et très proches dans un grand échantillon.""",
   r"""(a) Each observation \(Y_i\) equals 1 with probability \(p\) and 0 with probability \(1-p\), that is \(\mathbb{P}(Y_i=y)=p^y(1-p)^{1-y}\). The observations being independent, the likelihood is the product of these probabilities; with 8 successes and 12 failures, \(L(p)=p^8(1-p)^{12}\). The log-likelihood is maximised instead, which reaches its maximum at the same point:
\[\ln L(p)=8\ln p+12\ln(1-p)\qquad\dfrac{\mathrm{d}\ln L}{\mathrm{d}p}(p)=\dfrac{8}{p}-\dfrac{12}{1-p}\]
The derivative vanishes when \(8(1-p)=12p\), that is \(8=20p\), hence \(p=\frac{8}{20}=0{,}4\). The second derivative, \(-\frac{8}{p^2}-\frac{12}{(1-p)^2}\), is negative: the log-likelihood is concave, and this point is indeed a maximum. Hence \(\widehat{p}_{\text{MV}}=0{,}4\): it is the observed frequency of successes, an intuitive result.

(b) No. In the Gaussian linear model, maximising the likelihood with respect to \(\textbf{b}\) amounts to minimising the residual sum of squares, hence the coincidence with OLS. On the other hand, the maximum likelihood estimator of \(\sigma^2\) is \(\text{SCR}/n\): it divides by \(n\), whereas the unbiased estimator divides by \(n-(k+1)\). It is therefore biased downwards, by a factor \(\frac{n-k-1}{n}\); but this factor tends to 1, so that both estimators are consistent, and very close in a large sample.""")

# ---------------------------------------------------------------------------- chapitres 6 et 7
co('6.1.1', 1, '(a) D\'après',
   r"""(a) La marche aléatoire s'écrit \(X_t=v_1+v_2+\cdots+v_t\), somme des chocs passés. Les chocs étant non corrélés et de variance \(\sigma^2\), \(\textbf{Var}(X_t)=t\sigma^2\). Pour la covariance, on écrit \(X_{t+h}=X_t+(v_{t+1}+\cdots+v_{t+h})\) ; les chocs postérieurs à \(t\) sont non corrélés à \(X_t\), d'où \(\textbf{Cov}(X_t,X_{t+h})=\textbf{Var}(X_t)=t\sigma^2\). La corrélation vaut donc :
\[\dfrac{\textbf{Cov}(X_t,X_{t+h})}{\sqrt{\textbf{Var}(X_t)\,\textbf{Var}(X_{t+h})}}=\dfrac{t\sigma^2}{\sqrt{t\sigma^2\times(t+h)\sigma^2}}=\sqrt{\dfrac{t}{t+h}}\]
(b) Pour \(t=100\) et \(h=10\), elle vaut \(\sqrt{100/110}\approx 0{,}95\) ; pour \(t=10\) et le même écart \(h=10\), elle vaudrait \(\sqrt{10/20}\approx 0{,}71\). La corrélation dépend de la date \(t\), et non seulement de l'écart \(h\), ce qui confirme que la marche aléatoire n'est pas stationnaire. Elle tend vers 1 quand \(t\) augmente, \(h\) étant fixé : deux valeurs proches dans le temps partagent presque tous leurs chocs. C'est pourquoi l'autocorrélogramme empirique d'une marche aléatoire décroît très lentement.""",
   r"""(a) The random walk reads \(X_t=v_1+v_2+\cdots+v_t\), the sum of past shocks. The shocks being uncorrelated with variance \(\sigma^2\), \(\textbf{Var}(X_t)=t\sigma^2\). For the covariance, we write \(X_{t+h}=X_t+(v_{t+1}+\cdots+v_{t+h})\); the shocks after \(t\) are uncorrelated with \(X_t\), hence \(\textbf{Cov}(X_t,X_{t+h})=\textbf{Var}(X_t)=t\sigma^2\). The correlation is therefore:
\[\dfrac{\textbf{Cov}(X_t,X_{t+h})}{\sqrt{\textbf{Var}(X_t)\,\textbf{Var}(X_{t+h})}}=\dfrac{t\sigma^2}{\sqrt{t\sigma^2\times(t+h)\sigma^2}}=\sqrt{\dfrac{t}{t+h}}\]
(b) For \(t=100\) and \(h=10\), it equals \(\sqrt{100/110}\approx 0{,}95\); for \(t=10\) and the same gap \(h=10\), it would equal \(\sqrt{10/20}\approx 0{,}71\). The correlation depends on the date \(t\), and not only on the gap \(h\), which confirms that the random walk is not stationary. It tends to 1 as \(t\) increases, \(h\) being fixed: two values close in time share almost all their shocks. This is why the sample autocorrelogram of a random walk decreases very slowly.""")

co('6.1.2', 0, '(a) D\'après',
   r"""(a) L'autocorrélation partielle d'ordre 2 mesure le lien entre \(X_t\) et \(X_{t-2}\) une fois retiré l'effet de \(X_{t-1}\). C'est le dernier coefficient de la régression de \(X_t\) sur \(X_{t-1}\) et \(X_{t-2}\), dont les équations de Yule-Walker donnent la formule :
\[r(2)=\dfrac{\rho(2)-\rho(1)^2}{1-\rho(1)^2}=\dfrac{0{,}2-0{,}36}{1-0{,}36}=\dfrac{-0{,}16}{0{,}64}=-0{,}25\]
Le numérateur compare \(\rho(2)\) à la corrélation \(\rho(1)^2\) qu'induirait la seule transmission par \(X_{t-1}\) : ici, \(X_t\) et \(X_{t-2}\) sont moins corrélés que cette transmission ne le voudrait.

(b) Dans un AR(1) de paramètre \(\phi\), on aurait \(\rho(h)=\phi^h\) : ici \(\phi=\rho(1)=0{,}6\), puis \(\rho(2)=0{,}36\) et \(r(2)=0\), puisque tout le lien entre \(X_t\) et \(X_{t-2}\) passerait par \(X_{t-1}\). Or \(\rho(2)=0{,}2\neq 0{,}36\), et \(r(2)=-0{,}25\neq 0\) : l'autocorrélation décroît plus vite qu'une suite géométrique, et les valeurs ne sont pas celles d'un AR(1). Un AR(2), ou un modèle comportant une partie moyenne mobile, conviendrait mieux.""",
   r"""(a) The partial autocorrelation of order 2 measures the link between \(X_t\) and \(X_{t-2}\) once the effect of \(X_{t-1}\) has been removed. It is the last coefficient of the regression of \(X_t\) on \(X_{t-1}\) and \(X_{t-2}\), whose formula is given by the Yule-Walker equations:
\[r(2)=\dfrac{\rho(2)-\rho(1)^2}{1-\rho(1)^2}=\dfrac{0{,}2-0{,}36}{1-0{,}36}=\dfrac{-0{,}16}{0{,}64}=-0{,}25\]
The numerator compares \(\rho(2)\) with the correlation \(\rho(1)^2\) that transmission through \(X_{t-1}\) alone would induce: here, \(X_t\) and \(X_{t-2}\) are less correlated than this transmission would imply.

(b) In an AR(1) with parameter \(\phi\), we would have \(\rho(h)=\phi^h\): here \(\phi=\rho(1)=0{,}6\), then \(\rho(2)=0{,}36\) and \(r(2)=0\), since the whole link between \(X_t\) and \(X_{t-2}\) would go through \(X_{t-1}\). Now \(\rho(2)=0{,}2\neq 0{,}36\), and \(r(2)=-0{,}25\neq 0\): the autocorrelation decreases faster than a geometric sequence, and the values are not those of an AR(1). An AR(2), or a model with a moving average part, would fit better.""")

co('6.1.3', 1, '(a) C\'est',
   r"""(a) La série \(Y_t\) est un filtre linéaire du bruit blanc, de coefficients \(\psi_{-1}=\psi_0=\psi_1=\frac{1}{3}\). Pour calculer \(\gamma_Y(h)=\textbf{Cov}(Y_t,Y_{t+h})\), on compte les chocs communs à \(Y_t\) et à \(Y_{t+h}\) : les chocs distincts étant non corrélés, chaque choc commun apporte \(\frac{1}{3}\times\frac{1}{3}\times\sigma^2=\frac{\sigma^2}{9}\). Pour \(h=0\), les trois chocs \(v_{t-1}\), \(v_t\) et \(v_{t+1}\) sont communs ; pour \(h=1\), \(Y_{t+1}\) contient \(v_t\), \(v_{t+1}\) et \(v_{t+2}\), soit deux chocs communs ; pour \(h=2\), il n'en reste qu'un, \(v_{t+1}\). D'où :
\[\gamma_Y(0)=\dfrac{3\sigma^2}{9}=\dfrac{\sigma^2}{3}\qquad\gamma_Y(1)=\dfrac{2\sigma^2}{9}\qquad\gamma_Y(2)=\dfrac{\sigma^2}{9}\]
Pour \(|h|\geq 3\), les deux moyennes n'ont plus aucun choc commun, et \(\gamma_Y(h)=0\).

(b) Oui : en divisant par \(\gamma_Y(0)\), on obtient \(\rho_Y(1)=\frac{2/9}{1/3}=\frac{2}{3}\) et \(\rho_Y(2)=\frac{1/9}{1/3}=\frac{1}{3}\), alors que le bruit blanc n'était pas autocorrélé. Deux valeurs voisines de la série lissée partagent des chocs, et se ressemblent donc. Lisser une série crée mécaniquement des oscillations régulières, c'est l'effet de Slutsky : il faut s'en souvenir avant d'interpréter les cycles d'une série lissée.""",
   r"""(a) The series \(Y_t\) is a linear filter of the white noise, with coefficients \(\psi_{-1}=\psi_0=\psi_1=\frac{1}{3}\). To compute \(\gamma_Y(h)=\textbf{Cov}(Y_t,Y_{t+h})\), the shocks common to \(Y_t\) and \(Y_{t+h}\) are counted: distinct shocks being uncorrelated, each common shock brings \(\frac{1}{3}\times\frac{1}{3}\times\sigma^2=\frac{\sigma^2}{9}\). For \(h=0\), the three shocks \(v_{t-1}\), \(v_t\) and \(v_{t+1}\) are common; for \(h=1\), \(Y_{t+1}\) contains \(v_t\), \(v_{t+1}\) and \(v_{t+2}\), that is two common shocks; for \(h=2\), only one remains, \(v_{t+1}\). Hence:
\[\gamma_Y(0)=\dfrac{3\sigma^2}{9}=\dfrac{\sigma^2}{3}\qquad\gamma_Y(1)=\dfrac{2\sigma^2}{9}\qquad\gamma_Y(2)=\dfrac{\sigma^2}{9}\]
For \(|h|\geq 3\), the two averages no longer have any common shock, and \(\gamma_Y(h)=0\).

(b) Yes: dividing by \(\gamma_Y(0)\), we get \(\rho_Y(1)=\frac{2/9}{1/3}=\frac{2}{3}\) and \(\rho_Y(2)=\frac{1/9}{1/3}=\frac{1}{3}\), whereas the white noise was not autocorrelated. Two neighbouring values of the smoothed series share shocks, and therefore resemble each other. Smoothing a series mechanically creates regular oscillations, the Slutsky effect: this must be remembered before interpreting the cycles of a smoothed series.""")

co('6.1.4', 1, '(a) On a',
   r"""(a) Pour un AR(1) de variance \(\gamma(0)=1\), l'autocovariance vaut \(\gamma(h)=\phi^{|h|}\gamma(0)=0{,}8^{|h|}\). La somme sur tous les entiers relatifs comprend le terme \(h=0\) et, par symétrie, deux fois la somme sur les \(h\) positifs, qui est une série géométrique de raison \(0{,}8\) :
\[\sum_{h\in\mathbb Z}\gamma(h)=1+2\sum_{h=1}^{+\infty}0{,}8^h=1+2\times\dfrac{0{,}8}{1-0{,}8}=1+2\times 4=9\]
(b) Pour \(n\) grand, \(\textbf{Var}(\overline{\textbf{X}}_n)\approx\frac{1}{n}\sum_{h}\gamma(h)\), d'où \(\textbf{Var}(\overline{\textbf{X}}_{400})\approx\frac{9}{400}\) et un écart-type de \(\frac{3}{20}=0{,}15\). Avec 400 observations indépendantes de même variance, on aurait \(\textbf{Var}(\overline{\textbf{X}}_{400})=\frac{1}{400}\) et un écart-type de \(\frac{1}{20}=0{,}05\), trois fois plus petit. Tout se passe comme si l'on ne disposait que de \(400/9\approx 44\) observations indépendantes : chaque nouvelle observation, très corrélée à la précédente, apporte peu d'information nouvelle. Ignorer l'autocorrélation conduirait à des intervalles de confiance trois fois trop étroits.""",
   r"""(a) For an AR(1) with variance \(\gamma(0)=1\), the autocovariance is \(\gamma(h)=\phi^{|h|}\gamma(0)=0{,}8^{|h|}\). The sum over all integers includes the term \(h=0\) and, by symmetry, twice the sum over positive \(h\), which is a geometric series with ratio \(0{,}8\):
\[\sum_{h\in\mathbb Z}\gamma(h)=1+2\sum_{h=1}^{+\infty}0{,}8^h=1+2\times\dfrac{0{,}8}{1-0{,}8}=1+2\times 4=9\]
(b) For large \(n\), \(\textbf{Var}(\overline{\textbf{X}}_n)\approx\frac{1}{n}\sum_{h}\gamma(h)\), hence \(\textbf{Var}(\overline{\textbf{X}}_{400})\approx\frac{9}{400}\) and a standard deviation of \(\frac{3}{20}=0{,}15\). With 400 independent observations with the same variance, we would have \(\textbf{Var}(\overline{\textbf{X}}_{400})=\frac{1}{400}\) and a standard deviation of \(\frac{1}{20}=0{,}05\), three times smaller. Everything happens as if only \(400/9\approx 44\) independent observations were available: each new observation, strongly correlated with the previous one, brings little new information. Ignoring autocorrelation would lead to confidence intervals three times too narrow.""")

co('6.2.1', 0, '(a) On a',
   r"""(a) Les chocs étant centrés, \(\mathbb E[X_t]=10\). Pour les autocovariances, on écrit \(X_t-10=\theta_0v_t+\theta_1v_{t-1}+\theta_2v_{t-2}\), avec \(\theta_0=1\), \(\theta_1=0{,}4\) et \(\theta_2=-0{,}3\). Les chocs étant non corrélés et de variance \(\sigma^2=4\), la covariance de deux combinaisons de chocs ne fait intervenir que les chocs communs, chacun contribuant pour le produit de ses deux coefficients multiplié par \(\sigma^2\). On en déduit la formule \(\gamma(h)=\sigma^2\sum_j\theta_j\theta_{j+h}\).

Pour \(h=0\), tous les chocs sont communs :
\[\gamma(0)=\sigma^2\left(\theta_0^2+\theta_1^2+\theta_2^2\right)=4\,(1+0{,}16+0{,}09)=4\times 1{,}25=5\]
Pour \(h=1\), \(X_t\) et \(X_{t+1}=10+v_{t+1}+0{,}4v_t-0{,}3v_{t-1}\) ont en commun \(v_t\), de coefficients 1 et \(0{,}4\), et \(v_{t-1}\), de coefficients \(0{,}4\) et \(-0{,}3\) :
\[\gamma(1)=\sigma^2\left(\theta_0\theta_1+\theta_1\theta_2\right)=4\,(0{,}4-0{,}12)=1{,}12\]
Pour \(h=2\), seul \(v_t\) est commun, de coefficients 1 dans \(X_t\) et \(-0{,}3\) dans \(X_{t+2}\) : \(\gamma(2)=\sigma^2\theta_0\theta_2=4\times(-0{,}3)=-1{,}2\). Pour \(h=3\), \(X_{t+3}\) ne contient que \(v_{t+3}\), \(v_{t+2}\) et \(v_{t+1}\), tous postérieurs aux chocs de \(X_t\) : il n'y a plus de choc commun, et \(\gamma(3)=0\). Plus généralement, l'autocovariance d'un MA(\(q\)) est nulle au-delà de l'ordre \(q\).

(b) Les autocorrélations s'obtiennent en divisant par la variance : \(\rho(1)=\frac{1{,}12}{5}=0{,}224\) et \(\rho(2)=\frac{-1{,}2}{5}=-0{,}24\). L'autocorrélogramme est nul au-delà de l'ordre 2 : c'est la signature d'un MA(2).""",
   r"""(a) The shocks having zero mean, \(\mathbb E[X_t]=10\). For the autocovariances, we write \(X_t-10=\theta_0v_t+\theta_1v_{t-1}+\theta_2v_{t-2}\), with \(\theta_0=1\), \(\theta_1=0{,}4\) and \(\theta_2=-0{,}3\). The shocks being uncorrelated with variance \(\sigma^2=4\), the covariance of two combinations of shocks only involves the common shocks, each contributing the product of its two coefficients multiplied by \(\sigma^2\). We deduce the formula \(\gamma(h)=\sigma^2\sum_j\theta_j\theta_{j+h}\).

For \(h=0\), all shocks are common:
\[\gamma(0)=\sigma^2\left(\theta_0^2+\theta_1^2+\theta_2^2\right)=4\,(1+0{,}16+0{,}09)=4\times 1{,}25=5\]
For \(h=1\), \(X_t\) and \(X_{t+1}=10+v_{t+1}+0{,}4v_t-0{,}3v_{t-1}\) have in common \(v_t\), with coefficients 1 and \(0{,}4\), and \(v_{t-1}\), with coefficients \(0{,}4\) and \(-0{,}3\):
\[\gamma(1)=\sigma^2\left(\theta_0\theta_1+\theta_1\theta_2\right)=4\,(0{,}4-0{,}12)=1{,}12\]
For \(h=2\), only \(v_t\) is common, with coefficients 1 in \(X_t\) and \(-0{,}3\) in \(X_{t+2}\): \(\gamma(2)=\sigma^2\theta_0\theta_2=4\times(-0{,}3)=-1{,}2\). For \(h=3\), \(X_{t+3}\) only contains \(v_{t+3}\), \(v_{t+2}\) and \(v_{t+1}\), all later than the shocks of \(X_t\): there is no common shock left, and \(\gamma(3)=0\). More generally, the autocovariance of an MA(\(q\)) is zero beyond order \(q\).

(b) The autocorrelations are obtained by dividing by the variance: \(\rho(1)=\frac{1{,}12}{5}=0{,}224\) and \(\rho(2)=\frac{-1{,}2}{5}=-0{,}24\). The autocorrelogram is zero beyond order 2: this is the signature of an MA(2).""")

co('6.2.2', 0, '(a) On a',
   r"""(a) Un AR(2) \(X_t=\phi_1X_{t-1}+\phi_2X_{t-2}+v_t\) est stationnaire lorsque ses coefficients se trouvent dans le triangle de stationnarité, défini par trois conditions : \(\phi_1+\phi_2<1\), \(\phi_2-\phi_1<1\) et \(|\phi_2|<1\). Ici, \(\phi_1+\phi_2=0{,}8<1\), \(\phi_2-\phi_1=-0{,}2<1\) et \(|\phi_2|=0{,}3<1\) : les trois conditions sont vérifiées, et le processus est stationnaire.

(b) On multiplie l'équation par \(X_{t-h}\), pour \(h\geq 1\), et l'on prend l'espérance. Le choc \(v_t\) étant non corrélé aux valeurs passées, il disparaît, et il reste \(\gamma(h)=\phi_1\gamma(h-1)+\phi_2\gamma(h-2)\) ; en divisant par \(\gamma(0)\), \(\rho(h)=\phi_1\rho(h-1)+\phi_2\rho(h-2)\). Ce sont les équations de Yule-Walker. Pour \(h=1\), avec \(\rho(0)=1\) et \(\rho(-1)=\rho(1)\), on obtient :
\[\rho(1)=\phi_1+\phi_2\rho(1)\qquad\text{d'où}\qquad\rho(1)=\dfrac{\phi_1}{1-\phi_2}=\dfrac{0{,}5}{0{,}7}\approx 0{,}714\]
Les ordres suivants se calculent de proche en proche :
\[\rho(2)=0{,}5\times 0{,}714+0{,}3\times 1\approx 0{,}657\qquad\rho(3)=0{,}5\times 0{,}657+0{,}3\times 0{,}714\approx 0{,}543\]
Les autocorrélations décroissent lentement, sans s'annuler.

(c) Pour \(h=0\), on multiplie l'équation par \(X_t\) lui-même : le choc \(v_t\) contribue cette fois pour \(\textbf{Cov}(v_t,X_t)=\sigma^2\), d'où \(\gamma(0)=\phi_1\gamma(1)+\phi_2\gamma(2)+\sigma^2\). En écrivant \(\gamma(1)=\rho(1)\gamma(0)\) et \(\gamma(2)=\rho(2)\gamma(0)\), il vient :
\[\gamma(0)=\dfrac{\sigma^2}{1-\phi_1\rho(1)-\phi_2\rho(2)}\approx\dfrac{1}{1-0{,}357-0{,}197}=\dfrac{1}{0{,}446}\approx 2{,}24\]
L'autocorrélation partielle d'ordre \(h\) est le dernier coefficient de la régression de \(X_t\) sur ses \(h\) dernières valeurs. À l'ordre 1, elle est égale à l'autocorrélation : \(r(1)=\rho(1)\approx 0{,}714\). À l'ordre 2, la régression de \(X_t\) sur \(X_{t-1}\) et \(X_{t-2}\) est le modèle lui-même, d'où \(r(2)=\phi_2=0{,}3\). À l'ordre 3, la régression sur \(X_{t-1}\), \(X_{t-2}\) et \(X_{t-3}\) donne un coefficient nul à \(X_{t-3}\), qui n'apporte rien une fois connues les deux valeurs précédentes : \(r(3)=0\). L'autocorrélogramme partiel s'annule au-delà de l'ordre 2 : c'est la signature d'un AR(2).""",
   r"""(a) An AR(2) \(X_t=\phi_1X_{t-1}+\phi_2X_{t-2}+v_t\) is stationary when its coefficients lie in the stationarity triangle, defined by three conditions: \(\phi_1+\phi_2<1\), \(\phi_2-\phi_1<1\) and \(|\phi_2|<1\). Here, \(\phi_1+\phi_2=0{,}8<1\), \(\phi_2-\phi_1=-0{,}2<1\) and \(|\phi_2|=0{,}3<1\): the three conditions hold, and the process is stationary.

(b) The equation is multiplied by \(X_{t-h}\), for \(h\geq 1\), and the expectation is taken. The shock \(v_t\) being uncorrelated with past values, it disappears, and what remains is \(\gamma(h)=\phi_1\gamma(h-1)+\phi_2\gamma(h-2)\); dividing by \(\gamma(0)\), \(\rho(h)=\phi_1\rho(h-1)+\phi_2\rho(h-2)\). These are the Yule-Walker equations. For \(h=1\), with \(\rho(0)=1\) and \(\rho(-1)=\rho(1)\), we get:
\[\rho(1)=\phi_1+\phi_2\rho(1)\qquad\text{d'où}\qquad\rho(1)=\dfrac{\phi_1}{1-\phi_2}=\dfrac{0{,}5}{0{,}7}\approx 0{,}714\]
The following orders are computed step by step:
\[\rho(2)=0{,}5\times 0{,}714+0{,}3\times 1\approx 0{,}657\qquad\rho(3)=0{,}5\times 0{,}657+0{,}3\times 0{,}714\approx 0{,}543\]
The autocorrelations decrease slowly, without vanishing.

(c) For \(h=0\), the equation is multiplied by \(X_t\) itself: the shock \(v_t\) now contributes \(\textbf{Cov}(v_t,X_t)=\sigma^2\), hence \(\gamma(0)=\phi_1\gamma(1)+\phi_2\gamma(2)+\sigma^2\). Writing \(\gamma(1)=\rho(1)\gamma(0)\) and \(\gamma(2)=\rho(2)\gamma(0)\), we get:
\[\gamma(0)=\dfrac{\sigma^2}{1-\phi_1\rho(1)-\phi_2\rho(2)}\approx\dfrac{1}{1-0{,}357-0{,}197}=\dfrac{1}{0{,}446}\approx 2{,}24\]
The partial autocorrelation of order \(h\) is the last coefficient of the regression of \(X_t\) on its last \(h\) values. At order 1, it equals the autocorrelation: \(r(1)=\rho(1)\approx 0{,}714\). At order 2, the regression of \(X_t\) on \(X_{t-1}\) and \(X_{t-2}\) is the model itself, hence \(r(2)=\phi_2=0{,}3\). At order 3, the regression on \(X_{t-1}\), \(X_{t-2}\) and \(X_{t-3}\) gives a zero coefficient to \(X_{t-3}\), which brings nothing once the two previous values are known: \(r(3)=0\). The partial autocorrelogram vanishes beyond order 2: this is the signature of an AR(2).""")

co('6.2.2', 1, '(a) En développant',
   r"""(a) En développant le produit, \((1-\lambda_1z)(1-\lambda_2z)=1-(\lambda_1+\lambda_2)z+\lambda_1\lambda_2z^2\). Par identification avec \(1-\phi_1z-\phi_2z^2\), coefficient par coefficient, on obtient \(\phi_1=\lambda_1+\lambda_2\) et \(-\phi_2=\lambda_1\lambda_2\), soit \(\phi_2=-\lambda_1\lambda_2\).

(b) On évalue le polynôme en \(z=1\) et en \(z=-1\), en utilisant ses deux écritures. En \(z=1\), on obtient :
\[1-\phi_1-\phi_2=\Phi(1)=(1-\lambda_1)(1-\lambda_2)\]
Si \(|\lambda_1|<1\) et \(|\lambda_2|<1\), les deux facteurs \(1-\lambda_1\) et \(1-\lambda_2\) sont strictement positifs, et leur produit aussi : \(1-\phi_1-\phi_2>0\), soit \(\phi_1+\phi_2<1\). En \(z=-1\), on obtient :
\[1+\phi_1-\phi_2=\Phi(-1)=(1+\lambda_1)(1+\lambda_2)\]
Les deux facteurs sont encore strictement positifs, d'où \(1+\phi_1-\phi_2>0\), soit \(\phi_2-\phi_1<1\). Enfin, \(|\phi_2|=|\lambda_1|\,|\lambda_2|<1\) : on retrouve les trois conditions du triangle de stationnarité.""",
   r"""(a) Expanding the product, \((1-\lambda_1z)(1-\lambda_2z)=1-(\lambda_1+\lambda_2)z+\lambda_1\lambda_2z^2\). Identifying with \(1-\phi_1z-\phi_2z^2\), coefficient by coefficient, we get \(\phi_1=\lambda_1+\lambda_2\) and \(-\phi_2=\lambda_1\lambda_2\), that is \(\phi_2=-\lambda_1\lambda_2\).

(b) The polynomial is evaluated at \(z=1\) and at \(z=-1\), using both its expressions. At \(z=1\), we get:
\[1-\phi_1-\phi_2=\Phi(1)=(1-\lambda_1)(1-\lambda_2)\]
If \(|\lambda_1|<1\) and \(|\lambda_2|<1\), the two factors \(1-\lambda_1\) and \(1-\lambda_2\) are strictly positive, and so is their product: \(1-\phi_1-\phi_2>0\), that is \(\phi_1+\phi_2<1\). At \(z=-1\), we get:
\[1+\phi_1-\phi_2=\Phi(-1)=(1+\lambda_1)(1+\lambda_2)\]
Both factors are again strictly positive, hence \(1+\phi_1-\phi_2>0\), that is \(\phi_2-\phi_1<1\). Finally, \(|\phi_2|=|\lambda_1|\,|\lambda_2|<1\): the three conditions of the stationarity triangle are recovered.""")

co('6.2.3', 0, '(a) Oui',
   r"""(a) Un ARMA(1,1) \(X_t=\phi X_{t-1}+v_t+\theta v_{t-1}\) est stationnaire si \(|\phi|<1\), et inversible si \(|\theta|<1\). Ici \(\phi=0{,}8\) et \(\theta=-0{,}3\) : \(|\phi|=0{,}8<1\) et \(|\theta|=0{,}3<1\). Les deux parties n'ont pas de racine commune, puisque \(\phi\neq-\theta\) : le modèle ne se simplifie pas, et le processus est stationnaire et inversible.

(b) Les coefficients \(\psi_j\) de l'écriture \(X_t=\sum_j\psi_jv_{t-j}\) s'obtiennent en remplaçant \(X_{t-1}\) par sa propre écriture : on trouve \(\psi_0=1\), \(\psi_1=\phi+\theta\) et \(\psi_j=\phi\,\psi_{j-1}\) pour \(j\geq 2\), soit \(\psi_j=(\phi+\theta)\phi^{j-1}\). Ici \(\phi+\theta=0{,}5\), d'où \(\psi_1=0{,}5\), \(\psi_2=0{,}5\times 0{,}8=0{,}4\) et \(\psi_3=0{,}4\times 0{,}8=0{,}32\).

La variance vaut \(\gamma(0)=\sigma^2\sum_j\psi_j^2\). Les \(\psi_j^2\) pour \(j\geq 1\) forment une série géométrique de premier terme \((\phi+\theta)^2\) et de raison \(\phi^2\), d'où :
\[\gamma(0)=1+\dfrac{(\phi+\theta)^2}{1-\phi^2}=1+\dfrac{0{,}25}{0{,}36}\approx 1{,}694\]
On retrouve la formule du cours, \(\frac{1+2\phi\theta+\theta^2}{1-\phi^2}=\frac{1-0{,}48+0{,}09}{0{,}36}=\frac{0{,}61}{0{,}36}\). Pour l'autocovariance d'ordre 1, on multiplie l'équation par \(X_{t-1}\) et l'on prend l'espérance : \(\gamma(1)=\phi\gamma(0)+\theta\sigma^2\), puisque \(\textbf{Cov}(v_{t-1},X_{t-1})=\sigma^2\) et que \(v_t\) est non corrélé à \(X_{t-1}\). D'où \(\gamma(1)\approx 0{,}8\times 1{,}694-0{,}3\approx 1{,}056\), et \(\rho(1)=\gamma(1)/\gamma(0)\approx 0{,}623\). Au-delà, la partie moyenne mobile ne joue plus, et \(\rho(h)=\phi\,\rho(h-1)\) : \(\rho(2)=0{,}8\times 0{,}623\approx 0{,}498\).""",
   r"""(a) An ARMA(1,1) \(X_t=\phi X_{t-1}+v_t+\theta v_{t-1}\) is stationary if \(|\phi|<1\), and invertible if \(|\theta|<1\). Here \(\phi=0{,}8\) and \(\theta=-0{,}3\): \(|\phi|=0{,}8<1\) and \(|\theta|=0{,}3<1\). The two parts have no common root, since \(\phi\neq-\theta\): the model does not simplify, and the process is stationary and invertible.

(b) The coefficients \(\psi_j\) of the representation \(X_t=\sum_j\psi_jv_{t-j}\) are obtained by replacing \(X_{t-1}\) with its own representation: we find \(\psi_0=1\), \(\psi_1=\phi+\theta\) and \(\psi_j=\phi\,\psi_{j-1}\) for \(j\geq 2\), that is \(\psi_j=(\phi+\theta)\phi^{j-1}\). Here \(\phi+\theta=0{,}5\), hence \(\psi_1=0{,}5\), \(\psi_2=0{,}5\times 0{,}8=0{,}4\) and \(\psi_3=0{,}4\times 0{,}8=0{,}32\).

The variance is \(\gamma(0)=\sigma^2\sum_j\psi_j^2\). The \(\psi_j^2\) for \(j\geq 1\) form a geometric series with first term \((\phi+\theta)^2\) and ratio \(\phi^2\), hence:
\[\gamma(0)=1+\dfrac{(\phi+\theta)^2}{1-\phi^2}=1+\dfrac{0{,}25}{0{,}36}\approx 1{,}694\]
This matches the formula of the course, \(\frac{1+2\phi\theta+\theta^2}{1-\phi^2}=\frac{1-0{,}48+0{,}09}{0{,}36}=\frac{0{,}61}{0{,}36}\). For the first-order autocovariance, the equation is multiplied by \(X_{t-1}\) and the expectation taken: \(\gamma(1)=\phi\gamma(0)+\theta\sigma^2\), since \(\textbf{Cov}(v_{t-1},X_{t-1})=\sigma^2\) and \(v_t\) is uncorrelated with \(X_{t-1}\). Hence \(\gamma(1)\approx 0{,}8\times 1{,}694-0{,}3\approx 1{,}056\), and \(\rho(1)=\gamma(1)/\gamma(0)\approx 0{,}623\). Beyond that, the moving average part no longer plays, and \(\rho(h)=\phi\,\rho(h-1)\): \(\rho(2)=0{,}8\times 0{,}623\approx 0{,}498\).""")

co('6.2.3', 1, '(a) Coupure',
   r"""(a) On rappelle les signatures des deux familles. L'autocorrélogramme d'un MA(\(q\)) s'annule au-delà de l'ordre \(q\), et son autocorrélogramme partiel décroît progressivement ; c'est l'inverse pour un AR(\(p\)), dont l'autocorrélogramme décroît progressivement et dont l'autocorrélogramme partiel s'annule au-delà de l'ordre \(p\). Ici, l'autocorrélation s'annule après 2 retards, et l'autocorrélation partielle décroît : c'est un MA(2).

(b) L'autocorrélation partielle s'annule après 2 retards, et l'autocorrélation décroît lentement et régulièrement : c'est un AR(2).

(c) Aucun des deux autocorrélogrammes ne présente de coupure nette : le processus a à la fois une partie autorégressive et une partie moyenne mobile. On propose un ARMA\((p,q)\), en commençant par le plus simple, l'ARMA(1,1). En pratique, on estime plusieurs modèles candidats, on compare leurs critères d'information, AIC ou BIC, et l'on vérifie que leurs résidus forment un bruit blanc, par exemple avec le test de Ljung-Box.""",
   r"""(a) Recall the signatures of the two families. The autocorrelogram of an MA(\(q\)) vanishes beyond order \(q\), and its partial autocorrelogram decreases gradually; it is the opposite for an AR(\(p\)), whose autocorrelogram decreases gradually and whose partial autocorrelogram vanishes beyond order \(p\). Here, the autocorrelation vanishes after 2 lags, and the partial autocorrelation decreases: it is an MA(2).

(b) The partial autocorrelation vanishes after 2 lags, and the autocorrelation decreases slowly and regularly: it is an AR(2).

(c) Neither autocorrelogram shows a clear cut-off: the process has both an autoregressive part and a moving average part. An ARMA\((p,q)\) is proposed, starting with the simplest, the ARMA(1,1). In practice, several candidate models are estimated, their information criteria, AIC or BIC, are compared, and one checks that their residuals form a white noise, for instance with the Ljung-Box test.""")

co('6.2.4', 0, '(a) On a',
   r"""(a) Dans un AR(1) centré, \(X_t=\phi X_{t-1}+v_t\), l'estimateur des moindres carrés de \(\phi\) est la pente de la régression sans constante de \(X_t\) sur \(X_{t-1}\) :
\[\widehat{\phi}=\dfrac{\sum_{t=2}^{200}X_tX_{t-1}}{\sum_{t=2}^{200}X_{t-1}^2}=\dfrac{144}{240}=0{,}6\]
L'estimateur de Yule-Walker remplace \(\phi\) par l'autocorrélation empirique d'ordre 1, puisque \(\rho(1)=\phi\) dans un AR(1) : il vaut \(\widehat{\rho}(1)=0{,}6\). Les deux estimateurs ont le même numérateur ; leurs dénominateurs ne diffèrent que par un terme extrême de la somme des carrés, négligeable quand \(n\) est grand.

(b) Dans un AR(1) stationnaire, \(\widehat{\phi}\) est asymptotiquement normal, de variance \(\frac{1-\phi^2}{n}\). On estime l'écart-type en remplaçant \(\phi\) par \(\widehat{\phi}\) : \(\sqrt{(1-0{,}36)/200}=\sqrt{0{,}0032}\approx 0{,}0566\). L'intervalle de confiance asymptotique à 95 % est l'estimation augmentée ou diminuée de \(1{,}96\) écart-type :
\[\left[0{,}6-1{,}96\times 0{,}0566\,;\,0{,}6+1{,}96\times 0{,}0566\right]\approx[0{,}489\,;\,0{,}711]\]
Il exclut nettement 0 : l'autocorrélation est significative.""",
   r"""(a) In a centred AR(1), \(X_t=\phi X_{t-1}+v_t\), the least squares estimator of \(\phi\) is the slope of the regression without constant of \(X_t\) on \(X_{t-1}\):
\[\widehat{\phi}=\dfrac{\sum_{t=2}^{200}X_tX_{t-1}}{\sum_{t=2}^{200}X_{t-1}^2}=\dfrac{144}{240}=0{,}6\]
The Yule-Walker estimator replaces \(\phi\) with the first-order sample autocorrelation, since \(\rho(1)=\phi\) in an AR(1): it equals \(\widehat{\rho}(1)=0{,}6\). Both estimators have the same numerator; their denominators only differ by one extreme term of the sum of squares, negligible when \(n\) is large.

(b) In a stationary AR(1), \(\widehat{\phi}\) is asymptotically normal, with variance \(\frac{1-\phi^2}{n}\). The standard deviation is estimated by replacing \(\phi\) with \(\widehat{\phi}\): \(\sqrt{(1-0{,}36)/200}=\sqrt{0{,}0032}\approx 0{,}0566\). The 95% asymptotic confidence interval is the estimate plus or minus \(1{,}96\) standard deviations:
\[\left[0{,}6-1{,}96\times 0{,}0566\,;\,0{,}6+1{,}96\times 0{,}0566\right]\approx[0{,}489\,;\,0{,}711]\]
It clearly excludes 0: the autocorrelation is significant.""")

co('6.2.5', 0, '(a) On a',
   r"""(a) Un AR(1) stationnaire \(X_t=c+\phi X_{t-1}+v_t\) fluctue autour de sa moyenne \(\mu\), qui vérifie \(\mu=c+\phi\mu\) en prenant l'espérance des deux membres. Donc \(\mu=\frac{c}{1-\phi}=\frac{1}{1-0{,}875}=\frac{1}{0{,}125}=8\) %.

(b) En écrivant le modèle en écart à la moyenne, \(X_t-8=0{,}875\,(X_{t-1}-8)+v_t\), on voit que la prévision de l'écart est multipliée par \(0{,}875\) à chaque trimestre, les chocs futurs étant prévus nuls :
\[\widehat{X}_T(h)=8+0{,}875^h\times(X_T-8)=8+0{,}875^h\]
On obtient \(8{,}875\) % à un trimestre, \(8+0{,}875^4\approx 8+0{,}586=8{,}586\) % à quatre trimestres et \(8+0{,}875^8\approx 8+0{,}344=8{,}344\) % à huit trimestres. La prévision revient progressivement vers la moyenne de long terme, 8 %.

(c) À l'horizon 1, l'erreur de prévision est le seul choc \(v_{T+1}\), d'écart-type \(\sigma=0{,}2\). L'intervalle à 95 % vaut \(8{,}875\pm 1{,}96\times 0{,}2=8{,}875\pm 0{,}392\), soit \([8{,}48\,;\,9{,}27]\). À l'horizon \(h\), l'erreur cumule les chocs \(v_{T+1},\ldots,v_{T+h}\), le choc \(v_{T+j}\) étant multiplié par \(\phi^{h-j}\) ; sa variance vaut donc \(\sigma^2(1+\phi^2+\cdots+\phi^{2(h-1)})\), somme géométrique de raison \(\phi^2\). Pour \(h=4\), on obtient :
\[\sigma^2\,\dfrac{1-\phi^8}{1-\phi^2}=0{,}04\times\dfrac{1-0{,}875^8}{1-0{,}875^2}\approx 0{,}04\times\dfrac{0{,}656}{0{,}234}\approx 0{,}112\]
soit un écart-type d'environ \(0{,}335\) point. L'incertitude croît avec l'horizon, et tend vers l'écart-type de la série elle-même, \(\sigma/\sqrt{1-\phi^2}\approx 0{,}41\) point.""",
   r"""(a) A stationary AR(1) \(X_t=c+\phi X_{t-1}+v_t\) fluctuates around its mean \(\mu\), which satisfies \(\mu=c+\phi\mu\) by taking the expectation of both sides. Hence \(\mu=\frac{c}{1-\phi}=\frac{1}{1-0{,}875}=\frac{1}{0{,}125}=8\)%.

(b) Writing the model in deviation from the mean, \(X_t-8=0{,}875\,(X_{t-1}-8)+v_t\), we see that the forecast of the deviation is multiplied by \(0{,}875\) each quarter, future shocks being forecast as zero:
\[\widehat{X}_T(h)=8+0{,}875^h\times(X_T-8)=8+0{,}875^h\]
We get \(8{,}875\)% at one quarter, \(8+0{,}875^4\approx 8+0{,}586=8{,}586\)% at four quarters and \(8+0{,}875^8\approx 8+0{,}344=8{,}344\)% at eight quarters. The forecast gradually returns to the long-run mean, 8%.

(c) At horizon 1, the forecast error is the single shock \(v_{T+1}\), with standard deviation \(\sigma=0{,}2\). The 95% interval is \(8{,}875\pm 1{,}96\times 0{,}2=8{,}875\pm 0{,}392\), that is \([8{,}48\,;\,9{,}27]\). At horizon \(h\), the error accumulates the shocks \(v_{T+1},\ldots,v_{T+h}\), the shock \(v_{T+j}\) being multiplied by \(\phi^{h-j}\); its variance is therefore \(\sigma^2(1+\phi^2+\cdots+\phi^{2(h-1)})\), a geometric sum with ratio \(\phi^2\). For \(h=4\), we get:
\[\sigma^2\,\dfrac{1-\phi^8}{1-\phi^2}=0{,}04\times\dfrac{1-0{,}875^8}{1-0{,}875^2}\approx 0{,}04\times\dfrac{0{,}656}{0{,}234}\approx 0{,}112\]
that is a standard deviation of about \(0{,}335\) point. Uncertainty grows with the horizon, and tends to the standard deviation of the series itself, \(\sigma/\sqrt{1-\phi^2}\approx 0{,}41\) point.""")

co('6.2.5', 1, '(a) On a',
   r"""(a) La prévision optimale est l'espérance de la valeur future sachant le passé, les chocs futurs étant prévus nuls. À l'horizon 1, \(X_{T+1}=\mu+v_{T+1}+\theta v_T\) : le choc \(v_{T+1}\) est futur, de prévision nulle, alors que \(v_T\) est connu. D'où \(\widehat{X}_T(1)=\mu+\theta v_T\). À l'horizon 2, \(X_{T+2}=\mu+v_{T+2}+\theta v_{T+1}\) ne dépend que de chocs futurs, tous deux prévus nuls : \(\widehat{X}_T(2)=\mu\). Un MA(1) a une mémoire d'une seule période : au-delà, la meilleure prévision est la moyenne.

(b) L'erreur de prévision est la différence entre la valeur future et sa prévision. À un pas, elle vaut \(X_{T+1}-\widehat{X}_T(1)=v_{T+1}\), de variance \(\sigma^2\). À deux pas, elle vaut \(X_{T+2}-\mu=v_{T+2}+\theta v_{T+1}\) ; les deux chocs étant non corrélés, sa variance vaut \(\sigma^2+\theta^2\sigma^2=\sigma^2(1+\theta^2)\), qui est la variance \(\gamma(0)\) du processus. Au-delà d'un pas, la prévision n'apporte plus rien par rapport à la moyenne, et l'incertitude est celle de la série elle-même.""",
   r"""(a) The optimal forecast is the expectation of the future value given the past, future shocks being forecast as zero. At horizon 1, \(X_{T+1}=\mu+v_{T+1}+\theta v_T\): the shock \(v_{T+1}\) is future, with zero forecast, whereas \(v_T\) is known. Hence \(\widehat{X}_T(1)=\mu+\theta v_T\). At horizon 2, \(X_{T+2}=\mu+v_{T+2}+\theta v_{T+1}\) depends only on future shocks, both forecast as zero: \(\widehat{X}_T(2)=\mu\). An MA(1) has a memory of a single period: beyond that, the best forecast is the mean.

(b) The forecast error is the difference between the future value and its forecast. At one step, it equals \(X_{T+1}-\widehat{X}_T(1)=v_{T+1}\), with variance \(\sigma^2\). At two steps, it equals \(X_{T+2}-\mu=v_{T+2}+\theta v_{T+1}\); the two shocks being uncorrelated, its variance is \(\sigma^2+\theta^2\sigma^2=\sigma^2(1+\theta^2)\), which is the variance \(\gamma(0)\) of the process. Beyond one step, the forecast brings nothing more than the mean, and the uncertainty is that of the series itself.""")

co('6.3.3', 0, '(a) On a',
   r"""(a) En cumulant les variations, \(X_{T+h}=X_T+0{,}0004\,h+(v_{T+1}+\cdots+v_{T+h})\). Les chocs futurs étant prévus nuls, la prévision ajoute \(h\) fois la dérive à la dernière valeur : \(\widehat{X}_T(250)=8+250\times 0{,}0004=8+0{,}1=8{,}1\). La dérive de \(0{,}0004\) par jour correspond à une hausse d'environ 10 % par an, puisque \(\mathrm{e}^{0{,}1}\approx 1{,}105\).

(b) L'erreur de prévision est la somme des 250 chocs futurs, non corrélés : sa variance vaut \(250\,\sigma^2\), et son écart-type \(0{,}012\sqrt{250}\approx 0{,}012\times 15{,}81\approx 0{,}190\). L'écart-type croît comme la racine carrée de l'horizon, sans limite : c'est le propre d'une marche aléatoire. Avec des chocs gaussiens, l'intervalle à 95 % pour le logarithme vaut \(8{,}1\pm 1{,}96\times 0{,}190\approx 8{,}1\pm 0{,}372\), soit \([7{,}728\,;\,8{,}472]\). L'exponentielle étant croissante, l'intervalle pour l'indice s'obtient en prenant l'exponentielle des bornes :
\[\left[\mathrm{e}^{7{,}728}\,;\,\mathrm{e}^{8{,}472}\right]\approx[2\,270\,;\,4\,780]\]
Il entoure la valeur centrale \(\mathrm{e}^{8{,}1}\approx 3\,290\) de façon asymétrique, d'une baisse de 31 % à une hausse de 45 % : à un an, l'incertitude est considérable.""",
   r"""(a) Cumulating the changes, \(X_{T+h}=X_T+0{,}0004\,h+(v_{T+1}+\cdots+v_{T+h})\). Future shocks being forecast as zero, the forecast adds \(h\) times the drift to the last value: \(\widehat{X}_T(250)=8+250\times 0{,}0004=8+0{,}1=8{,}1\). The drift of \(0{,}0004\) per day corresponds to a rise of about 10% per year, since \(\mathrm{e}^{0{,}1}\approx 1{,}105\).

(b) The forecast error is the sum of the 250 future shocks, which are uncorrelated: its variance is \(250\,\sigma^2\), and its standard deviation \(0{,}012\sqrt{250}\approx 0{,}012\times 15{,}81\approx 0{,}190\). The standard deviation grows like the square root of the horizon, without limit: this is typical of a random walk. With Gaussian shocks, the 95% interval for the logarithm is \(8{,}1\pm 1{,}96\times 0{,}190\approx 8{,}1\pm 0{,}372\), that is \([7{,}728\,;\,8{,}472]\). The exponential being increasing, the interval for the index is obtained by taking the exponential of the bounds:
\[\left[\mathrm{e}^{7{,}728}\,;\,\mathrm{e}^{8{,}472}\right]\approx[2\,270\,;\,4\,780]\]
It surrounds the central value \(\mathrm{e}^{8{,}1}\approx 3\,290\) asymmetrically, from a 31% fall to a 45% rise: at one year, uncertainty is considerable.""")

co('6.5.1', 0, '(a) On a',
   r"""(a) Dans un ARCH(1), \(v_t=\sigma_t\varepsilon_t\) avec \(\sigma_t^2=\omega+\alpha v_{t-1}^2\) et \(\varepsilon_t\) de loi normale centrée réduite. En prenant l'espérance de \(v_t^2=\sigma_t^2\varepsilon_t^2\), et puisque \(\mathbb{E}[\varepsilon_t^2]=1\), on obtient \(\mathbb{E}[v_t^2]=\omega+\alpha\,\mathbb{E}[v_{t-1}^2]\). En régime stationnaire, les deux espérances sont égales, d'où :
\[\textbf{Var}(v_t)=\dfrac{\omega}{1-\alpha}=\dfrac{0{,}4}{1-0{,}5}=0{,}8\]
Le moment d'ordre quatre s'obtient de la même façon à partir de \(\mathbb{E}[\varepsilon_t^4]=3\) ; il est fini lorsque \(3\alpha^2<1\), ce qui est le cas ici, puisque \(3\alpha^2=0{,}75\). Le coefficient d'aplatissement, rapport du moment d'ordre quatre au carré de la variance, vaut alors :
\[3\,\dfrac{1-\alpha^2}{1-3\alpha^2}=3\times\dfrac{1-0{,}25}{1-0{,}75}=3\times\dfrac{0{,}75}{0{,}25}=9\]
Il est trois fois plus grand que celui d'une loi normale, égal à 3 : les queues de la distribution sont beaucoup plus épaisses, et les valeurs extrêmes beaucoup plus fréquentes.

(b) La variance conditionnelle se calcule avec le choc de la veille : \(\sigma_t^2=0{,}4+0{,}5\times 3^2=0{,}4+4{,}5=4{,}9\), soit \(\sigma_t\approx 2{,}21\). Conditionnellement au passé, \(v_t\) suit la loi normale \(\mathcal N(0\,;4{,}9)\), d'où l'intervalle à 95 % \([-1{,}96\times 2{,}21\,;\,1{,}96\times 2{,}21]\approx[-4{,}34\,;\,4{,}34]\). Il est plus de trois fois plus large qu'en période calme, où \(\sigma_t^2\) est proche de \(\omega=0{,}4\) et l'intervalle proche de \([-1{,}24\,;\,1{,}24]\) : un choc important annonce une forte volatilité le lendemain.""",
   r"""(a) In an ARCH(1), \(v_t=\sigma_t\varepsilon_t\) with \(\sigma_t^2=\omega+\alpha v_{t-1}^2\) and \(\varepsilon_t\) standard normal. Taking the expectation of \(v_t^2=\sigma_t^2\varepsilon_t^2\), and since \(\mathbb{E}[\varepsilon_t^2]=1\), we get \(\mathbb{E}[v_t^2]=\omega+\alpha\,\mathbb{E}[v_{t-1}^2]\). In the stationary regime, both expectations are equal, hence:
\[\textbf{Var}(v_t)=\dfrac{\omega}{1-\alpha}=\dfrac{0{,}4}{1-0{,}5}=0{,}8\]
The fourth moment is obtained in the same way from \(\mathbb{E}[\varepsilon_t^4]=3\); it is finite when \(3\alpha^2<1\), which is the case here, since \(3\alpha^2=0{,}75\). The kurtosis, the ratio of the fourth moment to the squared variance, then equals:
\[3\,\dfrac{1-\alpha^2}{1-3\alpha^2}=3\times\dfrac{1-0{,}25}{1-0{,}75}=3\times\dfrac{0{,}75}{0{,}25}=9\]
It is three times that of a normal distribution, equal to 3: the tails of the distribution are much thicker, and extreme values much more frequent.

(b) The conditional variance is computed with the previous day's shock: \(\sigma_t^2=0{,}4+0{,}5\times 3^2=0{,}4+4{,}5=4{,}9\), that is \(\sigma_t\approx 2{,}21\). Conditionally on the past, \(v_t\) follows the normal distribution \(\mathcal N(0\,;4{,}9)\), hence the 95% interval \([-1{,}96\times 2{,}21\,;\,1{,}96\times 2{,}21]\approx[-4{,}34\,;\,4{,}34]\). It is more than three times wider than in a calm period, where \(\sigma_t^2\) is close to \(\omega=0{,}4\) and the interval close to \([-1{,}24\,;\,1{,}24]\): a large shock heralds high volatility the next day.""")

co('6.5.1', 1, '(a) On a',
   r"""(a) Le test d'Engle régresse le carré des résidus sur ses \(q\) premiers retards. Sous l'hypothèse nulle d'absence d'effet ARCH, les coefficients des retards sont nuls, et la statistique \(nR^2\) suit approximativement une loi du \(\chi^2\) à \(q\) degrés de liberté. Ici, \(nR^2=1\,000\times 0{,}024=24\), à comparer au quantile \(7{,}81\) de la loi du \(\chi^2\) à 3 degrés de liberté. Comme \(24>7{,}81\), on rejette l'absence d'effet ARCH au niveau de 5 % : la variance des rendements dépend de leurs valeurs passées. Un \(R^2\) de \(0{,}024\) paraît faible, mais, sur 1 000 observations, il suffit à rejeter nettement l'hypothèse nulle.

(b) Oui. Dans un modèle ARCH, \(\mathbb{E}[v_t\,|\,\mathcal F_{t-1}]=0\), si bien que les rendements sont non autocorrélés : ils forment un bruit blanc, et aucune autocorrélation ne permet de prévoir leur signe. Mais leur variance conditionnelle, \(\sigma_t^2=\omega+\alpha v_{t-1}^2\), dépend du passé : un grand rendement, positif ou négatif, annonce une forte variabilité. Les carrés des rendements sont donc autocorrélés, et les rendements ne sont pas indépendants. L'absence de corrélation n'implique pas l'indépendance.""",
   r"""(a) Engle's test regresses the squared residuals on their first \(q\) lags. Under the null hypothesis of no ARCH effect, the coefficients of the lags are zero, and the statistic \(nR^2\) approximately follows a \(\chi^2\) distribution with \(q\) degrees of freedom. Here, \(nR^2=1\,000\times 0{,}024=24\), to be compared with the quantile \(7{,}81\) of the \(\chi^2\) distribution with 3 degrees of freedom. As \(24>7{,}81\), the absence of ARCH effect is rejected at the 5% level: the variance of returns depends on their past values. An \(R^2\) of \(0{,}024\) looks small, but, on 1,000 observations, it is enough to reject the null hypothesis clearly.

(b) Yes. In an ARCH model, \(\mathbb{E}[v_t\,|\,\mathcal F_{t-1}]=0\), so that returns are not autocorrelated: they form a white noise, and no autocorrelation allows predicting their sign. But their conditional variance, \(\sigma_t^2=\omega+\alpha v_{t-1}^2\), depends on the past: a large return, positive or negative, heralds high variability. The squared returns are therefore autocorrelated, and returns are not independent. Absence of correlation does not imply independence.""")

co('6.5.2', 0, '(a) On a',
   r"""(a) Dans un GARCH(1,1), \(\sigma_t^2=\omega+\alpha v_{t-1}^2+\beta\sigma_{t-1}^2\). En prenant l'espérance, et puisque \(\mathbb{E}[v_{t-1}^2]=\mathbb{E}[\sigma_{t-1}^2]\), la variance non conditionnelle \(\overline{\sigma}^2\) vérifie \(\overline{\sigma}^2=\omega+(\alpha+\beta)\,\overline{\sigma}^2\), d'où :
\[\overline{\sigma}^2=\dfrac{\omega}{1-\alpha-\beta}=\dfrac{0{,}02}{1-0{,}98}=\dfrac{0{,}02}{0{,}02}=1\]
Cette formule suppose \(\alpha+\beta<1\), ce qui est le cas ici. La volatilité quotidienne vaut \(\sqrt{1}=1\) %. Les rendements quotidiens étant non corrélés, leurs variances s'ajoutent sur l'année : la variance annuelle vaut \(250\times 1=250\), et la volatilité annuelle \(\sqrt{250}\approx 15{,}8\) %.

(b) Comme \(\mathbb{E}[v_t^2\,|\,\mathcal F_{t-1}]=\sigma_t^2\), l'équation donne, en espérance conditionnelle, \(\mathbb{E}[\sigma_{t+1}^2-\overline{\sigma}^2\,|\,\mathcal F_{t-1}]=(\alpha+\beta)(\sigma_t^2-\overline{\sigma}^2)\) : chaque jour, l'écart de la variance à sa valeur de long terme est multiplié en moyenne par \(\alpha+\beta=0{,}98\). Après \(h\) jours, il ne reste que la fraction \(0{,}98^h\) d'un choc de volatilité. La demi-vie est le nombre de jours au bout duquel cette fraction vaut \(\frac{1}{2}\) :
\[0{,}98^h=0{,}5\iff h=\dfrac{\ln 0{,}5}{\ln 0{,}98}\approx\dfrac{-0{,}693}{-0{,}0202}\approx 34{,}3\]
Un choc de volatilité met environ 34 jours de bourse, soit un mois et demi, à se résorber de moitié : la volatilité est très persistante.

(c) D'après le calcul précédent, l'écart à la variance de long terme est multiplié par \(0{,}98\) à chaque jour supplémentaire. Entre la variance prévue pour demain, \(\sigma_{T+1}^2\), et celle du dixième jour, \(\sigma_{T+10}^2\), il y a 9 jours, d'où :
\[\mathbb E[\sigma_{T+10}^2\,|\,\mathcal F_T]=\overline{\sigma}^2+0{,}98^9\times(\sigma_{T+1}^2-\overline{\sigma}^2)\approx 1+0{,}834\times 2\approx 2{,}67\]
La variance prévue reste très supérieure à sa valeur de long terme : elle ne revient que lentement vers 1.""",
   r"""(a) In a GARCH(1,1), \(\sigma_t^2=\omega+\alpha v_{t-1}^2+\beta\sigma_{t-1}^2\). Taking expectations, and since \(\mathbb{E}[v_{t-1}^2]=\mathbb{E}[\sigma_{t-1}^2]\), the unconditional variance \(\overline{\sigma}^2\) satisfies \(\overline{\sigma}^2=\omega+(\alpha+\beta)\,\overline{\sigma}^2\), hence:
\[\overline{\sigma}^2=\dfrac{\omega}{1-\alpha-\beta}=\dfrac{0{,}02}{1-0{,}98}=\dfrac{0{,}02}{0{,}02}=1\]
This formula assumes \(\alpha+\beta<1\), which is the case here. Daily volatility is \(\sqrt{1}=1\)%. Daily returns being uncorrelated, their variances add up over the year: the annual variance is \(250\times 1=250\), and annual volatility \(\sqrt{250}\approx 15{,}8\)%.

(b) Since \(\mathbb{E}[v_t^2\,|\,\mathcal F_{t-1}]=\sigma_t^2\), the equation gives, in conditional expectation, \(\mathbb{E}[\sigma_{t+1}^2-\overline{\sigma}^2\,|\,\mathcal F_{t-1}]=(\alpha+\beta)(\sigma_t^2-\overline{\sigma}^2)\): each day, the gap between the variance and its long-run value is multiplied on average by \(\alpha+\beta=0{,}98\). After \(h\) days, only the fraction \(0{,}98^h\) of a volatility shock remains. The half-life is the number of days after which this fraction equals \(\frac{1}{2}\):
\[0{,}98^h=0{,}5\iff h=\dfrac{\ln 0{,}5}{\ln 0{,}98}\approx\dfrac{-0{,}693}{-0{,}0202}\approx 34{,}3\]
A volatility shock takes about 34 trading days, that is a month and a half, to be halved: volatility is very persistent.

(c) According to the previous computation, the gap to the long-run variance is multiplied by \(0{,}98\) for each additional day. Between the variance forecast for tomorrow, \(\sigma_{T+1}^2\), and that of the tenth day, \(\sigma_{T+10}^2\), there are 9 days, hence:
\[\mathbb E[\sigma_{T+10}^2\,|\,\mathcal F_T]=\overline{\sigma}^2+0{,}98^9\times(\sigma_{T+1}^2-\overline{\sigma}^2)\approx 1+0{,}834\times 2\approx 2{,}67\]
The forecast variance remains well above its long-run value: it only slowly returns to 1.""")

co('7.1.2', 0, '(a) On a',
   r"""(a) Dans un modèle Tobit, \(Y_i^*=\textbf{x}_i^T\textbf{b}+u_i\) avec \(u_i\) de loi \(\mathcal N(0,\sigma^2)\), et l'on observe \(Y_i=\max(0,Y_i^*)\). L'individu fait du bénévolat lorsque \(Y_i^*>0\), soit \(u_i>-\textbf{x}_i^T\textbf{b}\). En divisant par \(\sigma\) et en utilisant la symétrie de la loi normale, \(\P(Y_i>0)=\Phi(\textbf{x}_i^T\textbf{b}/\sigma)\). On pose \(z_i:=\textbf{x}_i^T\widehat{\textbf{b}}/\widehat{\sigma}=-1/4=-0{,}25\), d'où \(\P(Y_i>0)\approx\Phi(-0{,}25)\approx 0{,}401\).

(b) L'espérance de \(Y_i\) combine la probabilité qu'il soit positif et la valeur moyenne qu'il prend alors. Pour le modèle Tobit, le cours donne :
\[\mathbb{E}[Y_i]=\Phi(z_i)\,\textbf{x}_i^T\widehat{\textbf{b}}+\widehat{\sigma}\,\varphi(z_i)\approx 0{,}401\times(-1)+4\times 0{,}387=-0{,}401+1{,}548\approx 1{,}147\]
soit environ \(1{,}15\) heure par semaine. Sachant que l'individu fait du bénévolat, on divise par la probabilité qu'il en fasse : \(\mathbb{E}[Y_i\,|\,Y_i>0]=\mathbb{E}[Y_i]/\P(Y_i>0)\approx 1{,}147/0{,}401\approx 2{,}86\) heures. On le retrouve par l'espérance d'une loi normale tronquée, \(\textbf{x}_i^T\widehat{\textbf{b}}+\widehat{\sigma}\,\varphi(z_i)/\Phi(z_i)\approx -1+4\times 0{,}387/0{,}401\approx -1+3{,}86=2{,}86\).

(c) Dans un Tobit, l'effet marginal d'un régresseur sur l'espérance de \(Y_i\) est son coefficient multiplié par la probabilité que \(Y_i\) soit positif, \(\Phi(z_i)\). Ici, \(0{,}401\times 0{,}2\approx 0{,}080\) heure par année d'âge, soit environ 40 % du coefficient. Le coefficient \(0{,}2\) mesure l'effet sur la variable latente \(Y_i^*\) ; une année de plus ne se traduit en heures observées que pour les individus qui font, ou se mettent à faire, du bénévolat, d'où la pondération par \(\Phi(z_i)\).""",
   r"""(a) In a Tobit model, \(Y_i^*=\textbf{x}_i^T\textbf{b}+u_i\) with \(u_i\) following \(\mathcal N(0,\sigma^2)\), and \(Y_i=\max(0,Y_i^*)\) is observed. The individual volunteers when \(Y_i^*>0\), that is \(u_i>-\textbf{x}_i^T\textbf{b}\). Dividing by \(\sigma\) and using the symmetry of the normal distribution, \(\P(Y_i>0)=\Phi(\textbf{x}_i^T\textbf{b}/\sigma)\). We set \(z_i:=\textbf{x}_i^T\widehat{\textbf{b}}/\widehat{\sigma}=-1/4=-0{,}25\), hence \(\P(Y_i>0)\approx\Phi(-0{,}25)\approx 0{,}401\).

(b) The expectation of \(Y_i\) combines the probability that it is positive and the mean value it then takes. For the Tobit model, the course gives:
\[\mathbb{E}[Y_i]=\Phi(z_i)\,\textbf{x}_i^T\widehat{\textbf{b}}+\widehat{\sigma}\,\varphi(z_i)\approx 0{,}401\times(-1)+4\times 0{,}387=-0{,}401+1{,}548\approx 1{,}147\]
that is about \(1{,}15\) hours per week. Given that the individual volunteers, we divide by the probability of doing so: \(\mathbb{E}[Y_i\,|\,Y_i>0]=\mathbb{E}[Y_i]/\P(Y_i>0)\approx 1{,}147/0{,}401\approx 2{,}86\) hours. This is recovered with the expectation of a truncated normal distribution, \(\textbf{x}_i^T\widehat{\textbf{b}}+\widehat{\sigma}\,\varphi(z_i)/\Phi(z_i)\approx -1+4\times 0{,}387/0{,}401\approx -1+3{,}86=2{,}86\).

(c) In a Tobit, the marginal effect of a regressor on the expectation of \(Y_i\) is its coefficient multiplied by the probability that \(Y_i\) is positive, \(\Phi(z_i)\). Here, \(0{,}401\times 0{,}2\approx 0{,}080\) hour per year of age, that is about 40% of the coefficient. The coefficient \(0{,}2\) measures the effect on the latent variable \(Y_i^*\); one more year only translates into observed hours for individuals who volunteer, or start volunteering, hence the weighting by \(\Phi(z_i)\).""")

# ---------------------------------------------------------------------------- IA, data mining, économétrie appliquée
co('IAF.1.2', 0, '(a) On a',
   r"""(a) La similarité cosinus est le produit scalaire des deux vecteurs divisé par le produit de leurs normes. Pour \(\textbf{u}\) et \(\textbf{v}\), \(\textbf{u}^T\textbf{v}=2\times 1+1\times 2+0\times 0=4\), et les normes valent \(\Vert\textbf{u}\Vert=\sqrt{4+1+0}=\sqrt{5}\) et \(\Vert\textbf{v}\Vert=\sqrt{1+4+0}=\sqrt{5}\), d'où :
\[\cos(\textbf{u},\textbf{v})=\dfrac{\textbf{u}^T\textbf{v}}{\Vert\textbf{u}\Vert\,\Vert\textbf{v}\Vert}=\dfrac{4}{\sqrt{5}\times\sqrt{5}}=\dfrac{4}{5}=0{,}8\]
Pour \(\textbf{u}\) et \(\textbf{w}\), \(\textbf{u}^T\textbf{w}=2\times 0+1\times 0+0\times 3=0\) : le cosinus est nul, quelle que soit la norme de \(\textbf{w}\).

(b) Un cosinus proche de 1 signifie que deux vecteurs pointent presque dans la même direction ; un cosinus nul, qu'ils sont orthogonaux. Les plongements sont appris de façon que des tokens qui apparaissent dans les mêmes contextes aient des vecteurs proches : les tokens de plongements \(\textbf{u}\) et \(\textbf{v}\), de cosinus \(0{,}8\), sont employés dans des contextes semblables. Le token de plongement \(\textbf{w}\), orthogonal aux deux autres, est employé dans des contextes sans rapport.

(c) Multiplier \(\textbf{v}\) par 10 multiplie le produit scalaire par 10, puisque \(\textbf{u}^T(10\textbf{v})=40\), et la norme de \(\textbf{v}\) aussi, puisque \(\Vert 10\textbf{v}\Vert=10\sqrt{5}\). Le rapport ne change pas : \(\cos(\textbf{u},10\textbf{v})=\frac{40}{\sqrt{5}\times 10\sqrt{5}}=0{,}8\). La similarité cosinus ne dépend que de la direction des vecteurs, pas de leur norme : c'est pourquoi on la préfère au simple produit scalaire pour comparer des plongements.""",
   r"""(a) The cosine similarity is the dot product of the two vectors divided by the product of their norms. For \(\textbf{u}\) and \(\textbf{v}\), \(\textbf{u}^T\textbf{v}=2\times 1+1\times 2+0\times 0=4\), and the norms are \(\Vert\textbf{u}\Vert=\sqrt{4+1+0}=\sqrt{5}\) and \(\Vert\textbf{v}\Vert=\sqrt{1+4+0}=\sqrt{5}\), hence:
\[\cos(\textbf{u},\textbf{v})=\dfrac{\textbf{u}^T\textbf{v}}{\Vert\textbf{u}\Vert\,\Vert\textbf{v}\Vert}=\dfrac{4}{\sqrt{5}\times\sqrt{5}}=\dfrac{4}{5}=0{,}8\]
For \(\textbf{u}\) and \(\textbf{w}\), \(\textbf{u}^T\textbf{w}=2\times 0+1\times 0+0\times 3=0\): the cosine is zero, whatever the norm of \(\textbf{w}\).

(b) A cosine close to 1 means that two vectors point almost in the same direction; a zero cosine, that they are orthogonal. Embeddings are learnt so that tokens appearing in the same contexts have close vectors: the tokens with embeddings \(\textbf{u}\) and \(\textbf{v}\), with cosine \(0{,}8\), are used in similar contexts. The token with embedding \(\textbf{w}\), orthogonal to the other two, is used in unrelated contexts.

(c) Multiplying \(\textbf{v}\) by 10 multiplies the dot product by 10, since \(\textbf{u}^T(10\textbf{v})=40\), and the norm of \(\textbf{v}\) too, since \(\Vert 10\textbf{v}\Vert=10\sqrt{5}\). The ratio does not change: \(\cos(\textbf{u},10\textbf{v})=\frac{40}{\sqrt{5}\times 10\sqrt{5}}=0{,}8\). Cosine similarity only depends on the direction of the vectors, not on their norm: this is why it is preferred to the plain dot product for comparing embeddings.""")

co('IAF.2.1', 0, '(a) On a',
   r"""(a) Le score d'attention du token 1 envers le token \(j\) est le produit scalaire de sa requête et de la clef de \(j\), divisé par \(\sqrt{d_k}\) pour que les scores gardent un ordre de grandeur stable quand la dimension augmente. Les produits scalaires valent \(\textbf{q}_1^T\textbf{k}_1=1\times 2+0\times 0+1\times 0+0\times 0=2\) et \(\textbf{q}_1^T\textbf{k}_2=1\times 0+0\times 0+1\times 2+0\times 2=2\). Avec \(\sqrt{d_k}=\sqrt{4}=2\), les scores valent \(s_{1,1}=2/2=1\) et \(s_{1,2}=2/2=1\).

(b) Les poids d'attention s'obtiennent en appliquant la fonction softmax aux scores :
\[a_{1,1}=\dfrac{\mathrm{e}^{s_{1,1}}}{\mathrm{e}^{s_{1,1}}+\mathrm{e}^{s_{1,2}}}=\dfrac{\mathrm{e}}{\mathrm{e}+\mathrm{e}}=0{,}5\qquad a_{1,2}=\dfrac{\mathrm{e}^{s_{1,2}}}{\mathrm{e}^{s_{1,1}}+\mathrm{e}^{s_{1,2}}}=0{,}5\]
Les deux scores étant égaux, les poids sont égaux. La sortie est la moyenne des valeurs pondérée par ces poids : \(\textbf{z}_1=a_{1,1}\textbf{v}_1+a_{1,2}\textbf{v}_2=0{,}5\,(1,0)+0{,}5\,(0,1)=(0{,}5\,;0{,}5)\). Le token 1 accorde autant d'attention à lui-même qu'au token 2, et sa sortie mélange à parts égales leurs valeurs.

(c) Un masque causal interdit à chaque token de consulter les tokens qui le suivent : on fixe à \(-\infty\) les scores correspondants avant la softmax, ce qui annule leurs poids. Le premier token ne peut donc consulter que lui-même : \(a_{1,1}=\mathrm{e}^{1}/\mathrm{e}^{1}=1\), \(a_{1,2}=0\) et \(\textbf{z}_1=\textbf{v}_1=(1\,;\,0)\). C'est ce masque qui permet d'entraîner un modèle de langage à prédire chaque token sans qu'il puisse voir les suivants.""",
   r"""(a) The attention score of token 1 towards token \(j\) is the dot product of its query and the key of \(j\), divided by \(\sqrt{d_k}\) so that the scores keep a stable order of magnitude as the dimension increases. The dot products are \(\textbf{q}_1^T\textbf{k}_1=1\times 2+0\times 0+1\times 0+0\times 0=2\) and \(\textbf{q}_1^T\textbf{k}_2=1\times 0+0\times 0+1\times 2+0\times 2=2\). With \(\sqrt{d_k}=\sqrt{4}=2\), the scores are \(s_{1,1}=2/2=1\) and \(s_{1,2}=2/2=1\).

(b) The attention weights are obtained by applying the softmax function to the scores:
\[a_{1,1}=\dfrac{\mathrm{e}^{s_{1,1}}}{\mathrm{e}^{s_{1,1}}+\mathrm{e}^{s_{1,2}}}=\dfrac{\mathrm{e}}{\mathrm{e}+\mathrm{e}}=0{,}5\qquad a_{1,2}=\dfrac{\mathrm{e}^{s_{1,2}}}{\mathrm{e}^{s_{1,1}}+\mathrm{e}^{s_{1,2}}}=0{,}5\]
The two scores being equal, the weights are equal. The output is the mean of the values weighted by these weights: \(\textbf{z}_1=a_{1,1}\textbf{v}_1+a_{1,2}\textbf{v}_2=0{,}5\,(1,0)+0{,}5\,(0,1)=(0{,}5\,;0{,}5)\). Token 1 pays as much attention to itself as to token 2, and its output mixes their values in equal parts.

(c) A causal mask forbids each token from consulting the tokens that follow it: the corresponding scores are set to \(-\infty\) before the softmax, which cancels their weights. The first token can therefore only consult itself: \(a_{1,1}=\mathrm{e}^{1}/\mathrm{e}^{1}=1\), \(a_{1,2}=0\) and \(\textbf{z}_1=\textbf{v}_1=(1\,;\,0)\). This mask is what allows training a language model to predict each token without seeing the following ones.""")

co('B.3.1', 0, '(a) On a',
   r"""(a) La somme des carrés inter-groupes mesure la dispersion des moyennes des groupes autour de la moyenne générale, chaque écart au carré étant pondéré par l'effectif du groupe, ici 4 :
\[\text{SC}_{\text{inter}}=4\left((10-13)^2+(12-13)^2+(17-13)^2\right)=4\times(9+1+16)=104\]
(b) Avec \(k=3\) groupes et \(n=12\) observations, la somme inter-groupes a \(k-1=2\) degrés de liberté, et la somme intra-groupes \(n-k=9\). On divise chaque somme par son nombre de degrés de liberté pour obtenir les carrés moyens, puis on forme leur rapport :
\[\widehat{F}=\dfrac{\text{SC}_{\text{inter}}/(k-1)}{\text{SC}_{\text{intra}}/(n-k)}=\dfrac{104/2}{60/9}\approx\dfrac{52}{6{,}67}\approx 7{,}8\]
Sous l'hypothèse d'égalité des trois moyennes, \(\widehat{F}\) suit une loi de Fisher à 2 et 9 degrés de liberté. Comme \(7{,}8>4{,}26\), on rejette l'égalité des moyennes au niveau de confiance 95 % : le panier moyen diffère selon le groupe. Les écarts entre groupes, mesurés par le carré moyen inter-groupes, sont près de huit fois plus grands que ce que laisserait attendre la dispersion au sein des groupes.

(c) Le test de Fisher suppose que la variable suit une loi normale dans chaque groupe, ce que l'on vérifie par exemple avec le test de Shapiro-Wilk ; que les variances des groupes sont égales, ce que l'on vérifie avec le test de Levene ; et que les observations sont indépendantes, ce qui dépend de la façon dont les clients ont été choisis. Avec quatre clients par groupe, ces vérifications sont fragiles, et la conclusion doit être prise avec prudence.""",
   r"""(a) The between-group sum of squares measures the dispersion of the group means around the overall mean, each squared deviation being weighted by the size of the group, here 4:
\[\text{SC}_{\text{inter}}=4\left((10-13)^2+(12-13)^2+(17-13)^2\right)=4\times(9+1+16)=104\]
(b) With \(k=3\) groups and \(n=12\) observations, the between-group sum has \(k-1=2\) degrees of freedom, and the within-group sum \(n-k=9\). Each sum is divided by its number of degrees of freedom to get the mean squares, then their ratio is formed:
\[\widehat{F}=\dfrac{\text{SC}_{\text{inter}}/(k-1)}{\text{SC}_{\text{intra}}/(n-k)}=\dfrac{104/2}{60/9}\approx\dfrac{52}{6{,}67}\approx 7{,}8\]
Under the hypothesis of equal means, \(\widehat{F}\) follows a Fisher distribution with 2 and 9 degrees of freedom. As \(7{,}8>4{,}26\), the equality of means is rejected at the 95% confidence level: the average basket differs across groups. The gaps between groups, measured by the between-group mean square, are almost eight times larger than what the dispersion within the groups would lead one to expect.

(c) The Fisher test assumes that the variable follows a normal distribution in each group, which is checked for instance with the Shapiro-Wilk test; that the variances of the groups are equal, which is checked with Levene's test; and that the observations are independent, which depends on how the customers were chosen. With four customers per group, these checks are fragile, and the conclusion must be taken with caution.""")

co('B.4.2', 0, '(a) On a',
   r"""(a) En ACP normée, chaque variable est centrée et réduite, donc de variance 1 : l'inertie totale du nuage, somme des variances, est égale au nombre de variables, 4. Les valeurs propres décomposent cette inertie entre les axes : \(2{,}2+1{,}1+0{,}5+0{,}2=4\). La somme est bien vérifiée.

(b) L'inertie projetée sur le premier plan factoriel est la somme des deux premières valeurs propres, \(2{,}2+1{,}1=3{,}3\), soit une part de \(3{,}3/4=82{,}5\) % de l'inertie totale. Le premier axe en représente à lui seul \(2{,}2/4=55\) %, et le second \(1{,}1/4=27{,}5\) %. Le premier plan donne donc une image fidèle du nuage : les distances entre individus y sont peu déformées.

(c) Le critère de Kaiser retient les axes dont la valeur propre dépasse la moyenne des valeurs propres, qui vaut 1 en ACP normée : un tel axe résume plus d'information qu'une variable initiale. Ici, \(2{,}2\) et \(1{,}1\) dépassent 1, mais pas \(0{,}5\) ni \(0{,}2\) : on retient deux axes, ce que confirme la part de \(82{,}5\) % du premier plan.""",
   r"""(a) In standardised PCA, each variable is centred and scaled, hence has variance 1: the total inertia of the cloud, the sum of the variances, equals the number of variables, 4. The eigenvalues split this inertia between the axes: \(2{,}2+1{,}1+0{,}5+0{,}2=4\). The sum does check out.

(b) The inertia projected on the first factorial plane is the sum of the first two eigenvalues, \(2{,}2+1{,}1=3{,}3\), that is a share of \(3{,}3/4=82{,}5\)% of the total inertia. The first axis alone represents \(2{,}2/4=55\)% of it, and the second \(1{,}1/4=27{,}5\)%. The first plane therefore gives a faithful picture of the cloud: the distances between individuals are little distorted.

(c) Kaiser's criterion retains the axes whose eigenvalue exceeds the mean of the eigenvalues, which equals 1 in standardised PCA: such an axis sums up more information than an initial variable. Here, \(2{,}2\) and \(1{,}1\) exceed 1, but not \(0{,}5\) or \(0{,}2\): two axes are retained, which the \(82{,}5\)% share of the first plane confirms.""")

co('B.5.2', 0, '(a) Profils-lignes',
   r"""(a) Le profil-ligne d'une modalité est sa ligne divisée par son total. La ligne « en ligne » vaut \((30,20)\), de total 50 : son profil est \((30/50\,;20/50)=(0{,}6\,;0{,}4)\). La ligne « en magasin » vaut \((10,40)\), de total 50 : son profil est \((0{,}2\,;0{,}8)\). Le profil moyen est la marge des colonnes divisée par l'effectif total, \((40/100\,;60/100)\), soit \(\textbf{c}=(0{,}4\,;0{,}6)\) : 40 % des clients ont moins de 35 ans. Les acheteurs en ligne sont plus jeunes que l'ensemble des clients, les acheteurs en magasin plus âgés.

(b) La distance du \(\chi^2\) somme les carrés des écarts entre profils, chacun divisé par la fréquence de la colonne correspondante :
\[d^2_{\chi^2}=\dfrac{(0{,}6-0{,}2)^2}{0{,}4}+\dfrac{(0{,}4-0{,}8)^2}{0{,}6}=\dfrac{0{,}16}{0{,}4}+\dfrac{0{,}16}{0{,}6}\approx 0{,}4+0{,}267\approx 0{,}667\]
L'inertie du nuage est la somme des distances au carré de chaque profil au profil moyen, pondérées par les poids des lignes, ici \(50/100=0{,}5\) chacune. Chaque profil s'écarte de \(0{,}2\) du profil moyen sur chaque colonne, d'où une distance au carré de \(\frac{0{,}2^2}{0{,}4}+\frac{0{,}2^2}{0{,}6}\approx 0{,}1+0{,}067\approx 0{,}167\), et une inertie \(I\approx 0{,}5\times 0{,}167+0{,}5\times 0{,}167\approx 0{,}167\). Comme \(D^2\approx 16{,}7\) et \(n=100\), on vérifie que \(\frac{D^2}{n}\approx 0{,}167\) : l'inertie du nuage des profils mesure l'écart à l'indépendance, indépendamment de l'effectif total.""",
   r"""(a) The row profile of a category is its row divided by its total. The row “online” is \((30,20)\), with total 50: its profile is \((30/50\,;20/50)=(0{,}6\,;0{,}4)\). The row “in store” is \((10,40)\), with total 50: its profile is \((0{,}2\,;0{,}8)\). The average profile is the column margin divided by the total count, \((40/100\,;60/100)\), that is \(\textbf{c}=(0{,}4\,;0{,}6)\): 40% of customers are under 35. Online buyers are younger than customers as a whole, in-store buyers older.

(b) The \(\chi^2\) distance adds up the squared gaps between profiles, each divided by the frequency of the corresponding column:
\[d^2_{\chi^2}=\dfrac{(0{,}6-0{,}2)^2}{0{,}4}+\dfrac{(0{,}4-0{,}8)^2}{0{,}6}=\dfrac{0{,}16}{0{,}4}+\dfrac{0{,}16}{0{,}6}\approx 0{,}4+0{,}267\approx 0{,}667\]
The inertia of the cloud is the sum of the squared distances of each profile to the average profile, weighted by the row weights, here \(50/100=0{,}5\) each. Each profile lies \(0{,}2\) away from the average profile on each column, hence a squared distance of \(\frac{0{,}2^2}{0{,}4}+\frac{0{,}2^2}{0{,}6}\approx 0{,}1+0{,}067\approx 0{,}167\), and an inertia \(I\approx 0{,}5\times 0{,}167+0{,}5\times 0{,}167\approx 0{,}167\). Since \(D^2\approx 16{,}7\) and \(n=100\), one checks that \(\frac{D^2}{n}\approx 0{,}167\): the inertia of the cloud of profiles measures the departure from independence, independently of the total count.""")

co('B.5.4', 0, '(a) On a',
   r"""(a) La contribution d'une modalité à un axe est sa part dans l'inertie de cet axe : sa masse multipliée par le carré de sa coordonnée, divisée par la valeur propre, qui est l'inertie totale de l'axe. Le cosinus carré est la part de sa distance au carré au profil moyen restituée par sa projection sur l'axe :
\[\text{CTR}_1(i)=\dfrac{f_{i,\bullet}\,\psi_{i,1}^2}{\lambda_1}=\dfrac{0{,}1\times 0{,}64}{0{,}2}=0{,}32\qquad\cos^2_1(i)=\dfrac{\psi_{i,1}^2}{d^2}=\dfrac{0{,}64}{0{,}8}=0{,}8\]
(b) Les deux indicateurs répondent à deux questions différentes. La contribution regarde l'axe : la modalité apporte 32 % de l'inertie de l'axe 1, bien plus que sa masse, 10 % ; elle participe fortement à sa construction, et c'est à partir de telles modalités que l'on interprète l'axe. Le cosinus carré regarde la modalité : 80 % de son écart au profil moyen est visible sur l'axe 1, si bien que sa position sur cet axe reflète fidèlement son profil. Une modalité peut avoir une forte contribution et un faible cosinus carré, ou l'inverse : on vérifie les deux avant d'interpréter.""",
   r"""(a) The contribution of a category to an axis is its share in the inertia of this axis: its mass multiplied by the square of its coordinate, divided by the eigenvalue, which is the total inertia of the axis. The squared cosine is the share of its squared distance to the average profile that is rendered by its projection on the axis:
\[\text{CTR}_1(i)=\dfrac{f_{i,\bullet}\,\psi_{i,1}^2}{\lambda_1}=\dfrac{0{,}1\times 0{,}64}{0{,}2}=0{,}32\qquad\cos^2_1(i)=\dfrac{\psi_{i,1}^2}{d^2}=\dfrac{0{,}64}{0{,}8}=0{,}8\]
(b) The two indicators answer two different questions. The contribution looks at the axis: the category brings 32% of the inertia of axis 1, much more than its mass, 10%; it takes a large part in its construction, and the axis is interpreted from such categories. The squared cosine looks at the category: 80% of its gap to the average profile is visible on axis 1, so that its position on this axis faithfully reflects its profile. A category can have a large contribution and a small squared cosine, or the reverse: both are checked before interpreting.""")

co('B.6.1', 0, '(a) Avec',
   r"""(a) Le tableau disjonctif complet consacre une colonne à chaque modalité de chaque variable, ici H, F, oui, non et sans opinion, et une ligne à chaque individu ; il porte un 1 dans la colonne de la modalité que présente l'individu pour chaque variable, et 0 ailleurs :
\[\textbf{X}=\begin{pmatrix}1&0&1&0&0\\0&1&1&0&0\\0&1&0&1&0\\1&0&0&0&1\end{pmatrix}\]
Chaque individu présente exactement une modalité de chacune des \(s=2\) variables : chaque ligne somme à 2, et le tableau entier à \(ns=4\times 2=8\). Les sommes des colonnes sont les effectifs des modalités : 2 hommes, 2 femmes, 2 oui, 1 non et 1 sans opinion.

(b) Le tableau de Burt est \(\textbf{X}^T\textbf{X}\) : son terme de la ligne \(j\) et de la colonne \(\ell\) compte les individus qui présentent à la fois les modalités \(j\) et \(\ell\). Les blocs diagonaux croisent une variable avec elle-même : deux modalités différentes d'une même variable ne sont jamais présentes ensemble, si bien que ces blocs sont diagonaux, et contiennent les effectifs des modalités, \(\text{diag}(2,2)\) pour le sexe et \(\text{diag}(2,1,1)\) pour l'avis. Les blocs hors de la diagonale croisent deux variables différentes : ce sont leurs tableaux de contingence. Ici, le bloc qui croise le sexe, en lignes, et l'avis, en colonnes, vaut :
\[\begin{pmatrix}1&0&1\\1&1&0\end{pmatrix}\]
puisque les hommes ont répondu oui et sans opinion, et les femmes oui et non.""",
   r"""(a) The complete disjunctive table devotes one column to each category of each variable, here H, F, yes, no and no opinion, and one row to each individual; it has a 1 in the column of the category the individual presents for each variable, and 0 elsewhere:
\[\textbf{X}=\begin{pmatrix}1&0&1&0&0\\0&1&1&0&0\\0&1&0&1&0\\1&0&0&0&1\end{pmatrix}\]
Each individual presents exactly one category of each of the \(s=2\) variables: each row adds up to 2, and the whole table to \(ns=4\times 2=8\). The column sums are the counts of the categories: 2 men, 2 women, 2 yes, 1 no and 1 no opinion.

(b) Burt's table is \(\textbf{X}^T\textbf{X}\): its entry in row \(j\) and column \(\ell\) counts the individuals who present both categories \(j\) and \(\ell\). The diagonal blocks cross a variable with itself: two different categories of the same variable are never present together, so that these blocks are diagonal, and contain the counts of the categories, \(\text{diag}(2,2)\) for sex and \(\text{diag}(2,1,1)\) for the opinion. The off-diagonal blocks cross two different variables: they are their contingency tables. Here, the block crossing sex, in rows, and opinion, in columns, is:
\[\begin{pmatrix}1&0&1\\1&1&0\end{pmatrix}\]
since the men answered yes and no opinion, and the women yes and no.""")

co('B.6.3', 0, '(a) Ceux',
   r"""(a) En ACM, le codage disjonctif crée une inertie artificielle, si bien que les valeurs propres sous-estiment l'importance des premiers axes. Benzécri conseille de ne retenir que les axes dont la valeur propre dépasse la moyenne des valeurs propres, \(\frac{1}{s}=\frac{1}{4}=0{,}25\). Ici, \(\mu_1=0{,}5\) et \(\mu_2=0{,}3\) dépassent toutes deux \(0{,}25\) : on retient les deux axes.

(b) La correction de Benzécri remplace chaque valeur propre \(\mu\) supérieure à \(\frac{1}{s}\) par \(\left(\frac{s}{s-1}\right)^2\left(\mu-\frac{1}{s}\right)^2\), avec ici \(\frac{s}{s-1}=\frac{4}{3}\) :
\[\mu_1^{\text{Benz}}=\dfrac{16}{9}\times(0{,}5-0{,}25)^2=\dfrac{16}{9}\times 0{,}0625\approx 0{,}111\qquad\mu_2^{\text{Benz}}=\dfrac{16}{9}\times(0{,}3-0{,}25)^2\approx 0{,}0044\]
La part corrigée du premier axe rapporte sa valeur corrigée à la somme des valeurs corrigées, \(0{,}111+0{,}0044\approx 0{,}1155\) : elle vaut environ \(0{,}111/0{,}1155\approx 96\) %. La part brute, calculée sur l'inertie totale de l'ACM, est beaucoup plus faible : elle sous-estime fortement l'importance du premier axe, qui résume en réalité l'essentiel de la structure.""",
   r"""(a) In MCA, disjunctive coding creates artificial inertia, so that the eigenvalues underestimate the importance of the first axes. Benzécri advises retaining only the axes whose eigenvalue exceeds the mean of the eigenvalues, \(\frac{1}{s}=\frac{1}{4}=0{,}25\). Here, \(\mu_1=0{,}5\) and \(\mu_2=0{,}3\) both exceed \(0{,}25\): both axes are retained.

(b) Benzécri's correction replaces each eigenvalue \(\mu\) above \(\frac{1}{s}\) by \(\left(\frac{s}{s-1}\right)^2\left(\mu-\frac{1}{s}\right)^2\), with here \(\frac{s}{s-1}=\frac{4}{3}\):
\[\mu_1^{\text{Benz}}=\dfrac{16}{9}\times(0{,}5-0{,}25)^2=\dfrac{16}{9}\times 0{,}0625\approx 0{,}111\qquad\mu_2^{\text{Benz}}=\dfrac{16}{9}\times(0{,}3-0{,}25)^2\approx 0{,}0044\]
The corrected share of the first axis divides its corrected value by the sum of the corrected values, \(0{,}111+0{,}0044\approx 0{,}1155\): it is about \(0{,}111/0{,}1155\approx 96\)%. The raw share, computed on the total inertia of the MCA, is much smaller: it strongly underestimates the importance of the first axis, which actually sums up most of the structure.""")

co('B.6.4', 0, '(a) La valeur',
   r"""(a) En ACM, la valeur propre d'un axe est la moyenne des rapports de corrélation entre les variables et la composante principale de cet axe. Le rapport de corrélation d'une variable qualitative avec une composante est la part de la variance de la composante expliquée par les modalités de la variable, comme un coefficient de détermination d'analyse de la variance. Ici :
\[\mu_1=\dfrac{0{,}6+0{,}3+0{,}3}{3}=\dfrac{1{,}2}{3}=0{,}4\]
(b) La première variable, dont le rapport de corrélation vaut \(0{,}6\) : 60 % de la variance de la première composante s'explique par ses modalités, contre 30 % pour chacune des deux autres. C'est elle qui discrimine le mieux les individus le long de l'axe, ses modalités y occupant des positions très différentes, et c'est par elle que l'on commence pour interpréter cet axe.""",
   r"""(a) In MCA, the eigenvalue of an axis is the mean of the correlation ratios between the variables and the principal component of this axis. The correlation ratio of a qualitative variable with a component is the share of the variance of the component explained by the categories of the variable, like a coefficient of determination in analysis of variance. Here:
\[\mu_1=\dfrac{0{,}6+0{,}3+0{,}3}{3}=\dfrac{1{,}2}{3}=0{,}4\]
(b) The first variable, whose correlation ratio is \(0{,}6\): 60% of the variance of the first component is explained by its categories, against 30% for each of the other two. It is the one that best discriminates individuals along the axis, its categories occupying very different positions on it, and it is the starting point for interpreting this axis.""")

co('A.5.1', 0, '(a) Les deux',
   r"""(a) En R, x vaut \((2,4,6)\), et x[2] désigne son deuxième terme, puisque R numérote à partir de 1 : il vaut 4. En Python, x[1] désigne aussi le deuxième terme, puisque Python numérote à partir de 0 : il vaut 4. Ensuite, 1:3 en R et np.arange(1, 4) en Python produisent tous deux \((1,2,3)\) ; concaténés avec x, ils donnent le vecteur \((2,4,6,1,2,3)\), de longueur 6. Les deux langages renvoient donc 4, puis 6.

(b) En R, seq(from = 1, to = 2, by = 0.25) part de 1 et ajoute \(0{,}25\) jusqu'à atteindre 2, borne incluse : \((1\,;1{,}25\,;1{,}5\,;1{,}75\,;2)\). En Python, np.arange(1, 2.25, 0.25) part de 1 et ajoute \(0{,}25\) tant que la valeur reste strictement inférieure à \(2{,}25\) : la borne de droite est exclue, d'où le choix de \(2{,}25\) pour obtenir la même suite de cinq termes. Avec np.arange(1, 2, 0.25), on n'obtiendrait que quatre termes, sans le 2.

(c) R numérote les termes à partir de 1, et Python à partir de 0 : le deuxième terme s'écrit x[2] en R et x[1] en Python. De même, les suites de Python excluent la borne de droite, alors que celles de R l'incluent. Ces deux différences sont la source d'erreurs la plus fréquente lorsque l'on passe d'un langage à l'autre.""",
   r"""(a) In R, x is \((2,4,6)\), and x[2] denotes its second term, since R counts from 1: it equals 4. In Python, x[1] also denotes the second term, since Python counts from 0: it equals 4. Then, 1:3 in R and np.arange(1, 4) in Python both produce \((1,2,3)\); concatenated with x, they give the vector \((2,4,6,1,2,3)\), of length 6. Both languages therefore return 4, then 6.

(b) In R, seq(from = 1, to = 2, by = 0.25) starts at 1 and adds \(0{,}25\) until reaching 2, bound included: \((1\,;1{,}25\,;1{,}5\,;1{,}75\,;2)\). In Python, np.arange(1, 2.25, 0.25) starts at 1 and adds \(0{,}25\) as long as the value remains strictly below \(2{,}25\): the right bound is excluded, hence the choice of \(2{,}25\) to get the same sequence of five terms. With np.arange(1, 2, 0.25), only four terms would be obtained, without the 2.

(c) R numbers terms from 1, and Python from 0: the second term is written x[2] in R and x[1] in Python. Likewise, Python sequences exclude the right bound, whereas R's include it. These two differences are the most frequent source of errors when moving from one language to the other.""")
