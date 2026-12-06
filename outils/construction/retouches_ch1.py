C1 = 'chap01_prise_de_vue.tex'
LIMITES = r"""\paragraph{Limites d'une fonction.} Soit $f$ une fonction définie sur un intervalle $I$ de $\R$ et $a$ un point de $I$ ou une borne de $I$, éventuellement infinie. On dit que $f$ admet pour limite le réel $\ell$ en $a$ lorsque $f(x)$ devient aussi proche que l'on veut de $\ell$ dès que $x$ est suffisamment proche de $a$. Formellement, lorsque $a$ est réel, cela s'écrit :
$$\forall\varepsilon>0\quad\exists\eta>0\quad\forall x\in I\qquad|x-a|\leq\eta\implies|f(x)-\ell|\leq\varepsilon$$
On note alors $\lim_{x\to a}f(x)=\ell$. De même, $f$ tend vers $+\infty$ en $a$ lorsque $f(x)$ dépasse n'importe quel seuil dès que $x$ est suffisamment proche de $a$, et $f$ admet la limite $\ell$ en $+\infty$ lorsque $f(x)$ est aussi proche que l'on veut de $\ell$ dès que $x$ est suffisamment grand. Une fonction peut ne pas admettre de limite : la fonction $x\mapsto\sin(1/x)$ oscille indéfiniment entre $-1$ et $1$ lorsque $x$ tend vers 0. Enfin, $f$ est dite \emph{continue} en un point $a$ de $I$ lorsque $\lim_{x\to a}f(x)=f(a)$ : sa courbe représentative ne présente pas de saut en $a$.

\paragraph{Opérations sur les limites.} Si $f$ et $g$ admettent en $a$ des limites réelles $\ell$ et $\ell'$, alors $f+g$ et $fg$ admettent pour limites respectives $\ell+\ell'$ et $\ell\ell'$, et $f/g$ admet pour limite $\ell/\ell'$ lorsque $\ell'\neq 0$. Lorsque des limites infinies interviennent, les mêmes règles s'appliquent avec des conventions naturelles (par exemple $\ell+\infty=+\infty$ pour tout réel $\ell$, ou $\ell/\infty=0$), sauf dans quatre cas appelés \emph{formes indéterminées} : $+\infty-\infty$, $0\times\infty$, $\infty/\infty$ et $0/0$. On lève une indétermination en factorisant par le terme prépondérant ou en utilisant les \emph{croissances comparées}, valables pour tout réel $\alpha>0$ :
$$\lim_{x\to+\infty}\dfrac{\ln(x)}{x^\alpha}=0\qquad\lim_{x\to+\infty}\dfrac{x^\alpha}{\ee^x}=0\qquad\lim_{x\to 0^+}x^\alpha\ln(x)=0$$
Autrement dit, l'exponentielle l'emporte sur toute puissance, et toute puissance l'emporte sur le logarithme.

\paragraph{Monotonie.} Soit $f$ une fonction définie sur un intervalle $I$. On dit que $f$ est \emph{croissante} sur $I$ si, pour tous réels $x$ et $y$ de $I$ tels que $x\leq y$, on a $f(x)\leq f(y)$, et \emph{strictement croissante} si $x<y$ implique $f(x)<f(y)$ ; on définit de même une fonction décroissante ou strictement décroissante, et une fonction \emph{monotone} est une fonction croissante ou décroissante. Une fonction strictement monotone sur $I$ est injective : elle réalise une bijection de $I$ sur $f(I)$. La composée de deux fonctions croissantes, ou de deux fonctions décroissantes, est croissante ; la composée d'une fonction croissante et d'une fonction décroissante est décroissante. Comme les fonctions logarithme et exponentielle sont strictement croissantes, maximiser une quantité strictement positive revient à maximiser son logarithme : c'est l'idée qu'exploite la méthode du maximum de vraisemblance.

"""
CONVOLUTION = r"""\paragraph{Théorème de convolution.} Soit $X$ et $Y$ deux variables aléatoires indépendantes. Si elles sont discrètes et à valeurs entières, la loi de $X+Y$ est donnée, pour tout entier $k$, par la formule suivante :
$$\P([X+Y=k])=\dsum{j\in\Z}{}\P([X=j])\,\P([Y=k-j])$$
Si elles admettent des densités $f_X$ et $f_Y$, la variable $X+Y$ admet pour densité le \emph{produit de convolution} de $f_X$ et $f_Y$, défini pour tout réel $z$ par :
$$f_{X+Y}(z)=\dint{-\infty}{+\infty}f_X(x)\,f_Y(z-x)\,\dd x$$
C'est ainsi que l'on montre que la somme de deux variables indépendantes de lois de Poisson, ou de lois normales, suit encore une loi de Poisson, ou une loi normale (sous-section \lien{1.4.2a}).

"""
CONDITIONNEMENT = r"""\paragraph{Conditionnement par une variable aléatoire.} Soit $X$ et $Y$ deux variables aléatoires, $Y$ admettant une espérance. Pour toute valeur $x$ prise par $X$, on peut calculer l'espérance conditionnelle $\E{Y|X=x}$ ; la fonction $m:x\mapsto\E{Y|X=x}$ est appelée \emph{fonction de régression} de $Y$ sur $X$, et la variable aléatoire $m(X)$, notée $\E{Y|X}$, est l'\emph{espérance conditionnelle} de $Y$ sachant $X$. Lorsque $Y$ admet une variance, c'est la meilleure prévision de $Y$ à partir de $X$, au sens où elle minimise $\E{\big(Y-g(X)\big)^2}$ parmi toutes les fonctions $g$. Elle vérifie la \emph{loi des espérances itérées} et permet de sortir de l'espérance conditionnelle toute fonction $g$ de $X$ :
$$\E{\E{Y|X}}=\E{Y}\qquad\E{g(X)Y|X}=g(X)\,\E{Y|X}$$
En particulier, si une perturbation $u$ vérifie $\E{u|X}=0$, alors $\E{u}=0$ et $\Cov{X,u}=\E{Xu}=\E{X\,\E{u|X}}=0$ : l'hypothèse $\E{u|X}=0$, dite d'exogénéité du régresseur, est donc plus forte que la simple absence de corrélation entre le régresseur et la perturbation. Enfin, la variance de $Y$ se décompose en une variance intra-groupes et une variance inter-groupes :
$$\Var{Y}=\E{\Var{Y|X}}+\Var{\E{Y|X}}$$

"""
TCL = r"""

\paragraph{Loi des grands nombres et théorème central limite.} Soit $\left(X_n\right)_{n\in\N^*}$ une suite de variables aléatoires indépendantes, de même loi, d'espérance $\mu$ et de variance $\sigma^2>0$, et $\overline{X}_n:=\frac{1}{n}\dsum{i=1}{n}X_i$ leur moyenne empirique. On a $\E{\overline{X}_n}=\mu$ et, par indépendance, $\Var{\overline{X}_n}=\sigma^2/n$. L'\emph{inégalité de Bienaymé-Tchebychev}, selon laquelle $\P\big(|Y-\E{Y}|\geq\varepsilon\big)\leq\Var{Y}/\varepsilon^2$ pour toute variable aléatoire $Y$ admettant une variance et tout réel $\varepsilon>0$, donne alors $\P\big(|\overline{X}_n-\mu|\geq\varepsilon\big)\leq\sigma^2/(n\varepsilon^2)$, qui tend vers 0 : la moyenne empirique converge en probabilité vers $\mu$. C'est la \emph{loi faible des grands nombres}. Le \emph{théorème central limite} précise l'ampleur des fluctuations de $\overline{X}_n$ autour de $\mu$ : quelle que soit la loi des $X_i$, on a :
$$\sqrt{n}\,\dfrac{\overline{X}_n-\mu}{\sigma}\underset{n\to+\infty}{\overset{\mathcal L}{\longrightarrow}}\mathcal N(0,1)$$
Autrement dit, pour $n$ grand, $\overline{X}_n$ suit approximativement la loi $\mathcal N(\mu,\sigma^2/n)$. Ce résultat justifie l'usage de la loi normale pour construire des intervalles de confiance et des tests lorsque la loi des observations est inconnue (sous-section \lien{1.4.4}), et fonde la théorie asymptotique des estimateurs des moindres carrés (chapitre 6)."""
R_CH1 = [
    (C1, "\\paragraph{Fonctions linéaires.}", LIMITES + "\\paragraph{Fonctions linéaires.}"),
    (C1, "\\paragraph{Formule des probabilités totales.}", CONVOLUTION + "\\paragraph{Formule des probabilités totales.}"),
    (C1, "\\paragraph{Covariance et corrélation.}", CONDITIONNEMENT + "\\paragraph{Covariance et corrélation.}"),
    (C1, "(elle est toutefois vraie si la convergence en loi se fait vers une variable certaine).",
         "(elle est toutefois vraie si la convergence en loi se fait vers une variable certaine)." + TCL),
    (C1, "\\section{Rappels sur les probabilités}", "\\section{Rappels sur les probabilités et les statistiques}"),
]
