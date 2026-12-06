"""Exercices rédigés pour le site (ils ne viennent pas du LaTeX).

RAPPELS : chapitre 1, un court exercice corrigé après chaque élément rappelé ; la liste d'une page
suit l'ordre de ses intertitres numérotés (1.2.1.1, 1.2.1.2…).
FIN : exercices de fin de page, qui reprennent les notions de la page.

Chaque exercice est un couple (énoncé, corrigé). Les formules s'écrivent \\( … \\) dans le texte et
\\[ … \\] sur une ligne à part ; une ligne mathématique est annoncée par deux points et ne contient
jamais de ponctuation. Un paragraphe vide sépare les paragraphes.
"""

RAPPELS = {
    # ------------------------------------------------------------------ 1.2.1
    '1.2.1': [
        (r"""On considère les matrices suivantes :
\[\textbf{A}:=\begin{pmatrix}2&-1&0\\3&4&5\end{pmatrix}\qquad\textbf{B}:=\begin{pmatrix}1&2\\0&-3\end{pmatrix}\]
(a) Donner la dimension de \(\textbf{A}\) et son terme \(a_{2,3}\).

(b) Écrire la transposée \(\textbf{A}^T\).

(c) Calculer la trace de \(\textbf{B}\). Peut-on parler de la trace de \(\textbf{A}\) ?""",
         r"""(a) On remarque que \(\textbf{A}\) a 2 lignes et 3 colonnes : sa dimension est \((2,3)\). Le terme \(a_{2,3}\) est celui de la deuxième ligne et de la troisième colonne, soit \(a_{2,3}=5\).

(b) Les lignes de \(\textbf{A}\) deviennent les colonnes de \(\textbf{A}^T\), qui est de dimension \((3,2)\) :
\[\textbf{A}^T=\begin{pmatrix}2&3\\-1&4\\0&5\end{pmatrix}\]
(c) On a \(\text{Tr}(\textbf{B})=1+(-3)=-2\). La trace n'est définie que pour une matrice carrée : \(\textbf{A}\), qui a deux lignes et trois colonnes, n'a pas de trace."""),
        (r"""Pour chacune des matrices suivantes, dire si elle est diagonale, triangulaire supérieure, triangulaire inférieure, et si elle est symétrique :
\[\textbf{M}_1:=\begin{pmatrix}3&0&0\\0&-1&0\\0&0&2\end{pmatrix}\qquad\textbf{M}_2:=\begin{pmatrix}1&4&7\\0&2&5\\0&0&3\end{pmatrix}\qquad\textbf{M}_3:=\begin{pmatrix}1&0&0\\2&1&0\\0&6&1\end{pmatrix}\]""",
         r"""On remarque que \(\textbf{M}_1\) est diagonale : tous ses termes hors de la diagonale sont nuls. Elle est donc à la fois triangulaire supérieure et triangulaire inférieure, et elle est symétrique, comme toute matrice diagonale.

On remarque que \(\textbf{M}_2\) est triangulaire supérieure : les termes situés sous la diagonale sont nuls. Elle n'est pas symétrique, puisque par exemple \(m_{1,2}=4\) alors que \(m_{2,1}=0\).

On remarque que \(\textbf{M}_3\) est triangulaire inférieure, et non symétrique. On remarque que \(\textbf{M}_3^T\) est triangulaire supérieure : la transposée d'une matrice triangulaire inférieure est triangulaire supérieure."""),
        (r"""On pose :
\[\textbf{A}:=\begin{pmatrix}1&-2\\0&3\end{pmatrix}\qquad\textbf{B}:=\begin{pmatrix}4&1\\-1&2\end{pmatrix}\]
(a) Calculer \(\textbf{A}+\textbf{B}\), \(3\textbf{A}\) et \(2\textbf{A}-\textbf{B}\).

(b) Vérifier sur cet exemple que \((\textbf{A}+\textbf{B})^T=\textbf{A}^T+\textbf{B}^T\).""",
         r"""(a) On opère terme à terme :
\[\textbf{A}+\textbf{B}=\begin{pmatrix}5&-1\\-1&5\end{pmatrix}\qquad 3\textbf{A}=\begin{pmatrix}3&-6\\0&9\end{pmatrix}\qquad 2\textbf{A}-\textbf{B}=\begin{pmatrix}-2&-5\\1&4\end{pmatrix}\]
(b) La matrice \(\textbf{A}+\textbf{B}\) est symétrique, donc égale à sa transposée. Par ailleurs :
\[\textbf{A}^T+\textbf{B}^T=\begin{pmatrix}1&0\\-2&3\end{pmatrix}+\begin{pmatrix}4&-1\\1&2\end{pmatrix}=\begin{pmatrix}5&-1\\-1&5\end{pmatrix}\]
On retrouve bien \((\textbf{A}+\textbf{B})^T\)."""),
        (r"""On pose :
\[\textbf{A}:=\begin{pmatrix}1&2\\0&1\\3&-1\end{pmatrix}\qquad\textbf{B}:=\begin{pmatrix}2&0&1\\1&-1&0\end{pmatrix}\]
(a) Quelles sont les dimensions des produits \(\textbf{AB}\) et \(\textbf{BA}\) ?

(b) Calculer ces deux produits. Le produit matriciel est-il commutatif ?""",
         r"""(a) On remarque que \(\textbf{A}\) est de dimension \((3,2)\) et \(\textbf{B}\) de dimension \((2,3)\) : \(\textbf{AB}\) est de dimension \((3,3)\) et \(\textbf{BA}\) de dimension \((2,2)\).

(b) Le terme \((i,j)\) du produit est le produit scalaire de la \(i\)-ème ligne du premier facteur par la \(j\)-ème colonne du second :
\[\textbf{AB}=\begin{pmatrix}4&-2&1\\1&-1&0\\5&1&3\end{pmatrix}\qquad\textbf{BA}=\begin{pmatrix}5&3\\1&1\end{pmatrix}\]
Les deux produits n'ont même pas la même dimension : le produit matriciel n'est pas commutatif. Même pour deux matrices carrées de même ordre, on a en général \(\textbf{AB}\neq\textbf{BA}\)."""),
        (r"""On pose :
\[\textbf{A}:=\begin{pmatrix}2&1\\-1&3\end{pmatrix}\]
(a) Vérifier que \(\textbf{A}\textbf{I}_2=\textbf{I}_2\textbf{A}=\textbf{A}\).

(b) Calculer \(\textbf{A}^2\), puis montrer que \(\textbf{A}^2-5\textbf{A}+7\textbf{I}_2\) est la matrice nulle d'ordre 2.""",
         r"""(a) Multiplier par la matrice identité, à gauche comme à droite, laisse toute matrice carrée inchangée : on le vérifie en calculant les quatre termes du produit, par exemple le terme \((1,1)\) de \(\textbf{A}\textbf{I}_2\) vaut \(2\times 1+1\times 0=2\).

(b) On trouve :
\[\textbf{A}^2=\begin{pmatrix}3&5\\-5&8\end{pmatrix}\qquad\text{donc}\qquad\textbf{A}^2-5\textbf{A}+7\textbf{I}_2=\begin{pmatrix}3-10+7&5-5+0\\-5+5+0&8-15+7\end{pmatrix}=\begin{pmatrix}0&0\\0&0\end{pmatrix}\]"""),
        (r"""On reprend la matrice \(\textbf{A}\) de l'exercice précédent et l'on pose :
\[\textbf{B}:=\dfrac{1}{7}\begin{pmatrix}3&-1\\1&2\end{pmatrix}\]
(a) Vérifier que \(\textbf{B}\) est l'inverse de \(\textbf{A}\).

(b) Retrouver ce résultat à partir de l'égalité \(\textbf{A}^2-5\textbf{A}+7\textbf{I}_2=\textbf{0}\).""",
         r"""(a) On calcule :
\[\textbf{AB}=\dfrac{1}{7}\begin{pmatrix}2\times 3+1\times 1&2\times(-1)+1\times 2\\-1\times 3+3\times 1&(-1)\times(-1)+3\times 2\end{pmatrix}=\dfrac{1}{7}\begin{pmatrix}7&0\\0&7\end{pmatrix}=\textbf{I}_2\]
et l'on vérifie de même que \(\textbf{BA}=\textbf{I}_2\). Donc \(\textbf{A}\) est inversible et \(\textbf{A}^{-1}=\textbf{B}\).

(b) L'égalité s'écrit \(\textbf{A}(5\textbf{I}_2-\textbf{A})=7\textbf{I}_2\), soit \(\textbf{A}\times\frac{1}{7}(5\textbf{I}_2-\textbf{A})=\textbf{I}_2\), et de même à gauche. Donc \(\textbf{A}^{-1}=\frac{1}{7}(5\textbf{I}_2-\textbf{A})\), ce qui redonne bien \(\textbf{B}\)."""),
    ],
    # ------------------------------------------------------------------ 1.2.2
    '1.2.2': [
        (r"""On pose :
\[\textbf{P}:=\begin{pmatrix}1&1\\0&1\end{pmatrix}\qquad\textbf{D}:=\begin{pmatrix}2&0\\0&3\end{pmatrix}\qquad\textbf{A}:=\textbf{PDP}^{-1}\]
(a) Vérifier que \(\textbf{P}^{-1}=\begin{pmatrix}1&-1\\0&1\end{pmatrix}\) et calculer \(\textbf{A}\).

(b) En déduire \(\textbf{A}^k\) pour tout entier naturel \(k\), puis vérifier le résultat pour \(k=2\).""",
         r"""(a) Le produit de \(\textbf{P}\) par la matrice proposée vaut \(\textbf{I}_2\), d'où \(\textbf{P}^{-1}\). On trouve alors :
\[\textbf{A}=\begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}2&0\\0&3\end{pmatrix}\begin{pmatrix}1&-1\\0&1\end{pmatrix}=\begin{pmatrix}2&1\\0&3\end{pmatrix}\]
(b) Comme \(\textbf{A}^k=\textbf{PD}^k\textbf{P}^{-1}\) et que \(\textbf{D}^k=\text{diag}(2^k,3^k)\) :
\[\textbf{A}^k=\begin{pmatrix}2^k&3^k-2^k\\0&3^k\end{pmatrix}\]
Pour \(k=2\), la formule donne \(\begin{pmatrix}4&5\\0&9\end{pmatrix}\), ce que l'on retrouve en calculant directement \(\textbf{A}\times\textbf{A}\)."""),
        (r"""On pose :
\[\textbf{A}:=\begin{pmatrix}4&1\\2&3\end{pmatrix}\]
(a) Calculer le polynôme caractéristique de \(\textbf{A}\) et ses valeurs propres.

(b) Déterminer un vecteur propre associé à chaque valeur propre. La matrice \(\textbf{A}\) est-elle diagonalisable ?""",
         r"""(a) On a \(\chi(\lambda)=\text{det}(\textbf{A}-\lambda\textbf{I}_2)=(4-\lambda)(3-\lambda)-2=\lambda^2-7\lambda+10=(\lambda-2)(\lambda-5)\). Les valeurs propres sont 2 et 5.

(b) Pour \(\lambda=5\), le système \((\textbf{A}-5\textbf{I}_2)\textbf{X}=\textbf{0}\) se réduit à \(-x+y=0\) : le vecteur \((1,1)^T\) convient. Pour \(\lambda=2\), il se réduit à \(2x+y=0\) : le vecteur \((1,-2)^T\) convient. Les deux valeurs propres étant distinctes, \(\textbf{A}\) est diagonalisable :
\[\textbf{A}=\textbf{PDP}^{-1}\qquad\text{avec}\qquad\textbf{P}=\begin{pmatrix}1&1\\1&-2\end{pmatrix}\quad\text{et}\quad\textbf{D}=\begin{pmatrix}5&0\\0&2\end{pmatrix}\]"""),
        (r"""Diagonaliser la matrice suivante, en suivant la démarche de l'exemple :
\[\textbf{B}:=\begin{pmatrix}2&0&0\\1&3&0\\0&0&1\end{pmatrix}\]""",
         r"""\(\textbf{B}\) est triangulaire inférieure : son polynôme caractéristique est \((2-\lambda)(3-\lambda)(1-\lambda)\) et ses valeurs propres sont 2, 3 et 1. Elles sont distinctes, donc \(\textbf{B}\) est diagonalisable.

Pour \(\lambda=2\), le système \((\textbf{B}-2\textbf{I}_3)\textbf{X}=\textbf{0}\) donne \(x+y=0\) et \(z=0\) : \((1,-1,0)^T\) convient. Pour \(\lambda=3\), il donne \(x=0\) et \(z=0\) : \((0,1,0)^T\). Pour \(\lambda=1\), il donne \(x=0\) et \(y=0\) : \((0,0,1)^T\). D'où :
\[\textbf{B}=\textbf{PDP}^{-1}\qquad\text{avec}\qquad\textbf{P}=\begin{pmatrix}1&0&0\\-1&1&0\\0&0&1\end{pmatrix}\quad\text{et}\quad\textbf{D}=\begin{pmatrix}2&0&0\\0&3&0\\0&0&1\end{pmatrix}\]
On vérifie par exemple que \(\textbf{B}(1,-1,0)^T=(2,-2,0)^T=2\,(1,-1,0)^T\)."""),
    ],
    # ------------------------------------------------------------------ 1.2.3
    '1.2.3': [
        (r"""Déterminer le noyau de chacune des matrices suivantes. Sont-elles inversibles ?
\[\textbf{A}:=\begin{pmatrix}1&2\\2&4\end{pmatrix}\qquad\textbf{B}:=\begin{pmatrix}1&2\\0&1\end{pmatrix}\]""",
         r"""Pour \(\textbf{A}\), le système \(\textbf{AX}=\textbf{0}\) se réduit à l'équation \(x+2y=0\) (la seconde ligne est le double de la première) : \(\text{Ker}(\textbf{A})=\text{Vect}\big((-2,1)^T\big)\), de dimension 1. Le noyau n'est pas réduit au vecteur nul : \(\textbf{A}\) n'est pas inversible, et 0 est valeur propre de \(\textbf{A}\).

Pour \(\textbf{B}\), la seconde équation donne \(y=0\), puis la première \(x=0\) : \(\text{Ker}(\textbf{B})=\{\textbf{0}\}\) et \(\textbf{B}\) est inversible."""),
        (r"""On pose \(\textbf{X}_1:=(1,0,1)^T\) et \(\textbf{X}_2:=(0,1,1)^T\).

(a) Le vecteur \((2,3,5)^T\) appartient-il à \(\text{Vect}(\textbf{X}_1,\textbf{X}_2)\) ? Et le vecteur \((1,1,1)^T\) ?

(b) Quelle est la dimension de \(\text{Vect}(\textbf{X}_1,\textbf{X}_2)\) ?""",
         r"""(a) Un vecteur de \(\text{Vect}(\textbf{X}_1,\textbf{X}_2)\) s'écrit \(\lambda_1\textbf{X}_1+\lambda_2\textbf{X}_2=(\lambda_1,\lambda_2,\lambda_1+\lambda_2)^T\) : sa troisième coordonnée est la somme des deux premières. C'est le cas de \((2,3,5)^T\), obtenu avec \(\lambda_1=2\) et \(\lambda_2=3\), mais pas de \((1,1,1)^T\), puisque \(1+1\neq 1\).

(b) On remarque que \(\textbf{X}_1\) et \(\textbf{X}_2\) ne sont pas colinéaires, donc linéairement indépendants : l'espace engendré est de dimension 2. C'est un plan de \(\mathbb{R}^3\)."""),
        (r"""On pose :
\[\textbf{M}:=\begin{pmatrix}1&2&3\\2&4&6\\1&0&1\end{pmatrix}\]
(a) Montrer que la troisième colonne de \(\textbf{M}\) est la somme des deux premières. En déduire le rang de \(\textbf{M}\).

(b) À l'aide du théorème du rang, donner la dimension du noyau de \(\textbf{M}\) et un vecteur qui l'engendre.""",
         r"""(a) On a bien \((3,6,1)^T=(1,2,1)^T+(2,4,0)^T\). Les deux premières colonnes ne sont pas colinéaires : elles sont linéairement indépendantes. Le nombre maximal de colonnes linéairement indépendantes vaut donc 2 : \(\text{rg}(\textbf{M})=2\).

(b) On remarque que \(\textbf{M}\) a trois colonnes, donc \(\text{dim}(\text{Ker}(\textbf{M}))=3-2=1\). La relation entre colonnes s'écrit \(\textbf{M}(1,1,-1)^T=\textbf{0}\) : le noyau est engendré par \((1,1,-1)^T\). En particulier, \(\textbf{M}\) n'est pas inversible. En économétrie, c'est exactement la situation de multicolinéarité parfaite : une variable explicative est combinaison linéaire des autres."""),
        (r"""On pose \(\textbf{X}_1:=(1,2,2)^T\) et \(\textbf{X}_2:=(2,-1,0)^T\).

(a) Calculer \(\left<\textbf{X}_1,\textbf{X}_2\right>\). Que peut-on en conclure ?

(b) Calculer \(||\textbf{X}_1||\) et \(||\textbf{X}_2||\), puis donner un vecteur normé colinéaire à \(\textbf{X}_1\).""",
         r"""(a) On a \(\left<\textbf{X}_1,\textbf{X}_2\right>=1\times 2+2\times(-1)+2\times 0=0\) : les deux vecteurs sont orthogonaux.

(b) On a \(||\textbf{X}_1||=\sqrt{1+4+4}=3\) et \(||\textbf{X}_2||=\sqrt{4+1+0}=\sqrt{5}\). Le vecteur \(\frac{1}{3}\textbf{X}_1=\left(\frac{1}{3},\frac{2}{3},\frac{2}{3}\right)^T\) est de norme 1."""),
        (r"""On pose \(\textbf{1}:=(1,1,1)^T\) et \(\textbf{X}:=(1,2,3)^T\).

(a) Déterminer le projeté orthogonal \(\widetilde{\textbf{X}}\) de \(\textbf{X}\) sur \(\text{Vect}(\textbf{1})\).

(b) Vérifier que \(\textbf{X}-\widetilde{\textbf{X}}\) est orthogonal à \(\textbf{1}\). Quel lien avec la moyenne empirique ?""",
         r"""(a) Le projeté s'écrit \(\widetilde{\textbf{X}}=c\,\textbf{1}\), où \(c\) est tel que \(\left<\textbf{X}-c\textbf{1},\textbf{1}\right>=0\), soit \((1+2+3)-3c=0\), d'où \(c=2\) et \(\widetilde{\textbf{X}}=(2,2,2)^T\).

(b) On a \(\textbf{X}-\widetilde{\textbf{X}}=(-1,0,1)^T\) et \(\left<(-1,0,1)^T,\textbf{1}\right>=0\). Le coefficient \(c=2\) est la moyenne empirique de la série \((1,2,3)\) : projeter sur les vecteurs constants, c'est remplacer chaque observation par la moyenne. C'est ce que fait la régression d'une variable sur la seule constante."""),
        (r"""On pose :
\[\textbf{A}:=\begin{pmatrix}2&1\\1&2\end{pmatrix}\]
(a) Déterminer les valeurs propres de \(\textbf{A}\) et une base orthonormée de vecteurs propres.

(b) Écrire \(\textbf{A}=\textbf{PDP}^T\) avec \(\textbf{P}\) orthogonale, et vérifier que \(\textbf{P}^T\textbf{P}=\textbf{I}_2\).""",
         r"""(a) On a \(\chi(\lambda)=(2-\lambda)^2-1=(\lambda-1)(\lambda-3)\) : les valeurs propres sont 1 et 3. Les vecteurs \((1,-1)^T\) et \((1,1)^T\) sont propres, associés respectivement à 1 et à 3, et orthogonaux ; en les divisant par leur norme \(\sqrt{2}\), on obtient une base orthonormée.

(b) On pose :
\[\textbf{P}=\dfrac{1}{\sqrt{2}}\begin{pmatrix}1&1\\-1&1\end{pmatrix}\qquad\textbf{D}=\begin{pmatrix}1&0\\0&3\end{pmatrix}\]
Alors \(\textbf{P}^T\textbf{P}=\frac{1}{2}\begin{pmatrix}2&0\\0&2\end{pmatrix}=\textbf{I}_2\), donc \(\textbf{P}^{-1}=\textbf{P}^T\) et \(\textbf{A}=\textbf{PDP}^T\). C'est le cas de toute matrice symétrique réelle."""),
    ],
    # ------------------------------------------------------------------ 1.3.1
    '1.3.1': [
        (r"""On considère la fonction \(f:x\mapsto\dfrac{1}{x-2}\).

(a) Sur quel ensemble \(f\) est-elle définie ? Quelle est l'image de 0 ?

(b) Quel est l'antécédent de 1 ? Le réel 0 admet-il un antécédent ?""",
         r"""(a) On remarque que \(f\) est définie sur \(\mathbb{R}\setminus\{2\}\), puisqu'on ne peut pas diviser par zéro. L'image de 0 est \(f(0)=-\frac{1}{2}\).

(b) L'équation \(f(x)=1\) équivaut à \(x-2=1\), soit \(x=3\) : l'antécédent de 1 est 3. En revanche, une fraction de numérateur 1 ne s'annule jamais : 0 n'a pas d'antécédent."""),
        (r"""On considère la fonction \(g:x\mapsto x^2\).

(a) La fonction \(g\), vue comme fonction de \(\mathbb{R}\) dans \(\mathbb{R}\), est-elle injective ? surjective ?

(b) Et vue comme fonction de \(\mathbb{R}_+\) dans \(\mathbb{R}_+\) ? Quelle est alors sa réciproque ?""",
         r"""(a) On a \(g(-1)=g(1)=1\) : le réel 1 a deux antécédents, donc \(g\) n'est pas injective. Le réel \(-1\) n'a aucun antécédent, donc \(g\) n'est pas surjective.

(b) Sur \(\mathbb{R}_+\), tout réel positif \(y\) a exactement un antécédent positif, \(\sqrt{y}\) : \(g\) est bijective de \(\mathbb{R}_+\) dans \(\mathbb{R}_+\), et sa réciproque est la fonction racine carrée."""),
        (r"""La fonction affine \(f:x\mapsto a+bx\) vérifie \(f(1)=5\) et \(f(3)=9\).

(a) Déterminer \(a\) et \(b\).

(b) Interpréter \(b\), puis résoudre \(f(x)=0\).""",
         r"""(a) La pente vaut \(b=\frac{9-5}{3-1}=2\), puis \(a=f(1)-b=3\) : \(f(x)=3+2x\).

(b) Quand \(x\) augmente d'une unité, \(f(x)\) augmente de \(b=2\) unités : c'est exactement ainsi qu'on lira la pente d'une droite de régression. Enfin, \(f(x)=0\) équivaut à \(x=-\frac{3}{2}\)."""),
        (r"""On pose \(P(x):=2x^2-4x-6\).

(a) Calculer le discriminant de \(P\), ses racines et sa forme factorisée.

(b) Donner le signe de \(P\) et la valeur de son minimum.""",
         r"""(a) On a \(\Delta=(-4)^2-4\times 2\times(-6)=64\), donc \(P\) a deux racines : \(x_1=\frac{4+8}{4}=3\) et \(x_2=\frac{4-8}{4}=-1\). D'où \(P(x)=2(x-3)(x+1)\).

(b) Le coefficient dominant est positif : \(P\) est positif sur \(]-\infty,-1]\cup[3,+\infty[\) et négatif entre les racines. Son minimum est atteint en \(x=-\frac{b}{2a}=1\) et vaut \(P(1)=-8\)."""),
        (r"""(a) Simplifier \(\ln(\mathrm{e}^3\times\mathrm{e}^{-1})\) et résoudre \(\mathrm{e}^{2x}=5\).

(b) Calculer la dérivée de \(h:x\mapsto\ln(1+x^2)\).

(c) Comparer \(\ln(1{,}03)\) à 0,03. Quel usage en fait-on dans les modèles en logarithme ?""",
         r"""(a) On a \(\ln(\mathrm{e}^3\times\mathrm{e}^{-1})=\ln(\mathrm{e}^2)=2\). L'équation \(\mathrm{e}^{2x}=5\) équivaut à \(2x=\ln 5\), soit \(x=\frac{\ln 5}{2}\approx 0{,}805\).

(b) En dérivant une composée : \(h'(x)=\dfrac{2x}{1+x^2}\).

(c) On a \(\ln(1{,}03)\approx 0{,}0296\), très proche de 0,03 : pour \(t\) petit, \(\ln(1+t)\approx t\). C'est ce qui permet de lire une variation de \(\ln(Y)\) comme une variation relative de \(Y\), en pourcentage."""),
    ],
    # ------------------------------------------------------------------ 1.3.2
    '1.3.2': [
        (r"""On considère la fonction de production de Cobb-Douglas \(f:(K,L)\mapsto K^{\alpha}L^{1-\alpha}\), avec \(\alpha\) un réel compris entre 0 et 1.

(a) Pour \(\alpha=\frac{1}{2}\), calculer \(f(4,9)\).

(b) Montrer que, pour tout réel \(\lambda>0\), on a \(f(\lambda K,\lambda L)=\lambda f(K,L)\). Interpréter.""",
         r"""(a) On a \(f(4,9)=\sqrt{4}\times\sqrt{9}=6\).

(b) On a \(f(\lambda K,\lambda L)=\lambda^{\alpha}K^{\alpha}\lambda^{1-\alpha}L^{1-\alpha}=\lambda f(K,L)\). Doubler à la fois le capital et le travail double la production : les rendements d'échelle sont constants."""),
        (r"""On pose \(f(x,y):=x^2y+3xy^2-y\).

(a) Calculer les dérivées partielles premières de \(f\).

(b) Les évaluer au point \((1,2)\).""",
         r"""(a) On dérive par rapport à une variable en traitant l'autre comme une constante :
\[\dfrac{\partial f}{\partial x}(x,y)=2xy+3y^2\qquad\dfrac{\partial f}{\partial y}(x,y)=x^2+6xy-1\]
(b) Au point \((1,2)\) : \(\frac{\partial f}{\partial x}(1,2)=4+12=16\) et \(\frac{\partial f}{\partial y}(1,2)=1+12-1=12\)."""),
        (r"""On reprend la fonction \(f(x,y):=x^2y+3xy^2-y\) de l'exercice précédent. Calculer ses dérivées partielles secondes et sa matrice hessienne au point \((1,2)\).""",
         r"""On a \(\frac{\partial^2 f}{\partial x^2}=2y\), \(\frac{\partial^2 f}{\partial y^2}=6x\) et \(\frac{\partial^2 f}{\partial y\,\partial x}=\frac{\partial^2 f}{\partial x\,\partial y}=2x+6y\). Au point \((1,2)\) :
\[\textbf{H}_f(1,2)=\begin{pmatrix}4&14\\14&6\end{pmatrix}\]
Les deux dérivées croisées sont égales : la hessienne est symétrique, comme le garantit le théorème de Schwarz."""),
        (r"""(a) Montrer que \(f:x\mapsto x^2\) est convexe en vérifiant l'inégalité de convexité.

(b) La fonction \(\ln\) est-elle convexe ou concave sur \(]0,+\infty[\) ? On pourra utiliser le signe de sa dérivée seconde.""",
         r"""(a) Pour tous réels \(x\) et \(x'\) et tout \(\lambda\) de \([0,1]\), un calcul direct donne :
\[\lambda x^2+(1-\lambda)x'^2-\big(\lambda x+(1-\lambda)x'\big)^2=\lambda(1-\lambda)(x-x')^2\]
Cette quantité est positive : \(f(\lambda x+(1-\lambda)x')\leq\lambda f(x)+(1-\lambda)f(x')\), et \(f\) est convexe.

(b) On a \(\ln''(x)=-\frac{1}{x^2}<0\) : la fonction logarithme est concave. C'est pourquoi on l'utilise pour représenter des rendements décroissants (une utilité, une production)."""),
    ],
    # ------------------------------------------------------------------ 1.3.3
    '1.3.3': [
        (r"""Dans \(\mathbb{R}^2\), on note \(B_F\) la boule fermée et \(B_O\) la boule ouverte de centre \((0,0)\) et de rayon \(\sqrt{2}\). Les points \((1,1)\) et \((0{,}5\,;0{,}5)\) appartiennent-ils à \(B_F\) ? à \(B_O\) ?""",
         r"""La distance de \((1,1)\) à l'origine vaut \(\sqrt{1+1}=\sqrt{2}\) : ce point est sur le bord, donc dans la boule fermée mais pas dans la boule ouverte. La distance de \((0{,}5\,;0{,}5)\) à l'origine vaut \(\sqrt{0{,}5}\approx 0{,}71<\sqrt{2}\) : ce point appartient aux deux boules."""),
        (r"""Étudier les extrema sur \(\mathbb{R}\) des fonctions \(f:x\mapsto(x-1)^2+3\), \(g:x\mapsto 4-x^2\) et \(h:x\mapsto x^3\).""",
         r"""On remarque que \(f\) atteint en \(x=1\) un minimum global strict, égal à 3, puisque \((x-1)^2>0\) dès que \(x\neq 1\). On remarque que \(g\) atteint en \(x=0\) un maximum global strict, égal à 4. On remarque que \(h\) est strictement croissante : elle n'a aucun extremum, bien que sa dérivée s'annule en 0. Une dérivée nulle est une condition nécessaire, mais pas suffisante, d'extremum."""),
        (r"""On pose :
\[\textbf{A}:=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\qquad\textbf{B}:=\begin{pmatrix}1&2\\2&1\end{pmatrix}\]
Écrire les formes quadratiques \(q_{\textbf{A}}\) et \(q_{\textbf{B}}\). Ces matrices sont-elles définies-positives ?""",
         r"""On a \(q_{\textbf{A}}(x_1,x_2)=2x_1^2-2x_1x_2+2x_2^2=x_1^2+x_2^2+(x_1-x_2)^2\), strictement positif dès que \((x_1,x_2)\neq(0,0)\) : \(\textbf{A}\) est définie-positive.

On remarque que \(q_{\textbf{B}}(x_1,x_2)=x_1^2+4x_1x_2+x_2^2\) vaut 1 en \((1,0)\) et \(-2\) en \((1,-1)\) : elle change de signe, donc \(\textbf{B}\) n'est ni définie-positive ni définie-négative. On retrouve ces résultats avec les valeurs propres : 1 et 3 pour \(\textbf{A}\), \(-1\) et 3 pour \(\textbf{B}\)."""),
        (r"""On pose \(f(x,y,z):=x^2+y^2+z^2-2x+4z\). Déterminer le point critique de \(f\), puis sa nature.""",
         r"""Le gradient \((2x-2,\,2y,\,2z+4)\) s'annule en un seul point, \((1,0,-2)\). La matrice hessienne vaut \(2\textbf{I}_3\) en tout point : elle est définie-positive, donc ce point critique est un minimum local, qui vaut \(f(1,0,-2)=-5\). En écrivant \(f(x,y,z)=(x-1)^2+y^2+(z+2)^2-5\), on voit même que c'est un minimum global."""),
        (r"""On pose \(f(x,y):=x^3-3x+y^2\). Déterminer les points critiques de \(f\) et leur nature.""",
         r"""Le gradient \((3x^2-3,\,2y)\) s'annule en \((1,0)\) et en \((-1,0)\). La matrice hessienne vaut :
\[\textbf{H}_f(x,y)=\begin{pmatrix}6x&0\\0&2\end{pmatrix}\]
En \((1,0)\), son déterminant vaut \(12>0\) et \(\frac{\partial^2 f}{\partial x^2}=6>0\) : c'est un minimum local, égal à \(-2\). En \((-1,0)\), le déterminant vaut \(-12<0\) : ce n'est pas un extremum mais un point-selle (ou point col)."""),
        (r"""Maximiser \(f(x,y):=xy\) sous la contrainte \(x+y=10\), à l'aide d'un lagrangien.""",
         r"""On pose \(\mathcal L(x,y,\lambda):=xy-\lambda(x+y-10)\). Les conditions du premier ordre s'écrivent \(y=\lambda\), \(x=\lambda\) et \(x+y=10\), d'où \(x=y=\lambda=5\). Sur la contrainte, \(f(x,10-x)=10x-x^2\) est concave : ce point est bien un maximum, égal à 25. Le multiplicateur \(\lambda=5\) mesure le gain marginal d'un relâchement de la contrainte : avec \(x+y=10{,}1\), le maximum passerait à environ \(25{,}5\)."""),
    ],
    # ------------------------------------------------------------------ 1.3.4
    '1.3.4': [
        (r"""Minimiser \(f(x,y,z):=x^2+y^2+z^2\) sous la contrainte \(x+2y+2z=9\).""",
         r"""On pose \(\mathcal L:=x^2+y^2+z^2-\lambda(x+2y+2z-9)\). Les conditions du premier ordre donnent \(2x=\lambda\), \(2y=2\lambda\) et \(2z=2\lambda\), soit \(x=\frac{\lambda}{2}\), \(y=z=\lambda\). La contrainte impose alors \(\frac{\lambda}{2}+4\lambda=9\), d'où \(\lambda=2\) et le point \((1,2,2)\), où \(f\) vaut 9. Géométriquement, c'est le carré de la distance de l'origine au plan d'équation \(x+2y+2z=9\)."""),
        (r"""Minimiser \(f(x,y,z):=x^2+y^2+z^2\) sous les deux contraintes \(x+y+z=3\) et \(x-y=1\).""",
         r"""On pose \(\mathcal L:=x^2+y^2+z^2-\lambda_1(x+y+z-3)-\lambda_2(x-y-1)\). Les conditions du premier ordre s'écrivent \(2x=\lambda_1+\lambda_2\), \(2y=\lambda_1-\lambda_2\) et \(2z=\lambda_1\). En reportant dans les contraintes : \(x+y+z=\frac{3}{2}\lambda_1=3\), d'où \(\lambda_1=2\), et \(x-y=\lambda_2=1\). On obtient le point \((1{,}5\,;0{,}5\,;1)\), où \(f\) vaut 3,5 ; on vérifie que les deux contraintes sont satisfaites."""),
        (r"""Minimiser \(f(x,y):=(x-2)^2+(y-1)^2\) sous la contrainte d'inégalité \(x+y\leq 2\).""",
         r"""Sans contrainte, le minimum serait atteint en \((2,1)\), qui ne vérifie pas \(x+y\leq 2\) : la contrainte est donc saturée à l'optimum. On écrit les conditions de Karush-Kuhn-Tucker avec \(g(x,y):=x+y-2\) : \(\nabla f+\mu\nabla g=\textbf{0}\), \(\mu\geq 0\) et \(\mu g(x,y)=0\). Elles donnent \(2(x-2)+\mu=0\), \(2(y-1)+\mu=0\) et \(x+y=2\), d'où \(x=1{,}5\), \(y=0{,}5\) et \(\mu=1\geq 0\). Le minimum vaut \(0{,}25+0{,}25=0{,}5\) : c'est le carré de la distance du point \((2,1)\) au demi-plan admissible."""),
    ],
    # ------------------------------------------------------------------ 1.4.1
    '1.4.1': [
        (r"""On lance deux fois une pièce équilibrée.

(a) Décrire l'univers \(\Omega\) et l'événement \(A\) : « obtenir au moins une fois face ».

(b) Calculer \(\mathbb{P}(A)\) à l'aide de l'événement contraire.""",
         r"""(a) En notant P pour pile et F pour face, \(\Omega=\{PP,PF,FP,FF\}\), et \(A=\{PF,FP,FF\}\).

(b) L'événement contraire de \(A\) est \(\{PP\}\), de probabilité \(\frac{1}{4}\) puisque les quatre issues sont équiprobables. Donc \(\mathbb{P}(A)=1-\frac{1}{4}=\frac{3}{4}\)."""),
        (r"""Dans l'expérience précédente, on note \(X\) le nombre de « face » obtenus. Expliquer en quoi \(X\) est une variable aléatoire, et donner son support.""",
         r"""On remarque que \(X\) associe un nombre réel à chaque issue : \(X(PP)=0\), \(X(PF)=X(FP)=1\) et \(X(FF)=2\). C'est donc une fonction de \(\Omega\) dans \(\mathbb{R}\), c'est-à-dire une variable aléatoire réelle, de support \(X(\Omega)=\{0,1,2\}\). Elle est discrète, puisque son support est fini."""),
        (r"""(a) Donner la loi de la variable \(X\) de l'exercice précédent et vérifier que les probabilités somment à 1.

(b) On considère une variable \(Y\) de densité \(f:y\mapsto 2y\) sur \([0,1]\) (nulle ailleurs). Vérifier que \(f\) est bien une densité et calculer \(\mathbb{P}([Y\leq\frac{1}{2}])\).""",
         r"""(a) On a \(\mathbb{P}([X=0])=\frac{1}{4}\), \(\mathbb{P}([X=1])=\frac{2}{4}=\frac{1}{2}\) et \(\mathbb{P}([X=2])=\frac{1}{4}\), dont la somme vaut bien 1.

(b) On remarque que \(f\) est positive et \(\int_0^1 2y\,\mathrm{d}y=\big[y^2\big]_0^1=1\) : c'est bien une densité. Puis \(\mathbb{P}([Y\leq\frac{1}{2}])=\int_0^{1/2}2y\,\mathrm{d}y=\frac{1}{4}\). Pour une variable à densité, \(\mathbb{P}([Y=\frac{1}{2}])=0\) : seules les probabilités d'intervalles ont un sens."""),
        (r"""On lance un dé équilibré à six faces. On note \(A\) : « le résultat est pair », \(B\) : « le résultat est au plus 2 » et \(C\) : « le résultat est au plus 3 ». Les événements \(A\) et \(B\) sont-ils indépendants ? Et \(A\) et \(C\) ?""",
         r"""On a \(\mathbb{P}(A)=\frac{1}{2}\), \(\mathbb{P}(B)=\frac{1}{3}\) et \(A\cap B=\{2\}\), donc \(\mathbb{P}(A\cap B)=\frac{1}{6}=\mathbb{P}(A)\mathbb{P}(B)\) : \(A\) et \(B\) sont indépendants.

On a \(\mathbb{P}(C)=\frac{1}{2}\) et \(A\cap C=\{2\}\), donc \(\mathbb{P}(A\cap C)=\frac{1}{6}\neq\frac{1}{4}=\mathbb{P}(A)\mathbb{P}(C)\) : \(A\) et \(C\) ne sont pas indépendants."""),
        (r"""Une usine produit 60 % de ses pièces sur une machine \(M_1\) et 40 % sur une machine \(M_2\). Une pièce de \(M_1\) est défectueuse avec probabilité 0,02, une pièce de \(M_2\) avec probabilité 0,05. Quelle est la probabilité qu'une pièce prise au hasard soit défectueuse ?""",
         r"""Les événements « la pièce vient de \(M_1\) » et « la pièce vient de \(M_2\) » forment un système complet d'événements. En notant \(D\) l'événement « la pièce est défectueuse », la formule des probabilités totales donne :
\[\mathbb{P}(D)=\mathbb{P}(D\cap M_1)+\mathbb{P}(D\cap M_2)=0{,}6\times 0{,}02+0{,}4\times 0{,}05=0{,}032\]"""),
    ],
    # ------------------------------------------------------------------ 1.4.2
    '1.4.2': [
        (r"""Une variable aléatoire \(X\) prend les valeurs 0, 1 et 4 avec les probabilités respectives 0,2, 0,5 et 0,3. Calculer \(\mathbb{E}[X]\) puis \(\mathbb{E}[3X-2]\).""",
         r"""\(\mathbb{E}[X]=0\times 0{,}2+1\times 0{,}5+4\times 0{,}3=1{,}7\). Par linéarité de l'espérance, \(\mathbb{E}[3X-2]=3\,\mathbb{E}[X]-2=3{,}1\)."""),
        (r"""On reprend la variable \(X\) de l'exercice précédent. Calculer \(\textbf{Var}(X)\), puis \(\textbf{Var}(3X-2)\).""",
         r"""On a \(\mathbb{E}[X^2]=0\times 0{,}2+1\times 0{,}5+16\times 0{,}3=5{,}3\). Par la formule de Kœnig-Huygens, \(\textbf{Var}(X)=\mathbb{E}[X^2]-\mathbb{E}[X]^2=5{,}3-2{,}89=2{,}41\). Enfin \(\textbf{Var}(3X-2)=9\,\textbf{Var}(X)=21{,}69\) : une translation ne change pas la dispersion, une dilatation la multiplie par le carré du facteur."""),
        (r"""On lance un dé équilibré à six faces et on note \(X\) le résultat. Calculer \(\mathbb{P}([X=6]\,|\,[X\text{ pair}])\) et \(\mathbb{P}([X\geq 5]\,|\,[X\geq 3])\).""",
         r"""\(\mathbb{P}([X=6]\,|\,[X\text{ pair}])=\dfrac{\mathbb{P}([X=6])}{\mathbb{P}([X\text{ pair}])}=\dfrac{1/6}{1/2}=\dfrac{1}{3}\), car l'événement \([X=6]\) est inclus dans \([X\text{ pair}]\). De même, \(\mathbb{P}([X\geq 5]\,|\,[X\geq 3])=\dfrac{2/6}{4/6}=\dfrac{1}{2}\)."""),
        (r"""Une variable \(X\) prend les valeurs \(-1\), 0 et 1 avec probabilité \(\frac{1}{3}\) chacune, et l'on pose \(Y:=X^2\).

(a) Calculer \(\textbf{Cov}(X,Y)\).

(b) Les variables \(X\) et \(Y\) sont-elles indépendantes ? Que retenir ?""",
         r"""(a) On a \(\mathbb{E}[X]=0\) et \(XY=X^3\), d'espérance nulle par symétrie. Donc \(\textbf{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]=0\) : les variables sont non corrélées.

(b) Elles ne sont pas indépendantes : \(\mathbb{P}([X=0]\cap[Y=1])=0\), alors que \(\mathbb{P}([X=0])\mathbb{P}([Y=1])=\frac{1}{3}\times\frac{2}{3}\neq 0\). Une covariance nulle n'implique pas l'indépendance : la covariance ne mesure que le lien linéaire."""),
        (r"""Un vecteur aléatoire \(\textbf{X}:=(X_1,X_2)^T\) vérifie \(\textbf{Var}(X_1)=4\), \(\textbf{Var}(X_2)=9\) et \(\textbf{Cov}(X_1,X_2)=3\).

(a) Écrire sa matrice de variances-covariances et le coefficient de corrélation entre \(X_1\) et \(X_2\).

(b) Calculer \(\textbf{Var}(X_1+X_2)\).""",
         r"""(a) On a :
\[\textbf{Var}(\textbf{X})=\begin{pmatrix}4&3\\3&9\end{pmatrix}\qquad\rho=\dfrac{3}{\sqrt{4}\sqrt{9}}=0{,}5\]
(b) On a \(\textbf{Var}(X_1+X_2)=\textbf{Var}(X_1)+\textbf{Var}(X_2)+2\,\textbf{Cov}(X_1,X_2)=19\). C'est aussi \(\textbf{a}^T\textbf{Var}(\textbf{X})\textbf{a}\) avec \(\textbf{a}=(1,1)^T\), la formule qui donnera la variance d'une combinaison linéaire d'estimateurs."""),
    ],
    # ------------------------------------------------------------------ 1.4.3
    '1.4.3': [
        (r"""Soit \((X_n)_{n\in\mathbb{N}^*}\) une suite de variables aléatoires indépendantes, de même espérance \(\mu\) et de même variance \(\sigma^2\), et \(\overline{\textbf{X}}_n:=\frac{1}{n}(X_1+\cdots+X_n)\). En admettant l'inégalité de Bienaymé-Tchebychev \(\mathbb{P}\big([|Z-\mathbb{E}[Z]|\geq\varepsilon]\big)\leq\frac{\textbf{Var}(Z)}{\varepsilon^2}\), montrer que \(\overline{\textbf{X}}_n\) converge en probabilité vers \(\mu\).""",
         r"""Par linéarité, \(\mathbb{E}[\overline{\textbf{X}}_n]=\mu\), et par indépendance, \(\textbf{Var}(\overline{\textbf{X}}_n)=\frac{1}{n^2}\times n\sigma^2=\frac{\sigma^2}{n}\). Pour tout \(\varepsilon>0\), l'inégalité donne \(\mathbb{P}\big([|\overline{\textbf{X}}_n-\mu|\geq\varepsilon]\big)\leq\frac{\sigma^2}{n\varepsilon^2}\), qui tend vers 0 : \(\overline{\textbf{X}}_n\) converge en probabilité vers \(\mu\). C'est la loi faible des grands nombres."""),
        (r"""Pour tout entier \(n\geq 1\), \(X_n\) suit la loi uniforme sur \(\{\frac{1}{n},\frac{2}{n},\ldots,\frac{n}{n}\}\). Montrer que \((X_n)\) converge en loi vers une variable \(U\) de loi uniforme sur \([0,1]\).""",
         r"""Pour \(x\) dans \([0,1]\), \(\mathbb{P}([X_n\leq x])\) est la proportion des \(n\) valeurs \(\frac{k}{n}\) inférieures ou égales à \(x\), soit \(\frac{\lfloor nx\rfloor}{n}\). Comme \(nx-1<\lfloor nx\rfloor\leq nx\), cette quantité est comprise entre \(x-\frac{1}{n}\) et \(x\), donc tend vers \(x=\mathbb{P}([U\leq x])\). Pour \(x<0\) ou \(x>1\), les deux fonctions de répartition valent 0 ou 1. D'où la convergence en loi."""),
    ],
}

from exercices_fin import FIN  # noqa: E402  (exercices de fin de page)

from corriges_detailles import appliquer_rappels as _detailler_rappels  # noqa: E402
_detailler_rappels(RAPPELS)  # corrigés détaillés (audit de décembre 2026)
