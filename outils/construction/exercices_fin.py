"""Exercices de fin de page (voir exercices_cours.py pour les conventions d'écriture).

Plusieurs exercices des chapitres 2 et 3 utilisent le même petit jeu de données, noté (D) :
cinq observations conjointes de X et de Y,
    X = (1, 2, 3, 4, 5)    et    Y = (3, 5, 4, 7, 6).
Valeurs de référence (vérifiées numériquement) : moyennes 3 et 5 ; variance empirique de X : 2 ;
covariance empirique : 1,6 ; b̂ = 0,8 ; â = 2,6 ; résidus (−0,4 ; 0,8 ; −1 ; 1,2 ; −0,6) ;
SCR = 3,6 ; SCE = 6,4 ; SCT = 10 ; R² = 0,64 ; σ̂² = 1,2 ; erreurs-types 0,346 (pente) et 1,149 (constante).
"""

D = r"""On reprend le jeu de données (D) : cinq observations conjointes de \(X\) et de \(Y\), avec \(\textbf{X}=(1,2,3,4,5)\) et \(\textbf{Y}=(3,5,4,7,6)\). On étudie le modèle \(Y_i=a+bX_i+u_i\) sous les hypothèses de Gauss-Markov."""

EXO_RANG = (r"""Soit \(k\) un entier naturel non nul et \(n\) un entier naturel au moins égal à \(k+1\). Soit \(\textbf{X}\) une matrice à \(n\) lignes et \(k\) colonnes. On note \(\textbf{X}_1,\ldots,\textbf{X}_k\) les vecteurs formant les colonnes de \(\textbf{X}\), et \(\textbf{1}\) le vecteur colonne à \(n\) lignes ne contenant que des 1. Pour tout entier \(j\) compris entre 1 et \(k\), on note \(m_j\) la moyenne empirique du vecteur \(\textbf{X}_j\) et \(s_j\) la racine carrée de la variance empirique du vecteur \(\textbf{X}_j\), puis on pose \(\textbf{X}_j^*:=\dfrac{\textbf{X}_j-m_j\textbf{1}}{s_j}\) (vecteur centré et réduit). Soit \(\textbf{X}^*\) la matrice à \(n\) lignes et \(k\) colonnes formée par les colonnes \(\textbf{X}_1^*,\ldots,\textbf{X}_k^*\). On suppose que la famille \((\textbf{1},\textbf{X}_1,\ldots,\textbf{X}_k)\) est libre.

1. Montrer que \(\textbf{X}^*\) est de rang \(k\) si et seulement si \(\textbf{X}\) est de rang \(k\).

2. Montrer, sans utiliser les formules sur la transposition matricielle, que la matrice \(\textbf{X}^T\textbf{X}\) est symétrique.

3. Montrer que, si \(\textbf{X}\) est de rang \(k\), alors \(\textbf{X}^T\textbf{X}\) est inversible.

4. Montrer qu'on a \(\text{rg}(\textbf{X}^T\textbf{X})\leq\min\big(\text{rg}(\textbf{X}^T),\text{rg}(\textbf{X})\big)\).

5. Montrer que, si \(\textbf{X}^T\textbf{X}\) est inversible, alors \(\textbf{X}\) est de rang \(k\).

6. Montrer que la matrice \(\textbf{R}\) des corrélations entre les vecteurs \(\textbf{X}_1,\ldots,\textbf{X}_k\) est proportionnelle à \((\textbf{X}^*)^T\textbf{X}^*\).

7. En déduire que \(\textbf{X}\) est de rang \(k\) si et seulement si \(\textbf{R}\) est inversible.""",
r"""Remarquons d'abord que les vecteurs \(\textbf{X}_j^*\) sont bien définis. En effet, pour tout entier \(j\) compris entre 1 et \(k\), la famille \((\textbf{1},\textbf{X}_j)\) est libre, puisqu'elle est extraite de la famille libre \((\textbf{1},\textbf{X}_1,\ldots,\textbf{X}_k)\) : le vecteur \(\textbf{X}_j\) n'est donc pas colinéaire à \(\textbf{1}\), c'est-à-dire que ses coordonnées ne sont pas toutes égales. Sa variance empirique est donc strictement positive, et l'on a \(s_j>0\). Rappelons par ailleurs que le rang d'une matrice est la dimension de l'espace vectoriel engendré par ses colonnes : une matrice à \(k\) colonnes est de rang \(k\) si et seulement si ses colonnes forment une famille libre. Notons enfin \(x_{i,j}\) le coefficient de \(\textbf{X}\) situé à la ligne \(i\) et à la colonne \(j\), et \(x^*_{i,j}:=(x_{i,j}-m_j)/s_j\) celui de \(\textbf{X}^*\).

1. Montrons d'abord que, si \(\textbf{X}^*\) est de rang \(k\), alors \(\textbf{X}\) est de rang \(k\). Supposons \(\textbf{X}^*\) de rang \(k\), et soit \((\lambda_1,\ldots,\lambda_k)\) une famille de réels telle que \(\lambda_1\textbf{X}_1+\cdots+\lambda_k\textbf{X}_k=\textbf{0}\). Comme \(\textbf{X}_j=s_j\textbf{X}_j^*+m_j\textbf{1}\) pour tout entier \(j\) compris entre 1 et \(k\), on a :
\[\sum_{j=1}^{k}\lambda_js_j\textbf{X}_j^*+\left(\sum_{j=1}^{k}\lambda_jm_j\right)\textbf{1}=\textbf{0}\]
Or chaque vecteur \(\textbf{X}_j^*\) est centré : la somme de ses \(n\) coordonnées est nulle. En sommant les \(n\) coordonnées de l'égalité précédente, il vient donc \(n\sum_{j=1}^{k}\lambda_jm_j=0\), soit \(\sum_{j=1}^{k}\lambda_jm_j=0\), puis \(\sum_{j=1}^{k}\lambda_js_j\textbf{X}_j^*=\textbf{0}\). Comme \(\textbf{X}^*\) est de rang \(k\), ses colonnes forment une famille libre : on a donc \(\lambda_js_j=0\) pour tout entier \(j\) compris entre 1 et \(k\), et, puisque \(s_j>0\), \(\lambda_j=0\). La famille \((\textbf{X}_1,\ldots,\textbf{X}_k)\) est donc libre, c'est-à-dire que \(\textbf{X}\) est de rang \(k\).

Réciproquement, supposons \(\textbf{X}\) de rang \(k\), et soit \((\mu_1,\ldots,\mu_k)\) une famille de réels telle que \(\mu_1\textbf{X}_1^*+\cdots+\mu_k\textbf{X}_k^*=\textbf{0}\). En remplaçant chaque \(\textbf{X}_j^*\) par son expression, on obtient :
\[\sum_{j=1}^{k}\dfrac{\mu_j}{s_j}\textbf{X}_j-\left(\sum_{j=1}^{k}\dfrac{\mu_jm_j}{s_j}\right)\textbf{1}=\textbf{0}\]
C'est une combinaison linéaire nulle des vecteurs de la famille \((\textbf{1},\textbf{X}_1,\ldots,\textbf{X}_k)\), qui est libre par hypothèse : tous ses coefficients sont nuls. En particulier, \(\mu_j/s_j=0\), donc \(\mu_j=0\), pour tout entier \(j\) compris entre 1 et \(k\). La famille \((\textbf{X}_1^*,\ldots,\textbf{X}_k^*)\) est donc libre, c'est-à-dire que \(\textbf{X}^*\) est de rang \(k\). On a bien montré l'équivalence.

C'est dans ce second sens qu'intervient l'hypothèse de liberté de la famille \((\textbf{1},\textbf{X}_1,\ldots,\textbf{X}_k)\), plus forte que le simple fait que \(\textbf{X}\) soit de rang \(k\). Sans elle, la réciproque peut être fausse : avec \(n=3\), \(\textbf{X}_1=(1,2,3)^T\) et \(\textbf{X}_2=\textbf{X}_1+\textbf{1}=(2,3,4)^T\), la matrice \(\textbf{X}\) est de rang 2, mais \(\textbf{X}_1^*=\textbf{X}_2^*\), de sorte que \(\textbf{X}^*\) est de rang 1 : centrer les variables fait disparaître toute différence de niveau entre elles.

2. Notons \(\textbf{A}:=\textbf{X}^T\textbf{X}\), qui est une matrice carrée d'ordre \(k\), et \(a_{j,l}\) son coefficient situé à la ligne \(j\) et à la colonne \(l\). Par définition de la transposée, le coefficient de \(\textbf{X}^T\) situé à la ligne \(j\) et à la colonne \(i\) est \(x_{i,j}\). Par définition du produit matriciel, on a donc, pour tous entiers \(j\) et \(l\) compris entre 1 et \(k\) :
\[a_{j,l}=\sum_{i=1}^{n}x_{i,j}\,x_{i,l}\]
En échangeant les rôles de \(j\) et \(l\), on obtient de même \(a_{l,j}=\sum_{i=1}^{n}x_{i,l}\,x_{i,j}\). La multiplication des réels étant commutative, on a \(x_{i,j}x_{i,l}=x_{i,l}x_{i,j}\) pour tout entier \(i\), donc \(a_{j,l}=a_{l,j}\) pour tous entiers \(j\) et \(l\) compris entre 1 et \(k\) : la matrice \(\textbf{X}^T\textbf{X}\) est symétrique. On remarque au passage que \(a_{j,l}\) est le produit scalaire des colonnes \(\textbf{X}_j\) et \(\textbf{X}_l\) : \(\textbf{X}^T\textbf{X}\) est la matrice des produits scalaires des colonnes de \(\textbf{X}\).

3. Supposons \(\textbf{X}\) de rang \(k\). La matrice \(\textbf{X}^T\textbf{X}\) étant carrée d'ordre \(k\), il suffit de montrer que son noyau est réduit au vecteur nul : d'après le théorème du rang, elle est alors de rang \(k\), donc inversible. Soit \(\textbf{v}\) un vecteur de \(\R^k\) tel que \(\textbf{X}^T\textbf{X}\textbf{v}=\textbf{0}\). En multipliant à gauche par \(\textbf{v}^T\), on obtient \(\textbf{v}^T\textbf{X}^T\textbf{X}\textbf{v}=0\), c'est-à-dire \((\textbf{X}\textbf{v})^T(\textbf{X}\textbf{v})=0\). En notant \(w_1,\ldots,w_n\) les coordonnées du vecteur \(\textbf{w}:=\textbf{X}\textbf{v}\), cela s'écrit :
\[w_1^2+w_2^2+\cdots+w_n^2=0\]
Une somme de carrés de réels n'est nulle que si chacun d'eux est nul : on a donc \(\textbf{X}\textbf{v}=\textbf{0}\). Or \(\textbf{X}\textbf{v}=v_1\textbf{X}_1+\cdots+v_k\textbf{X}_k\) est une combinaison linéaire des colonnes de \(\textbf{X}\), qui forment une famille libre puisque \(\textbf{X}\) est de rang \(k\). Tous les coefficients \(v_j\) sont donc nuls, et \(\textbf{v}=\textbf{0}\). Le noyau de \(\textbf{X}^T\textbf{X}\) est réduit au vecteur nul, et \(\textbf{X}^T\textbf{X}\) est inversible.

4. Rappelons que le rang d'une matrice \(\textbf{M}\) est la dimension de son image \(\text{Im}(\textbf{M})\), et que, d'après le théorème du rang, si \(\textbf{M}\) possède \(p\) colonnes, on a \(\text{rg}(\textbf{M})+\dim\text{Ker}(\textbf{M})=p\).

D'une part, tout vecteur de l'image de \(\textbf{X}^T\textbf{X}\) s'écrit \(\textbf{X}^T\textbf{X}\textbf{v}=\textbf{X}^T(\textbf{X}\textbf{v})\) pour un certain vecteur \(\textbf{v}\) de \(\R^k\) : il appartient donc à l'image de \(\textbf{X}^T\). On a ainsi \(\text{Im}(\textbf{X}^T\textbf{X})\subset\text{Im}(\textbf{X}^T)\), d'où \(\text{rg}(\textbf{X}^T\textbf{X})\leq\text{rg}(\textbf{X}^T)\).

D'autre part, si un vecteur \(\textbf{v}\) de \(\R^k\) vérifie \(\textbf{X}\textbf{v}=\textbf{0}\), alors \(\textbf{X}^T\textbf{X}\textbf{v}=\textbf{X}^T\textbf{0}=\textbf{0}\) : on a donc \(\text{Ker}(\textbf{X})\subset\text{Ker}(\textbf{X}^T\textbf{X})\), d'où \(\dim\text{Ker}(\textbf{X})\leq\dim\text{Ker}(\textbf{X}^T\textbf{X})\). Les matrices \(\textbf{X}\) et \(\textbf{X}^T\textbf{X}\) ayant toutes deux \(k\) colonnes, le théorème du rang donne :
\[\text{rg}(\textbf{X}^T\textbf{X})=k-\dim\text{Ker}(\textbf{X}^T\textbf{X})\leq k-\dim\text{Ker}(\textbf{X})=\text{rg}(\textbf{X})\]
En réunissant les deux inégalités, on obtient \(\text{rg}(\textbf{X}^T\textbf{X})\leq\min\big(\text{rg}(\textbf{X}^T),\text{rg}(\textbf{X})\big)\). Le raisonnement de la question (c) montre d'ailleurs que \(\text{Ker}(\textbf{X}^T\textbf{X})\subset\text{Ker}(\textbf{X})\), si bien que les deux noyaux sont égaux et que \(\text{rg}(\textbf{X}^T\textbf{X})=\text{rg}(\textbf{X})\).

5. Supposons \(\textbf{X}^T\textbf{X}\) inversible. Étant carrée d'ordre \(k\), elle est alors de rang \(k\). D'après la question (d), on a donc \(k=\text{rg}(\textbf{X}^T\textbf{X})\leq\text{rg}(\textbf{X})\). Par ailleurs, le rang de \(\textbf{X}\) est au plus égal à son nombre de colonnes, à savoir \(k\). On a donc \(\text{rg}(\textbf{X})=k\).

6. Notons \(r_{j,l}\) le coefficient de \(\textbf{R}\) situé à la ligne \(j\) et à la colonne \(l\), c'est-à-dire le coefficient de corrélation linéaire empirique entre les vecteurs \(\textbf{X}_j\) et \(\textbf{X}_l\). Par définition, c'est le rapport de leur covariance empirique au produit de leurs écarts-types empiriques. Pour tous entiers \(j\) et \(l\) compris entre 1 et \(k\), on a donc :
\[r_{j,l}=\dfrac{\dfrac{1}{n}\sum_{i=1}^{n}(x_{i,j}-m_j)(x_{i,l}-m_l)}{s_js_l}=\dfrac{1}{n}\sum_{i=1}^{n}\dfrac{x_{i,j}-m_j}{s_j}\times\dfrac{x_{i,l}-m_l}{s_l}=\dfrac{1}{n}\sum_{i=1}^{n}x^*_{i,j}\,x^*_{i,l}\]
D'après le calcul de la question (b), appliqué à la matrice \(\textbf{X}^*\), la dernière somme est le coefficient de \((\textbf{X}^*)^T\textbf{X}^*\) situé à la ligne \(j\) et à la colonne \(l\). On a donc :
\[\textbf{R}=\dfrac{1}{n}(\textbf{X}^*)^T\textbf{X}^*\]
La matrice des corrélations est donc proportionnelle à \((\textbf{X}^*)^T\textbf{X}^*\), avec un coefficient de proportionnalité égal à \(1/n\). On vérifie que ses termes diagonaux valent bien 1 : on a \(r_{j,j}=\frac{1}{n}\sum_{i=1}^{n}(x^*_{i,j})^2\), qui est la variance empirique du vecteur centré réduit \(\textbf{X}_j^*\), égale à 1.

7. D'après la question (f), on a \(\textbf{R}=\frac{1}{n}(\textbf{X}^*)^T\textbf{X}^*\), donc \(\det(\textbf{R})=n^{-k}\det\big((\textbf{X}^*)^T\textbf{X}^*\big)\) : la matrice \(\textbf{R}\) est inversible si et seulement si \((\textbf{X}^*)^T\textbf{X}^*\) l'est. Les questions (c) et (e) n'utilisent que le fait que \(\textbf{X}\) est une matrice à \(n\) lignes et \(k\) colonnes : on peut donc les appliquer à la matrice \(\textbf{X}^*\), ce qui montre que \((\textbf{X}^*)^T\textbf{X}^*\) est inversible si et seulement si \(\textbf{X}^*\) est de rang \(k\). Enfin, d'après la question (a), \(\textbf{X}^*\) est de rang \(k\) si et seulement si \(\textbf{X}\) est de rang \(k\). En enchaînant ces trois équivalences, on obtient que \(\textbf{X}\) est de rang \(k\) si et seulement si \(\textbf{R}\) est inversible.

Ce résultat éclaire l'hypothèse d'absence de multicolinéarité : lorsque le modèle comporte une constante, l'absence de relation linéaire exacte entre la constante et les régresseurs équivaut à l'inversibilité de la matrice des corrélations des régresseurs. C'est pourquoi l'on examine cette matrice, et en particulier son déterminant, pour détecter une quasi-multicolinéarité : un déterminant proche de 0 signale des régresseurs presque liés.""")

FIN = {
    # ================================================================== chapitre 1
    '1.1.1': [
        (r"""(a) En quelle année l'économétrie devient-elle une discipline à part entière, et à quelle occasion ?

(b) Citer deux usages opérationnels de l'économétrie mentionnés dans cette page.

(c) Pour quels travaux Robert Engle et Clive Granger ont-ils reçu le prix Nobel en 2003 ?""",
         r"""(a) En 1930, avec la création de la Société d'économétrie par Ragnar Frisch, Charles Roos et Irving Fisher.

(b) Les modèles macroéconométriques servent d'instruments de simulation et d'aide à la décision (conjoncture, politique économique) ; en finance, l'économétrie aide à comprendre la dynamique des marchés.

(c) Pour leurs méthodes d'analyse des séries temporelles économiques, qui ont amélioré les prévisions de croissance, de taux d'intérêt et de cours boursiers."""),
    ],
    '1.1.2': [
        (r"""On veut étudier le lien entre la consommation \(C\) et le revenu \(R\) des ménages à l'aide du modèle \(C=a+bR+u\).

(a) Quelle est la variable dépendante ? la variable explicative ? Comment interpréter \(a\) et \(b\) en macroéconomie ?

(b) Pourquoi ajoute-t-on une perturbation \(u\) ? Citer deux de ses sources possibles.

(c) Pourquoi ne régresse-t-on pas plutôt le revenu sur la consommation ? En quoi cette démarche se distingue-t-elle du data mining ?""",
         r"""(a) Ici, \(C\) est la variable dépendante (expliquée, endogène) et \(R\) la variable explicative (régresseur, exogène). Ici, \(a\) est la consommation incompressible, \(b\) la propension marginale à consommer.

(b) La relation entre consommation et revenu n'est pas exacte : \(u\) résume les erreurs de mesure et l'effet des variables non mesurables ou omises par le modèle.

(c) Les deux régressions feraient apparaître la même corrélation, mais seule la première a un sens économique : c'est le revenu qui détermine la consommation. Le modèle part d'une théorie que l'on teste, alors que le data mining cherche le meilleur ajustement sans fondement théorique."""),
    ],
    '1.1.3': [
        (r"""Pour chacun des jeux de données suivants, dire s'il s'agit de données en coupe transversale, d'une série temporelle ou de données de panel.

(a) Le taux de chômage mensuel de la France de 2000 à 2024.

(b) Le salaire et le diplôme de 2 000 salariés interrogés en 2023.

(c) Le PIB et l'investissement des 27 pays de l'Union européenne, chaque année de 2010 à 2023.""",
         r"""(a) Un seul « individu » (la France) observé à plusieurs dates : c'est une série temporelle.

(b) Plusieurs individus observés à une même date : ce sont des données en coupe transversale.

(c) Plusieurs individus (les pays) observés à plusieurs dates : ce sont des données de panel."""),
    ],
    '1.1.4': [
        (r"""Pour chacun des outils suivants, indiquer dans quelle partie des rappels du chapitre 1 on le trouve, et à quoi il servira dans le cours : la formule de Kœnig-Huygens, la matrice hessienne, la projection orthogonale.""",
         r"""La formule de Kœnig-Huygens (rappels de probabilités) sert à calculer variances et covariances, donc les estimateurs des moindres carrés. La matrice hessienne (rappels d'analyse) permet de vérifier que les estimateurs des moindres carrés minimisent bien la somme des carrés des résidus. La projection orthogonale (rappels d'algèbre linéaire) donne l'interprétation géométrique de la régression : les valeurs ajustées sont le projeté de la variable expliquée sur l'espace engendré par les régresseurs."""),
    ],
    # ================================================================== chapitre 2
    '2.1.1': [
        (r"""On étudie, comme dans cette page, le salaire horaire \(Y_i\) et le nombre d'années de scolarité \(X_i\) de plusieurs individus.

(a) Quelle est la variable expliquée ? la variable explicative ? Quel signe attend-on pour \(b\) dans le modèle \(Y_i=a+bX_i+u_i\) ?

(b) Citer deux déterminants du salaire qui ne figurent pas dans le modèle. Où se retrouvent-ils ?

(c) Pourquoi un nuage de points ne suffit-il pas à conclure que la scolarité « cause » le salaire ?""",
         r"""(a) Le salaire est expliqué par la scolarité. La théorie du capital humain prédit qu'une année d'études supplémentaire augmente le salaire : on attend \(b>0\).

(b) Par exemple l'expérience professionnelle, le secteur d'activité ou l'âge : ces facteurs omis se retrouvent dans la perturbation \(u_i\).

(c) Le nuage montre une corrélation. Pour parler de causalité, il faut un argument théorique et s'assurer qu'aucun facteur omis, corrélé à la scolarité, n'explique à lui seul le lien observé."""),
    ],
    '2.1.2': [
        (r"""On ajuste une droite \(y=\alpha+\beta x\) au nuage de points \((X_i,Y_i)\).

(a) Définir l'écart (le résidu) entre une observation et la droite.

(b) Pourquoi ne choisit-on pas la droite qui rend nulle la somme des écarts ? Pourquoi les élève-t-on au carré plutôt que de prendre leur valeur absolue ?""",
         r"""(a) Pour l'observation \(i\), l'écart vertical vaut \(Y_i-(\alpha+\beta X_i)\).

(b) Une infinité de droites (toutes celles qui passent par le point moyen) annulent la somme des écarts, les écarts positifs compensant les négatifs : ce critère ne détermine pas la droite. Les carrés empêchent cette compensation et pénalisent fortement les grands écarts ; ils donnent une fonction dérivable, dont le minimum se calcule explicitement, ce que la valeur absolue ne permet pas aussi simplement."""),
    ],
    '2.1.3': [
        (r"""Pour chacune des situations suivantes, dire quelle hypothèse de Gauss-Markov risque d'être violée.

(a) On régresse la dépense de loisirs sur le revenu : les ménages aisés ont des dépenses beaucoup plus dispersées que les ménages modestes.

(b) On régresse le PIB trimestriel sur l'investissement : une crise affecte plusieurs trimestres consécutifs.

(c) On a oublié une constante dans un modèle où la variable expliquée est en moyenne non nulle quand le régresseur est nul.""",
         r"""(a) La variance de la perturbation augmente avec le revenu : l'hypothèse d'homoscédasticité est violée (hétéroscédasticité).

(b) Les perturbations de trimestres voisins sont liées : l'hypothèse d'absence de corrélation entre les erreurs est violée (autocorrélation).

(c) La perturbation absorbe le niveau moyen omis : elle n'est plus d'espérance nulle, et l'hypothèse d'absence d'erreur en moyenne est violée."""),
    ],
    '2.2.1': [
        (D + r"""

(a) Calculer les moyennes empiriques \(\overline{\textbf{X}}\) et \(\overline{\textbf{Y}}\).

(b) Calculer la variance empirique de \(\textbf{X}\) par la définition, puis par la formule de Kœnig-Huygens.

(c) Calculer de même la covariance empirique de \(\textbf{X}\) et \(\textbf{Y}\).""",
         r"""(a) On a \(\overline{\textbf{X}}=\frac{15}{5}=3\) et \(\overline{\textbf{Y}}=\frac{25}{5}=5\).

(b) Par la définition : \(\widetilde{\textbf{Var}}(\textbf{X})=\frac{1}{5}(4+1+0+1+4)=2\). Par Kœnig-Huygens : \(\overline{\textbf{X}^2}=\frac{1+4+9+16+25}{5}=11\), et \(11-3^2=2\).

(c) Par la définition : \(\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})=\frac{1}{5}\big((-2)(-2)+(-1)(0)+0\times(-1)+1\times 2+2\times 1\big)=1{,}6\). Par Kœnig-Huygens : \(\overline{\textbf{XY}}=\frac{3+10+12+28+30}{5}=16{,}6\), et \(16{,}6-3\times 5=1{,}6\)."""),
    ],
    '2.2.2': [
        (D + r"""

(a) Calculer les estimateurs des moindres carrés ordinaires \(\widehat{a}\) et \(\widehat{b}\).

(b) Interpréter \(\widehat{b}\), puis prévoir \(Y\) pour \(X=6\).""",
         r"""(a) Avec les résultats de la page précédente :
\[\widehat{b}=\dfrac{\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})}{\widetilde{\textbf{Var}}(\textbf{X})}=\dfrac{1{,}6}{2}=0{,}8\qquad\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}=5-0{,}8\times 3=2{,}6\]
(b) Quand \(X\) augmente d'une unité, \(Y\) augmente en moyenne de 0,8 unité. Pour \(X=6\), la prévision vaut \(2{,}6+0{,}8\times 6=7{,}4\)."""),
    ],
    '2.2.3': [
        (D + r"""

(a) Vérifier que la droite de régression passe par le point moyen du nuage.

(b) Montrer que \(\widehat{b}\) s'écrit \(\widehat{b}=\sum_{i=1}^5 w_iY_i\) avec des poids \(w_i\) ne dépendant que de \(\textbf{X}\), et les calculer. Vérifier que \(\sum w_i=0\) et \(\sum w_iX_i=1\).""",
         r"""(a) On a \(\widehat{a}+\widehat{b}\,\overline{\textbf{X}}=2{,}6+0{,}8\times 3=5=\overline{\textbf{Y}}\) : le point \((3,5)\) est bien sur la droite.

(b) On a, pour tout \(i\) : \[w_i=\frac{X_i-\overline{\textbf{X}}}{\sum_j(X_j-\overline{\textbf{X}})^2}=\frac{X_i-3}{10}\] soit \(w=(-0{,}2\,;-0{,}1\,;0\,;0{,}1\,;0{,}2)\). Alors \(\sum w_iY_i=-0{,}6-0{,}5+0+0{,}7+1{,}2=0{,}8\), \(\sum w_i=0\) et \(\sum w_iX_i=-0{,}2-0{,}2+0+0{,}4+1=1\). Ces deux propriétés des poids sont celles qui servent à montrer que \(\widehat{b}\) est sans biais."""),
    ],
    '2.3.1': [
        (D + r""" On note \(\textbf{1}:=(1,1,1,1,1)^T\) et \(\widehat{\textbf{Y}}:=\widehat{a}\,\textbf{1}+\widehat{b}\,\textbf{X}\), avec \(\widehat{a}=2{,}6\) et \(\widehat{b}=0{,}8\).

(a) Calculer \(\widehat{\textbf{Y}}\) et le vecteur des résidus \(\widehat{\textbf{u}}:=\textbf{Y}-\widehat{\textbf{Y}}\).

(b) Vérifier que \(\widehat{\textbf{u}}\) est orthogonal à \(\textbf{1}\) et à \(\textbf{X}\). Interpréter géométriquement.""",
         r"""(a) On a \(\widehat{\textbf{Y}}=(3{,}4\,;4{,}2\,;5\,;5{,}8\,;6{,}6)\) et \(\widehat{\textbf{u}}=(-0{,}4\,;0{,}8\,;-1\,;1{,}2\,;-0{,}6)\).

(b) On a \(\left<\widehat{\textbf{u}},\textbf{1}\right>=-0{,}4+0{,}8-1+1{,}2-0{,}6=0\) et \(\left<\widehat{\textbf{u}},\textbf{X}\right>=-0{,}4+1{,}6-3+4{,}8-3=0\). Le vecteur \(\widehat{\textbf{Y}}\) est donc le projeté orthogonal de \(\textbf{Y}\) sur le plan \(\text{Vect}(\textbf{1},\textbf{X})\) : minimiser la somme des carrés des résidus, c'est chercher le point de ce plan le plus proche de \(\textbf{Y}\)."""),
    ],
    '2.3.2': [
        (D + r""" On rappelle que \(\widehat{a}=2{,}6\) et \(\widehat{b}=0{,}8\).

(a) Calculer la somme des carrés totale, la somme des carrés expliquée et la somme des carrés des résidus. Vérifier l'équation d'analyse de la variance.

(b) En déduire le coefficient de détermination \(R^2\) et l'interpréter.""",
         r"""(a) On a \(\text{SCT}=\sum(Y_i-5)^2=4+0+1+4+1=10\). Les valeurs ajustées étant \(3{,}4\), \(4{,}2\), 5, \(5{,}8\) et \(6{,}6\), \(\text{SCE}=2{,}56+0{,}64+0+0{,}64+2{,}56=6{,}4\). Les résidus donnent \(\text{SCR}=0{,}16+0{,}64+1+1{,}44+0{,}36=3{,}6\). On a bien \(10=6{,}4+3{,}6\).

(b) On a \(R^2=\frac{\text{SCE}}{\text{SCT}}=0{,}64\) : 64 % de la variabilité de \(Y\) dans l'échantillon est expliquée par celle de \(X\)."""),
    ],
    '2.3.3': [
        (D + r"""

(a) Calculer le coefficient de corrélation linéaire empirique entre \(\textbf{X}\) et \(\textbf{Y}\).

(b) Vérifier qu'il permet de retrouver le \(R^2\) de la régression.

(c) Ce lien vaut-il encore dans un modèle à plusieurs variables explicatives ?""",
         r"""(a) Avec \(\widetilde{\textbf{Cov}}(\textbf{X},\textbf{Y})=1{,}6\), \(\widetilde{\textbf{Var}}(\textbf{X})=2\) et \(\widetilde{\textbf{Var}}(\textbf{Y})=\frac{10}{5}=2\) : \(r=\frac{1{,}6}{\sqrt{2\times 2}}=0{,}8\).

(b) On a \(r^2=0{,}64\), qui est bien le \(R^2\) trouvé à la page précédente.

(c) Non : dans le modèle multiple, le \(R^2\) est le carré du coefficient de corrélation entre \(Y\) et ses valeurs ajustées, et non entre \(Y\) et l'un des régresseurs."""),
    ],
    '2.4.1': [
        (r"""On écrit \(\widehat{b}=\sum_{i=1}^n w_iY_i\) avec \(w_i:=(X_i-\overline{\textbf{X}})/\sum_j(X_j-\overline{\textbf{X}})^2\), les \(X_i\) étant non aléatoires.

(a) Vérifier que \(\sum w_i=0\) et \(\sum w_iX_i=1\).

(b) En remplaçant \(Y_i\) par \(a+bX_i+u_i\), montrer que \(\mathbb{E}[\widehat{b}]=b\). Quelle hypothèse de Gauss-Markov a-t-on utilisée ?""",
         r"""(a) On remarque que \(\sum(X_i-\overline{\textbf{X}})=0\) donne \(\sum w_i=0\). Puis \(\sum(X_i-\overline{\textbf{X}})X_i=\sum(X_i-\overline{\textbf{X}})^2\), car \(\sum(X_i-\overline{\textbf{X}})\overline{\textbf{X}}=0\) ; d'où \(\sum w_iX_i=1\).

(b) On a \(\widehat{b}=a\sum w_i+b\sum w_iX_i+\sum w_iu_i=b+\sum w_iu_i\). Par linéarité de l'espérance, \(\mathbb{E}[\widehat{b}]=b+\sum w_i\,\mathbb{E}[u_i]=b\). On a seulement utilisé l'hypothèse d'absence d'erreur en moyenne, \(\mathbb{E}[u_i]=0\)."""),
    ],
    '2.4.2': [
        (D + r""" On note \(\sigma^2\) la variance commune des perturbations.

(a) Exprimer \(\textbf{Var}(\widehat{b})\) et \(\textbf{Var}(\widehat{a})\) en fonction de \(\sigma^2\).

(b) On ajoute aux données les points \(X=0\) et \(X=6\) (avec des \(Y\) quelconques). Comment évolue la variance de \(\widehat{b}\) ? Que retenir pour le choix des observations ?""",
         r"""(a) On a \(n\,\widetilde{\textbf{Var}}(\textbf{X})=\sum(X_i-3)^2=10\) et \(\overline{\textbf{X}^2}=11\), d'où :
\[\textbf{Var}(\widehat{b})=\dfrac{\sigma^2}{10}=0{,}1\,\sigma^2\qquad\textbf{Var}(\widehat{a})=\dfrac{\sigma^2\times 11}{10}=1{,}1\,\sigma^2\]
(b) Avec les sept valeurs \(0,1,\ldots,6\), la moyenne reste 3 et \(\sum(X_i-3)^2=28\) : la variance de \(\widehat{b}\) tombe à \(\frac{\sigma^2}{28}\). Plus le régresseur est dispersé (et plus on a d'observations), plus la pente est estimée précisément."""),
    ],
    '2.4.3': [
        (D + r""" On considère l'estimateur « naïf » de la pente \(\widetilde{b}:=\dfrac{Y_5-Y_1}{X_5-X_1}\), qui ne retient que les deux points extrêmes.

(a) Montrer que \(\widetilde{b}\) est linéaire en \(Y\) et sans biais.

(b) Calculer sa variance et la comparer à celle de \(\widehat{b}\). Était-ce prévisible ?""",
         r"""(a) Ici, \(\widetilde{b}=\frac{1}{4}Y_5-\frac{1}{4}Y_1\) est une combinaison linéaire des \(Y_i\). En remplaçant, \(\widetilde{b}=\frac{b(X_5-X_1)+u_5-u_1}{4}=b+\frac{u_5-u_1}{4}\), d'espérance \(b\).

(b) Les perturbations étant non corrélées et de même variance, \(\textbf{Var}(\widetilde{b})=\frac{2\sigma^2}{16}=0{,}125\,\sigma^2\), plus grande que \(\textbf{Var}(\widehat{b})=0{,}1\,\sigma^2\). C'était prévisible : d'après le théorème de Gauss-Markov, \(\widehat{b}\) a la plus petite variance parmi les estimateurs linéaires sans biais. Sur cet échantillon, \(\widetilde{b}\) vaut d'ailleurs \(\frac{6-3}{4}=0{,}75\)."""),
    ],
    '2.5.1': [
        (D + r""" Les résidus de la régression valent \((-0{,}4\,;0{,}8\,;-1\,;1{,}2\,;-0{,}6)\).

(a) Calculer l'estimateur sans biais \(\widehat{\sigma^2}\) de la variance des perturbations.

(b) Pourquoi divise-t-on par \(n-2\) et non par \(n\) ?""",
         r"""(a) On a \(\text{SCR}=3{,}6\), donc \(\widehat{\sigma^2}=\frac{3{,}6}{5-2}=1{,}2\).

(b) On a estimé deux paramètres, \(a\) et \(b\), à partir des mêmes données : les résidus vérifient deux relations (leur somme est nulle et ils sont orthogonaux à \(\textbf{X}\)), si bien qu'il ne reste que \(n-2\) « degrés de liberté ». Diviser par \(n\) sous-estimerait \(\sigma^2\) en moyenne : on aurait \(\mathbb{E}\big[\frac{\text{SCR}}{n}\big]=\frac{n-2}{n}\sigma^2\)."""),
    ],
    '2.5.2': [
        (D + r""" On a trouvé \(\widehat{\sigma^2}=1{,}2\).

(a) Calculer les erreurs-types de \(\widehat{b}\) et de \(\widehat{a}\).

(b) Comparer \(\widehat{b}\) à son erreur-type : l'effet de \(X\) semble-t-il nettement distinct de zéro ?""",
         r"""(a) On a \(\widehat{\textbf{Var}}(\widehat{b})=\frac{1{,}2}{10}=0{,}12\), d'où une erreur-type de \(\sqrt{0{,}12}\approx 0{,}346\). Puis \(\widehat{\textbf{Var}}(\widehat{a})=\frac{1{,}2\times 11}{10}=1{,}32\), d'où une erreur-type d'environ 1,149.

(b) On remarque que \(\widehat{b}=0{,}8\) ne vaut que 2,3 fois son erreur-type : avec seulement cinq observations, l'effet est imprécis. Le chapitre 4 dira s'il est significatif, avec un test de Student."""),
    ],
    '2.5.3': [
        (D + r""" On note \(\sigma^2\) la variance commune des perturbations.

(a) Calculer la variance du résidu \(\widehat{u_1}\) et celle du résidu \(\widehat{u_3}\).

(b) Pourquoi les résidus des points extrêmes sont-ils moins variables ? Les résidus sont-ils homoscédastiques ?""",
         r"""(a) Avec \(\sum(X_j-3)^2=10\) :
\[\textbf{Var}(\widehat{u_1})=\sigma^2\left(1-\dfrac{1}{5}-\dfrac{4}{10}\right)=0{,}4\,\sigma^2\qquad\textbf{Var}(\widehat{u_3})=\sigma^2\left(1-\dfrac{1}{5}-0\right)=0{,}8\,\sigma^2\]
(b) Un point éloigné de la moyenne de \(X\) a un fort effet de levier : il « tire » la droite vers lui, si bien que son résidu reste petit. Les résidus n'ont donc pas tous la même variance, même lorsque les perturbations sont homoscédastiques, et ils sont en général corrélés entre eux."""),
    ],
    '2.6.1': [
        (D + r""" On estime cette fois le modèle sans constante \(Y_i=bX_i+u_i\).

(a) Calculer l'estimateur \(\widehat{b}_c\) des moindres carrés de ce modèle et sa variance.

(b) Comparer à la pente \(\widehat{b}=0{,}8\) et à sa variance \(0{,}1\,\sigma^2\) dans le modèle avec constante. Quand peut-on supprimer la constante ?""",
         r"""(a) On a \(\widehat{b}_c=\dfrac{\sum X_iY_i}{\sum X_i^2}=\dfrac{83}{55}\approx 1{,}509\), et \(\textbf{Var}(\widehat{b}_c)=\dfrac{\sigma^2}{55}\approx 0{,}018\,\sigma^2\).

(b) La droite forcée à passer par l'origine est beaucoup plus pentue : la constante absorbait le niveau de \(Y\) en \(X=0\). La variance est plus faible, mais l'estimateur est biaisé si la vraie constante n'est pas nulle. On ne supprime la constante que si la théorie impose \(a=0\) (par exemple, une production nulle sans facteur de production)."""),
    ],
    '2.6.2': [
        (r"""On a estimé \(\widehat{Y}=1\,500+80X\), où \(Y\) est un salaire mensuel en euros et \(X\) l'expérience en années.

(a) Que deviennent les estimations si l'on exprime le salaire en dollars, au taux de 1,10 dollar pour un euro ?

(b) Et si l'on exprime l'expérience en mois ?

(c) Le \(R^2\) change-t-il dans ces deux cas ?""",
         r"""(a) Une dilatation de la variable expliquée multiplie les deux estimateurs : \(\widehat{Y}'=1\,650+88X\).

(b) Une dilatation du régresseur (\(X'=12X\)) divise la pente par 12 et laisse la constante inchangée : \(\widehat{Y}=1\,500+\frac{80}{12}X'\approx 1\,500+6{,}67X'\).

(c) Non : un changement d'unités ne modifie ni la qualité de l'ajustement ni la corrélation entre les variables, et le \(R^2\) est inchangé."""),
    ],
    '2.6.3': [
        (r"""Interpréter la pente dans chacun des modèles estimés suivants.

(a) Modèle \(\ln(Y)=2+0{,}05X\), où \(Y\) est un salaire et \(X\) le nombre d'années d'études.

(b) Modèle \(Y=3+4\ln(X)\), où \(Y\) est un score de satisfaction et \(X\) un revenu.

(c) Modèle \(\ln(Y)=1+0{,}8\ln(X)\), où \(Y\) est une quantité produite et \(X\) un nombre d'heures de travail.""",
         r"""(a) Modèle log-niveau : une année d'études supplémentaire augmente le salaire d'environ \(100\times 0{,}05=5\) %.

(b) Modèle niveau-log : une hausse de 1 % du revenu augmente le score d'environ \(0{,}01\times 4=0{,}04\) point.

(c) Modèle log-log : la pente est une élasticité. Une hausse de 1 % des heures travaillées augmente la production d'environ 0,8 %."""),
    ],
    '2.6.4': [
        (r"""On modélise le taux d'équipement (en %) des ménages en un nouveau bien par la courbe logistique \(y(t)=\dfrac{a}{1+\mathrm{e}^{-(b+ct)}}\), avec \(a=100\), \(b=-4\) et \(c=0{,}5\), \(t\) étant mesuré en années.

(a) Vers quelle valeur tend \(y(t)\) lorsque \(t\) tend vers \(+\infty\) ? Interpréter.

(b) À quelle date la diffusion est-elle la plus rapide ? Quel est alors le taux d'équipement ?""",
         r"""(a) On remarque que \(\mathrm{e}^{-(b+ct)}\) tend vers 0, donc \(y(t)\) tend vers \(a=100\) : à long terme, tous les ménages sont équipés (niveau de saturation).

(b) La croissance est la plus rapide au point d'inflexion, où \(b+ct=0\), soit \(t=-\frac{b}{c}=8\) ans. Le taux d'équipement vaut alors \(\frac{a}{2}=50\) %."""),
        (r"""Le taux d'équipement \(y(t)\), en %, suit une courbe logistique de niveau de saturation \(a=100\). On observe \(y(0)=10\) et \(y(10)=50\).

(a) Écrire le modèle linéarisé vérifié par \(z(t):=\ln\left(\dfrac{y(t)}{a-y(t)}\right)\).

(b) En déduire \(b\) et \(c\), puis prévoir le taux d'équipement en \(t=20\).""",
         r"""(a) On a \(z(t)=b+ct\) : on peut estimer \(b\) et \(c\) par les moindres carrés ordinaires en régressant \(z\) sur \(t\).

(b) On a \(z(0)=\ln\frac{10}{90}=-\ln 9\approx -2{,}197\), donc \(b\approx -2{,}197\). Puis \(z(10)=\ln 1=0\), donc \(c=\frac{\ln 9}{10}\approx 0{,}220\). En \(t=20\), \(z(20)=\ln 9\), d'où :
\[y(20)=\dfrac{100}{1+\mathrm{e}^{-\ln 9}}=\dfrac{100}{1+1/9}=90\]"""),
    ],
}

M = r"""On considère le jeu de données (M) : quatre observations de deux régresseurs \(X_1\), \(X_2\) et d'une variable \(Y\), avec \(\textbf{X}_1=(-1,1,-1,1)^T\), \(\textbf{X}_2=(-1,-1,1,1)^T\) et \(\textbf{Y}=(1,3,4,8)^T\). On étudie le modèle \(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\) sous les hypothèses de Gauss-Markov, et l'on note \(\textbf{X}\) la matrice dont les colonnes sont \(\textbf{1}\), \(\textbf{X}_1\) et \(\textbf{X}_2\)."""

FIN.update({
    # ================================================================== chapitre 3
    '3.1.1': [
        (r"""Le vrai modèle est \(Y_i=1+2X_{1,i}+3X_{2,i}+u_i\), où \(u_i\) vérifie les hypothèses de Gauss-Markov. On régresse pourtant \(Y\) sur \(X_1\) seul. Dans l'échantillon, la régression de \(X_2\) sur \(X_1\) a une pente de 0,5.

(a) Quelle pente obtient-on en moyenne pour \(X_1\) ? Quel est le biais ?

(b) Quel serait le signe du biais si \(X_1\) et \(X_2\) étaient corrélées négativement ? Et si elles n'étaient pas corrélées ?""",
         r"""(a) L'estimateur de la pente dans le modèle simple a pour espérance \(b_1+b_2\delta\), où \(\delta\) est la pente de \(X_2\) sur \(X_1\) : ici \(2+3\times 0{,}5=3{,}5\). Le biais d'omission vaut 1,5 : \(X_1\) « récupère » une partie de l'effet de \(X_2\).

(b) Avec \(\delta<0\) et \(b_2>0\), le biais \(b_2\delta\) serait négatif. Si \(X_1\) et \(X_2\) ne sont pas corrélées, \(\delta=0\) : l'omission de \(X_2\) ne biaise pas l'estimation de \(b_1\) (elle augmente seulement la variance des perturbations)."""),
    ],
    '3.1.2': [
        (M + r"""

(a) Écrire le modèle sous forme matricielle et donner les dimensions de \(\textbf{X}\), \(\textbf{b}\) et \(\textbf{u}\).

(b) Traduire matriciellement les hypothèses d'absence d'erreur en moyenne, d'absence de corrélation entre les erreurs et d'homoscédasticité.""",
         r"""(a) Le modèle s'écrit \(\textbf{Y}=\textbf{Xb}+\textbf{u}\), avec \(\textbf{X}\) de dimension \((4,3)\), \(\textbf{b}=(b_0,b_1,b_2)^T\) de dimension \((3,1)\) et \(\textbf{u}\) de dimension \((4,1)\).

(b) L'absence d'erreur en moyenne s'écrit \(\mathbb{E}[\textbf{u}]=\textbf{0}\). Les deux autres hypothèses se résument en une seule égalité, \(\textbf{Var}(\textbf{u})=\sigma^2\textbf{I}_4\) : les termes diagonaux (variances) sont tous égaux à \(\sigma^2\), les termes hors diagonale (covariances) sont nuls."""),
    ],
    '3.1.3': [
        (r"""On étudie le salaire de 200 personnes à l'aide du modèle \(Y_i=b_0+b_1H_i+b_2F_i+u_i\), où \(H_i\) vaut 1 si l'individu \(i\) est un homme (0 sinon) et \(F_i\) vaut 1 si c'est une femme (0 sinon).

(a) Montrer que l'hypothèse d'absence de multicolinéarité est violée.

(b) Comment corriger le modèle ? Comment interpréter alors le coefficient de l'indicatrice conservée ?""",
         r"""(a) Pour tout individu, \(H_i+F_i=1\) : la somme des colonnes \(\textbf{H}\) et \(\textbf{F}\) est égale à la colonne \(\textbf{1}\) de la constante. Les colonnes de \(\textbf{X}\) sont liées, \(\textbf{X}^T\textbf{X}\) n'est pas inversible et les estimateurs des moindres carrés ne sont pas définis : c'est le « piège des indicatrices ».

(b) On retire l'une des indicatrices, par exemple \(F\) : \(Y_i=b_0+b_1H_i+u_i\). Alors \(b_0\) est le salaire moyen des femmes (modalité de référence) et \(b_1\) l'écart de salaire moyen des hommes par rapport aux femmes. On pourrait aussi garder les deux indicatrices et retirer la constante."""),
    ],
    '3.2.1': [
        (M + r"""

(a) Calculer \(\textbf{X}^T\textbf{X}\) et \(\textbf{X}^T\textbf{Y}\).

(b) En déduire \(\widehat{\textbf{b}}=(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{Y}\).""",
         r"""(a) Les colonnes de \(\textbf{X}\) sont deux à deux orthogonales et de norme au carré 4 :
\[\textbf{X}^T\textbf{X}=\begin{pmatrix}4&0&0\\0&4&0\\0&0&4\end{pmatrix}\qquad\textbf{X}^T\textbf{Y}=\begin{pmatrix}16\\6\\8\end{pmatrix}\]
(b) On a \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\), donc \(\widehat{\textbf{b}}=(4\,;1{,}5\,;2)^T\). Quand les régresseurs sont orthogonaux, chaque coefficient s'obtient comme dans une régression simple."""),
    ],
    '3.2.2': [
        (M + r""" On a obtenu \(\widehat{\textbf{b}}=(4\,;1{,}5\,;2)^T\).

(a) Calculer les valeurs ajustées et les résidus, puis vérifier que \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\).

(b) Calculer le coefficient de détermination.""",
         r"""(a) On a \(\widehat{\textbf{Y}}=(0{,}5\,;3{,}5\,;4{,}5\,;7{,}5)^T\) et \(\widehat{\textbf{u}}=(0{,}5\,;-0{,}5\,;-0{,}5\,;0{,}5)^T\). La somme des résidus est nulle, et \(\left<\widehat{\textbf{u}},\textbf{X}_1\right>=\left<\widehat{\textbf{u}},\textbf{X}_2\right>=0\) : les résidus sont orthogonaux à chaque colonne de \(\textbf{X}\).

(b) On a \(\text{SCR}=4\times 0{,}25=1\) et \(\text{SCT}=\sum(Y_i-4)^2=9+1+0+16=26\), d'où \(R^2=1-\frac{1}{26}\approx 0{,}962\)."""),
    ],
    '3.2.3': [
        (M + r"""

(a) Calculer la matrice de projection \(\textbf{H}:=\textbf{X}(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\) et ses termes diagonaux (les leviers).

(b) Vérifier que leur somme vaut \(k+1\). Un point est-il influent selon la règle \(h_{i,i}>2\overline{\textbf{h}}\) ?""",
         r"""(a) Comme \((\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\), on a \(\textbf{H}=\frac{1}{4}\textbf{X}\textbf{X}^T\). Chaque ligne de \(\textbf{X}\) a trois termes égaux à \(\pm 1\), donc \(h_{i,i}=\frac{3}{4}\) pour tout \(i\).

(b) On a \(\text{Tr}(\textbf{H})=4\times\frac{3}{4}=3=k+1\). Le levier moyen vaut \(\frac{3}{4}\) et aucun levier ne dépasse \(2\times\frac{3}{4}=1{,}5\) : aucun point n'est influent selon cette règle (un levier ne peut d'ailleurs pas dépasser 1)."""),
    ],
    '3.3.1': [
        (r"""On rappelle que \(\widehat{\textbf{b}}=\textbf{b}+(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{u}\) dans le modèle \(\textbf{Y}=\textbf{Xb}+\textbf{u}\) avec constante.

(a) En déduire que \(\widehat{\textbf{b}}\) est sans biais lorsque \(\mathbb{E}[\textbf{u}]=\textbf{0}\).

(b) On suppose maintenant \(\mathbb{E}[u_i]=c\neq 0\) pour tout \(i\). Montrer que seule la constante est biaisée, et de combien.""",
         r"""(a) La matrice \(\textbf{X}\) étant non aléatoire, \(\mathbb{E}[\widehat{\textbf{b}}]=\textbf{b}+(\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\mathbb{E}[\textbf{u}]=\textbf{b}\).

(b) Alors \(\mathbb{E}[\textbf{u}]=c\,\textbf{1}\), et \(\textbf{1}\) est la première colonne de \(\textbf{X}\) : \(\textbf{1}=\textbf{X}\textbf{e}_1\) avec \(\textbf{e}_1=(1,0,\ldots,0)^T\). Donc \((\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T c\,\textbf{1}=c\,\textbf{e}_1\) : \(\mathbb{E}[\widehat{b}_0]=b_0+c\), et les pentes restent sans biais. Une erreur moyenne constante est absorbée par la constante."""),
    ],
    '3.3.2': [
        (M + r""" On note \(\sigma^2\) la variance commune des perturbations.

(a) Donner la matrice de variances-covariances de \(\widehat{\textbf{b}}\).

(b) En déduire \(\textbf{Var}(\widehat{b}_1+\widehat{b}_2)\). Pourquoi les covariances sont-elles nulles ici ?""",
         r"""(a) On a \(\textbf{Var}(\widehat{\textbf{b}})=\sigma^2(\textbf{X}^T\textbf{X})^{-1}=\frac{\sigma^2}{4}\textbf{I}_3\).

(b) On a \(\textbf{Var}(\widehat{b}_1+\widehat{b}_2)=\frac{\sigma^2}{4}+\frac{\sigma^2}{4}+2\times 0=\frac{\sigma^2}{2}\). Les covariances sont nulles parce que les colonnes de \(\textbf{X}\) sont orthogonales : \(\textbf{X}^T\textbf{X}\) est diagonale. Avec des régresseurs corrélés, les estimateurs le seraient aussi."""),
    ],
    '3.3.3': [
        (M + r""" On considère l'estimateur \(\widetilde{b}_1:=\frac{1}{2}(Y_2-Y_1)\), qui n'utilise que les deux premières observations.

(a) Montrer qu'il est linéaire et sans biais.

(b) Comparer sa variance à celle de \(\widehat{b}_1\), qui vaut \(\frac{\sigma^2}{4}\).""",
         r"""(a) Ici, \(\widetilde{b}_1\) est une combinaison linéaire des \(Y_i\). Les observations 1 et 2 ont la même valeur de \(X_2\) (\(-1\)) et des valeurs de \(X_1\) qui diffèrent de 2 : \(Y_2-Y_1=2b_1+u_2-u_1\), d'où \(\widetilde{b}_1=b_1+\frac{u_2-u_1}{2}\), d'espérance \(b_1\).

(b) On a \(\textbf{Var}(\widetilde{b}_1)=\frac{2\sigma^2}{4}=\frac{\sigma^2}{2}\), le double de celle de \(\widehat{b}_1\). C'est conforme au théorème de Gauss-Markov : l'estimateur des moindres carrés ordinaires est le meilleur des estimateurs linéaires sans biais (il utilise toute l'information de l'échantillon)."""),
    ],
    '3.4.1': [
        (M + r""" Les résidus valent \((0{,}5\,;-0{,}5\,;-0{,}5\,;0{,}5)\).

(a) Calculer l'estimateur sans biais \(\widehat{\sigma^2}\).

(b) Combien de degrés de liberté reste-t-il ? Que se passerait-il avec seulement trois observations ?""",
         r"""(a) On a \(\text{SCR}=1\) et \(n-(k+1)=4-3=1\), donc \(\widehat{\sigma^2}=1\).

(b) Il reste un seul degré de liberté. Avec trois observations, on aurait autant de paramètres que d'observations : le plan passerait exactement par les trois points, tous les résidus seraient nuls et \(\sigma^2\) ne pourrait pas être estimé (division par 0)."""),
    ],
    '3.4.2': [
        (M + r""" On a obtenu \(\widehat{\sigma^2}=1\).

(a) Calculer l'estimateur de la matrice de variances-covariances de \(\widehat{\textbf{b}}\).

(b) En déduire les erreurs-types des trois coefficients.""",
         r"""(a) On a \(\widehat{\textbf{Var}}(\widehat{\textbf{b}})=\widehat{\sigma^2}(\textbf{X}^T\textbf{X})^{-1}=\frac{1}{4}\textbf{I}_3\).

(b) Chaque erreur-type vaut \(\sqrt{0{,}25}=0{,}5\). On rapprochera ces valeurs des estimations \(4\), \(1{,}5\) et \(2\) au chapitre 4, pour tester leur significativité."""),
    ],
    '3.4.3': [
        (M + r""" On note \(\sigma^2\) la variance des perturbations et \(\textbf{H}\) la matrice de projection, dont les termes diagonaux valent tous \(\frac{3}{4}\).

(a) Calculer la variance de chaque résidu.

(b) Les résidus sont-ils non corrélés entre eux ?""",
         r"""(a) On a \(\textbf{Var}(\widehat{\textbf{u}})=\sigma^2(\textbf{I}_4-\textbf{H})\), donc \(\textbf{Var}(\widehat{u}_i)=\sigma^2\left(1-\frac{3}{4}\right)=\frac{\sigma^2}{4}\) : les résidus sont bien moins variables que les perturbations.

(b) Non : les termes hors diagonale de \(\textbf{I}_4-\textbf{H}\) ne sont pas nuls. Par exemple \(h_{1,2}=\frac{1}{4}(1-1+1)=\frac{1}{4}\), d'où \(\textbf{Cov}(\widehat{u}_1,\widehat{u}_2)=-\frac{\sigma^2}{4}\). Les résidus sont liés, puisqu'ils vérifient \(\textbf{X}^T\widehat{\textbf{u}}=\textbf{0}\)."""),
    ],
    '3.5.1': [
        (r"""On considère le modèle \(Y_i=bX_i+u_i\), où les \(X_i\) sont strictement positifs et où les perturbations, non corrélées et centrées, vérifient \(\textbf{Var}(u_i)=\sigma^2X_i^2\).

(a) Écrire la matrice \(\boldsymbol{\Omega}\) telle que \(\textbf{Var}(\textbf{u})=\sigma^2\boldsymbol{\Omega}\).

(b) En divisant l'équation par \(X_i\), obtenir un modèle homoscédastique, et en déduire l'estimateur des moindres carrés généralisés de \(b\).""",
         r"""(a) On a \(\boldsymbol{\Omega}=\text{diag}(X_1^2,\ldots,X_n^2)\).

(b) On a \(\dfrac{Y_i}{X_i}=b+\dfrac{u_i}{X_i}\), et \(\textbf{Var}\left(\frac{u_i}{X_i}\right)=\sigma^2\) : le modèle transformé est homoscédastique, avec pour seul paramètre une constante. Son estimateur des moindres carrés est la moyenne de la variable expliquée :
\[\widehat{b}_{\text{MCG}}=\dfrac{1}{n}\sum_{i=1}^{n}\dfrac{Y_i}{X_i}\]
C'est l'estimateur des moindres carrés généralisés : on donne moins de poids aux observations les plus bruitées."""),
    ],
    '3.5.2': [
        (r"""On soupçonne que la variance des perturbations d'un modèle \(\textbf{Y}=\textbf{Xb}+\textbf{u}\) est proportionnelle au carré d'un régresseur \(Z\), sans connaître le coefficient de proportionnalité. Décrire les étapes de l'estimation par les moindres carrés quasi-généralisés. Pourquoi parle-t-on de « quasi » ?""",
         r"""On estime d'abord le modèle par les moindres carrés ordinaires (estimateur sans biais, mais pas de variance minimale) et l'on récupère les résidus. On estime ensuite la forme de l'hétéroscédasticité, par exemple en régressant \(\widehat{u}_i^2\) sur \(Z_i^2\), ce qui fournit un estimateur \(\widehat{\boldsymbol{\Omega}}\) de \(\boldsymbol{\Omega}\). On applique enfin la formule des moindres carrés généralisés avec \(\widehat{\boldsymbol{\Omega}}\) à la place de \(\boldsymbol{\Omega}\), ce qui revient à pondérer chaque observation par l'inverse de sa variance estimée. On parle de « quasi » parce que \(\boldsymbol{\Omega}\) est estimée et non connue : les bonnes propriétés de l'estimateur ne sont alors garanties qu'asymptotiquement."""),
    ],
    '3.5.3': [
        (r"""Les perturbations d'un modèle suivent un processus AR(1) : \(u_t=0{,}5\,u_{t-1}+v_t\), où \((v_t)\) est un bruit blanc de variance \(0{,}75\).

(a) Calculer \(\textbf{Var}(u_t)\), \(\textbf{Cov}(u_t,u_{t-1})\) et \(\textbf{Cov}(u_t,u_{t-2})\).

(b) Écrire la matrice de variances-covariances de \((u_1,u_2,u_3)\). Quelles hypothèses de Gauss-Markov sont violées ?""",
         r"""(a) On a \(\textbf{Var}(u_t)=\frac{0{,}75}{1-0{,}5^2}=1\), puis \(\textbf{Cov}(u_t,u_{t-j})=0{,}5^j\) : 0,5 pour \(j=1\) et 0,25 pour \(j=2\).

(b) On obtient :
\[\textbf{Var}\begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}=\begin{pmatrix}1&0{,}5&0{,}25\\0{,}5&1&0{,}5\\0{,}25&0{,}5&1\end{pmatrix}\]
Les perturbations restent homoscédastiques, mais elles sont corrélées : l'hypothèse d'absence de corrélation entre les erreurs est violée."""),
    ],
    '3.6.1': [
        (r"""Dans un modèle à deux régresseurs, on admet que la variance de \(\widehat{b}_1\) s'écrit : \[\textbf{Var}(\widehat{b}_1)=\frac{\sigma^2}{n\,\widetilde{\textbf{Var}}(\textbf{X}_1)\,(1-r_{12}^2)}\] où \(r_{12}\) est la corrélation empirique entre \(X_1\) et \(X_2\).

(a) Par combien cette variance est-elle multipliée lorsque \(r_{12}\) passe de 0 à 0,95 ?

(b) Citer deux symptômes de la quasi-multicolinéarité et deux remèdes.""",
         r"""(a) Par \(\frac{1}{1-0{,}95^2}\approx 10{,}3\) : l'erreur-type est multipliée par environ 3,2.

(b) Symptômes : des coefficients instables (qui changent fortement quand on ajoute ou retire une observation ou une variable), un \(R^2\) élevé alors qu'aucun coefficient n'est significatif, des signes contraires à l'intuition. Remèdes : retirer une variable redondante, combiner les variables, augmenter l'échantillon, introduire des informations a priori (moindres carrés contraints) ou utiliser la régression ridge."""),
    ],
    '3.6.2': [
        (r"""On estime une fonction de production de Cobb-Douglas sous forme logarithmique, \(\ln(Y_i)=b_0+b_1\ln(K_i)+b_2\ln(L_i)+u_i\), et l'on veut imposer des rendements d'échelle constants.

(a) Écrire la contrainte sous la forme \(\textbf{Rb}=\textbf{r}\).

(b) Montrer qu'on peut l'imposer en estimant par les moindres carrés ordinaires un modèle transformé, que l'on précisera.""",
         r"""(a) La contrainte est \(b_1+b_2=1\), soit \(\textbf{R}=(0,1,1)\) et \(\textbf{r}=1\) (une seule contrainte, \(p=1\)).

(b) En remplaçant \(b_2\) par \(1-b_1\) : \(\ln(Y_i)-\ln(L_i)=b_0+b_1\big(\ln(K_i)-\ln(L_i)\big)+u_i\), c'est-à-dire \(\ln\left(\frac{Y_i}{L_i}\right)=b_0+b_1\ln\left(\frac{K_i}{L_i}\right)+u_i\). On régresse la productivité du travail sur l'intensité capitalistique, puis on en déduit \(\widehat{b}_2=1-\widehat{b}_1\). Le résultat coïncide avec l'estimateur des moindres carrés contraints."""),
    ],
    '3.6.3': [
        (M + r""" On estime les pentes par la régression ridge de paramètre \(\lambda>0\), en gardant la constante \(\widehat{b}_0=4\) (les régresseurs étant centrés).

(a) Montrer que \(\widehat{b}_{j,\text{ridge}}=\dfrac{4}{4+\lambda}\widehat{b}_j\) pour \(j=1,2\), et calculer les estimations pour \(\lambda=4\).

(b) Comparer la variance et le biais de l'estimateur ridge à ceux des moindres carrés ordinaires.""",
         r"""(a) Pour les pentes, \(\textbf{X}^T\textbf{X}+\lambda\textbf{I}\) vaut \((4+\lambda)\textbf{I}_2\), donc \(\widehat{b}_{j,\text{ridge}}=\frac{\left<\textbf{X}_j,\textbf{Y}\right>}{4+\lambda}=\frac{4}{4+\lambda}\widehat{b}_j\). Pour \(\lambda=4\), les pentes sont divisées par deux : \(0{,}75\) et \(1\).

(b) La variance est multipliée par \(\left(\frac{4}{4+\lambda}\right)^2<1\), mais l'estimateur est biaisé vers 0 : son espérance vaut \(\frac{4}{4+\lambda}b_j\). La régression ridge échange un peu de biais contre beaucoup de variance, ce qui est intéressant en cas de quasi-multicolinéarité."""),
    ],
    '3.7.1': [
        (D + r""" Dans le modèle sans constante, on a obtenu \(\widehat{b}_c=\frac{83}{55}\).

(a) Calculer la somme des résidus de ce modèle. Est-elle nulle ?

(b) Pourquoi le \(R^2\) affiché par les logiciels pour un modèle sans constante est-il trompeur ?""",
         r"""(a) On a \(\sum\widehat{u}_i=\sum Y_i-\widehat{b}_c\sum X_i=25-\frac{83}{55}\times 15\approx 2{,}36\neq 0\). Sans constante, la colonne \(\textbf{1}\) n'est pas dans l'espace sur lequel on projette : les résidus n'ont aucune raison d'avoir une somme nulle.

(b) L'équation d'analyse de la variance \(\text{SCT}=\text{SCE}+\text{SCR}\) n'est plus vraie. Les logiciels calculent alors un \(R^2\) « non centré », qui compare la variabilité autour de 0 et non autour de la moyenne : il est en général très élevé et ne peut pas être comparé au \(R^2\) d'un modèle avec constante."""),
    ],
    '3.7.2': [
        (r"""Interpréter les effets marginaux dans les modèles estimés suivants.

(a) Modèle \(\widehat{Y}=10+2X_1+0{,}5X_2-0{,}1X_2^2\) : effet de \(X_2\) ? Pour quelle valeur de \(X_2\) devient-il négatif ?

(b) Modèle \(\widehat{Y}=1+2X_1+3X_2+0{,}5X_1X_2\) : effet de \(X_1\) lorsque \(X_2=4\) ?

(c) Modèle \(\widehat{\ln(Y)}=3+0{,}4\ln(X_1)+0{,}02X_2\) : effets de \(X_1\) et de \(X_2\) ?""",
         r"""(a) L'effet marginal vaut \(\frac{\partial Y}{\partial X_2}=0{,}5-0{,}2X_2\) : positif tant que \(X_2<2{,}5\), négatif au-delà. L'effet est d'abord croissant puis décroissant : c'est un effet-seuil.

(b) On a \(\frac{\partial Y}{\partial X_1}=2+0{,}5X_2\), soit 4 lorsque \(X_2=4\) : avec une interaction, l'effet de \(X_1\) dépend du niveau de \(X_2\).

(c) Une hausse de 1 % de \(X_1\) augmente \(Y\) d'environ 0,4 % (élasticité) ; une hausse d'une unité de \(X_2\) augmente \(Y\) d'environ 2 %, toutes choses égales par ailleurs."""),
    ],
    '3.7.3': [
        (r"""Un modèle avec constante estimé sur \(n=5\) observations avec \(k=1\) régresseur a un \(R^2\) de 0,64. On lui ajoute un second régresseur, et le \(R^2\) passe à 0,70.

(a) Calculer le \(R^2\) ajusté des deux modèles.

(b) Quel modèle préférer ? Pourquoi ne peut-on pas comparer directement les \(R^2\) ?""",
         r"""(a) Avec \(\overline{R^2}=1-\frac{(1-R^2)(n-1)}{n-(k+1)}\) : pour le premier modèle, \(1-\frac{0{,}36\times 4}{3}=0{,}52\) ; pour le second, \(1-\frac{0{,}30\times 4}{2}=0{,}40\).

(b) Le \(R^2\) ajusté baisse : l'ajout du second régresseur n'améliore pas assez l'ajustement pour compenser le degré de liberté perdu, et l'on préfère le premier modèle. Le \(R^2\) augmente mécaniquement dès qu'on ajoute une variable, même inutile : il ne peut pas servir à comparer des modèles de tailles différentes."""),
    ],
    '3.7.4': [
        (r"""On compare deux modèles expliquant la même variable sur les mêmes \(n=50\) observations. Le modèle A a \(K=3\) paramètres et une somme des carrés des résidus de 200 ; le modèle B a \(K=5\) paramètres et une somme des carrés des résidus de 190.

(a) Calculer les critères AIC et BIC des deux modèles.

(b) Quel modèle retenir ?""",
         r"""(a) Avec \(\text{AIC}=n\ln\left(\frac{\text{SCR}}{n}\right)+2K\) et \(\text{BIC}=n\ln\left(\frac{\text{SCR}}{n}\right)+K\ln(n)\) :
\[\text{AIC}_A=50\ln 4+6\approx 75{,}3\qquad\text{AIC}_B=50\ln 3{,}8+10\approx 76{,}8\]
\[\text{BIC}_A=50\ln 4+3\ln 50\approx 81{,}1\qquad\text{BIC}_B=50\ln 3{,}8+5\ln 50\approx 86{,}3\]
(b) Les deux critères sont plus faibles pour le modèle A : on le retient. La baisse de la somme des carrés des résidus permise par les deux paramètres supplémentaires de B ne compense pas la pénalité qu'ils entraînent."""),
    ],
    '3.8.1': [
        (r"""On estime le salaire mensuel \(Y\) (en euros) en fonction de l'expérience \(E\) (en années) et de l'indicatrice \(H\) (1 pour un homme, 0 pour une femme) : \(\widehat{Y}=1\,200+50E+200H+20E\times H\).

(a) Écrire l'équation estimée pour les femmes, puis pour les hommes.

(b) Quel est l'écart de salaire estimé entre un homme et une femme ayant dix ans d'expérience ?""",
         r"""(a) Pour les femmes (\(H=0\)) : \(\widehat{Y}=1\,200+50E\). Pour les hommes (\(H=1\)) : \(\widehat{Y}=1\,400+70E\). L'indicatrice décale la constante, l'interaction modifie la pente : chaque année d'expérience rapporte 20 euros de plus aux hommes.

(b) L'écart vaut \(200+20\times 10=400\) euros par mois en faveur des hommes."""),
    ],
    '3.8.2': [
        (r"""Une politique d'aide à l'embauche est mise en place dans une région (groupe traité) et pas dans une région voisine (groupe témoin). Le taux d'emploi moyen (en %) vaut 60 avant et 66 après dans la région traitée, 58 avant et 61 après dans la région témoin.

(a) Calculer l'estimateur en double différence de l'effet de la politique.

(b) Écrire la régression qui fournit cet estimateur. Quelle hypothèse identifiante fait-on ?""",
         r"""(a) On a \((66-60)-(61-58)=6-3=3\) points de pourcentage.

(b) On a \(Y_{i,t}=b_0+b_1T_i+b_2P_t+b_3T_iP_t+u_{i,t}\), où \(T_i\) indique le groupe traité et \(P_t\) la période d'après la réforme : \(\widehat{b}_3\) est l'estimateur en double différence. On suppose des « tendances parallèles » : sans la politique, l'emploi aurait évolué de la même façon dans les deux régions."""),
    ],
    '3.8.3': [
        (r"""On estime par les moindres carrés ordinaires le modèle de probabilité linéaire \(\mathbb{P}(Y_i=1)=b_0+b_1X_i\), où \(Y_i\) vaut 1 si le client \(i\) achète et \(X_i\) est son revenu en milliers d'euros. On obtient \(\widehat{b}_0=0{,}2\) et \(\widehat{b}_1=0{,}05\).

(a) Interpréter \(\widehat{b}_1\) et calculer la probabilité prédite pour \(X=10\) et pour \(X=20\).

(b) Quels sont les deux défauts de ce modèle mis en évidence ici ?""",
         r"""(a) Mille euros de revenu supplémentaire augmentent la probabilité d'achat de 5 points. La probabilité prédite vaut 0,7 pour \(X=10\), mais 1,2 pour \(X=20\).

(b) Les prédictions peuvent sortir de \([0,1]\), ce qui n'a pas de sens pour une probabilité. De plus, la perturbation est hétéroscédastique : sa variance \(p_i(1-p_i)\) dépend de \(X_i\). C'est ce qui motive les modèles logit et probit."""),
    ],
    '3.8.4': [
        (r"""On modélise un choix binaire par une variable latente \(Y_i^*=\textbf{x}_i^T\textbf{b}+u_i\), avec \(Y_i=1\) si \(Y_i^*>0\) et \(Y_i=0\) sinon. La loi de \(u_i\) est symétrique, de fonction de répartition \(F\).

(a) Montrer que \(\mathbb{P}(Y_i=1)=F(\textbf{x}_i^T\textbf{b})\).

(b) Pourquoi ce modèle règle-t-il le principal défaut du modèle de probabilité linéaire ?""",
         r"""(a) On a \(\mathbb{P}(Y_i=1)=\mathbb{P}(u_i>-\textbf{x}_i^T\textbf{b})=1-F(-\textbf{x}_i^T\textbf{b})=F(\textbf{x}_i^T\textbf{b})\), la dernière égalité venant de la symétrie de la loi.

(b) Une fonction de répartition prend ses valeurs dans \([0,1]\) : les probabilités prédites sont toujours comprises entre 0 et 1, quel que soit \(\textbf{x}_i\). Avec \(F=\Lambda\) on obtient le logit, avec \(F=\Phi\) le probit."""),
    ],
    '3.9.1': [
        (r"""Un modèle logit estimé donne \(\mathbb{P}(Y=1)=\Lambda(-1+0{,}5X)\), avec \(\Lambda(z)=\dfrac{1}{1+\mathrm{e}^{-z}}\).

(a) Calculer la probabilité prédite pour \(X=2\) et pour \(X=4\).

(b) Interpréter le coefficient 0,5 à l'aide du rapport de cotes.""",
         r"""(a) Pour \(X=2\), l'indice vaut 0 et la probabilité \(\Lambda(0)=0{,}5\). Pour \(X=4\), l'indice vaut 1 et la probabilité \(\Lambda(1)=\frac{1}{1+\mathrm{e}^{-1}}\approx 0{,}731\).

(b) Dans un logit, \(\ln\frac{p}{1-p}=-1+0{,}5X\) : chaque unité supplémentaire de \(X\) multiplie la cote \(\frac{p}{1-p}\) par \(\mathrm{e}^{0{,}5}\approx 1{,}65\), soit une hausse de 65 %. Le coefficient ne se lit pas directement comme un effet sur la probabilité."""),
    ],
    '3.9.2': [
        (r"""Un modèle probit estimé donne \(\mathbb{P}(Y=1)=\Phi(-1+0{,}5X)\), où \(\Phi\) est la fonction de répartition de la loi normale centrée réduite.

(a) Calculer la probabilité prédite pour \(X=2\) et pour \(X=4\) (on donne \(\Phi(1)\approx 0{,}841\)).

(b) Un logit estimé sur les mêmes données donnerait des coefficients environ 1,6 fois plus grands. Pourquoi ?""",
         r"""(a) Pour \(X=2\), \(\Phi(0)=0{,}5\) ; pour \(X=4\), \(\Phi(1)\approx 0{,}841\).

(b) La loi logistique standard a une variance de \(\frac{\pi^2}{3}\approx 3{,}3\), contre 1 pour la loi normale centrée réduite : ses quantiles sont environ \(\sqrt{3{,}3}\approx 1{,}8\) fois plus grands, et en pratique les coefficients d'un logit sont 1,6 à 1,8 fois ceux d'un probit. Les probabilités prédites, elles, sont très proches."""),
    ],
    '3.9.3': [
        (r"""On reprend le logit \(\mathbb{P}(Y=1)=\Lambda(-1+0{,}5X)\) et le probit \(\mathbb{P}(Y=1)=\Phi(-1+0{,}5X)\) des pages précédentes.

(a) Calculer l'effet marginal de \(X\) en \(X=4\) dans le logit, puis dans le probit (on donne \(\varphi(1)\approx 0{,}242\)).

(b) En quel point l'effet marginal est-il maximal ?""",
         r"""(a) Dans le logit, l'effet marginal vaut \(\Lambda(z)\big(1-\Lambda(z)\big)b\) avec \(z=1\) : \(0{,}731\times 0{,}269\times 0{,}5\approx 0{,}098\). Dans le probit, il vaut \(\varphi(z)b=0{,}242\times 0{,}5\approx 0{,}121\). Une unité de \(X\) en plus augmente la probabilité d'environ 10 à 12 points.

(b) La densité est maximale en 0 : l'effet marginal l'est donc là où l'indice s'annule, c'est-à-dire en \(X=2\), où la probabilité vaut 0,5. Il vaut alors \(0{,}25\times 0{,}5=0{,}125\) dans le logit."""),
    ],
    '3.9.4': [
        (r"""Un logit à trois régresseurs, estimé sur 120 observations, a une log-vraisemblance de \(-40\). Le modèle réduit à la seule constante a une log-vraisemblance de \(-60\).

(a) Calculer le pseudo-\(R^2\) de McFadden.

(b) Tester la nullité jointe des trois coefficients des régresseurs au seuil de 5 % (le quantile à 95 % d'une loi du \(\chi^2\) à 3 degrés de liberté vaut 7,81).""",
         r"""(a) On a \(R^2_{\text{McF}}=1-\frac{-40}{-60}=\frac{1}{3}\approx 0{,}33\).

(b) La statistique du rapport de vraisemblance vaut \(LR=2\big(-40-(-60)\big)=40\), à comparer à 7,81. On rejette l'hypothèse nulle : les régresseurs sont conjointement significatifs."""),
    ],
})

FIN.update({
    # ================================================================== chapitre 4
    '4.1.1': [
        (r"""(a) Soit \(X\sim\mathcal N(10,4)\). Calculer \(\mathbb{P}([X\leq 12])\) et \(\mathbb{P}([8\leq X\leq 12])\), sachant que \(\Phi(1)\approx 0{,}841\).

(b) Soit \(Y\sim\mathcal N(5,9)\), indépendante de \(X\). Quelle est la loi de \(X+Y\) ? de \(2X-3\) ?

(c) On tire 100 observations indépendantes d'une loi d'espérance 2 et de variance 9. Que dit le théorème central limite de leur moyenne ? Estimer la probabilité qu'elle dépasse 2,6.""",
         r"""(a) On remarque que \(\frac{X-10}{2}\) suit une loi normale centrée réduite : \(\mathbb{P}([X\leq 12])=\Phi(1)\approx 0{,}841\) et \(\mathbb{P}([8\leq X\leq 12])=\Phi(1)-\Phi(-1)=2\Phi(1)-1\approx 0{,}683\).

(b) Par stabilité de la loi normale : \(X+Y\sim\mathcal N(15,13)\) (les variances s'ajoutent grâce à l'indépendance) et \(2X-3\sim\mathcal N(17,16)\).

(c) La moyenne \(\overline{\textbf{X}}_{100}\) suit approximativement la loi \(\mathcal N\left(2,\frac{9}{100}\right)\), d'écart-type 0,3. Donc \(\mathbb{P}([\overline{\textbf{X}}_{100}>2{,}6])\approx 1-\Phi(2)\approx 0{,}023\)."""),
    ],
    '4.1.2': [
        (D + r""" On ajoute l'hypothèse de normalité des perturbations, de variance \(\sigma^2\).

(a) Quelle est la loi de \(\widehat{b}\) ?

(b) Quelle est la loi de \(\dfrac{3\,\widehat{\sigma^2}}{\sigma^2}\) ? Pourquoi l'indépendance entre \(\widehat{b}\) et \(\widehat{\sigma^2}\) est-elle importante ?""",
         r"""(a) Ici, \(\widehat{b}\) est une combinaison linéaire des \(Y_i\), donc des perturbations gaussiennes : \(\widehat{b}\sim\mathcal N\left(b,\frac{\sigma^2}{10}\right)\).

(b) Avec \(n-2=3\) degrés de liberté, \(\frac{3\,\widehat{\sigma^2}}{\sigma^2}\) suit une loi du \(\chi^2\) à 3 degrés de liberté. L'indépendance de \(\widehat{b}\) et de \(\widehat{\sigma^2}\) est ce qui permet de construire la statistique de Student, rapport d'une variable normale et de la racine d'un \(\chi^2\) indépendant."""),
    ],
    '4.1.3': [
        (r"""On teste la normalité des résidus d'une régression avec le test de Shapiro-Wilk, et l'on obtient une \(p\)-value de 0,03.

(a) Rappeler l'hypothèse nulle et l'hypothèse alternative du test.

(b) Conclure au niveau de confiance 95 %, puis au niveau de confiance 99 %.

(c) Que représentent l'erreur de première espèce et l'erreur de seconde espèce dans ce contexte ?""",
         r"""(a) Hypothèse nulle \((H_0)\) : les perturbations suivent une loi normale ; hypothèse alternative \((H_1)\) : elles ne suivent pas une loi normale.

(b) Au niveau de confiance 95 % (\(\alpha=0{,}05\)), on rejette \((H_0)\) puisque \(0{,}03<0{,}05\). Au niveau de confiance 99 % (\(\alpha=0{,}01\)), on ne la rejette pas puisque \(0{,}03>0{,}01\).

(c) L'erreur de première espèce consiste à conclure à tort que les perturbations ne sont pas gaussiennes (faux positif), avec une probabilité \(\alpha\). L'erreur de seconde espèce consiste à accepter la normalité alors qu'elle est fausse (faux négatif)."""),
    ],
    '4.2.1': [
        (D + r""" On suppose les perturbations gaussiennes, et l'on a trouvé \(\widehat{\sigma^2}=1{,}2\).

(a) Si \(Z_1\), \(Z_2\) et \(Z_3\) sont indépendantes et de loi normale centrée réduite, quelles sont l'espérance et la variance de \(Z_1^2+Z_2^2+Z_3^2\) ?

(b) Construire un intervalle de confiance à 95 % pour \(\sigma^2\), sachant que les quantiles à 2,5 % et à 97,5 % d'une loi du \(\chi^2\) à 3 degrés de liberté valent environ 0,216 et 9,348.""",
         r"""(a) Cette somme suit une loi du \(\chi^2\) à 3 degrés de liberté. Chaque \(Z_i^2\) a pour espérance 1 et pour variance \(\mathbb{E}[Z_i^4]-1=3-1=2\) : la somme a pour espérance 3 et pour variance 6.

(b) Puisque \(\frac{3\,\widehat{\sigma^2}}{\sigma^2}\) suit une loi du \(\chi^2\) à 3 degrés de liberté, on a avec probabilité 0,95 :
\[0{,}216\leq\dfrac{3\times 1{,}2}{\sigma^2}\leq 9{,}348\qquad\text{soit}\qquad 0{,}385\leq\sigma^2\leq 16{,}7\]
L'intervalle est très large : avec trois degrés de liberté, la variance est très mal connue."""),
    ],
    '4.2.2': [
        (D + r""" On suppose les perturbations gaussiennes ; on a trouvé \(\widehat{b}=0{,}8\) et une erreur-type de 0,346. Les quantiles d'une loi de Student à 3 degrés de liberté valent 2,353 (à 95 %) et 3,182 (à 97,5 %).

(a) Tester au niveau de confiance 95 % l'hypothèse \((H_0):b=0\) contre \((H_1):b\neq 0\).

(b) Tester \((H_0):b=0\) contre \((H_1):b>0\) au même niveau.

(c) Donner un intervalle de confiance à 95 % pour \(b\).""",
         r"""(a) La statistique de Student vaut \(\widehat{t}=\frac{0{,}8}{0{,}346}\approx 2{,}31\). Comme \(|\widehat{t}|<3{,}182\), on ne rejette pas \((H_0)\) : la pente n'est pas significativement différente de 0 au niveau de confiance 95 % (la \(p\)-value bilatérale vaut environ 0,10).

(b) Pour le test unilatéral à droite, on compare \(\widehat{t}\) à 2,353 : \(2{,}31<2{,}353\), on ne rejette toujours pas \((H_0)\), de justesse.

(c) On a \(0{,}8\pm 3{,}182\times 0{,}346\), soit environ \([-0{,}30\,;1{,}90]\). L'intervalle contient 0, ce qui est cohérent avec le test bilatéral."""),
    ],
    '4.2.3': [
        (r"""(a) Dans le jeu de données (D) (\(n=5\), un régresseur, \(R^2=0{,}64\)), calculer la statistique de Fisher du test de significativité globale. Comparer au carré de la statistique de Student de la page précédente (2,31), et conclure sachant que le quantile à 95 % de la loi de Fisher à 1 et 3 degrés de liberté vaut 10,13.

(b) Dans un autre modèle estimé sur \(n=30\) observations avec \(K=4\) paramètres, la somme des carrés des résidus vaut 50 ; en imposant \(p=2\) contraintes, elle passe à 62. Tester ces contraintes au niveau de confiance 95 % (le quantile à 95 % de la loi de Fisher à 2 et 26 degrés de liberté vaut 3,37).""",
         r"""(a) On a \(\widehat{F}=\frac{R^2}{1-R^2}\times\frac{n-(k+1)}{k}=\frac{0{,}64}{0{,}36}\times 3\approx 5{,}33\), qui est bien \(2{,}31^2\) : avec un seul régresseur, le test de Fisher global et le test de Student bilatéral coïncident. Comme \(5{,}33<10{,}13\), on ne rejette pas l'hypothèse de nullité de la pente.

(b) On a \(\widehat{F}=\frac{(62-50)/2}{50/26}\approx 3{,}12<3{,}37\) : on ne rejette pas les contraintes, que l'on peut donc imposer au modèle."""),
    ],
    '4.2.4': [
        (r"""On estime une fonction de consommation \(C_t=b_0+b_1R_t+u_t\) sur 45 années, et l'on soupçonne une rupture après une crise : 20 années avant, 25 après. Les sommes des carrés des résidus valent 120 sur l'ensemble de la période, 40 avant la crise et 50 après.

(a) Écrire l'hypothèse nulle du test de Chow.

(b) Calculer la statistique et conclure au niveau de confiance 95 % (le quantile à 95 % de la loi de Fisher à 2 et 41 degrés de liberté vaut 3,23).""",
         r"""(a) Hypothèse nulle \((H_0)\) : les coefficients sont les mêmes avant et après la crise (\(b_0\) et \(b_1\) inchangés).

(b) Le modèle non contraint (deux régressions séparées) a une somme des carrés des résidus de \(40+50=90\) et \(n-2K=45-4=41\) degrés de liberté ; les contraintes sont au nombre de \(K=2\). D'où \(\widehat{F}=\frac{(120-90)/2}{90/41}\approx 6{,}83>3{,}23\) : on rejette la stabilité des coefficients, la crise a modifié le comportement de consommation."""),
        (r"""On reprend l'exemple de la page précédente avec une indicatrice \(D_t\) valant 1 après la crise : \(C_t=b_0+b_1R_t+\delta_0D_t+\delta_1D_tR_t+u_t\).

(a) Interpréter \(\delta_0\) et \(\delta_1\).

(b) Quelle hypothèse faut-il tester pour retrouver le test de Chow ? Avec quelle loi ?

(c) Comment tester seulement un changement de la propension marginale à consommer ?""",
         r"""(a) Avant la crise, la constante est \(b_0\) et la pente \(b_1\) ; après la crise, elles deviennent \(b_0+\delta_0\) et \(b_1+\delta_1\). On remarque que \(\delta_0\) et \(\delta_1\) mesurent donc les changements de constante et de pente.

(b) On teste \((H_0):\delta_0=\delta_1=0\) par un test de Fisher à 2 et \(n-4=41\) degrés de liberté : c'est exactement le test de Chow, et l'on retrouve \(\widehat{F}\approx 6{,}83\).

(c) Par un test de Student sur le seul coefficient \(\delta_1\)."""),
    ],
    '4.2.5': [
        (D + r""" On a \(\widehat{a}=2{,}6\), \(\widehat{b}=0{,}8\) et \(\widehat{\sigma^2}=1{,}2\). On veut prévoir \(Y_0\) pour \(X_0=6\).

(a) Calculer la prévision ponctuelle.

(b) Calculer la variance estimée de l'erreur de prévision, puis un intervalle de prévision à 95 % (le quantile à 97,5 % d'une loi de Student à 3 degrés de liberté vaut 3,182).""",
         r"""(a) On a \(\widehat{Y}_0=2{,}6+0{,}8\times 6=7{,}4\).

(b) La variance de l'erreur de prévision vaut \(\sigma^2\left(1+\frac{1}{n}+\frac{(X_0-\overline{\textbf{X}})^2}{\sum(X_i-\overline{\textbf{X}})^2}\right)=\sigma^2\left(1+0{,}2+\frac{9}{10}\right)=2{,}1\,\sigma^2\), estimée par \(2{,}52\) ; l'erreur-type vaut environ 1,59. L'intervalle de prévision est \(7{,}4\pm 3{,}182\times 1{,}59\), soit environ \([2{,}35\,;12{,}45]\). Il est large : on extrapole hors de l'intervalle des \(X\) observés, et l'aléa de la nouvelle observation s'ajoute à l'incertitude sur les coefficients."""),
    ],
    '4.3.1': [
        (r"""Une régression avec constante et trois régresseurs, estimée sur 27 observations annuelles, donne une statistique de Durbin-Watson égale à 1,072. Au niveau de confiance 95 %, la table donne \(d_L=1{,}162\) et \(d_U=1{,}651\).

(a) Conclure.

(b) En déduire une estimation approximative du coefficient d'autocorrélation \(\rho\).

(c) Pourquoi ce test ne convient-il pas si l'un des régresseurs est la variable expliquée retardée ?""",
         r"""(a) On a \(\text{DW}=1{,}072<d_L\) : on rejette l'hypothèse d'absence d'autocorrélation et l'on conclut à une autocorrélation positive d'ordre 1.

(b) On a \(\text{DW}\approx 2(1-\widehat{\rho})\), d'où \(\widehat{\rho}\approx 1-\frac{1{,}072}{2}\approx 0{,}46\).

(c) La statistique est alors biaisée vers 2 : le test conclut trop souvent à l'absence d'autocorrélation. On utilise dans ce cas le test de Durbin (1970) ou celui de Breusch-Godfrey."""),
    ],
    '4.3.2': [
        (r"""Sur \(n=100\) résidus, les autocorrélations empiriques d'ordre 1 et 2 valent \(\widehat{\rho}_1=0{,}25\) et \(\widehat{\rho}_2=0{,}10\).

(a) Calculer les statistiques de Box-Pierce et de Ljung-Box jusqu'à l'ordre 2.

(b) Conclure au niveau de confiance 95 %, sachant que le quantile à 95 % d'une loi du \(\chi^2\) à 2 degrés de liberté vaut 5,99. Quel est l'avantage du test de Breusch-Godfrey ?""",
         r"""(a) On a \(\widehat{Q}=100\,(0{,}25^2+0{,}10^2)=7{,}25\) et \(\text{LB}=100\times 102\times\left(\frac{0{,}0625}{99}+\frac{0{,}01}{98}\right)\approx 7{,}48\).

(b) Les deux statistiques dépassent 5,99 : on rejette l'absence d'autocorrélation jusqu'à l'ordre 2. Le test de Breusch-Godfrey, fondé sur une régression auxiliaire des résidus sur les régresseurs et les résidus retardés, reste valable lorsque la variable expliquée retardée figure parmi les régresseurs."""),
    ],
    '4.3.3': [
        (r"""Pour détecter une autocorrélation jusqu'à l'ordre 2 dans un modèle à \(k=2\) régresseurs estimé sur \(n=60\) observations, on régresse les résidus \(\widehat{u}_t\) sur la constante, les deux régresseurs, \(\widehat{u}_{t-1}\) et \(\widehat{u}_{t-2}\). Cette régression auxiliaire a un \(R^2\) de 0,12.

(a) Écrire l'hypothèse nulle et la statistique de Fisher correspondante, sachant que les résidus sont orthogonaux aux régresseurs du modèle initial.

(b) Conclure au niveau de confiance 95 % (le quantile à 95 % de la loi de Fisher à 2 et 55 degrés de liberté vaut 3,16).""",
         r"""(a) Hypothèse nulle \((H_0)\) : les coefficients de \(\widehat{u}_{t-1}\) et \(\widehat{u}_{t-2}\) sont nuls. Les résidus étant orthogonaux aux régresseurs, le modèle contraint a un \(R^2\) nul, et la statistique s'écrit \(\widehat{F}=\frac{R^2/2}{(1-R^2)/(60-5)}=\frac{0{,}06}{0{,}016}=3{,}75\).

(b) On a \(3{,}75>3{,}16\) : on rejette l'absence d'autocorrélation."""),
    ],
    '4.4.1': [
        (r"""Pour tester si la variance des perturbations croît avec un régresseur \(X\), on classe les 40 observations par valeurs croissantes de \(X\), on retire les 8 observations centrales et l'on estime le modèle (une constante et une pente) sur chacun des deux sous-échantillons de 16 observations. Les sommes des carrés des résidus valent 20 pour les petites valeurs de \(X\) et 60 pour les grandes.

(a) Calculer la statistique de Goldfeld-Quandt.

(b) Conclure au niveau de confiance 95 % (le quantile à 95 % de la loi de Fisher à 14 et 14 degrés de liberté vaut 2,48). Pourquoi retire-t-on des observations centrales ?""",
         r"""(a) Chaque sous-échantillon a \(16-2=14\) degrés de liberté : \(\text{GQ}=\frac{60/14}{20/14}=3\).

(b) On a \(3>2{,}48\) : on rejette l'homoscédasticité, la variance des perturbations augmente avec \(X\). Retirer les observations centrales sépare davantage les deux groupes et rend le test plus puissant."""),
    ],
    '4.4.2': [
        (r"""Pour un modèle à trois régresseurs estimé sur 80 observations, la régression des carrés des résidus sur une constante et les trois régresseurs a un \(R^2\) de 0,12.

(a) Calculer la statistique de Breusch-Pagan et conclure au niveau de confiance 95 % (le quantile à 95 % d'une loi du \(\chi^2\) à 3 degrés de liberté vaut 7,81).

(b) Quel est l'avantage de ce test sur celui de Goldfeld-Quandt ?""",
         r"""(a) On a \(\text{BP}=nR^2_{\text{aux.}}=80\times 0{,}12=9{,}6>7{,}81\) : on rejette l'homoscédasticité.

(b) Il envisage que plusieurs régresseurs, et non un seul, influent sur la variance des perturbations, sans exiger de classer les observations ni de supposer une variance monotone."""),
    ],
    '4.4.3': [
        (r"""On applique le test de White à un modèle à deux régresseurs \(X_1\) et \(X_2\), estimé sur 60 observations. La régression auxiliaire a un \(R^2\) de 0,23.

(a) Quelles variables la régression auxiliaire contient-elle ? Combien de degrés de liberté a la statistique ?

(b) Conclure au niveau de confiance 95 % (le quantile à 95 % d'une loi du \(\chi^2\) à 5 degrés de liberté vaut 11,07).""",
         r"""(a) On régresse \(\widehat{u}_i^2\) sur une constante, \(X_1\), \(X_2\), \(X_1^2\), \(X_2^2\) et \(X_1X_2\), soit \(2k+\frac{k(k-1)}{2}=5\) variables hors constante : la statistique a 5 degrés de liberté.

(b) On a \(\text{W}=60\times 0{,}23=13{,}8>11{,}07\) : on rejette l'homoscédasticité. Le modèle souffre d'hétéroscédasticité, et l'on utilisera des erreurs-types robustes ou les moindres carrés pondérés."""),
    ],
    '4.4.4': [
        (r"""On estime le modèle sans constante \(Y_i=bX_i+u_i\) sur trois observations, avec \(\textbf{X}=(1,2,3)^T\). Les résidus valent \((1,1,-1)\).

(a) Vérifier que les résidus sont orthogonaux à \(\textbf{X}\), puis calculer la variance estimée de \(\widehat{b}\) par la formule usuelle \(\widehat{\sigma^2}(\textbf{X}^T\textbf{X})^{-1}\).

(b) Calculer l'estimateur de White de cette variance.

(c) Les estimateurs des moindres carrés ordinaires sont-ils biaisés en présence d'hétéroscédasticité ?""",
         r"""(a) On a \(1+2-3=0\). Avec \(\text{SCR}=3\) et \(n-1=2\) degrés de liberté, \(\widehat{\sigma^2}=1{,}5\) ; comme \(\textbf{X}^T\textbf{X}=14\), la variance usuelle vaut \(\frac{1{,}5}{14}\approx 0{,}107\).

(b) La formule « en sandwich » donne :
\[\widehat{\textbf{Var}}_{\text{W}}(\widehat{b})=\dfrac{\sum X_i^2\widehat{u}_i^2}{\left(\sum X_i^2\right)^2}=\dfrac{1+4+9}{196}\approx 0{,}071\]
(c) Non : ils restent sans biais. C'est l'estimation de leur variance, donc les erreurs-types, les tests et les intervalles de confiance, qui devient fausse ; les erreurs-types robustes corrigent ce problème sans modifier les coefficients."""),
    ],
    '4.5.1': [
        (r"""La matrice des corrélations entre trois régresseurs est la suivante :
\[\textbf{R}=\begin{pmatrix}1&0{,}85&0{,}20\\0{,}85&1&0{,}40\\0{,}20&0{,}40&1\end{pmatrix}\]
Qualifier chaque corrélation selon les seuils de Cohen. Quel couple pose problème ? Pourquoi l'examen de \(\textbf{R}\) ne suffit-il pas à exclure toute quasi-multicolinéarité ?""",
         r"""On remarque que \(r_{1,2}=0{,}85\) est forte, \(r_{2,3}=0{,}40\) moyenne et \(r_{1,3}=0{,}20\) faible. Le couple \((X_1,X_2)\) pose problème : sa corrélation dépasse 0,7. Mais la matrice des corrélations ne détecte que les liens entre deux variables : une variable peut être presque combinaison linéaire de plusieurs autres sans qu'aucune corrélation deux à deux soit forte. D'où les tests globaux (Farrar-Glauber, indice de conditionnement)."""),
    ],
    '4.5.2': [
        (r"""Un modèle à deux régresseurs est estimé sur \(n=50\) observations ; la corrélation empirique entre les régresseurs vaut 0,6.

(a) Calculer le déterminant \(D\) de la matrice des corrélations.

(b) Calculer la statistique de Farrar-Glauber \(-\left(n-1-\frac{2k+5}{6}\right)\ln D\) et conclure au niveau de confiance 95 % (le quantile à 95 % d'une loi du \(\chi^2\) à 1 degré de liberté vaut 3,84).""",
         r"""(a) On a \(D=1-0{,}6^2=0{,}64\).

(b) Avec \(k=2\) : \(-\left(49-\frac{9}{6}\right)\ln 0{,}64\approx 47{,}5\times 0{,}446\approx 21{,}2\), pour \(\frac{k(k-1)}{2}=1\) degré de liberté. Comme \(21{,}2>3{,}84\), on rejette l'orthogonalité des régresseurs : leur corrélation est significative. Reste à juger si elle est assez forte pour gêner l'estimation."""),
    ],
    '4.5.3': [
        (r"""Les valeurs propres de la matrice \(\left(\textbf{X}^*\right)^T\textbf{X}^*\) (régresseurs centrés et réduits) vont de \(\lambda_{\min}=0{,}01\) à \(\lambda_{\max}=2{,}5\).

(a) Calculer l'indice de conditionnement et l'interpréter avec les seuils de Belsley, Kuh et Welsch.

(b) Que vaudrait-il si les régresseurs étaient orthogonaux ?""",
         r"""(a) On a \(\eta=\sqrt{\frac{2{,}5}{0{,}01}}=\sqrt{250}\approx 15{,}8\), compris entre 10 et 30 : multicolinéarité moyenne.

(b) Si les régresseurs étaient orthogonaux, la matrice des corrélations serait l'identité et toutes ses valeurs propres seraient égales (à 1 pour la matrice des corrélations, à une constante commune pour \(\left(\textbf{X}^*\right)^T\textbf{X}^*\)) : l'indice vaudrait 1, sa valeur minimale."""),
    ],
    # ================================================================== chapitre 5
    '5.1.1': [
        (r"""Le vrai modèle est \(Y_i=bX_i^*+u_i\), mais on observe \(X_i=X_i^*+e_i\), où l'erreur de mesure \(e_i\) est centrée, de variance 1, indépendante de \(X_i^*\) et de \(u_i\). La variable \(X^*\) a une variance de 4, et \(b=2\).

(a) Vers quelle valeur l'estimateur des moindres carrés de la pente dans la régression de \(Y\) sur \(X\) converge-t-il ?

(b) Pourquoi parle-t-on de biais d'atténuation ? Quelle hypothèse est violée ?""",
         r"""(a) Il converge vers \(b\,\frac{\textbf{Var}(X^*)}{\textbf{Var}(X^*)+\textbf{Var}(e)}=2\times\frac{4}{5}=1{,}6\).

(b) L'estimation est rapprochée de 0 (atténuée), d'autant plus que l'erreur de mesure est grande par rapport à la variabilité du vrai régresseur. Le régresseur observé \(X\) est corrélé à la perturbation du modèle réécrit, \(u_i-be_i\) : l'hypothèse d'exogénéité est violée."""),
    ],
    '5.1.2': [
        (r"""Un couple \((X,Y)\) de variables à valeurs dans \(\{0,1\}\) a pour loi conjointe \(\mathbb{P}([X=0]\cap[Y=0])=0{,}3\), \(\mathbb{P}([X=0]\cap[Y=1])=0{,}2\), \(\mathbb{P}([X=1]\cap[Y=0])=0{,}1\) et \(\mathbb{P}([X=1]\cap[Y=1])=0{,}4\).

(a) Calculer les lois marginales de \(X\) et de \(Y\).

(b) Les variables \(X\) et \(Y\) sont-elles indépendantes ? Calculer \(\textbf{Cov}(X,Y)\).""",
         r"""(a) On a \(\mathbb{P}([X=1])=0{,}1+0{,}4=0{,}5\) et \(\mathbb{P}([Y=1])=0{,}2+0{,}4=0{,}6\).

(b) On a \(\mathbb{P}([X=1]\cap[Y=1])=0{,}4\neq 0{,}5\times 0{,}6=0{,}3\) : elles ne sont pas indépendantes. On a \(\textbf{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]=0{,}4-0{,}3=0{,}1\)."""),
    ],
    '5.1.3': [
        (r"""Dans une population, la moitié des individus appartient au groupe \(G=0\) et l'autre moitié au groupe \(G=1\). Le revenu \(X\) a pour espérance 10 et pour variance 4 dans le groupe 0, pour espérance 14 et pour variance 9 dans le groupe 1.

(a) Calculer \(\mathbb{E}[X]\) avec la loi de l'espérance totale.

(b) Calculer \(\textbf{Var}(X)\) avec la loi de la variance totale, et interpréter ses deux termes.""",
         r"""(a) On a \(\mathbb{E}[X]=\mathbb{E}\big[\mathbb{E}[X|G]\big]=0{,}5\times 10+0{,}5\times 14=12\).

(b) On a \(\mathbb{E}\big[\textbf{Var}(X|G)\big]=0{,}5\times 4+0{,}5\times 9=6{,}5\) (variance intra-groupe) et \(\textbf{Var}\big(\mathbb{E}[X|G]\big)=0{,}5\times(10-12)^2+0{,}5\times(14-12)^2=4\) (variance inter-groupes). D'où \(\textbf{Var}(X)=6{,}5+4=10{,}5\). C'est la même décomposition que celle de l'analyse de la variance."""),
    ],
    '5.1.4': [
        (r"""Pour chacune des situations suivantes, expliquer pourquoi l'hypothèse \(\mathbb{E}[u_i|\textbf{X}]=0\) est douteuse.

(a) On régresse le salaire sur le nombre d'années d'études, sans mesure des aptitudes individuelles.

(b) On régresse la quantité demandée d'un bien sur son prix, à partir de données de marché.

(c) On régresse la consommation sur un revenu déclaré, mesuré avec erreur.""",
         r"""(a) Les aptitudes, omises, se retrouvent dans la perturbation et sont corrélées à la durée des études : variable omise.

(b) Le prix est déterminé en même temps que la quantité par l'offre et la demande : un choc de demande modifie à la fois la perturbation et le prix (simultanéité).

(c) L'erreur de mesure du revenu passe dans la perturbation et est corrélée au revenu observé. Dans les trois cas, les moindres carrés ordinaires ne sont pas convergents."""),
    ],
    '5.2.1': [
        (r"""Soit \(X_1,\ldots,X_n\) des variables indépendantes de même loi, d'espérance \(\mu\) et de variance \(\sigma^2\).

(a) Montrer que \(\overline{\textbf{X}}_n\) est un estimateur sans biais et convergent de \(\mu\).

(b) L'estimateur \(X_1\) est-il sans biais ? convergent ?

(c) Donner un estimateur biaisé mais convergent de \(\sigma^2\).""",
         r"""(a) On a \(\mathbb{E}[\overline{\textbf{X}}_n]=\mu\) et \(\textbf{Var}(\overline{\textbf{X}}_n)=\frac{\sigma^2}{n}\to 0\) : par l'inégalité de Bienaymé-Tchebychev, \(\overline{\textbf{X}}_n\) converge en probabilité vers \(\mu\).

(b) On remarque que \(X_1\) est sans biais mais pas convergent : sa loi ne dépend pas de \(n\), et il ne se rapproche pas de \(\mu\) quand l'échantillon grandit.

(c) La variance empirique \(\frac{1}{n}\sum(X_i-\overline{\textbf{X}}_n)^2\) a pour espérance \(\frac{n-1}{n}\sigma^2\) : elle est biaisée, mais converge vers \(\sigma^2\). L'absence de biais et la convergence sont deux propriétés distinctes."""),
    ],
    '5.2.2': [
        (r"""Dans le modèle \(Y_i=a+bX_i+u_i\), le régresseur \(X\) est endogène. On dispose d'un instrument \(Z\), avec \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})=3\) et \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=1{,}5\).

(a) Calculer l'estimateur des variables instrumentales de \(b\).

(b) Quelles conditions l'instrument doit-il remplir ? Que se passe-t-il si \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})\) est proche de 0 ?""",
         r"""(a) On a \(\widehat{b}_{\text{IV}}=\frac{\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})}{\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})}=2\).

(b) L'instrument doit être exogène (non corrélé à la perturbation) et pertinent (corrélé au régresseur endogène). Si \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})\) est proche de 0, l'instrument est faible : l'estimateur devient très imprécis, le dénominateur amplifiant la moindre variation de \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})\)."""),
    ],
    '5.2.3': [
        (r"""On considère un marché décrit par une équation de demande \(Q_t=a_1+b_1P_t+u_t\) et une équation d'offre \(Q_t=a_2+b_2P_t+c_2W_t+v_t\), où \(W_t\) est une variable météorologique exogène.

(a) Pourquoi ne peut-on pas estimer l'équation de demande par les moindres carrés ordinaires ?

(b) Quelle variable peut servir d'instrument pour estimer la demande ? Peut-on estimer de même l'équation d'offre ?""",
         r"""(a) Le prix et la quantité sont déterminés simultanément : un choc de demande \(u_t\) modifie l'équilibre, donc le prix. On remarque que \(P_t\) est corrélé à \(u_t\) et l'estimateur des moindres carrés ordinaires n'est pas convergent.

(b) On remarque que \(W_t\) déplace l'offre sans affecter directement la demande : elle fait varier le prix le long de la courbe de demande, et peut servir d'instrument (estimation par doubles moindres carrés). L'équation d'offre, elle, n'est pas identifiée : aucune variable exclue de l'offre ne déplace la demande."""),
    ],
    '5.3.1': [
        (r"""(a) On observe \(n=20\) variables de Bernoulli indépendantes de paramètre \(p\), dont la somme vaut 8. Écrire la vraisemblance et calculer l'estimateur du maximum de vraisemblance de \(p\).

(b) Dans le modèle linéaire gaussien, l'estimateur du maximum de vraisemblance de \(\textbf{b}\) coïncide avec celui des moindres carrés. Est-ce aussi le cas pour \(\sigma^2\) ?""",
         r"""(a) On a \(L(p)=p^8(1-p)^{12}\), donc \(\ln L(p)=8\ln p+12\ln(1-p)\). La dérivée \(\frac{8}{p}-\frac{12}{1-p}\) s'annule en \(p=\frac{8}{20}=0{,}4\), et la fonction est concave : \(\widehat{p}_{\text{MV}}=0{,}4\), la fréquence observée.

(b) Non : le maximum de vraisemblance donne \(\frac{\text{SCR}}{n}\), biaisé, alors que l'estimateur sans biais divise par \(n-(k+1)\). Les deux sont convergents."""),
    ],
    '5.3.2': [
        (r"""Un modèle estimé sur un grand échantillon donne \(\widehat{b}_1=2\) et \(\widehat{b}_2=4\), avec des variances estimées de 0,04 et 0,09 et une covariance estimée de 0,01. On s'intéresse au rapport \(\theta:=\frac{b_1}{b_2}\).

(a) Estimer \(\theta\) et, par la méthode delta, son erreur-type.

(b) Tester \((H_0):\theta=0{,}5\) contre \((H_1):\theta\neq 0{,}5\) au niveau de confiance 95 %. Quel lien entre la statistique de Wald et celle de Student pour une seule contrainte ?""",
         r"""(a) On a \(\widehat{\theta}=0{,}5\). Le gradient de \((b_1,b_2)\mapsto\frac{b_1}{b_2}\) vaut \(\left(\frac{1}{b_2},-\frac{b_1}{b_2^2}\right)=(0{,}25\,;-0{,}125)\) au point estimé, d'où :
\[\widehat{\textbf{Var}}(\widehat{\theta})\approx 0{,}25^2\times 0{,}04+0{,}125^2\times 0{,}09-2\times 0{,}25\times 0{,}125\times 0{,}01\approx 0{,}00328\]
L'erreur-type vaut environ 0,057.

(b) La statistique vaut \(\frac{0{,}5-0{,}5}{0{,}057}=0\) : on ne rejette pas \((H_0)\). Pour une seule contrainte, la statistique de Wald est le carré de la statistique de Student (asymptotique), et suit une loi du \(\chi^2\) à 1 degré de liberté."""),
    ],
})

FIN.update({
    # ================================================================== data mining
    'B.1.1': [
        (r"""(a) En quoi consiste le test de Turing (1950) ? Que faut-il pour qu'une machine le réussisse ?

(b) Pourquoi la compréhension du développement du langage chez l'humain intéresse-t-elle les concepteurs d'interfaces entre l'homme et la machine ?""",
         r"""(a) Un humain converse, sans la voir, avec un interlocuteur qui peut être un humain ou un ordinateur, et doit deviner lequel. La machine réussit le test si ses réponses sont indiscernables de celles d'un humain.

(b) Parce que l'objectif est de donner aux machines la capacité de s'exprimer et de comprendre comme les êtres humains : connaître les mécanismes par lesquels l'enfant acquiert le langage (imitation, interaction, contexte affectif) aide à concevoir des systèmes capables d'apprendre et d'interagir de façon naturelle."""),
    ],
    'B.1.2': [
        (r"""(a) Qu'appelle-t-on informatique affective ? Quel enjeu soulève-t-elle pour l'intelligence artificielle ?

(b) Pourquoi le ressenti émotionnel est-il présenté comme ce qui distingue encore l'humain de la machine ? Citer une question éthique que pose une « empathie artificielle ».""",
         r"""(a) C'est le domaine, ouvert par Picard (1997), qui cherche à doter les systèmes informatiques de la capacité de reconnaître, d'interpréter et de simuler les émotions humaines. L'enjeu est de retranscrire les émotions, pour des interactions plus naturelles et plus adaptées à l'état de l'utilisateur.

(b) Les émotions produisent des réactions inattendues, propres à chaque situation, que des algorithmes reproduisent mal. Parmi les questions éthiques : qui est responsable d'une machine qui simule l'empathie (d'où l'idée d'un métier d'« empathologue ») ? Comment éviter qu'elle serve à manipuler l'utilisateur ?"""),
    ],
    'B.2.1': [
        (r"""On veut prédire si un client va résilier son abonnement à partir de son historique.

(a) S'agit-il d'apprentissage supervisé ? Qu'est-ce qu'une fonction de perte, et le risque d'un prédicteur ?

(b) Un modèle a un taux d'erreur de 2 % sur les données d'entraînement et de 30 % sur les données de test. Que se passe-t-il ? Comment découper les données si elles sont datées ?""",
         r"""(a) Oui : on dispose d'exemples étiquetés (les clients passés, dont on sait s'ils ont résilié). La fonction de perte mesure le coût d'une prédiction erronée ; le risque est l'espérance de cette perte, c'est-à-dire le coût moyen des erreurs du prédicteur.

(b) C'est du surapprentissage : le modèle a appris par cœur les données d'entraînement, bruit compris, et généralise mal. Avec des données datées, on entraîne le modèle sur les observations les plus anciennes (par exemple 80 %) et on le teste sur les plus récentes (20 %), pour ne jamais utiliser le futur pour prédire le passé."""),
    ],
    'B.2.2': [
        (r"""Un nœud d'un arbre de décision contient 10 clients : 6 « restent » et 4 « partent ».

(a) Calculer l'indice de Gini du nœud.

(b) Une coupure produit deux nœuds fils, l'un avec 5 « restent » et 1 « part », l'autre avec 1 « reste » et 3 « partent ». Calculer l'indice de Gini moyen des fils, pondéré par leurs effectifs. La coupure est-elle utile ?

(c) Qu'apporte une forêt aléatoire par rapport à un arbre unique ?""",
         r"""(a) On a \(G=1-0{,}6^2-0{,}4^2=0{,}48\).

(b) Premier fils : \(1-\left(\frac{5}{6}\right)^2-\left(\frac{1}{6}\right)^2\approx 0{,}278\) ; second fils : \(1-0{,}25^2-0{,}75^2=0{,}375\). La moyenne pondérée vaut \(0{,}6\times 0{,}278+0{,}4\times 0{,}375\approx 0{,}317<0{,}48\) : la coupure rend les nœuds plus homogènes, elle est utile.

(c) La forêt agrège de nombreux arbres, chacun entraîné sur un échantillon tiré au hasard (bagging) : en moyennant leurs prédictions, on réduit fortement la variance, et donc le surapprentissage, d'un arbre isolé."""),
    ],
    'B.2.3': [
        (r"""Dans le plan, un hyperplan séparateur a pour équation \(3x_1+4x_2-12=0\).

(a) Calculer la distance du point \((0,0)\) à cet hyperplan, et celle du point \((4,3)\).

(b) Qu'est-ce que la marge, et pourquoi la maximiser ? Que faire si les données ne sont pas linéairement séparables ?""",
         r"""(a) La distance de \(\textbf{x}\) à l'hyperplan vaut \(\frac{|3x_1+4x_2-12|}{\sqrt{3^2+4^2}}\) : \(\frac{12}{5}=2{,}4\) pour \((0,0)\), et \(\frac{|12+12-12|}{5}=2{,}4\) pour \((4,3)\). Les deux points sont de part et d'autre, à égale distance.

(b) La marge est la plus petite distance entre l'hyperplan et les observations. La maximiser donne une frontière aussi éloignée que possible des deux classes, donc plus tolérante aux petites variations des données. Si les données ne sont pas linéairement séparables, l'astuce du noyau les plonge dans un espace de dimension supérieure où elles le deviennent."""),
    ],
    'B.2.4': [
        (r"""Un neurone reçoit les entrées \(x_1=2\) et \(x_2=-1\), avec les poids \(w_1=0{,}5\), \(w_2=1\) et un biais de \(0{,}5\).

(a) Calculer la valeur d'entrée du neurone, puis sa sortie avec la fonction d'activation ReLU, puis avec la sigmoïde.

(b) À quoi servent les couches cachées et l'algorithme de descente de gradient ?""",
         r"""(a) L'entrée vaut \(0{,}5\times 2+1\times(-1)+0{,}5=0{,}5\). Avec ReLU, la sortie vaut \(\max(0\,;0{,}5)=0{,}5\) ; avec la sigmoïde, \(\frac{1}{1+\mathrm{e}^{-0{,}5}}\approx 0{,}622\).

(b) Les couches cachées combinent les entrées de façon non linéaire, ce qui permet d'approcher des relations complexes (au prix d'une interprétation difficile : c'est une « boîte noire »). La descente de gradient ajuste itérativement les poids dans la direction qui fait le plus baisser la fonction de perte."""),
    ],
    'B.3.1': [
        (r"""On compare le panier moyen de trois groupes de 4 clients. Les moyennes des groupes valent 10, 12 et 17 (moyenne générale : 13), et la somme des carrés intra-groupes vaut 60.

(a) Calculer la somme des carrés inter-groupes.

(b) Tester l'égalité des trois moyennes au niveau de confiance 95 % (le quantile à 95 % de la loi de Fisher à 2 et 9 degrés de liberté vaut 4,26).

(c) Quelles hypothèses faut-il vérifier au préalable ?""",
         r"""(a) On a \(\text{SC}_{\text{inter}}=4\big((10-13)^2+(12-13)^2+(17-13)^2\big)=104\).

(b) Avec \(k=3\) groupes et \(n=12\) observations : \(\widehat{F}=\frac{104/2}{60/9}=7{,}8>4{,}26\). On rejette l'égalité des moyennes : le groupe influe sur le panier moyen.

(c) La normalité de la variable dans chaque groupe (test de Shapiro-Wilk) et l'homogénéité des variances entre groupes (test de Levene), ainsi que l'indépendance des observations."""),
    ],
    'B.3.2': [
        (r"""Une ANOVA à deux facteurs croise le sexe (\(k_1=2\) modalités) et la tranche d'âge (\(k_2=3\) modalités), avec \(m=4\) individus par case. La somme des carrés liée au premier facteur vaut 30, la somme des carrés résiduelle 90.

(a) Calculer la statistique de Fisher de l'effet principal du sexe et conclure au niveau de confiance 95 % (le quantile à 95 % de la loi de Fisher à 1 et 18 degrés de liberté vaut 4,41).

(b) Qu'appelle-t-on un effet d'interaction ? Donner un exemple.""",
         r"""(a) On a \(\widehat{F}^{(1)}=\frac{30/(2-1)}{90/(2\times 3\times 3)}=\frac{30}{5}=6>4{,}41\) : il existe un effet principal du sexe.

(b) Il y a interaction lorsque l'effet d'un facteur dépend de la modalité de l'autre : par exemple, l'écart de fréquentation des cinémas entre hommes et femmes peut être fort chez les jeunes et nul chez les plus âgés."""),
    ],
    'B.3.3': [
        (r"""On compare les moyennes \(\mu_1\), \(\mu_2\) et \(\mu_3\) de trois groupes.

(a) Écrire un modèle de régression linéaire, avec des indicatrices, équivalent à l'ANOVA à un facteur.

(b) À quel test de la régression le test de Fisher de l'ANOVA correspond-il ? Quel est alors l'intérêt de l'ANOVA ?""",
         r"""(a) Avec \(D_2\) et \(D_3\) les indicatrices des groupes 2 et 3 : \(Y_i=\mu_1+(\mu_2-\mu_1)D_{2,i}+(\mu_3-\mu_1)D_{3,i}+u_i\). Le groupe 1 sert de référence.

(b) Au test de significativité globale du modèle, \((H_0):\mu_2-\mu_1=\mu_3-\mu_1=0\). L'ANOVA n'apporte rien de plus que la régression, mais sa procédure est plus simple à mener et à présenter, en particulier lorsque les facteurs ont beaucoup de modalités."""),
    ],
    'B.4.1': [
        (r"""On réalise une ACP sur deux variables : la taille (en cm, variance 100) et la masse (en kg, variance 25) de 200 individus.

(a) Calculer l'inertie totale du nuage centré. Quelle variable domine l'analyse ?

(b) Que devient l'inertie totale si l'on réduit les variables ? Quand faut-il réduire ?""",
         r"""(a) L'inertie totale est la trace de la matrice de variances-covariances : \(100+25=125\). La taille pèse quatre fois plus que la masse, uniquement à cause des unités.

(b) Après réduction, chaque variable a une variance de 1 et l'inertie vaut \(k=2\). On réduit dès que les variables n'ont pas la même unité ou des ordres de grandeur très différents : l'ACP porte alors sur la matrice des corrélations (ACP normée)."""),
    ],
    'B.4.2': [
        (r"""Une ACP normée sur 4 variables donne les valeurs propres 2,2, 1,1, 0,5 et 0,2.

(a) Vérifier la somme des valeurs propres.

(b) Quelle part de l'inertie le premier plan factoriel représente-t-il ?

(c) Combien d'axes retenir selon le critère de Kaiser ?""",
         r"""(a) On a \(2{,}2+1{,}1+0{,}5+0{,}2=4\) : c'est l'inertie totale d'une ACP normée, égale au nombre de variables.

(b) On a \(\frac{2{,}2+1{,}1}{4}=82{,}5\) % : le premier plan donne une image fidèle du nuage.

(c) On retient les axes dont la valeur propre dépasse la moyenne, 1 : deux axes."""),
    ],
    'B.4.3': [
        (r"""Dans une ACP normée, la variable \(X_1\) a une corrélation de 0,9 avec la première composante principale et de 0,3 avec la seconde.

(a) Quelle est la qualité de représentation de \(X_1\) sur le premier plan factoriel ? Où se situe-t-elle sur le cercle des corrélations ?

(b) Deux variables bien représentées sont proches sur le cercle. Que peut-on en dire ? Et si elles sont diamétralement opposées ?""",
         r"""(a) Son cosinus carré sur le plan vaut \(0{,}9^2+0{,}3^2=0{,}9\) : la variable est très bien représentée, et son point est proche du cercle de rayon 1.

(b) Elles sont fortement et positivement corrélées. Diamétralement opposées, elles sont fortement et négativement corrélées. Ces lectures ne valent que pour des variables proches du cercle, c'est-à-dire bien représentées sur le plan."""),
    ],
    'B.4.4': [
        (r"""Dans l'ACP du décathlon, le temps au 100 m et la longueur du saut en longueur sont opposés sur le premier axe.

(a) Pourquoi ces deux variables sont-elles corrélées négativement, alors qu'elles mesurent toutes deux la vitesse ?

(b) Un athlète a une coordonnée très positive sur l'axe 1, du côté du saut en longueur. Que peut-on dire de lui ? À quelle condition cette lecture est-elle fiable ?""",
         r"""(a) Un bon sprinteur a un temps faible, alors qu'un bon sauteur a une longueur élevée : les deux performances vont dans le même sens, mais leurs mesures varient en sens contraire.

(b) Il est plutôt rapide : il saute loin et court vite (temps faible au 100 m). La lecture n'est fiable que si l'athlète est bien représenté sur l'axe (cosinus carré élevé) ; on regarde aussi sa contribution à la construction de l'axe."""),
    ],
    'B.5.1': [
        (r"""On croise le canal d'achat (en ligne, en magasin) et la tranche d'âge (moins de 35 ans, 35 ans et plus) de 100 clients :
\[\textbf{N}=\begin{pmatrix}30&20\\10&40\end{pmatrix}\]
les lignes correspondant au canal et les colonnes à l'âge.

(a) Calculer les effectifs théoriques sous l'hypothèse d'indépendance.

(b) Calculer la statistique \(D^2\) du \(\chi^2\) et conclure au niveau de confiance 95 % (le quantile à 95 % d'une loi du \(\chi^2\) à 1 degré de liberté vaut 3,84).""",
         r"""(a) Les marges valent 50 et 50 en ligne, 40 et 60 en colonne. Les effectifs théoriques \(\frac{n_{i,\bullet}n_{\bullet,j}}{n}\) valent 20 et 30 sur chaque ligne.

(b) On a \(D^2=\frac{10^2}{20}+\frac{10^2}{30}+\frac{10^2}{20}+\frac{10^2}{30}\approx 16{,}7\), pour \((2-1)(2-1)=1\) degré de liberté. Comme \(16{,}7>3{,}84\), on rejette l'indépendance : le canal d'achat dépend de l'âge."""),
    ],
    'B.5.2': [
        (r"""On reprend le tableau \(\textbf{N}\) de la page précédente (lignes : en ligne, en magasin ; colonnes : moins de 35 ans, 35 ans et plus).

(a) Calculer les profils-lignes et le profil moyen.

(b) Calculer la distance du \(\chi^2\) entre les deux profils-lignes, puis l'inertie du nuage des profils-lignes. Vérifier qu'elle vaut \(\frac{D^2}{n}\).""",
         r"""(a) Profils-lignes : \((0{,}6\,;0{,}4)\) pour les achats en ligne et \((0{,}2\,;0{,}8)\) pour les achats en magasin. Le profil moyen est la marge en colonne, \(\textbf{c}=(0{,}4\,;0{,}6)\).

(b) On a \(d^2_{\chi^2}=\frac{(0{,}6-0{,}2)^2}{0{,}4}+\frac{(0{,}4-0{,}8)^2}{0{,}6}=0{,}4+0{,}267\approx 0{,}667\). Chaque profil est à la distance au carré \(\frac{0{,}2^2}{0{,}4}+\frac{0{,}2^2}{0{,}6}\approx 0{,}167\) du profil moyen et pèse 0,5, d'où une inertie de \(0{,}167=\frac{16{,}7}{100}\)."""),
    ],
    'B.5.3': [
        (r"""(a) Combien d'axes factoriels non triviaux une AFC d'un tableau de contingence à 4 lignes et 6 colonnes comporte-t-elle au plus ?

(b) Dans l'exemple du tableau \(2\times 2\) des pages précédentes, quelle est la valeur propre non triviale ?

(c) Que signifie une valeur propre égale à 1 ?""",
         r"""(a) Au plus \(\min(4,6)-1=3\) axes.

(b) Il n'y a qu'un axe, qui porte toute l'inertie : \(\lambda_1=\phi^2=\frac{D^2}{n}\approx 0{,}167\).

(c) Les valeurs propres sont comprises entre 0 et 1. Une valeur propre égale à 1 traduit une association parfaite sur cet axe : les modalités se partagent en groupes qui ne se croisent jamais (certaines lignes ne sont associées qu'à certaines colonnes)."""),
    ],
    'B.5.4': [
        (r"""Dans une AFC, le premier axe a pour valeur propre \(\lambda_1=0{,}2\). Une modalité-ligne de masse \(f_{i,\bullet}=0{,}1\) a pour coordonnée \(\psi_{i,1}=0{,}8\) sur cet axe et se trouve à la distance du \(\chi^2\) au carré \(d^2=0{,}8\) du profil moyen.

(a) Calculer sa contribution à l'axe 1 et son cosinus carré.

(b) Comment interpréter ces deux indicateurs ?""",
         r"""(a) On a \(\text{CTR}_1(i)=\frac{0{,}1\times 0{,}64}{0{,}2}=0{,}32\) et \(\cos^2_1(i)=\frac{0{,}64}{0{,}8}=0{,}8\).

(b) La modalité contribue pour 32 % à l'inertie de l'axe 1 : elle participe fortement à sa construction et sert à l'interpréter. Son cosinus carré de 0,8 indique qu'elle est bien représentée sur cet axe : sa position sur le graphique reflète fidèlement son profil."""),
    ],
    'B.6.1': [
        (r"""Quatre clients sont décrits par deux variables qualitatives : le sexe (H, F) et l'avis sur un produit (oui, non, sans opinion). Les réponses sont : (H, oui), (F, oui), (F, non), (H, sans opinion).

(a) Écrire le tableau disjonctif complet. Que vaut la somme de chaque ligne ? de tout le tableau ?

(b) Que contiennent les blocs diagonaux et hors diagonale du tableau de Burt ?""",
         r"""(a) Avec les colonnes H, F, oui, non, sans opinion :
\[\textbf{X}=\begin{pmatrix}1&0&1&0&0\\0&1&1&0&0\\0&1&0&1&0\\1&0&0&0&1\end{pmatrix}\]
Chaque ligne somme à \(s=2\), le tableau entier à \(ns=8\).

(b) Les blocs diagonaux sont les matrices diagonales des effectifs des modalités (\(\text{diag}(2,2)\) pour le sexe, \(\text{diag}(2,1,1)\) pour l'avis). Les blocs hors diagonale sont les tableaux de contingence croisant les deux variables."""),
    ],
    'B.6.2': [
        (r"""Une ACM porte sur trois variables qualitatives ayant respectivement 3, 2 et 4 modalités.

(a) Calculer l'inertie totale du nuage et l'inertie apportée par chaque variable.

(b) Une modalité est choisie par 10 % des individus. Quelle inertie apporte-t-elle ? Que retenir pour les modalités rares ?""",
         r"""(a) Avec \(J=9\) modalités et \(s=3\) variables, \(I_T=\frac{J}{s}-1=2\). Chaque variable apporte \(\frac{J_v-1}{s}\) : \(\frac{2}{3}\), \(\frac{1}{3}\) et 1, dont la somme vaut bien 2.

(b) Elle apporte \(\frac{1-0{,}1}{3}=0{,}3\), et cette inertie augmente quand la fréquence diminue. Les modalités rares, éloignées du centre du nuage, risquent de dominer l'analyse : on les regroupe souvent avec d'autres modalités avant de lancer l'ACM."""),
    ],
    'B.6.3': [
        (r"""Une ACM sur \(s=4\) variables donne une première valeur propre \(\mu_1=0{,}5\) et une deuxième \(\mu_2=0{,}3\).

(a) Quels axes Benzécri conseille-t-il de retenir ?

(b) Calculer les valeurs propres corrigées et la part d'inertie corrigée du premier axe, en supposant qu'aucun autre axe ne dépasse le seuil.""",
         r"""(a) Ceux dont la valeur propre dépasse la moyenne \(\frac{1}{s}=0{,}25\) : les deux axes.

(b) On a \(\mu_1^{\text{Benz}}=\left(\frac{4}{3}\right)^2(0{,}5-0{,}25)^2\approx 0{,}111\) et \(\mu_2^{\text{Benz}}=\left(\frac{4}{3}\right)^2(0{,}05)^2\approx 0{,}0044\). La part corrigée du premier axe vaut environ \(\frac{0{,}111}{0{,}1155}\approx 96\) %, bien plus que la part brute, qui sous-estime fortement l'importance des premiers axes."""),
    ],
    'B.6.4': [
        (r"""Dans une ACM sur trois variables, les rapports de corrélation entre chaque variable et la première composante valent 0,6, 0,3 et 0,3.

(a) En déduire la première valeur propre.

(b) Quelle variable structure le plus le premier axe ?""",
         r"""(a) La valeur propre est le rapport de corrélation moyen : \(\mu_1=\frac{0{,}6+0{,}3+0{,}3}{3}=0{,}4\).

(b) La première variable, dont le rapport de corrélation est le plus élevé : c'est elle qui discrimine le mieux les individus le long de l'axe."""),
    ],
    'B.7.1': [
        (r"""On classe par une CAH quatre individus repérés sur une seule variable, aux valeurs 0, 1, 5 et 6 (poids égaux).

(a) Quelles sont les deux premières agrégations ?

(b) Combien de classes retenir, et pourquoi ?""",
         r"""(a) On regroupe d'abord les individus les plus proches : 0 et 1, puis 5 et 6 (même distance). On obtient deux classes, \(\{0,1\}\) et \(\{5,6\}\), qui ne sont réunies qu'à la dernière étape.

(b) Deux classes : la dernière agrégation réunit des groupes très éloignés, ce qui se traduit par un saut important dans le dendrogramme. On coupe l'arbre juste avant ce saut."""),
    ],
    'B.7.2': [
        (r"""On reprend les quatre individus de valeurs 0, 1, 5 et 6, chacun de poids \(\frac{1}{4}\).

(a) Calculer l'inertie totale du nuage.

(b) Pour la partition \(\{0,1\}\), \(\{5,6\}\), calculer l'inertie intra-classe et l'inertie inter-classes, et vérifier le théorème de Huygens.

(c) Calculer la distance de Ward entre les deux classes. Que constate-t-on ?""",
         r"""(a) La moyenne vaut 3 : \(I_T=\frac{1}{4}(9+4+4+9)=6{,}5\).

(b) Chaque classe a pour centre 0,5 ou 5,5 : \(I_W=\frac{1}{4}(4\times 0{,}25)=0{,}25\). Chaque classe pèse 0,5 et son centre est à 2,5 de la moyenne : \(I_B=2\times 0{,}5\times 2{,}5^2=6{,}25\). On a bien \(I_T=I_B+I_W\).

(c) On a \(d_W=\frac{0{,}5\times 0{,}5}{0{,}5+0{,}5}\times 5^2=6{,}25\) : c'est exactement l'augmentation de l'inertie intra-classe provoquée par la fusion des deux classes, que la CAH de Ward cherche à rendre minimale à chaque étape."""),
    ],
    'B.7.3': [
        (r"""Dans un dendrogramme construit avec la distance de Ward, les hauteurs des cinq dernières agrégations sont 0,8, 1,1, 1,4, 6,2 et 9,5.

(a) Combien de classes retenir ?

(b) Pourquoi réalise-t-on souvent la CAH sur les premières composantes d'une ACP plutôt que sur les variables brutes ?""",
         r"""(a) Le saut le plus important se produit entre 1,4 et 6,2 : on coupe l'arbre juste au-dessus de 1,4, avant les deux dernières agrégations, ce qui donne trois classes.

(b) Les premières composantes concentrent l'information utile et éliminent une partie du bruit ; elles sont non corrélées, ce qui évite qu'un groupe de variables redondantes ne pèse trop dans les distances."""),
    ],
    'B.7.4': [
        (r"""On applique l'algorithme des \(k\)-means, avec \(k=2\), à quatre individus repérés sur une seule variable, aux valeurs 0, 2, 4 et 7 (poids égaux).

(a) Dérouler l'algorithme à partir des centres de départ 0 et 2, jusqu'à la convergence.

(b) Faire de même à partir des centres de départ 4 et 7.

(c) Calculer l'inertie intra-classe des deux partitions obtenues. Que constate-t-on ?""",
         r"""(a) Affectation : 0 rejoint le centre 0 ; 2, 4 et 7 rejoignent le centre 2. Mise à jour : les centres deviennent 0 et \(\frac{13}{3}\approx 4{,}33\). Affectation : 2, plus proche de 0 que de 4,33, change de classe, et les classes deviennent \(\{0,2\}\) et \(\{4,7\}\), de centres 1 et 5,5. Une nouvelle affectation ne change plus rien : l'algorithme s'arrête.

(b) Affectation : 0, 2 et 4 rejoignent le centre 4 ; 7 rejoint le centre 7. Mise à jour : les centres deviennent 2 et 7. Chaque individu est déjà dans la classe du centre le plus proche (4 est à distance 2 du centre 2 et à distance 3 du centre 7) : l'algorithme s'arrête sur la partition \(\{0,2,4\}\), \(\{7\}\).

(c) Pour \(\{0,2\}\), \(\{4,7\}\) : \(I_W=\frac{1}{4}(1+1+2{,}25+2{,}25)=1{,}625\). Pour \(\{0,2,4\}\), \(\{7\}\) : \(I_W=\frac{1}{4}(4+0+4+0)=2\). Les deux partitions sont des points d'arrêt de l'algorithme, mais seule la première minimise l'inertie intra-classe : la seconde est un minimum local, atteint à cause d'un mauvais choix des centres de départ. D'où l'usage de multiplier les initialisations."""),
    ],
    # ================================================================== économétrie appliquée
    'A.5.1': [
        (r"""Prévoir le résultat des commandes suivantes, en R puis en Python (avec numpy importé sous le nom np).

(a) En R : x <- c(2, 4, 6) ; x[2] ; length(c(x, 1:3)). En Python : x = np.array([2, 4, 6]) ; x[1] ; len(np.concatenate([x, np.arange(1, 4)])).

(b) En R : seq(from = 1, to = 2, by = 0.25). En Python : np.arange(1, 2.25, 0.25).

(c) Quelle différence majeure d'indexation entre les deux langages ces exemples font-ils apparaître ?""",
         r"""(a) Les deux renvoient 4, puis 6 : le vecteur concaténé \((2,4,6,1,2,3)\) a six termes.

(b) Les deux renvoient \((1\,;1{,}25\,;1{,}5\,;1{,}75\,;2)\). En Python, la borne de droite de arange est exclue, d'où 2.25.

(c) R numérote à partir de 1 (x[2] est le deuxième terme), Python à partir de 0 (x[1] est le deuxième terme)."""),
    ],
    'A.5.2': [
        (r"""On dispose d'une base db contenant une quantité Y et un prix X, tous deux strictement positifs.

(a) Écrire la commande R qui estime le modèle log-log \(\ln(Y)=a+b\ln(X)+u\), puis celle qui en affiche les résultats. Écrire l'équivalent en Python avec statsmodels.

(b) L'estimation donne \(\widehat{b}=-1{,}3\) avec une \(p\)-value inférieure à 0,001. Interpréter.""",
         r"""(a) En R : reg <- lm(log(Y) ~ log(X), data = db), puis summary(reg). En Python : reg = smf.ols("np.log(Y) ~ np.log(X)", data=db).fit(), puis print(reg.summary()).

(b) Le coefficient d'un modèle log-log est une élasticité : une hausse de 1 % du prix réduit la quantité d'environ 1,3 %. La demande est élastique, et l'effet est très significativement différent de 0."""),
    ],
    'A.5.3': [
        (r"""On veut expliquer le nombre de médailles obtenues par chaque pays aux Jeux olympiques.

(a) Proposer trois variables explicatives et le signe attendu de leur effet.

(b) Pourquoi utiliser le logarithme du PIB plutôt que le PIB lui-même ? Comment tenir compte du pays organisateur ?

(c) Rappeler, dans l'ordre, les grandes étapes d'une étude économétrique.""",
         r"""(a) Par exemple le PIB (effet positif : moyens consacrés au sport), la population (effet positif : vivier d'athlètes) et le fait d'être le pays organisateur (effet positif).

(b) Le PIB est très dispersé et son effet est vraisemblablement décroissant : le logarithme atténue le poids des très grandes économies et permet de lire l'effet d'une hausse de 1 % du PIB. Le pays organisateur se repère par une variable indicatrice.

(c) Recherche bibliographique et théorique, collecte des données, statistiques descriptives et graphiques, choix d'un modèle et vérification de l'absence de multicolinéarité, estimation, vérification des hypothèses (normalité, autocorrélation, homoscédasticité), interprétation et tests, simplification et comparaison des modèles, enfin prévision."""),
    ],
    'B.9.1': [
        (r"""(a) La moyenne mobile arithmétique sur 20 séances d'un actif vaut 100 et l'écart-type des cours sur la même période vaut 5. Calculer les bandes de Bollinger \(\text{BB}(20,20,2)\). Que suggère un cours qui sort de la bande supérieure ?

(b) Comment le MACD est-il construit ? Que signale le croisement de la ligne MACD et de sa ligne de signal ?

(c) Un RSI de 85 % indique-t-il plutôt une situation de sur-achat ou de sur-vente ?""",
         r"""(a) Les bandes valent \(100\pm 2\times 5\), soit 90 et 110. Un cours au-dessus de 110 est inhabituellement élevé au regard de la volatilité récente : on peut y voir une situation de surchauffe, ou le début d'un mouvement de forte amplitude.

(b) Le MACD est la différence entre deux moyennes mobiles exponentielles du cours, l'une rapide (12 périodes), l'autre lente (26) ; sa ligne de signal en est une moyenne mobile exponentielle (9 périodes). Un croisement à la hausse suggère un retournement haussier, un croisement à la baisse un retournement baissier.

(c) Un RSI proche de 100 % traduit une situation de sur-achat : le marché est en surchauffe, et une correction est possible."""),
    ],
    'B.9.2': [
        (r"""(a) Pourquoi doit-on découper les données d'un algorithme de trading chronologiquement (apprentissage sur le passé, test sur la période suivante), et non au hasard ?

(b) Un indicateur calculé avec le cours de clôture du jour sert à décider d'un achat à l'ouverture du même jour. Quel est le problème ?

(c) Pourquoi un algorithme qui obtient un rendement exceptionnel en backtest après des centaines de réglages doit-il inspirer la méfiance ?""",
         r"""(a) Pour ne jamais utiliser d'information future : un découpage au hasard mélange les périodes et rend l'évaluation trop optimiste.

(b) C'est un biais d'anticipation (look-ahead bias) : la décision utilise une information qui n'est pas encore connue au moment où elle est prise. Le backtest est alors faux.

(c) À force d'essayer des réglages, on finit par trouver une combinaison qui colle au passé par hasard : c'est du surapprentissage. Il faut valider l'algorithme sur une période qui n'a servi à aucun réglage."""),
    ],
    'B.9.3': [
        (r"""(a) La valeur d'un portefeuille passe successivement par 100, 150, 90 puis 120. Calculer le drawdown maximal.

(b) On achète un actif avec un effet de levier de 5. De combien le cours doit-il baisser (hors frais) pour que la marge initiale soit entièrement perdue ?

(c) Pourquoi comparer un backtest à une stratégie buy-and-hold sur le même actif ?""",
         r"""(a) Le plus haut vaut 150 et le plus bas atteint ensuite vaut 90 : le drawdown maximal est de \(\frac{150-90}{150}=40\) %.

(b) Avec un levier de 5, la position vaut cinq fois la marge : une baisse de 20 % du cours fait perdre l'équivalent de la marge, et la position est liquidée (en pratique un peu avant, à cause des frais et des marges de maintien).

(c) Parce qu'un algorithme n'a d'intérêt que s'il fait mieux, à risque comparable, que la simple détention de l'actif : un rendement positif en période de forte hausse peut cacher une stratégie moins bonne que l'achat suivi de la conservation."""),
    ],
})

# Exercice sur le rang de X, de XᵀX et de la matrice des corrélations (absence de multicolinéarité)
FIN.setdefault('3.1.3', []).append(EXO_RANG)

# Intelligence artificielle : mises en pratique des sections 4.1 à 4.3 (ia_exercices.py)
from ia_exercices import FIN as _FIN_IA  # noqa: E402
for _k, _v in _FIN_IA.items():
    FIN.setdefault(_k, []).extend(_v)

# Intelligence artificielle, chapitres 2 à 5 : un exercice corrigé sur chaque page qui n'en avait pas (ia5/ia_exos_plus2.py)
from ia5.ia_exos_plus2 import FIN as _FIN_IAP2  # noqa: E402
FIN.update(_FIN_IAP2)

# Chapitre 6 (séries temporelles) : ts/ts_exos.py
from ts.ts_exos import FR as _TS_FIN  # noqa: E402
FIN.update(_TS_FIN)

# Intelligence artificielle, chapitre 5 (déployer un site via GitHub et Render) : ia5/ia5_misc.py
from ia5.ia5_misc import FIN as _FIN_IA5  # noqa: E402
FIN.update(_FIN_IA5)

# Intelligence artificielle, chapitres 1 à 3 : exercices corrigés ajoutés pour le site (ia5/ia_exos_plus.py)
from ia5.ia_exos_plus import FIN as _FIN_IAP  # noqa: E402
for _k, _v in _FIN_IAP.items():
    FIN.setdefault(_k, []).extend(_v)

# Data mining : pages rédigées pour le site (dm/dm_donnees.py)
from dm.dm_donnees import FIN as _FIN_DM  # noqa: E402
FIN.update(_FIN_DM)

# Économétrie appliquée, chapitre 3 (données de panel et évaluation des politiques) : ea/ea_donnees.py
from ea.ea_donnees import FIN as _FIN_EA  # noqa: E402
FIN.update(_FIN_EA)

# Économétrie, chapitre 7 (compléments) : cp/cp_donnees.py
from cp.cp_donnees import FIN as _FIN_CP  # noqa: E402
FIN.update(_FIN_CP)

# Ajouts rédigés pour le site dans des pages existantes (plus/plus_donnees.py)
from plus.plus_donnees import FIN as _FIN_PL  # noqa: E402
for _k, _v in _FIN_PL.items():
    FIN.setdefault(_k, []).extend(_v)

# Pages fusionnées (pages_site.FUSIONS) : les données de la page absorbée rejoignent la page conservée
from pages_site import fusionner as _fusionner  # noqa: E402
_fusionner(FIN)

# corrigés détaillés pas à pas (audit de décembre 2026)
from corriges_detailles import appliquer as _detailler  # noqa: E402
_detailler(FIN)
