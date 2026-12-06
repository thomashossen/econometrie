"""Second exercice corrigé des pages de data mining consacrées à l'ANOVA, à l'ACP, à l'AFC et à l'ACM (décembre 2026)."""
from exos_denses import ex

# ---------------------------------------------------------------------------------------------- 6.4.2 (ACM, exemple)
ex('B.6.4p2', 'valeurs propres brutes et corrigées d’une ACM',
   r"""Une ACM porte sur un questionnaire de \(s=4\) questions, qui comptent ensemble \(J=10\) modalités. Elle donne les valeurs propres \(0{,}55\), \(0{,}32\), \(0{,}24\), \(0{,}18\), \(0{,}13\) et \(0{,}08\).

(a) Vérifier le nombre de valeurs propres, leur somme et leur moyenne.

(b) Calculer les parts d'inertie brutes des deux premiers axes. Quels axes dépassent la valeur propre moyenne ?

(c) Calculer les parts d'inertie corrigées de Benzécri des axes retenus, puis celles de Greenacre, sachant que \(\sum_k\mu_k^2=0{,}5182\). Que conclure sur la structure des réponses ?""",
   r"""(a) Une ACM a \(J-s=10-4=6\) valeurs propres non triviales : c'est bien le cas. Leur somme vaut \(0{,}55+0{,}32+0{,}24+0{,}18+0{,}13+0{,}08=1{,}5\), conformément à l'inertie totale \(J/s-1=2{,}5-1=1{,}5\). Leur moyenne vaut \(1{,}5/6=0{,}25=1/s\).

(b) Les parts brutes valent \(0{,}55/1{,}5\approx 36{,}7\) % et \(0{,}32/1{,}5\approx 21{,}3\) %, soit 58 % pour le premier plan. Seuls les deux premiers axes dépassent la moyenne \(1/s=0{,}25\) ; le troisième, à \(0{,}24\), est juste en dessous.

(c) La correction de Benzécri ne porte que sur les axes retenus. Avec \((s/(s-1))^2=16/9\), on obtient :
\[\mu_1^{\text{Benz}}=\dfrac{16}{9}(0{,}55-0{,}25)^2=0{,}16\qquad\mu_2^{\text{Benz}}=\dfrac{16}{9}(0{,}32-0{,}25)^2\approx 0{,}0087\]
Leur somme vaut \(0{,}1687\), d'où des parts de \(94{,}8\) % et \(5{,}2\) %. Pour Greenacre, l'inertie ajustée vaut :
\[\dfrac{s}{s-1}\left(\sum_k\mu_k^2-\dfrac{J-s}{s^2}\right)=\dfrac{4}{3}\left(0{,}5182-\dfrac{6}{16}\right)\approx 0{,}1909\]
d'où des parts de \(0{,}16/0{,}1909\approx 83{,}8\) % et \(0{,}0087/0{,}1909\approx 4{,}6\) %. Alors que les parts brutes laissaient croire à une structure diffuse, les deux corrections montrent qu'un seul axe résume l'essentiel de la liaison entre les réponses. Le deuxième axe, très faible, mérite d'être examiné avec prudence : si le premier plan dessine un arc, il n'est que la courbure du premier axe (effet Guttman).""",
   'raw and corrected eigenvalues of an MCA',
   r"""An MCA deals with a questionnaire of \(s=4\) questions, which together have \(J=10\) categories. It gives the eigenvalues \(0.55\), \(0.32\), \(0.24\), \(0.18\), \(0.13\) and \(0.08\).

(a) Check the number of eigenvalues, their sum and their mean.

(b) Compute the raw shares of inertia of the first two axes. Which axes exceed the mean eigenvalue?

(c) Compute Benzécri's corrected shares of inertia of the axes kept, then Greenacre's, given that \(\sum_k\mu_k^2=0.5182\). What can be concluded about the structure of the answers?""",
   r"""(a) An MCA has \(J-s=10-4=6\) non-trivial eigenvalues: this is indeed the case. Their sum is \(0.55+0.32+0.24+0.18+0.13+0.08=1.5\), in line with the total inertia \(J/s-1=2.5-1=1.5\). Their mean is \(1.5/6=0.25=1/s\).

(b) The raw shares are \(0.55/1.5\approx 36.7\) % and \(0.32/1.5\approx 21.3\) %, that is 58 % for the first plane. Only the first two axes exceed the mean \(1/s=0.25\); the third, at \(0.24\), is just below.

(c) Benzécri's correction only applies to the axes kept. With \((s/(s-1))^2=16/9\):
\[\mu_1^{\text{Benz}}=\dfrac{16}{9}(0.55-0.25)^2=0.16\qquad\mu_2^{\text{Benz}}=\dfrac{16}{9}(0.32-0.25)^2\approx 0.0087\]
Their sum is \(0.1687\), hence shares of \(94.8\) % and \(5.2\) %. For Greenacre, the adjusted inertia is:
\[\dfrac{s}{s-1}\left(\sum_k\mu_k^2-\dfrac{J-s}{s^2}\right)=\dfrac{4}{3}\left(0.5182-\dfrac{6}{16}\right)\approx 0.1909\]
hence shares of \(0.16/0.1909\approx 83.8\) % and \(0.0087/0.1909\approx 4.6\) %. Whereas the raw shares suggested a diffuse structure, both corrections show that a single axis sums up most of the association between the answers. The second axis, very weak, deserves caution: if the first plane draws an arch, it is only the curvature of the first axis (Guttman effect).""", 2)

# ---------------------------------------------------------------------------------------------- 2.5.2 (réseaux de neurones)
ex('B.2.4p2', 'un pas de descente de gradient à la main',
   r"""Un neurone d'activation sigmoïde calcule \(p=\sigma(w_0+w_1x)\), avec \(\sigma(z)=1/(1+e^{-z})\). On l'entraîne sur deux observations, \((x,y)=(1,1)\) et \((x,y)=(-1,0)\), en minimisant l'entropie croisée moyenne, à partir des poids nuls \(w_0=w_1=0\).

(a) Calculer les probabilités prédites et la perte moyenne au départ.

(b) Le gradient de la perte moyenne vaut \(\frac{1}{n}\sum_i(p_i-y_i)(1,x_i)\). Le calculer, puis faire un pas de descente de gradient avec \(\eta=2\). Calculer la nouvelle perte.

(c) Dans un réseau à une couche cachée, pourquoi ne pas initialiser tous les poids à 0 comme ici ?""",
   r"""(a) Avec des poids nuls, l'entrée du neurone vaut 0 pour les deux observations, et \(p=\sigma(0)=0{,}5\). La perte vaut \(-\ln(0{,}5)\) pour la première observation, de classe 1, et \(-\ln(1-0{,}5)\) pour la seconde, de classe 0 : la perte moyenne vaut \(\ln(2)\approx 0{,}693\).

(b) Pour la première observation, \((p-y)(1,x)=(-0{,}5)(1,1)=(-0{,}5;-0{,}5)\) ; pour la seconde, \((0{,}5)(1,-1)=(0{,}5;-0{,}5)\). La moyenne vaut \((0;-0{,}5)\). Le pas de descente donne :
\[(w_0,w_1)=(0,0)-2\times(0;-0{,}5)=(0,1)\]
Les probabilités prédites deviennent \(\sigma(1)\approx 0{,}731\) pour la première observation et \(\sigma(-1)\approx 0{,}269\) pour la seconde. La perte de chacune vaut \(-\ln(0{,}731)\approx 0{,}313\), et la perte moyenne tombe de \(0{,}693\) à \(0{,}313\). Le biais n'a pas bougé : les deux observations le tirent en sens opposés avec la même force.

(c) Si tous les poids d'une couche cachée valent 0, tous ses neurones calculent la même sortie, reçoivent la même erreur par la rétropropagation et subissent la même mise à jour : ils restent identiques à chaque pas, et le réseau se comporte comme s'il n'avait qu'un neurone caché. Un tirage au hasard des poids initiaux brise cette symétrie. Le problème ne se pose pas ici, puisqu'il n'y a qu'un neurone, dont la perte est convexe.""",
   'a gradient descent step by hand',
   r"""A neuron with sigmoid activation computes \(p=\sigma(w_0+w_1x)\), with \(\sigma(z)=1/(1+e^{-z})\). It is trained on two observations, \((x,y)=(1,1)\) and \((x,y)=(-1,0)\), by minimising the average cross-entropy, starting from zero weights \(w_0=w_1=0\).

(a) Compute the predicted probabilities and the average loss at the start.

(b) The gradient of the average loss is \(\frac{1}{n}\sum_i(p_i-y_i)(1,x_i)\). Compute it, then take a gradient descent step with \(\eta=2\). Compute the new loss.

(c) In a network with one hidden layer, why not initialise all the weights at 0 as here?""",
   r"""(a) With zero weights, the input of the neuron is 0 for both observations, and \(p=\sigma(0)=0.5\). The loss is \(-\ln(0.5)\) for the first observation, of class 1, and \(-\ln(1-0.5)\) for the second, of class 0: the average loss is \(\ln(2)\approx 0.693\).

(b) For the first observation, \((p-y)(1,x)=(-0.5)(1,1)=(-0.5;-0.5)\); for the second, \((0.5)(1,-1)=(0.5;-0.5)\). The mean is \((0;-0.5)\). The descent step gives:
\[(w_0,w_1)=(0,0)-2\times(0;-0.5)=(0,1)\]
The predicted probabilities become \(\sigma(1)\approx 0.731\) for the first observation and \(\sigma(-1)\approx 0.269\) for the second. The loss of each is \(-\ln(0.731)\approx 0.313\), and the average loss falls from \(0.693\) to \(0.313\). The bias has not moved: the two observations pull it in opposite directions with the same strength.

(c) If all the weights of a hidden layer are 0, all its neurons compute the same output, receive the same error through backpropagation and undergo the same update: they remain identical at each step, and the network behaves as if it had a single hidden neuron. Drawing the initial weights at random breaks this symmetry. The problem does not arise here, since there is only one neuron, whose loss is convex.""", 2)

G_FR = (r"On compare le temps d'attente, en minutes, dans trois agences, sur trois clients chacune : 4, 5 et 6 dans "
        r"l'agence A ; 6, 8 et 10 dans l'agence B ; 9, 11 et 13 dans l'agence C.")
G_EN = (r"The waiting time, in minutes, is compared in three branches, on three customers each: 4, 5 and 6 in branch A; "
        r"6, 8 and 10 in branch B; 9, 11 and 13 in branch C.")
T_FR = (r"On considère le tableau (T), qui croise la tranche d'âge de 200 clients d'une enseigne et le fait d'avoir déjà "
        r"acheté en ligne : parmi les jeunes, 60 oui et 20 non ; parmi les clients d'âge moyen, 40 oui et 40 non ; parmi "
        r"les seniors, 10 oui et 30 non.")
T_EN = (r"Consider the table (T), which crosses the age group of 200 customers of a retailer and whether they have already "
        r"bought online: among the young, 60 yes and 20 no; among middle-aged customers, 40 yes and 40 no; among seniors, "
        r"10 yes and 30 no.")

# ---------------------------------------------------------------------------------------------- 3.1.1 (ANOVA)
ex('B.3.1p1', 'vérifier l’homogénéité des variances avant une ANOVA',
   G_FR + r"""

(a) Calculer la moyenne de chaque agence et la moyenne générale. Rappeler le modèle de l'ANOVA à un facteur et ses hypothèses.

(b) Le test de Levene applique une ANOVA aux écarts absolus de chaque observation à la moyenne de son groupe. Calculer ces écarts, puis leurs moyennes par agence.

(c) Les sommes des carrés de l'ANOVA sur ces écarts valent \(0{,}89\) entre les groupes et 6 dans les groupes. Calculer la statistique de Fisher et conclure, sachant que le quantile d'ordre 95 % d'une loi \(\mathcal{F}(2,6)\) vaut \(5{,}14\).""",
   r"""(a) Les moyennes valent 5 pour A, 8 pour B et 11 pour C, et la moyenne générale vaut \(72/9=8\). Le modèle s'écrit \(Y_{ij}=\mu+\alpha_i+u_{ij}\), où \(Y_{ij}\) est le temps du client \(j\) de l'agence \(i\), \(\mu+\alpha_i\) la moyenne de l'agence \(i\), avec \(\sum_i\alpha_i=0\), et \(u_{ij}\) une perturbation. On suppose les perturbations indépendantes, gaussiennes, centrées et de même variance dans toutes les agences : c'est cette dernière hypothèse que le test de Levene examine.

(b) Les écarts absolus valent \(1\), \(0\) et \(1\) pour A, \(2\), \(0\) et \(2\) pour B, \(2\), \(0\) et \(2\) pour C. Leurs moyennes valent \(2/3\) pour A et \(4/3\) pour B et C : la dispersion paraît deux fois plus forte dans les agences B et C.

(c) Avec \(k=3\) groupes et \(n=9\) observations, on obtient :
\[F=\dfrac{0{,}89/(k-1)}{6/(n-k)}=\dfrac{0{,}444}{1}\approx 0{,}44\]
Comme \(0{,}44<5{,}14\), on ne rejette pas l'égalité des variances au niveau de 5 % : l'écart observé peut s'expliquer par le hasard, avec seulement trois clients par agence. On peut donc mener l'ANOVA sur les moyennes, en gardant à l'esprit que le test de Levene a peu de puissance sur un si petit échantillon.""",
   'checking the homogeneity of variances before an ANOVA',
   G_EN + r"""

(a) Compute the mean of each branch and the overall mean. Recall the one-way ANOVA model and its assumptions.

(b) The Levene test applies an ANOVA to the absolute deviations of each observation from the mean of its group. Compute these deviations, then their means by branch.

(c) The sums of squares of the ANOVA on these deviations are \(0.89\) between groups and 6 within groups. Compute the Fisher statistic and conclude, given that the quantile of order 95 % of an \(\mathcal{F}(2,6)\) distribution is \(5.14\).""",
   r"""(a) The means are 5 for A, 8 for B and 11 for C, and the overall mean is \(72/9=8\). The model is \(Y_{ij}=\mu+\alpha_i+u_{ij}\), where \(Y_{ij}\) is the time of customer \(j\) in branch \(i\), \(\mu+\alpha_i\) the mean of branch \(i\), with \(\sum_i\alpha_i=0\), and \(u_{ij}\) a disturbance. The disturbances are assumed independent, Gaussian, centred and with the same variance in all branches: this last assumption is the one examined by the Levene test.

(b) The absolute deviations are \(1\), \(0\) and \(1\) for A, \(2\), \(0\) and \(2\) for B, \(2\), \(0\) and \(2\) for C. Their means are \(2/3\) for A and \(4/3\) for B and C: the dispersion looks twice as large in branches B and C.

(c) With \(k=3\) groups and \(n=9\) observations:
\[F=\dfrac{0.89/(k-1)}{6/(n-k)}=\dfrac{0.444}{1}\approx 0.44\]
Since \(0.44<5.14\), the equality of variances is not rejected at the 5 % level: the observed gap can be explained by chance, with only three customers per branch. The ANOVA on the means can therefore be carried out, bearing in mind that the Levene test has little power on such a small sample.""", 2)

ex('B.3.1p2', 'le tableau d’ANOVA des trois agences',
   G_FR + r""" Les moyennes des agences valent 5, 8 et 11, et la moyenne générale 8.

(a) Calculer la somme des carrés inter-groupes et la somme des carrés intra-groupes. Vérifier l'équation d'analyse de la variance.

(b) Dresser le tableau d'ANOVA : sources, sommes des carrés, degrés de liberté, carrés moyens, statistique de Fisher. Conclure au niveau de 5 %, sachant que le quantile d'ordre 95 % d'une loi \(\mathcal{F}(2,6)\) vaut \(5{,}14\).

(c) Calculer la part de la variance du temps d'attente expliquée par l'agence. À quel coefficient de la régression correspond-elle ?""",
   r"""(a) La somme des carrés inter-groupes pondère l'écart de chaque moyenne à la moyenne générale par l'effectif du groupe : \(3\left[(5-8)^2+(8-8)^2+(11-8)^2\right]=3\times 18=54\). La somme des carrés intra-groupes cumule les écarts à la moyenne de chaque groupe : \((1+0+1)+(4+0+4)+(4+0+4)=18\). La somme des carrés totale vaut \(16+9+4+4+0+4+1+9+25=72\), et l'on vérifie que \(72=54+18\).

(b) On obtient :
\[\begin{array}{lcccc}\text{Source}&\text{SC}&\text{ddl}&\text{CM}&F\\\text{Inter}&54&2&27&9\\\text{Intra}&18&6&3&\\\text{Total}&72&8&&\end{array}\]
Comme \(9>5{,}14\), on rejette au niveau de 5 % l'égalité des temps d'attente moyens des trois agences.

(c) La part expliquée vaut \(54/72=0{,}75\) : l'agence rend compte de 75 % de la dispersion des temps d'attente. C'est le coefficient de détermination \(R^2\) de la régression du temps d'attente sur les indicatrices des agences : l'ANOVA à un facteur est une régression sur des variables indicatrices, et sa statistique de Fisher est celle de la significativité globale de cette régression.""",
   'the ANOVA table of the three branches',
   G_EN + r""" The means of the branches are 5, 8 and 11, and the overall mean 8.

(a) Compute the between-group sum of squares and the within-group sum of squares. Check the analysis of variance equation.

(b) Draw up the ANOVA table: sources, sums of squares, degrees of freedom, mean squares, Fisher statistic. Conclude at the 5 % level, given that the quantile of order 95 % of an \(\mathcal{F}(2,6)\) distribution is \(5.14\).

(c) Compute the share of the variance of the waiting time explained by the branch. To which regression coefficient does it correspond?""",
   r"""(a) The between-group sum of squares weights the gap between each mean and the overall mean by the size of the group: \(3\left[(5-8)^2+(8-8)^2+(11-8)^2\right]=3\times 18=54\). The within-group sum of squares adds up the deviations from the mean of each group: \((1+0+1)+(4+0+4)+(4+0+4)=18\). The total sum of squares is \(16+9+4+4+0+4+1+9+25=72\), and indeed \(72=54+18\).

(b) This gives:
\[\begin{array}{lcccc}\text{Source}&\text{SS}&\text{df}&\text{MS}&F\\\text{Between}&54&2&27&9\\\text{Within}&18&6&3&\\\text{Total}&72&8&&\end{array}\]
Since \(9>5.14\), the equality of the average waiting times of the three branches is rejected at the 5 % level.

(c) The explained share is \(54/72=0.75\): the branch accounts for 75 % of the dispersion of waiting times. This is the coefficient of determination \(R^2\) of the regression of the waiting time on the branch dummies: one-way ANOVA is a regression on dummy variables, and its Fisher statistic is that of the overall significance of this regression.""", 1)

ex('B.3.1p3', 'quels itinéraires diffèrent vraiment',
   r"""On mesure le temps de trajet, en minutes, de 10 trajets sur chacun de trois itinéraires A, B et C. Les moyennes valent 30, 34 et 41 minutes, le carré moyen intra-groupes vaut 16, et l'ANOVA rejette l'égalité des trois moyennes.

(a) Calculer l'erreur-type de la différence entre deux moyennes, \(\sqrt{\text{CM}_{\text{intra}}(1/10+1/10)}\), puis les statistiques \(t\) des trois comparaisons deux à deux.

(b) Avec la correction de Bonferroni, chaque comparaison est menée au niveau de \(5/3\) % : le quantile correspondant de la loi de Student à 27 degrés de liberté vaut \(2{,}55\). Quels itinéraires diffèrent significativement ?

(c) Pourquoi ne pas mener directement trois tests de Student au niveau de 5 % ?""",
   r"""(a) L'erreur-type vaut \(\sqrt{16\times 0{,}2}=\sqrt{3{,}2}\approx 1{,}79\). Les différences valent 4 entre A et B, 11 entre A et C et 7 entre B et C, d'où les statistiques \(4/1{,}79\approx 2{,}24\), \(11/1{,}79\approx 6{,}15\) et \(7/1{,}79\approx 3{,}91\).

(b) On compare chaque statistique à \(2{,}55\). L'itinéraire C diffère significativement de A et de B ; en revanche, l'écart de 4 minutes entre A et B n'est pas significatif après correction, puisque \(2{,}24<2{,}55\). L'ANOVA disait seulement que les trois moyennes ne sont pas toutes égales ; les comparaisons montrent que c'est l'itinéraire C qui se distingue.

(c) Avec trois tests au niveau de 5 %, la probabilité de rejeter à tort au moins une égalité, lorsque toutes sont vraies, peut atteindre près de 15 % : le risque global dépasse le niveau annoncé. La correction de Bonferroni divise le niveau par le nombre de comparaisons, ce qui garantit un risque global d'au plus 5 %. Elle est prudente ; la méthode de Tukey, conçue pour les comparaisons deux à deux, est un peu plus puissante.""",
   'which routes really differ',
   r"""The travel time, in minutes, of 10 trips is measured on each of three routes A, B and C. The means are 30, 34 and 41 minutes, the within-group mean square is 16, and the ANOVA rejects the equality of the three means.

(a) Compute the standard error of the difference between two means, \(\sqrt{\text{CM}_{\text{intra}}(1/10+1/10)}\), then the \(t\) statistics of the three pairwise comparisons.

(b) With the Bonferroni correction, each comparison is carried out at the \(5/3\) % level: the corresponding quantile of the Student distribution with 27 degrees of freedom is \(2.55\). Which routes differ significantly?

(c) Why not directly carry out three Student tests at the 5 % level?""",
   r"""(a) The standard error is \(\sqrt{16\times 0.2}=\sqrt{3.2}\approx 1.79\). The differences are 4 between A and B, 11 between A and C and 7 between B and C, hence the statistics \(4/1.79\approx 2.24\), \(11/1.79\approx 6.15\) and \(7/1.79\approx 3.91\).

(b) Each statistic is compared with \(2.55\). Route C differs significantly from A and from B; on the other hand, the 4-minute gap between A and B is not significant after correction, since \(2.24<2.55\). The ANOVA only said that the three means are not all equal; the comparisons show that route C is the one that stands out.

(c) With three tests at the 5 % level, the probability of wrongly rejecting at least one equality, when all are true, can reach almost 15 %: the overall risk exceeds the announced level. The Bonferroni correction divides the level by the number of comparisons, which guarantees an overall risk of at most 5 %. It is cautious; Tukey's method, designed for pairwise comparisons, is slightly more powerful.""", 2)

ex('B.3.2p1', 'effets principaux et interaction dans un tableau 2 × 3',
   r"""Dans un plan équilibré à deux facteurs, A à deux niveaux et B à trois niveaux, les moyennes par case valent 10, 12 et 14 pour le niveau \(a_1\), et 14, 16 et 18 pour le niveau \(a_2\).

(a) Calculer la moyenne générale \(\mu\), les effets \(\alpha_i\) du facteur A et \(\beta_j\) du facteur B, définis comme les écarts des moyennes marginales à la moyenne générale.

(b) Calculer les effets d'interaction \(\gamma_{ij}=\overline{Y}_{ij}-\mu-\alpha_i-\beta_j\). Que conclure ?

(c) La moyenne de la case \((a_2,b_3)\) vaut en réalité 22 et non 18. Que deviennent \(\alpha_2\), \(\beta_3\) et \(\gamma_{23}\) ? Interpréter.""",
   r"""(a) La moyenne générale vaut \((10+12+14+14+16+18)/6=14\). Les moyennes marginales de A valent 12 et 16, d'où \(\alpha_1=-2\) et \(\alpha_2=2\). Celles de B valent 12, 14 et 16, d'où \(\beta_1=-2\), \(\beta_2=0\) et \(\beta_3=2\). Les effets de chaque facteur sont de somme nulle.

(b) Pour la case \((a_1,b_1)\), \(\gamma_{11}=10-14+2+2=0\), et l'on trouve de même 0 pour toutes les cases : chaque moyenne est exactement \(\mu+\alpha_i+\beta_j\). Les effets des deux facteurs s'additionnent : passer de \(a_1\) à \(a_2\) ajoute 4, quel que soit le niveau de B. Sur un graphique des moyennes par case, les deux profils seraient des droites parallèles.

(c) La moyenne générale devient \(18/6\) de plus, soit \(14{,}67\). La moyenne marginale de \(a_2\) devient \(52/3\approx 17{,}33\), d'où \(\alpha_2\approx 2{,}67\) ; celle de \(b_3\) devient 18, d'où \(\beta_3\approx 3{,}33\). On obtient alors \(\gamma_{23}=22-14{,}67-2{,}67-3{,}33\approx 1{,}33\) : l'effet du niveau \(a_2\) est plus fort au niveau \(b_3\) qu'ailleurs. Une partie de la hausse de 4 est attribuée aux effets principaux, le reste à l'interaction, qui est alors non nulle et dont les six valeurs sont de somme nulle par ligne et par colonne.""",
   'main effects and interaction in a 2 × 3 table',
   r"""In a balanced two-way design, A with two levels and B with three levels, the cell means are 10, 12 and 14 for level \(a_1\), and 14, 16 and 18 for level \(a_2\).

(a) Compute the overall mean \(\mu\), the effects \(\alpha_i\) of factor A and \(\beta_j\) of factor B, defined as the gaps between the marginal means and the overall mean.

(b) Compute the interaction effects \(\gamma_{ij}=\overline{Y}_{ij}-\mu-\alpha_i-\beta_j\). What can be concluded?

(c) The mean of cell \((a_2,b_3)\) is actually 22 and not 18. What become \(\alpha_2\), \(\beta_3\) and \(\gamma_{23}\)? Interpret.""",
   r"""(a) The overall mean is \((10+12+14+14+16+18)/6=14\). The marginal means of A are 12 and 16, hence \(\alpha_1=-2\) and \(\alpha_2=2\). Those of B are 12, 14 and 16, hence \(\beta_1=-2\), \(\beta_2=0\) and \(\beta_3=2\). The effects of each factor sum to zero.

(b) For cell \((a_1,b_1)\), \(\gamma_{11}=10-14+2+2=0\), and likewise 0 for all the cells: each mean is exactly \(\mu+\alpha_i+\beta_j\). The effects of the two factors add up: going from \(a_1\) to \(a_2\) adds 4, whatever the level of B. On a plot of the cell means, the two profiles would be parallel lines.

(c) The overall mean rises by \(4/6\), to \(14.67\). The marginal mean of \(a_2\) becomes \(52/3\approx 17.33\), hence \(\alpha_2\approx 2.67\); that of \(b_3\) becomes 18, hence \(\beta_3\approx 3.33\). This gives \(\gamma_{23}=22-14.67-2.67-3.33\approx 1.33\): the effect of level \(a_2\) is stronger at level \(b_3\) than elsewhere. Part of the rise of 4 is attributed to the main effects, the rest to the interaction, which is then non-zero and whose six values sum to zero by row and by column.""", 2)

ex('B.3.2p2', 'compléter un tableau d’ANOVA à deux facteurs',
   r"""Une ANOVA à deux facteurs croise la méthode de vente, A à \(k_1=2\) niveaux, et la région, B à \(k_2=3\) niveaux, avec \(m=5\) magasins par case. Les sommes des carrés valent 40 pour A, 60 pour B, 12 pour l'interaction et 96 pour les résidus. Les quantiles d'ordre 95 % des lois \(\mathcal{F}(1,24)\) et \(\mathcal{F}(2,24)\) valent \(4{,}26\) et \(3{,}40\).

(a) Calculer les degrés de liberté de chaque source et vérifier que leur somme vaut \(n-1\).

(b) Dresser le tableau d'ANOVA et conclure pour chaque effet.

(c) Pourquoi examine-t-on l'interaction en premier ?""",
   r"""(a) On a \(n=2\times 3\times 5=30\). Le facteur A a \(k_1-1=1\) degré de liberté, B en a \(k_2-1=2\), l'interaction \((k_1-1)(k_2-1)=2\), et les résidus \(k_1k_2(m-1)=24\). La somme vaut \(1+2+2+24=29=n-1\).

(b) Les carrés moyens sont les sommes des carrés divisées par leurs degrés de liberté, et chaque statistique de Fisher rapporte un carré moyen au carré moyen résiduel, \(96/24=4\) :
\[\begin{array}{lcccc}\text{Source}&\text{SC}&\text{ddl}&\text{CM}&F\\\text{A}&40&1&40&10\\\text{B}&60&2&30&7{,}5\\\text{A}\times\text{B}&12&2&6&1{,}5\\\text{Résidus}&96&24&4&\end{array}\]
L'interaction n'est pas significative (\(1{,}5<3{,}40\)). Les effets de la méthode de vente (\(10>4{,}26\)) et de la région (\(7{,}5>3{,}40\)) sont significatifs au niveau de 5 %.

(c) Si l'interaction était significative, l'effet de la méthode de vente dépendrait de la région : parler d'un « effet de la méthode » en général n'aurait guère de sens, et il faudrait comparer les méthodes région par région. Ce n'est que parce que l'interaction n'est pas significative qu'on peut interpréter les effets principaux comme des effets valables pour toutes les régions.""",
   'completing a two-way ANOVA table',
   r"""A two-way ANOVA crosses the sales method, A with \(k_1=2\) levels, and the region, B with \(k_2=3\) levels, with \(m=5\) shops per cell. The sums of squares are 40 for A, 60 for B, 12 for the interaction and 96 for the residuals. The quantiles of order 95 % of the \(\mathcal{F}(1,24)\) and \(\mathcal{F}(2,24)\) distributions are \(4.26\) and \(3.40\).

(a) Compute the degrees of freedom of each source and check that their sum is \(n-1\).

(b) Draw up the ANOVA table and conclude for each effect.

(c) Why is the interaction examined first?""",
   r"""(a) We have \(n=2\times 3\times 5=30\). Factor A has \(k_1-1=1\) degree of freedom, B has \(k_2-1=2\), the interaction \((k_1-1)(k_2-1)=2\), and the residuals \(k_1k_2(m-1)=24\). The sum is \(1+2+2+24=29=n-1\).

(b) The mean squares are the sums of squares divided by their degrees of freedom, and each Fisher statistic divides a mean square by the residual mean square, \(96/24=4\):
\[\begin{array}{lcccc}\text{Source}&\text{SS}&\text{df}&\text{MS}&F\\\text{A}&40&1&40&10\\\text{B}&60&2&30&7.5\\\text{A}\times\text{B}&12&2&6&1.5\\\text{Residuals}&96&24&4&\end{array}\]
The interaction is not significant (\(1.5<3.40\)). The effects of the sales method (\(10>4.26\)) and of the region (\(7.5>3.40\)) are significant at the 5 % level.

(c) If the interaction were significant, the effect of the sales method would depend on the region: speaking of an “effect of the method” in general would make little sense, and the methods would have to be compared region by region. It is only because the interaction is not significant that the main effects can be interpreted as effects valid for all regions.""", 1)

ex('B.3.2p3', 'une interaction ordinale',
   r"""Une expérience croise un entraînement préalable (oui ou non) et la difficulté d'une tâche (facile ou difficile). Les scores moyens valent 80 sans entraînement et 82 avec pour la tâche facile, 50 sans entraînement et 70 avec pour la tâche difficile.

(a) Calculer l'effet de l'entraînement pour chaque tâche, puis son effet moyen.

(b) Calculer la moyenne générale, les effets principaux et les effets d'interaction, en convention de somme nulle.

(c) Représenter les moyennes par case sur un graphique, la difficulté en abscisse et une courbe par modalité de l'entraînement. Comment se traduit l'interaction ? Que conseiller ?""",
   r"""(a) L'entraînement fait gagner 2 points sur la tâche facile et 20 points sur la tâche difficile, soit 11 points en moyenne. Cette moyenne décrit mal chacun des deux cas.

(b) La moyenne générale vaut \((80+82+50+70)/4=70{,}5\). Les moyennes marginales valent 65 sans entraînement et 76 avec, d'où des effets de \(\mp 5{,}5\) ; 81 pour la tâche facile et 60 pour la difficile, d'où des effets de \(\pm 10{,}5\). L'interaction de la case « sans entraînement, tâche facile » vaut \(80-70{,}5+5{,}5-10{,}5=4{,}5\), et les autres valent \(\pm 4{,}5\) par symétrie : \(-4{,}5\) pour « avec, facile », \(-4{,}5\) pour « sans, difficile » et \(+4{,}5\) pour « avec, difficile ».

(c) Les deux courbes descendent de la tâche facile à la tâche difficile, mais celle de l'entraînement descend beaucoup moins : elles ne sont pas parallèles, ce qui traduit l'interaction. Elles ne se croisent pas, puisque l'entraînement aide dans les deux cas : l'interaction est dite ordinale. On conseillera de réserver l'entraînement aux tâches difficiles, où il est efficace ; sur la tâche facile, le gain de 2 points ne justifie sans doute pas son coût.""",
   'an ordinal interaction',
   r"""An experiment crosses prior training (yes or no) and the difficulty of a task (easy or hard). The average scores are 80 without training and 82 with training for the easy task, 50 without training and 70 with training for the hard task.

(a) Compute the effect of training for each task, then its average effect.

(b) Compute the overall mean, the main effects and the interaction effects, with the zero-sum convention.

(c) Represent the cell means on a graph, difficulty on the horizontal axis and one curve per training category. How does the interaction show? What should be advised?""",
   r"""(a) Training brings a gain of 2 points on the easy task and 20 points on the hard task, that is 11 points on average. This average describes each of the two cases poorly.

(b) The overall mean is \((80+82+50+70)/4=70.5\). The marginal means are 65 without training and 76 with, hence effects of \(\mp 5.5\); 81 for the easy task and 60 for the hard one, hence effects of \(\pm 10.5\). The interaction of the cell “without training, easy task” is \(80-70.5+5.5-10.5=4.5\), and the others are \(\pm 4.5\) by symmetry: \(-4.5\) for “with, easy”, \(-4.5\) for “without, hard” and \(+4.5\) for “with, hard”.

(c) Both curves go down from the easy task to the hard task, but the training curve goes down much less: they are not parallel, which expresses the interaction. They do not cross, since training helps in both cases: the interaction is said to be ordinal. The advice is to keep training for hard tasks, where it is effective; on the easy task, the gain of 2 points probably does not justify its cost.""", 2)

# ---------------------------------------------------------------------------------------------- 4 (ACP)
ex('B.4.1', 'une ACP non réduite dominée par une seule variable',
   r"""On décrit des ménages par leur revenu annuel, en euros, de variance \(250~000\), et l'âge de leur chef, en années, de variance 100. La covariance des deux variables vaut \(3~000\).

(a) Calculer le coefficient de corrélation entre le revenu et l'âge.

(b) Une ACP sur les données centrées donne les valeurs propres \(250~036\) et 64. Quelle part de l'inertie le premier axe explique-t-il ? Que représente-t-il ?

(c) Calculer les valeurs propres de l'ACP sur les données centrées réduites, dont la matrice est celle des corrélations. Quelle analyse retenir ?""",
   r"""(a) Le coefficient vaut \(3~000/\sqrt{250~000\times 100}=3~000/(500\times 10)=0{,}6\) : les deux variables sont assez fortement liées.

(b) L'inertie totale est la trace de la matrice de variance, \(250~000+100=250~100\), égale à la somme des valeurs propres. Le premier axe en explique \(250~036/250~100\approx 99{,}97\) %. Il se confond presque avec le revenu : le revenu, mesuré en euros, a une variance 2 500 fois plus grande que l'âge, et il écrase l'analyse. Le résultat ne dit rien de la structure des données, seulement des unités choisies.

(c) La matrice des corrélations vaut \(\begin{pmatrix}1&0{,}6\\0{,}6&1\end{pmatrix}\), dont les valeurs propres sont \(1\pm 0{,}6\), soit \(1{,}6\) et \(0{,}4\). Le premier axe, dirigé selon \((1,1)/\sqrt{2}\), explique 80 % de l'inertie, et il combine à parts égales le revenu et l'âge réduits : il oppose les ménages âgés et aisés aux ménages jeunes et modestes. Lorsque les variables sont exprimées dans des unités différentes, on réduit les données : c'est l'ACP normée qu'il faut retenir.""",
   'an unstandardised PCA dominated by a single variable',
   r"""Households are described by their annual income, in euros, with variance \(250~000\), and the age of their head, in years, with variance 100. The covariance of the two variables is \(3~000\).

(a) Compute the correlation coefficient between income and age.

(b) A PCA on the centred data gives the eigenvalues \(250~036\) and 64. Which share of the inertia does the first axis explain? What does it represent?

(c) Compute the eigenvalues of the PCA on the standardised data, whose matrix is the correlation matrix. Which analysis should be kept?""",
   r"""(a) The coefficient is \(3~000/\sqrt{250~000\times 100}=3~000/(500\times 10)=0.6\): the two variables are fairly strongly related.

(b) The total inertia is the trace of the variance matrix, \(250~000+100=250~100\), equal to the sum of the eigenvalues. The first axis explains \(250~036/250~100\approx 99.97\) % of it. It almost coincides with income: income, measured in euros, has a variance 2,500 times larger than age, and it crushes the analysis. The result says nothing about the structure of the data, only about the chosen units.

(c) The correlation matrix is \(\begin{pmatrix}1&0.6\\0.6&1\end{pmatrix}\), whose eigenvalues are \(1\pm 0.6\), that is \(1.6\) and \(0.4\). The first axis, along \((1,1)/\sqrt{2}\), explains 80 % of the inertia, and it combines in equal parts standardised income and age: it contrasts older, well-off households with young, modest ones. When the variables are expressed in different units, the data are standardised: the normed PCA is the one to keep.""", 1)

ex('B.4.2p1', 'le premier axe de trois variables également corrélées',
   r"""Trois variables centrées réduites ont toutes, deux à deux, une corrélation de \(0{,}8\).

(a) Écrire la matrice des corrélations \(\textbf{R}\) et vérifier que \(\textbf{u}_1=(1,1,1)^T/\sqrt{3}\) est un vecteur propre unitaire. Quelle est la valeur propre associée ?

(b) Sachant que la trace de \(\textbf{R}\) vaut 3, et que les deux autres valeurs propres sont égales, les calculer. Quelle part de l'inertie le premier axe explique-t-il ?

(c) Un individu a pour valeurs centrées réduites \((1;0{,}5;1{,}5)\). Calculer sa coordonnée sur le premier axe et l'interpréter.""",
   r"""(a) La matrice a des 1 sur la diagonale et \(0{,}8\) ailleurs. Chaque ligne de \(\textbf{R}(1,1,1)^T\) vaut \(1+0{,}8+0{,}8=2{,}6\), d'où \(\textbf{R}\textbf{u}_1=2{,}6\,\textbf{u}_1\) : le vecteur, de norme 1, est propre de valeur propre \(2{,}6\). C'est la plus grande, puisque les valeurs propres sont positives et de somme 3, et que les deux autres sont égales.

(b) Les deux autres valeurs propres valent \((3-2{,}6)/2=0{,}2\). Le premier axe explique \(2{,}6/3\approx 86{,}7\) % de l'inertie : les trois variables mesurent presque la même chose, et un seul indicateur les résume.

(c) La coordonnée est le produit scalaire des valeurs de l'individu avec \(\textbf{u}_1\) : \((1+0{,}5+1{,}5)/\sqrt{3}=3/\sqrt{3}\approx 1{,}73\). Le premier axe est, à un facteur près, la moyenne des trois variables réduites : l'individu, au-dessus de la moyenne sur les trois variables, a une forte coordonnée positive. La première composante principale est ici un indice synthétique.""",
   'the first axis of three equally correlated variables',
   r"""Three standardised variables all have, pairwise, a correlation of \(0.8\).

(a) Write the correlation matrix \(\textbf{R}\) and check that \(\textbf{u}_1=(1,1,1)^T/\sqrt{3}\) is a unit eigenvector. What is the associated eigenvalue?

(b) Given that the trace of \(\textbf{R}\) is 3, and that the other two eigenvalues are equal, compute them. Which share of the inertia does the first axis explain?

(c) An individual has standardised values \((1;0.5;1.5)\). Compute its coordinate on the first axis and interpret it.""",
   r"""(a) The matrix has 1 on the diagonal and \(0.8\) elsewhere. Each row of \(\textbf{R}(1,1,1)^T\) equals \(1+0.8+0.8=2.6\), hence \(\textbf{R}\textbf{u}_1=2.6\,\textbf{u}_1\): the vector, of norm 1, is an eigenvector with eigenvalue \(2.6\). It is the largest one, since the eigenvalues are positive and sum to 3, and the other two are equal.

(b) The other two eigenvalues are \((3-2.6)/2=0.2\). The first axis explains \(2.6/3\approx 86.7\) % of the inertia: the three variables measure almost the same thing, and a single indicator sums them up.

(c) The coordinate is the scalar product of the values of the individual with \(\textbf{u}_1\): \((1+0.5+1.5)/\sqrt{3}=3/\sqrt{3}\approx 1.73\). The first axis is, up to a factor, the mean of the three standardised variables: the individual, above the mean on all three variables, has a large positive coordinate. The first principal component is here a composite index.""", 1)

ex('B.4.2p2', 'un deuxième axe porté par une variable isolée',
   r"""Trois variables centrées réduites ont pour matrice des corrélations :
\[\textbf{R}=\begin{pmatrix}1&0{,}6&0\\0{,}6&1&0\\0&0&1\end{pmatrix}\]

(a) Vérifier que \((1,1,0)^T/\sqrt{2}\), \((0,0,1)^T\) et \((1,-1,0)^T/\sqrt{2}\) sont des vecteurs propres, et donner leurs valeurs propres.

(b) Quels sont les deux premiers axes de l'ACP ? Vérifier qu'ils sont orthogonaux, et calculer la part d'inertie expliquée par le premier plan factoriel.

(c) Interpréter le deuxième axe. Pourquoi le deuxième axe est-il cherché orthogonal au premier ?""",
   r"""(a) On a \(\textbf{R}(1,1,0)^T=(1{,}6;\,1{,}6;\,0)^T\), d'où la valeur propre \(1{,}6\) ; \(\textbf{R}(0,0,1)^T=(0,0,1)^T\), d'où la valeur propre 1 ; \(\textbf{R}(1,-1,0)^T=(0{,}4;\,-0{,}4;\,0)^T\), d'où la valeur propre \(0{,}4\). La somme, 3, est bien la trace de \(\textbf{R}\).

(b) Le premier axe est porté par \((1,1,0)^T/\sqrt{2}\), de valeur propre \(1{,}6\), et le deuxième par \((0,0,1)^T\), de valeur propre 1. Leur produit scalaire est nul : ils sont orthogonaux. Le premier plan explique \((1{,}6+1)/3\approx 86{,}7\) % de l'inertie.

(c) Le premier axe résume les deux variables corrélées \(X_1\) et \(X_2\) ; le deuxième est la variable \(X_3\) seule, qui n'est corrélée à aucune autre et apporte une information propre. Le deuxième axe maximise l'inertie restante parmi les directions orthogonales au premier : sans cette contrainte, on retrouverait le premier axe. L'orthogonalité garantit que les composantes principales sont non corrélées, chacune apportant une information que les précédentes ne contiennent pas.""",
   'a second axis carried by an isolated variable',
   r"""Three standardised variables have the correlation matrix:
\[\textbf{R}=\begin{pmatrix}1&0.6&0\\0.6&1&0\\0&0&1\end{pmatrix}\]

(a) Check that \((1,1,0)^T/\sqrt{2}\), \((0,0,1)^T\) and \((1,-1,0)^T/\sqrt{2}\) are eigenvectors, and give their eigenvalues.

(b) What are the first two axes of the PCA? Check that they are orthogonal, and compute the share of inertia explained by the first factor plane.

(c) Interpret the second axis. Why is the second axis sought orthogonal to the first?""",
   r"""(a) We have \(\textbf{R}(1,1,0)^T=(1.6;\,1.6;\,0)^T\), hence the eigenvalue \(1.6\); \(\textbf{R}(0,0,1)^T=(0,0,1)^T\), hence the eigenvalue 1; \(\textbf{R}(1,-1,0)^T=(0.4;\,-0.4;\,0)^T\), hence the eigenvalue \(0.4\). The sum, 3, is indeed the trace of \(\textbf{R}\).

(b) The first axis is carried by \((1,1,0)^T/\sqrt{2}\), with eigenvalue \(1.6\), and the second by \((0,0,1)^T\), with eigenvalue 1. Their scalar product is zero: they are orthogonal. The first plane explains \((1.6+1)/3\approx 86.7\) % of the inertia.

(c) The first axis sums up the two correlated variables \(X_1\) and \(X_2\); the second is the variable \(X_3\) alone, which is correlated with no other and brings information of its own. The second axis maximises the remaining inertia among the directions orthogonal to the first: without this constraint, the first axis would be found again. Orthogonality guarantees that the principal components are uncorrelated, each bringing information that the previous ones do not contain.""", 2)

ex('B.4.2p3', 'combien d’axes retenir',
   r"""Une ACP normée sur six variables donne les valeurs propres \(3\), \(1{,}5\), \(0{,}8\), \(0{,}4\), \(0{,}2\) et \(0{,}1\).

(a) Vérifier leur somme et calculer les parts d'inertie, simples et cumulées.

(b) Combien d'axes retient-on selon le critère de Kaiser ? Selon le critère du coude ? Pour expliquer au moins 85 % de l'inertie ?

(c) Pourquoi le critère de Kaiser retient-il les valeurs propres supérieures à 1 en ACP normée ?""",
   r"""(a) La somme vaut \(3+1{,}5+0{,}8+0{,}4+0{,}2+0{,}1=6\), le nombre de variables, comme pour toute ACP normée. Les parts valent 50 %, 25 %, \(13{,}3\) %, \(6{,}7\) %, \(3{,}3\) % et \(1{,}7\) %, et les parts cumulées 50 %, 75 %, \(88{,}3\) %, 95 %, \(98{,}3\) % et 100 %.

(b) Deux valeurs propres dépassent 1 : le critère de Kaiser retient deux axes. Les valeurs propres chutent nettement jusqu'à la troisième, puis décroissent lentement : le coude se situe après le deuxième ou le troisième axe, selon la lecture. Pour expliquer 85 % de l'inertie, il faut trois axes. Les critères ne sont que des guides : on retient en pratique les axes que l'on sait interpréter.

(c) En ACP normée, chaque variable apporte une inertie de 1. Une valeur propre inférieure à 1 désigne un axe qui résume moins d'information qu'une seule des variables d'origine : il n'apporte aucune synthèse. La valeur 1 est aussi la moyenne des valeurs propres, et le critère retient les axes au-dessus de la moyenne.""",
   'how many axes to keep',
   r"""A normed PCA on six variables gives the eigenvalues \(3\), \(1.5\), \(0.8\), \(0.4\), \(0.2\) and \(0.1\).

(a) Check their sum and compute the shares of inertia, simple and cumulative.

(b) How many axes are kept according to the Kaiser criterion? According to the elbow criterion? To explain at least 85 % of the inertia?

(c) Why does the Kaiser criterion keep the eigenvalues greater than 1 in normed PCA?""",
   r"""(a) The sum is \(3+1.5+0.8+0.4+0.2+0.1=6\), the number of variables, as for any normed PCA. The shares are 50 %, 25 %, \(13.3\) %, \(6.7\) %, \(3.3\) % and \(1.7\) %, and the cumulative shares 50 %, 75 %, \(88.3\) %, 95 %, \(98.3\) % and 100 %.

(b) Two eigenvalues exceed 1: the Kaiser criterion keeps two axes. The eigenvalues drop sharply up to the third, then decrease slowly: the elbow lies after the second or the third axis, depending on the reading. To explain 85 % of the inertia, three axes are needed. The criteria are only guides: in practice, the axes that can be interpreted are kept.

(c) In normed PCA, each variable brings an inertia of 1. An eigenvalue below 1 denotes an axis that sums up less information than a single original variable: it provides no synthesis. The value 1 is also the mean of the eigenvalues, and the criterion keeps the axes above the mean.""", 1)

ex('B.4.3p1', 'corrélations des variables avec la première composante',
   r"""On reprend trois variables centrées réduites deux à deux corrélées à \(0{,}8\). Le premier axe a pour valeur propre \(\lambda_1=2{,}6\) et pour vecteur propre unitaire \(\textbf{u}_1=(1,1,1)^T/\sqrt{3}\).

(a) La corrélation entre la variable \(X_j\) et la première composante principale vaut \(\sqrt{\lambda_1}\,u_{1,j}\). La calculer pour chaque variable.

(b) Calculer la qualité de représentation de chaque variable sur le premier axe, et la somme de ces qualités.

(c) Où les trois variables se placent-elles sur le cercle des corrélations ?""",
   r"""(a) On a \(\sqrt{2{,}6}\approx 1{,}612\) et \(u_{1,j}=1/\sqrt{3}\approx 0{,}577\) pour les trois variables, d'où une corrélation de \(1{,}612\times 0{,}577\approx 0{,}93\) pour chacune.

(b) La qualité de représentation est le carré de la corrélation : \(0{,}93^2\approx 0{,}867\) pour chaque variable. La somme vaut \(3\times 0{,}867=2{,}6=\lambda_1\) : la valeur propre est la somme des carrés des corrélations des variables avec la composante, c'est-à-dire l'inertie du nuage des variables projetée sur l'axe.

(c) Les trois variables sont confondues en un même point, d'abscisse \(0{,}93\), près du cercle : elles sont bien représentées et fortement corrélées entre elles, ce qu'on lit à leur proximité. La faible part restante de chaque variable, \(1-0{,}867\), se répartit sur les axes suivants.""",
   'correlations of the variables with the first component',
   r"""Consider again three standardised variables pairwise correlated at \(0.8\). The first axis has eigenvalue \(\lambda_1=2.6\) and unit eigenvector \(\textbf{u}_1=(1,1,1)^T/\sqrt{3}\).

(a) The correlation between the variable \(X_j\) and the first principal component is \(\sqrt{\lambda_1}\,u_{1,j}\). Compute it for each variable.

(b) Compute the quality of representation of each variable on the first axis, and the sum of these qualities.

(c) Where do the three variables lie on the correlation circle?""",
   r"""(a) We have \(\sqrt{2.6}\approx 1.612\) and \(u_{1,j}=1/\sqrt{3}\approx 0.577\) for the three variables, hence a correlation of \(1.612\times 0.577\approx 0.93\) for each.

(b) The quality of representation is the square of the correlation: \(0.93^2\approx 0.867\) for each variable. The sum is \(3\times 0.867=2.6=\lambda_1\): the eigenvalue is the sum of the squared correlations of the variables with the component, that is the inertia of the cloud of variables projected on the axis.

(c) The three variables coincide at the same point, with abscissa \(0.93\), close to the circle: they are well represented and strongly correlated with one another, which is read from their proximity. The small remaining share of each variable, \(1-0.867\), is spread over the following axes.""", 1)

ex('B.4.3p2', 'le cercle des corrélations d’une variable isolée',
   r"""On reprend trois variables centrées réduites dont la matrice des corrélations est :
\[\textbf{R}=\begin{pmatrix}1&0{,}6&0\\0{,}6&1&0\\0&0&1\end{pmatrix}\]

Ses valeurs propres sont \(1{,}6\), 1 et \(0{,}4\), et les vecteurs propres \((1,1,0)^T/\sqrt{2}\), \((0,0,1)^T\) et \((1,-1,0)^T/\sqrt{2}\).

(a) Calculer les coordonnées de chaque variable sur les trois axes, \(\sqrt{\lambda_k}\,u_{k,j}\).

(b) Vérifier que, pour chaque variable, la somme des carrés des coordonnées vaut 1. Calculer la qualité de représentation de chaque variable sur le premier plan.

(c) Placer les variables sur le cercle des corrélations du premier plan et interpréter.""",
   r"""(a) Pour \(X_1\), on trouve \(\sqrt{1{,}6}/\sqrt{2}\approx 0{,}894\) sur le premier axe, 0 sur le deuxième et \(\sqrt{0{,}4}/\sqrt{2}\approx 0{,}447\) sur le troisième. Pour \(X_2\), on trouve \(0{,}894\), 0 et \(-0{,}447\). Pour \(X_3\), on trouve 0, 1 et 0.

(b) Pour \(X_1\) et \(X_2\), \(0{,}8+0+0{,}2=1\) ; pour \(X_3\), \(0+1+0=1\). Une variable réduite a une variance de 1, entièrement répartie entre les axes. Sur le premier plan, la qualité de représentation vaut \(0{,}8\) pour \(X_1\) et \(X_2\), et 1 pour \(X_3\).

(c) Les variables \(X_1\) et \(X_2\) sont au même point \((0{,}894;\,0)\) du premier plan, sur le premier axe. Elles y sont confondues alors que leur corrélation ne vaut que \(0{,}6\) : leur différence est portée par le troisième axe, hors du plan, et la qualité de représentation de \(0{,}8\) en laisse une part non négligeable hors du plan. La variable \(X_3\) est sur le cercle, au point \((0,1)\), à angle droit des deux autres : elle n'est corrélée à aucune. Seules les variables proches du cercle s'interprètent sûrement à partir des angles.""",
   'the correlation circle of an isolated variable',
   r"""Consider again three standardised variables whose correlation matrix is:
\[\textbf{R}=\begin{pmatrix}1&0.6&0\\0.6&1&0\\0&0&1\end{pmatrix}\]

Its eigenvalues are \(1.6\), 1 and \(0.4\), and eigenvectors \((1,1,0)^T/\sqrt{2}\), \((0,0,1)^T\) and \((1,-1,0)^T/\sqrt{2}\).

(a) Compute the coordinates of each variable on the three axes, \(\sqrt{\lambda_k}\,u_{k,j}\).

(b) Check that, for each variable, the sum of the squared coordinates is 1. Compute the quality of representation of each variable on the first plane.

(c) Place the variables on the correlation circle of the first plane and interpret.""",
   r"""(a) For \(X_1\), this gives \(\sqrt{1.6}/\sqrt{2}\approx 0.894\) on the first axis, 0 on the second and \(\sqrt{0.4}/\sqrt{2}\approx 0.447\) on the third. For \(X_2\), \(0.894\), 0 and \(-0.447\). For \(X_3\), 0, 1 and 0.

(b) For \(X_1\) and \(X_2\), \(0.8+0+0.2=1\); for \(X_3\), \(0+1+0=1\). A standardised variable has a variance of 1, entirely shared among the axes. On the first plane, the quality of representation is \(0.8\) for \(X_1\) and \(X_2\), and 1 for \(X_3\).

(c) The variables \(X_1\) and \(X_2\) are at the same point \((0.894;\,0)\) of the first plane, on the first axis. They coincide there although their correlation is only \(0.6\): their difference is carried by the third axis, outside the plane, and the quality of representation of \(0.8\) leaves a non-negligible share of it outside the plane. The variable \(X_3\) is on the circle, at the point \((0,1)\), at a right angle to the other two: it is correlated with neither. Only the variables close to the circle can be safely interpreted from the angles.""", 2)

ex('B.4.3p3', 'des variables aux individus',
   r"""On reprend la même ACP normée sur trois variables, de valeurs propres \(1{,}6\), 1 et \(0{,}4\), et de vecteurs propres \(\textbf{u}_1=(1,1,0)^T/\sqrt{2}\), \(\textbf{u}_2=(0,0,1)^T\) et \(\textbf{u}_3=(1,-1,0)^T/\sqrt{2}\).

(a) Un individu a pour valeurs centrées réduites \((1,1,-1)\). Calculer ses coordonnées sur les trois axes.

(b) Un second individu a pour valeurs \((1,-1,0)\). Calculer ses coordonnées. Pourquoi est-il mal représenté sur le premier plan ?

(c) Comment le cercle des corrélations aide-t-il à interpréter la position des individus ?""",
   r"""(a) La coordonnée sur l'axe \(k\) est le produit scalaire des valeurs de l'individu avec \(\textbf{u}_k\) : \((1+1)/\sqrt{2}\approx 1{,}41\) sur le premier axe, \(-1\) sur le deuxième et \((1-1)/\sqrt{2}=0\) sur le troisième. L'individu est entièrement représenté dans le premier plan.

(b) Ici, on trouve \((1-1)/\sqrt{2}=0\) sur le premier axe, 0 sur le deuxième et \((1+1)/\sqrt{2}\approx 1{,}41\) sur le troisième. Projeté sur le premier plan, l'individu tombe à l'origine, comme un individu moyen, alors qu'il est éloigné du centre : sa qualité de représentation dans le plan est nulle. Sa particularité, une valeur élevée de \(X_1\) et faible de \(X_2\), est portée par le troisième axe.

(c) Les deux nuages sont liés : un individu se trouve du côté des variables pour lesquelles il prend des valeurs élevées. Le premier individu, à droite sur le premier axe et en bas sur le deuxième, a des valeurs élevées de \(X_1\) et \(X_2\), à droite sur le cercle, et une valeur faible de \(X_3\), en haut sur le cercle. Cette lecture ne vaut que pour les individus et les variables bien représentés dans le plan, ce que le deuxième individu illustre.""",
   'from the variables to the individuals',
   r"""Consider again the same normed PCA on three variables, with eigenvalues \(1.6\), 1 and \(0.4\), and eigenvectors \(\textbf{u}_1=(1,1,0)^T/\sqrt{2}\), \(\textbf{u}_2=(0,0,1)^T\) and \(\textbf{u}_3=(1,-1,0)^T/\sqrt{2}\).

(a) An individual has standardised values \((1,1,-1)\). Compute its coordinates on the three axes.

(b) A second individual has values \((1,-1,0)\). Compute its coordinates. Why is it poorly represented on the first plane?

(c) How does the correlation circle help to interpret the position of the individuals?""",
   r"""(a) The coordinate on axis \(k\) is the scalar product of the values of the individual with \(\textbf{u}_k\): \((1+1)/\sqrt{2}\approx 1.41\) on the first axis, \(-1\) on the second and \((1-1)/\sqrt{2}=0\) on the third. The individual is entirely represented in the first plane.

(b) Here, this gives \((1-1)/\sqrt{2}=0\) on the first axis, 0 on the second and \((1+1)/\sqrt{2}\approx 1.41\) on the third. Projected on the first plane, the individual falls at the origin, like an average individual, whereas it is far from the centre: its quality of representation in the plane is zero. Its peculiarity, a high value of \(X_1\) and a low value of \(X_2\), is carried by the third axis.

(c) The two clouds are linked: an individual lies on the side of the variables for which it takes high values. The first individual, on the right on the first axis and at the bottom on the second, has high values of \(X_1\) and \(X_2\), on the right on the circle, and a low value of \(X_3\), at the top of the circle. This reading only holds for the individuals and variables well represented in the plane, as the second individual illustrates.""", 2)

ex('B.4.4p3', 'lire une ACP sur des indicateurs de pays',
   r"""Une ACP normée porte sur cinq indicateurs de 100 pays : PIB par habitant, espérance de vie, mortalité infantile, taux de chômage et inflation. La première valeur propre vaut \(2{,}44\). Les corrélations des variables avec la première composante valent \(0{,}90\), \(0{,}85\), \(-0{,}88\), \(-0{,}20\) et \(-0{,}30\).

(a) Quelle part de l'inertie le premier axe explique-t-il ? Vérifier que la somme des carrés des corrélations vaut la valeur propre.

(b) Interpréter le premier axe. Quelles variables y sont mal représentées ?

(c) On dispose aussi du continent de chaque pays. Comment l'utiliser sans qu'il influence les axes ?""",
   r"""(a) L'inertie totale vaut 5, le nombre de variables : le premier axe en explique \(2{,}44/5\approx 49\) %. La somme des carrés des corrélations vaut \(0{,}81+0{,}7225+0{,}7744+0{,}04+0{,}09\approx 2{,}44\) : c'est la valeur propre, inertie du nuage des variables projetée sur l'axe.

(b) Le PIB par habitant et l'espérance de vie sont fortement corrélés positivement à l'axe, la mortalité infantile fortement négativement : l'axe oppose les pays développés, à droite, aux pays moins développés, à gauche. C'est un axe de niveau de développement. Le chômage et l'inflation y ont des corrélations faibles, et des qualités de représentation de \(0{,}04\) et \(0{,}09\) : ils ne participent pas à cet axe et seront à chercher sur les suivants.

(c) On le traite en variable qualitative supplémentaire : il ne participe pas au calcul des axes, mais l'on place sur le plan factoriel le barycentre des pays de chaque continent. On voit alors si les continents se distinguent le long de l'axe de développement, sans que leur prise en compte ait modifié cet axe.""",
   'reading a PCA on country indicators',
   r"""A normed PCA deals with five indicators of 100 countries: GDP per capita, life expectancy, infant mortality, unemployment rate and inflation. The first eigenvalue is \(2.44\). The correlations of the variables with the first component are \(0.90\), \(0.85\), \(-0.88\), \(-0.20\) and \(-0.30\).

(a) Which share of the inertia does the first axis explain? Check that the sum of the squared correlations is the eigenvalue.

(b) Interpret the first axis. Which variables are poorly represented on it?

(c) The continent of each country is also available. How can it be used without influencing the axes?""",
   r"""(a) The total inertia is 5, the number of variables: the first axis explains \(2.44/5\approx 49\) % of it. The sum of the squared correlations is \(0.81+0.7225+0.7744+0.04+0.09\approx 2.44\): it is the eigenvalue, the inertia of the cloud of variables projected on the axis.

(b) GDP per capita and life expectancy are strongly positively correlated with the axis, infant mortality strongly negatively: the axis contrasts developed countries, on the right, with less developed countries, on the left. It is an axis of the level of development. Unemployment and inflation have weak correlations with it, and qualities of representation of \(0.04\) and \(0.09\): they do not take part in this axis and should be looked for on the following ones.

(c) It is treated as a supplementary qualitative variable: it does not take part in the computation of the axes, but the barycentre of the countries of each continent is placed on the factor plane. One then sees whether the continents differ along the development axis, without their inclusion having changed this axis.""", 2)

# ---------------------------------------------------------------------------------------------- 5 (AFC), tableau (T)
ex('B.5.1p1', 'marges et fréquences du tableau (T)',
   T_FR + r"""

(a) Écrire le tableau de contingence avec ses marges en ligne et en colonne.

(b) Calculer le tableau des fréquences \(f_{ij}=n_{ij}/n\) et ses marges.

(c) Si l'âge et l'achat en ligne étaient indépendants, combien de jeunes auraient déjà acheté en ligne ? Comparer à l'effectif observé.""",
   r"""(a) Les marges en ligne sont les effectifs des tranches d'âge, 80, 80 et 40 ; les marges en colonne, les effectifs des deux réponses, \(60+40+10=110\) oui et \(20+40+30=90\) non. Le total vaut \(n=200\).

(b) On divise chaque effectif par 200. Les fréquences valent \(0{,}30\) et \(0{,}10\) pour les jeunes, \(0{,}20\) et \(0{,}20\) pour l'âge moyen, \(0{,}05\) et \(0{,}15\) pour les seniors. Les marges en ligne valent \(0{,}4\), \(0{,}4\) et \(0{,}2\), les marges en colonne \(0{,}55\) et \(0{,}45\) ; les unes et les autres sont de somme 1.

(c) Sous l'indépendance, la fréquence d'une case est le produit de ses marges : \(f_{11}=0{,}4\times 0{,}55=0{,}22\), soit \(0{,}22\times 200=44\) jeunes. On en observe 60, soit 16 de plus : les jeunes achètent en ligne plus souvent que l'ensemble des clients. Le test du \(\chi^2\) dira si cet écart, et ceux des autres cases, dépassent ce que le hasard peut produire.""",
   'margins and frequencies of the table (T)',
   T_EN + r"""

(a) Write the contingency table with its row and column margins.

(b) Compute the table of frequencies \(f_{ij}=n_{ij}/n\) and its margins.

(c) If age and online buying were independent, how many young customers would have already bought online? Compare with the observed count.""",
   r"""(a) The row margins are the counts of the age groups, 80, 80 and 40; the column margins, the counts of the two answers, \(60+40+10=110\) yes and \(20+40+30=90\) no. The total is \(n=200\).

(b) Each count is divided by 200. The frequencies are \(0.30\) and \(0.10\) for the young, \(0.20\) and \(0.20\) for middle age, \(0.05\) and \(0.15\) for seniors. The row margins are \(0.4\), \(0.4\) and \(0.2\), the column margins \(0.55\) and \(0.45\); both sum to 1.

(c) Under independence, the frequency of a cell is the product of its margins: \(f_{11}=0.4\times 0.55=0.22\), that is \(0.22\times 200=44\) young customers. Sixty are observed, 16 more: the young buy online more often than all customers. The \(\chi^2\) test will tell whether this gap, and those of the other cells, exceed what chance can produce.""", 1)

ex('B.5.1p2', 'le test du khi-deux sur le tableau (T)',
   T_FR + r""" Le quantile d'ordre 95 % d'une loi du \(\chi^2\) à 2 degrés de liberté vaut \(5{,}99\).

(a) Calculer le tableau des effectifs théoriques sous l'hypothèse d'indépendance.

(b) Calculer la statistique du \(\chi^2\) et son nombre de degrés de liberté. Conclure.

(c) Quelles cases contribuent le plus à la statistique ? Dans quel sens ?""",
   r"""(a) L'effectif théorique d'une case est le produit de ses marges divisé par \(n\). On obtient 44 et 36 pour les jeunes, 44 et 36 pour l'âge moyen, 22 et 18 pour les seniors.

(b) La statistique somme les carrés des écarts divisés par les effectifs théoriques :
\[\chi^2=\dfrac{16^2}{44}+\dfrac{16^2}{36}+\dfrac{4^2}{44}+\dfrac{4^2}{36}+\dfrac{12^2}{22}+\dfrac{12^2}{18}\approx 5{,}82+7{,}11+0{,}36+0{,}44+6{,}55+8\approx 28{,}3\]
Elle a \((3-1)(2-1)=2\) degrés de liberté. Comme \(28{,}3>5{,}99\), on rejette l'indépendance entre l'âge et l'achat en ligne.

(c) Les cases des jeunes et des seniors apportent presque toute la statistique : \(5{,}82+7{,}11\) pour les jeunes, \(6{,}55+8\) pour les seniors, contre \(0{,}80\) pour l'âge moyen. Les jeunes sont plus nombreux qu'attendu à avoir acheté en ligne (60 contre 44), les seniors moins nombreux (10 contre 22) ; les clients d'âge moyen sont proches de l'indépendance.""",
   'the chi-squared test on the table (T)',
   T_EN + r""" The quantile of order 95 % of a \(\chi^2\) distribution with 2 degrees of freedom is \(5.99\).

(a) Compute the table of expected counts under the independence hypothesis.

(b) Compute the \(\chi^2\) statistic and its number of degrees of freedom. Conclude.

(c) Which cells contribute most to the statistic? In which direction?""",
   r"""(a) The expected count of a cell is the product of its margins divided by \(n\). This gives 44 and 36 for the young, 44 and 36 for middle age, 22 and 18 for seniors.

(b) The statistic sums the squared gaps divided by the expected counts:
\[\chi^2=\dfrac{16^2}{44}+\dfrac{16^2}{36}+\dfrac{4^2}{44}+\dfrac{4^2}{36}+\dfrac{12^2}{22}+\dfrac{12^2}{18}\approx 5.82+7.11+0.36+0.44+6.55+8\approx 28.3\]
It has \((3-1)(2-1)=2\) degrees of freedom. Since \(28.3>5.99\), independence between age and online buying is rejected.

(c) The cells of the young and of the seniors provide almost all the statistic: \(5.82+7.11\) for the young, \(6.55+8\) for seniors, against \(0.80\) for middle age. The young are more numerous than expected to have bought online (60 against 44), seniors less numerous (10 against 22); middle-aged customers are close to independence.""", 1)

ex('B.5.1p3', 'intensité de la liaison et taille de l’échantillon',
   T_FR + r""" La statistique du \(\chi^2\) vaut \(28{,}3\).

(a) Calculer le coefficient \(\Phi^2=\chi^2/n\) et le V de Cramér \(\sqrt{\Phi^2/\min(I-1,J-1)}\).

(b) On interroge dix fois plus de clients et l'on obtient exactement les mêmes proportions. Que deviennent \(\chi^2\), \(\Phi^2\) et le V de Cramér ?

(c) Qu'en conclure sur l'usage de la statistique du \(\chi^2\) pour mesurer l'intensité d'une liaison ?""",
   r"""(a) On a \(\Phi^2=28{,}3/200\approx 0{,}141\). Le tableau a \(I=3\) lignes et \(J=2\) colonnes, d'où \(\min(I-1,J-1)=1\) et \(V=\sqrt{0{,}141}\approx 0{,}38\). Le V de Cramér, compris entre 0 et 1, indique une liaison d'intensité moyenne.

(b) Tous les effectifs observés et théoriques sont multipliés par 10 : chaque terme \((n_{ij}-t_{ij})^2/t_{ij}\) est multiplié par 10, et la statistique vaut 283. En revanche, \(\Phi^2=283/2~000\) et le V de Cramér ne changent pas, puisqu'ils ne dépendent que des proportions.

(c) La statistique du \(\chi^2\) croît proportionnellement à \(n\) pour une même liaison : elle mesure la force de la preuve contre l'indépendance, pas l'intensité de la liaison. Sur un très grand échantillon, une liaison insignifiante peut être très significative. On rapporte donc toujours, à côté du test, un indicateur d'intensité qui ne dépend pas de \(n\), comme \(\Phi^2\) ou le V de Cramér. On retrouvera \(\Phi^2\) comme inertie totale du nuage des profils en AFC.""",
   'strength of the association and sample size',
   T_EN + r""" The \(\chi^2\) statistic is \(28.3\).

(a) Compute the coefficient \(\Phi^2=\chi^2/n\) and Cramér's V, \(\sqrt{\Phi^2/\min(I-1,J-1)}\).

(b) Ten times more customers are surveyed and exactly the same proportions are obtained. What become \(\chi^2\), \(\Phi^2\) and Cramér's V?

(c) What can be concluded about the use of the \(\chi^2\) statistic to measure the strength of an association?""",
   r"""(a) We have \(\Phi^2=28.3/200\approx 0.141\). The table has \(I=3\) rows and \(J=2\) columns, hence \(\min(I-1,J-1)=1\) and \(V=\sqrt{0.141}\approx 0.38\). Cramér's V, between 0 and 1, indicates an association of moderate strength.

(b) All observed and expected counts are multiplied by 10: each term \((n_{ij}-t_{ij})^2/t_{ij}\) is multiplied by 10, and the statistic is 283. On the other hand, \(\Phi^2=283/2~000\) and Cramér's V do not change, since they only depend on the proportions.

(c) The \(\chi^2\) statistic grows proportionally to \(n\) for the same association: it measures the strength of the evidence against independence, not the strength of the association. On a very large sample, an insignificant association can be highly significant. Next to the test, an indicator of strength that does not depend on \(n\) is therefore always reported, such as \(\Phi^2\) or Cramér's V. The coefficient \(\Phi^2\) will be found again as the total inertia of the cloud of profiles in CA.""", 1)

ex('B.5.2p1', 'les profils du tableau (T)',
   T_FR + r"""

(a) Calculer les trois profils-lignes et le profil-ligne moyen.

(b) Vérifier que le profil moyen est la moyenne des profils-lignes pondérée par les marges en ligne.

(c) Calculer les deux profils-colonnes. Que décrit chacun des deux types de profils ?""",
   r"""(a) Le profil-ligne divise chaque ligne par son total : \((0{,}75;\,0{,}25)\) pour les jeunes, \((0{,}5;\,0{,}5)\) pour l'âge moyen et \((0{,}25;\,0{,}75)\) pour les seniors. Le profil moyen est la marge en colonne relative, \((110/200;\,90/200)=(0{,}55;\,0{,}45)\).

(b) Les poids des lignes valent \(0{,}4\), \(0{,}4\) et \(0{,}2\). Pour la première composante, \(0{,}4\times 0{,}75+0{,}4\times 0{,}5+0{,}2\times 0{,}25=0{,}3+0{,}2+0{,}05=0{,}55\), et l'on trouve de même \(0{,}45\) pour la seconde. Le profil moyen est le barycentre des profils-lignes.

(c) Les profils-colonnes divisent chaque colonne par son total : pour les acheteurs en ligne, \((60,40,10)/110\approx(0{,}545;\,0{,}364;\,0{,}091)\) ; pour les autres, \((20,40,30)/90\approx(0{,}222;\,0{,}444;\,0{,}333)\). Un profil-ligne décrit le comportement d'une tranche d'âge ; un profil-colonne décrit la composition par âge d'un groupe d'acheteurs. Les acheteurs en ligne sont jeunes à 55 %, alors que les jeunes ne représentent que 40 % de la clientèle.""",
   'the profiles of the table (T)',
   T_EN + r"""

(a) Compute the three row profiles and the average row profile.

(b) Check that the average profile is the mean of the row profiles weighted by the row margins.

(c) Compute the two column profiles. What does each of the two types of profiles describe?""",
   r"""(a) The row profile divides each row by its total: \((0.75;\,0.25)\) for the young, \((0.5;\,0.5)\) for middle age and \((0.25;\,0.75)\) for seniors. The average profile is the relative column margin, \((110/200;\,90/200)=(0.55;\,0.45)\).

(b) The weights of the rows are \(0.4\), \(0.4\) and \(0.2\). For the first component, \(0.4\times 0.75+0.4\times 0.5+0.2\times 0.25=0.3+0.2+0.05=0.55\), and likewise \(0.45\) for the second. The average profile is the barycentre of the row profiles.

(c) The column profiles divide each column by its total: for online buyers, \((60,40,10)/110\approx(0.545;\,0.364;\,0.091)\); for the others, \((20,40,30)/90\approx(0.222;\,0.444;\,0.333)\). A row profile describes the behaviour of an age group; a column profile describes the age composition of a group of buyers. Online buyers are 55 % young, whereas the young only make up 40 % of the customers.""", 1)

ex('B.5.2p2', 'distances du khi-deux entre les tranches d’âge',
   T_FR + r""" Les profils-lignes valent \((0{,}75;\,0{,}25)\), \((0{,}5;\,0{,}5)\) et \((0{,}25;\,0{,}75)\), et le profil moyen \((0{,}55;\,0{,}45)\).

(a) Calculer la distance du \(\chi^2\) au carré entre les profils des jeunes et des seniors, \(\sum_j(p_{1j}-p_{3j})^2/f_{\bullet j}\).

(b) Calculer la distance au carré de chaque profil-ligne au profil moyen.

(c) Comparer la distance de la question (a) à la distance euclidienne usuelle au carré. Pourquoi pondère-t-on par \(1/f_{\bullet j}\) ?""",
   r"""(a) Les écarts valent \(0{,}5\) et \(-0{,}5\), d'où :
\[d^2_{\chi^2}=\dfrac{0{,}5^2}{0{,}55}+\dfrac{0{,}5^2}{0{,}45}\approx 0{,}455+0{,}556\approx 1{,}01\]

(b) Pour les jeunes, les écarts au profil moyen valent \(0{,}2\) et \(-0{,}2\), d'où \(0{,}04/0{,}55+0{,}04/0{,}45\approx 0{,}162\). Pour l'âge moyen, \(0{,}05^2(1/0{,}55+1/0{,}45)\approx 0{,}010\). Pour les seniors, \(0{,}3^2(1/0{,}55+1/0{,}45)\approx 0{,}364\). Les seniors sont les plus éloignés du comportement moyen, les clients d'âge moyen les plus proches.

(c) La distance euclidienne au carré vaut \(0{,}5^2+0{,}5^2=0{,}5\). La distance du \(\chi^2\) divise chaque écart au carré par la fréquence de la colonne : un écart sur une modalité rare compte davantage qu'un même écart sur une modalité fréquente, car il est relativement plus important. Cette pondération rend aussi la distance insensible au regroupement de colonnes de même profil, c'est le principe d'équivalence distributionnelle, et elle relie l'inertie du nuage à la statistique du \(\chi^2\).""",
   'chi-squared distances between the age groups',
   T_EN + r""" The row profiles are \((0.75;\,0.25)\), \((0.5;\,0.5)\) and \((0.25;\,0.75)\), and the average profile \((0.55;\,0.45)\).

(a) Compute the squared \(\chi^2\) distance between the profiles of the young and of seniors, \(\sum_j(p_{1j}-p_{3j})^2/f_{\bullet j}\).

(b) Compute the squared distance of each row profile to the average profile.

(c) Compare the distance of question (a) with the usual squared Euclidean distance. Why weight by \(1/f_{\bullet j}\)?""",
   r"""(a) The gaps are \(0.5\) and \(-0.5\), hence:
\[d^2_{\chi^2}=\dfrac{0.5^2}{0.55}+\dfrac{0.5^2}{0.45}\approx 0.455+0.556\approx 1.01\]

(b) For the young, the gaps to the average profile are \(0.2\) and \(-0.2\), hence \(0.04/0.55+0.04/0.45\approx 0.162\). For middle age, \(0.05^2(1/0.55+1/0.45)\approx 0.010\). For seniors, \(0.3^2(1/0.55+1/0.45)\approx 0.364\). Seniors are the furthest from the average behaviour, middle-aged customers the closest.

(c) The squared Euclidean distance is \(0.5^2+0.5^2=0.5\). The \(\chi^2\) distance divides each squared gap by the frequency of the column: a gap on a rare category counts more than the same gap on a frequent category, because it is relatively larger. This weighting also makes the distance insensitive to merging columns with the same profile, which is the principle of distributional equivalence, and it links the inertia of the cloud to the \(\chi^2\) statistic.""", 1)

ex('B.5.2p3', 'scinder une colonne sans changer les distances',
   T_FR + r""" On distingue maintenant, parmi les clients qui n'ont jamais acheté en ligne, ceux qui ne le souhaitent pas et ceux qui l'envisagent : les jeunes se répartissent en 10 et 10, les clients d'âge moyen en 20 et 20, les seniors en 15 et 15.

(a) Écrire le nouveau tableau à trois colonnes et vérifier que les deux nouvelles colonnes ont le même profil, égal à celui de l'ancienne colonne « non ».

(b) Calculer la nouvelle distance du \(\chi^2\) au carré entre les jeunes et les seniors. Comparer à la valeur \(1{,}01\) obtenue avec deux colonnes.

(c) Énoncer le principe d'équivalence distributionnelle et dire pourquoi il rend l'AFC robuste au choix du découpage des modalités.""",
   r"""(a) Le tableau devient : jeunes 60, 10, 10 ; âge moyen 40, 20, 20 ; seniors 10, 15, 15, avec des marges en colonne de 110, 45 et 45. Les deux nouvelles colonnes ont le profil \((10,20,15)/45\approx(0{,}222;\,0{,}444;\,0{,}333)\), celui de l'ancienne colonne « non ».

(b) Les profils-lignes valent \((0{,}75;\,0{,}125;\,0{,}125)\) pour les jeunes et \((0{,}25;\,0{,}375;\,0{,}375)\) pour les seniors, et les fréquences des colonnes \(0{,}55\), \(0{,}225\) et \(0{,}225\). On obtient :
\[\dfrac{0{,}5^2}{0{,}55}+\dfrac{0{,}25^2}{0{,}225}+\dfrac{0{,}25^2}{0{,}225}\approx 0{,}455+0{,}278+0{,}278\approx 1{,}01\]
La distance est inchangée.

(c) Le principe d'équivalence distributionnelle affirme que regrouper deux colonnes de même profil, ou en scinder une en deux colonnes de même profil, ne modifie pas les distances du \(\chi^2\) entre les lignes, et réciproquement. L'AFC ne dépend donc pas d'un découpage arbitraire des modalités tant que les modalités regroupées se comportent de la même façon. Cette propriété est propre à la distance du \(\chi^2\) : la distance euclidienne usuelle la perdrait.""",
   'splitting a column without changing the distances',
   T_EN + r""" Among the customers who have never bought online, those who do not wish to and those who are considering it are now distinguished: the young split into 10 and 10, middle-aged customers into 20 and 20, seniors into 15 and 15.

(a) Write the new three-column table and check that the two new columns have the same profile, equal to that of the former “no” column.

(b) Compute the new squared \(\chi^2\) distance between the young and seniors. Compare with the value \(1.01\) obtained with two columns.

(c) State the principle of distributional equivalence and say why it makes CA robust to the choice of how categories are split.""",
   r"""(a) The table becomes: young 60, 10, 10; middle age 40, 20, 20; seniors 10, 15, 15, with column margins of 110, 45 and 45. The two new columns have the profile \((10,20,15)/45\approx(0.222;\,0.444;\,0.333)\), that of the former “no” column.

(b) The row profiles are \((0.75;\,0.125;\,0.125)\) for the young and \((0.25;\,0.375;\,0.375)\) for seniors, and the column frequencies \(0.55\), \(0.225\) and \(0.225\). This gives:
\[\dfrac{0.5^2}{0.55}+\dfrac{0.25^2}{0.225}+\dfrac{0.25^2}{0.225}\approx 0.455+0.278+0.278\approx 1.01\]
The distance is unchanged.

(c) The principle of distributional equivalence states that merging two columns with the same profile, or splitting one into two columns with the same profile, does not change the \(\chi^2\) distances between the rows, and conversely. CA therefore does not depend on an arbitrary splitting of the categories as long as the merged categories behave in the same way. This property is specific to the \(\chi^2\) distance: the usual Euclidean distance would lose it.""", 2)

ex('B.5.2p4', 'l’inertie du nuage des profils du tableau (T)',
   T_FR + r""" Les distances du \(\chi^2\) au carré des profils-lignes au profil moyen valent \(0{,}1616\), \(0{,}0101\) et \(0{,}3636\), et la statistique du \(\chi^2\) vaut \(28{,}28\).

(a) Calculer l'inertie du nuage des profils-lignes.

(b) Vérifier qu'elle vaut \(\chi^2/n\).

(c) Quelle part de l'inertie chaque tranche d'âge apporte-t-elle ? Que vaudrait l'inertie si l'âge et l'achat en ligne étaient indépendants ?""",
   r"""(a) L'inertie est la moyenne des distances au carré au barycentre, pondérée par les masses des lignes, \(0{,}4\), \(0{,}4\) et \(0{,}2\) :
\[I=0{,}4\times 0{,}1616+0{,}4\times 0{,}0101+0{,}2\times 0{,}3636\approx 0{,}0646+0{,}0040+0{,}0727\approx 0{,}1414\]

(b) On a \(\chi^2/n=28{,}28/200\approx 0{,}1414\) : l'inertie totale du nuage des profils est le coefficient \(\Phi^2\). L'AFC décompose donc, axe par axe, l'écart à l'indépendance mesuré par le \(\chi^2\).

(c) Les jeunes apportent \(0{,}0646/0{,}1414\approx 46\) % de l'inertie, l'âge moyen 3 % et les seniors 51 %, alors qu'ils ne représentent que 20 % des clients : leur profil, très éloigné du profil moyen, compense leur faible masse. Si les deux variables étaient indépendantes, tous les profils seraient égaux au profil moyen et l'inertie serait nulle.""",
   'the inertia of the cloud of profiles of the table (T)',
   T_EN + r""" The squared \(\chi^2\) distances of the row profiles to the average profile are \(0.1616\), \(0.0101\) and \(0.3636\), and the \(\chi^2\) statistic is \(28.28\).

(a) Compute the inertia of the cloud of row profiles.

(b) Check that it equals \(\chi^2/n\).

(c) Which share of the inertia does each age group bring? What would the inertia be if age and online buying were independent?""",
   r"""(a) The inertia is the mean of the squared distances to the barycentre, weighted by the masses of the rows, \(0.4\), \(0.4\) and \(0.2\):
\[I=0.4\times 0.1616+0.4\times 0.0101+0.2\times 0.3636\approx 0.0646+0.0040+0.0727\approx 0.1414\]

(b) We have \(\chi^2/n=28.28/200\approx 0.1414\): the total inertia of the cloud of profiles is the coefficient \(\Phi^2\). CA therefore breaks down, axis by axis, the departure from independence measured by the \(\chi^2\).

(c) The young bring \(0.0646/0.1414\approx 46\) % of the inertia, middle age 3 % and seniors 51 %, whereas they only make up 20 % of the customers: their profile, very far from the average profile, offsets their small mass. If the two variables were independent, all the profiles would equal the average profile and the inertia would be zero.""", 1)

ex('B.5.3p1', 'l’axe unique de l’AFC du tableau (T)',
   T_FR + r""" L'inertie totale vaut \(0{,}1414\) et les distances au carré des profils-lignes au profil moyen valent \(0{,}1616\), \(0{,}0101\) et \(0{,}3636\).

(a) Combien d'axes non triviaux l'AFC de ce tableau comporte-t-elle ? Quelle est la valeur propre de l'axe ?

(b) Les trois profils-lignes sont alignés. Calculer leurs coordonnées sur l'axe, en orientant l'axe des seniors vers les jeunes.

(c) Vérifier que la moyenne pondérée des coordonnées est nulle et que leur variance pondérée vaut la valeur propre. Interpréter l'axe.""",
   r"""(a) Une AFC d'un tableau à \(I\) lignes et \(J\) colonnes a au plus \(\min(I,J)-1\) axes non triviaux, soit \(\min(3,2)-1=1\). Cet axe porte toute l'inertie : sa valeur propre vaut \(0{,}1414\).

(b) Avec deux colonnes, un profil-ligne est déterminé par sa première composante, et les profils sont sur une droite. La coordonnée d'un profil est, au signe près, la racine de sa distance au carré au profil moyen : \(\sqrt{0{,}1616}\approx 0{,}402\) pour les jeunes, du côté positif, \(-\sqrt{0{,}0101}\approx -0{,}100\) pour l'âge moyen et \(-\sqrt{0{,}3636}\approx -0{,}603\) pour les seniors, du côté opposé.

(c) La moyenne pondérée vaut \(0{,}4\times 0{,}402+0{,}4\times(-0{,}100)+0{,}2\times(-0{,}603)\approx 0{,}161-0{,}040-0{,}121=0\), et la variance pondérée \(0{,}4\times 0{,}1616+0{,}4\times 0{,}0101+0{,}2\times 0{,}3636\approx 0{,}1414\), la valeur propre. L'axe ordonne les tranches d'âge selon leur propension à acheter en ligne, des jeunes aux seniors ; l'âge moyen, proche de l'origine, a un comportement proche de la moyenne.""",
   'the single axis of the CA of the table (T)',
   T_EN + r""" The total inertia is \(0.1414\) and the squared distances of the row profiles to the average profile are \(0.1616\), \(0.0101\) and \(0.3636\).

(a) How many non-trivial axes does the CA of this table have? What is the eigenvalue of the axis?

(b) The three row profiles are aligned. Compute their coordinates on the axis, orienting the axis from seniors towards the young.

(c) Check that the weighted mean of the coordinates is zero and that their weighted variance equals the eigenvalue. Interpret the axis.""",
   r"""(a) A CA of a table with \(I\) rows and \(J\) columns has at most \(\min(I,J)-1\) non-trivial axes, that is \(\min(3,2)-1=1\). This axis carries all the inertia: its eigenvalue is \(0.1414\).

(b) With two columns, a row profile is determined by its first component, and the profiles lie on a line. The coordinate of a profile is, up to the sign, the square root of its squared distance to the average profile: \(\sqrt{0.1616}\approx 0.402\) for the young, on the positive side, \(-\sqrt{0.0101}\approx -0.100\) for middle age and \(-\sqrt{0.3636}\approx -0.603\) for seniors, on the opposite side.

(c) The weighted mean is \(0.4\times 0.402+0.4\times(-0.100)+0.2\times(-0.603)\approx 0.161-0.040-0.121=0\), and the weighted variance \(0.4\times 0.1616+0.4\times 0.0101+0.2\times 0.3636\approx 0.1414\), the eigenvalue. The axis orders the age groups by their propensity to buy online, from the young to seniors; middle age, close to the origin, behaves close to the average.""", 2)

ex('B.5.3p2', 'des lignes aux colonnes par les relations de transition',
   T_FR + r""" L'AFC a un seul axe, de valeur propre \(\lambda=0{,}1414\), sur lequel les tranches d'âge ont pour coordonnées \(0{,}402\), \(-0{,}100\) et \(-0{,}603\). Les profils-colonnes valent \((0{,}545;\,0{,}364;\,0{,}091)\) pour « oui » et \((0{,}222;\,0{,}444;\,0{,}333)\) pour « non ».

(a) Calculer les coordonnées des deux colonnes par la relation de transition \(\varphi_j=\frac{1}{\sqrt{\lambda}}\sum_i\frac{f_{ij}}{f_{\bullet j}}\psi_i\).

(b) Vérifier que la moyenne des coordonnées des colonnes, pondérée par leurs masses \(0{,}55\) et \(0{,}45\), est nulle.

(c) Interpréter la représentation simultanée des lignes et des colonnes sur l'axe.""",
   r"""(a) Pour « oui », la moyenne des coordonnées des lignes pondérée par le profil-colonne vaut \(0{,}545\times 0{,}402+0{,}364\times(-0{,}100)+0{,}091\times(-0{,}603)\approx 0{,}219-0{,}037-0{,}055=0{,}128\). Avec \(\sqrt{0{,}1414}\approx 0{,}376\), on obtient \(\varphi_{\text{oui}}\approx 0{,}128/0{,}376\approx 0{,}340\). Pour « non », \(0{,}222\times 0{,}402+0{,}444\times(-0{,}100)+0{,}333\times(-0{,}603)\approx 0{,}089-0{,}045-0{,}201=-0{,}156\), d'où \(\varphi_{\text{non}}\approx -0{,}416\).

(b) On a \(0{,}55\times 0{,}340+0{,}45\times(-0{,}416)\approx 0{,}187-0{,}187=0\) : le nuage des colonnes est centré, comme celui des lignes.

(c) Une colonne est, à la dilatation \(1/\sqrt{\lambda}\) près, au barycentre des lignes pondérées par son profil, et réciproquement. La modalité « oui » est du côté des jeunes, qui en sont les principaux représentants, et « non » du côté des seniors. Sur l'axe, la proximité d'une ligne et d'une colonne de même côté signale une attraction : les jeunes achètent plus en ligne que la moyenne, les seniors moins. La distance entre un point-ligne et un point-colonne n'a toutefois pas de sens direct, car les deux nuages ne vivent pas dans le même espace.""",
   'from the rows to the columns through the transition formulas',
   T_EN + r""" The CA has a single axis, with eigenvalue \(\lambda=0.1414\), on which the age groups have coordinates \(0.402\), \(-0.100\) and \(-0.603\). The column profiles are \((0.545;\,0.364;\,0.091)\) for “yes” and \((0.222;\,0.444;\,0.333)\) for “no”.

(a) Compute the coordinates of the two columns through the transition formula \(\varphi_j=\frac{1}{\sqrt{\lambda}}\sum_i\frac{f_{ij}}{f_{\bullet j}}\psi_i\).

(b) Check that the mean of the coordinates of the columns, weighted by their masses \(0.55\) and \(0.45\), is zero.

(c) Interpret the simultaneous representation of rows and columns on the axis.""",
   r"""(a) For “yes”, the mean of the row coordinates weighted by the column profile is \(0.545\times 0.402+0.364\times(-0.100)+0.091\times(-0.603)\approx 0.219-0.037-0.055=0.128\). With \(\sqrt{0.1414}\approx 0.376\), this gives \(\varphi_{\text{oui}}\approx 0.128/0.376\approx 0.340\). For “no”, \(0.222\times 0.402+0.444\times(-0.100)+0.333\times(-0.603)\approx 0.089-0.045-0.201=-0.156\), hence \(\varphi_{\text{non}}\approx -0.416\).

(b) We have \(0.55\times 0.340+0.45\times(-0.416)\approx 0.187-0.187=0\): the cloud of columns is centred, like that of the rows.

(c) A column lies, up to the dilation \(1/\sqrt{\lambda}\), at the barycentre of the rows weighted by its profile, and conversely. The category “yes” is on the side of the young, who are its main representatives, and “no” on the side of seniors. On the axis, the proximity of a row and a column on the same side signals an attraction: the young buy online more than average, seniors less. The distance between a row point and a column point nevertheless has no direct meaning, because the two clouds do not live in the same space.""", 2)

ex('B.5.3p3', 'bornes de l’inertie et valeur propre triviale',
   T_FR + r""" L'AFC de ce tableau a une valeur propre non triviale, \(0{,}1414\).

(a) Pourquoi toute valeur propre d'une AFC est-elle comprise entre 0 et 1 ? Quelle est l'inertie totale maximale pour un tableau à 3 lignes et 2 colonnes ?

(b) Construire un tableau de mêmes marges en colonne (110 oui, 90 non) pour lequel l'inertie serait maximale avec trois tranches d'âge. Que vaudrait la valeur propre ?

(c) Qu'est-ce que la valeur propre triviale, et pourquoi l'écarte-t-on ?""",
   r"""(a) Une valeur propre d'AFC est le carré d'une corrélation entre une variable construite sur les lignes et une variable construite sur les colonnes, la corrélation canonique : elle est donc comprise entre 0 et 1. L'inertie totale, somme des valeurs propres non triviales, est au plus \(\min(I,J)-1=1\) ici. Le tableau (T), avec \(0{,}14\), est loin de ce maximum.

(b) La valeur propre vaut 1 lorsque la réponse est entièrement déterminée par la tranche d'âge : chaque ligne n'a d'effectif que dans une colonne. Par exemple, 70 jeunes et 40 clients d'âge moyen qui ont tous acheté en ligne, et 90 seniors dont aucun ne l'a fait, donnent les marges en colonne voulues. Les profils-lignes valent alors \((1;\,0)\) ou \((0;\,1)\), l'inertie atteint son maximum, 1, et la valeur propre vaut 1. Les deux premières tranches d'âge, de même profil, se confondent sur l'axe.

(c) La valeur propre triviale vaut 1 et correspond au vecteur des marges : elle traduit seulement le fait que les profils sont de somme 1, et non une liaison entre les variables. Elle ne porte aucune information sur l'écart à l'indépendance, et l'on ne la retient pas ; les logiciels l'omettent d'ailleurs.""",
   'bounds on the inertia and the trivial eigenvalue',
   T_EN + r""" The CA of this table has one non-trivial eigenvalue, \(0.1414\).

(a) Why does any eigenvalue of a CA lie between 0 and 1? What is the maximum total inertia for a table with 3 rows and 2 columns?

(b) Build a table with the same column margins (110 yes, 90 no) for which the inertia would be maximal with three age groups. What would the eigenvalue be?

(c) What is the trivial eigenvalue, and why is it discarded?""",
   r"""(a) A CA eigenvalue is the square of a correlation between a variable built on the rows and a variable built on the columns, the canonical correlation: it therefore lies between 0 and 1. The total inertia, the sum of the non-trivial eigenvalues, is at most \(\min(I,J)-1=1\) here. The table (T), with \(0.14\), is far from this maximum.

(b) The eigenvalue equals 1 when the answer is entirely determined by the age group: each row only has counts in one column. For instance, 70 young customers and 40 middle-aged customers who have all bought online, and 90 seniors none of whom has, give the required column margins. The row profiles are then \((1;\,0)\) or \((0;\,1)\), the inertia reaches its maximum, 1, and the eigenvalue equals 1. The first two age groups, with the same profile, coincide on the axis.

(c) The trivial eigenvalue equals 1 and corresponds to the vector of margins: it only expresses the fact that the profiles sum to 1, and not an association between the variables. It carries no information on the departure from independence, and it is not kept; software omits it anyway.""", 3)

ex('B.5.4p1', 'contributions et qualités de représentation sur le tableau (T)',
   T_FR + r""" L'AFC a un seul axe, de valeur propre \(\lambda=0{,}1414\) ; les tranches d'âge, de masses \(0{,}4\), \(0{,}4\) et \(0{,}2\), y ont pour coordonnées \(0{,}402\), \(-0{,}100\) et \(-0{,}603\), et leurs distances au carré au profil moyen valent \(0{,}1616\), \(0{,}0101\) et \(0{,}3636\).

(a) Calculer la contribution de chaque tranche d'âge à l'axe, \(f_{i\bullet}\psi_i^2/\lambda\). Quelles tranches dépassent le seuil moyen \(1/I\) ?

(b) Calculer la qualité de représentation \(\psi_i^2/d_i^2\) de chaque tranche. Pourquoi vaut-elle 1 ?

(c) La tranche d'âge moyen a une contribution très faible. Est-elle pour autant mal représentée ? Que signifie sa position ?""",
   r"""(a) On trouve \(0{,}4\times 0{,}1616/0{,}1414\approx 46\) % pour les jeunes, \(0{,}4\times 0{,}0101/0{,}1414\approx 3\) % pour l'âge moyen et \(0{,}2\times 0{,}3636/0{,}1414\approx 51\) % pour les seniors ; la somme vaut 100 %. Le seuil vaut \(1/3\approx 33\) % : les jeunes et les seniors construisent l'axe.

(b) On trouve \(0{,}1616/0{,}1616=1\), et de même pour les deux autres : avec un seul axe, chaque profil est entièrement sur l'axe, et sa projection ne perd rien de sa distance au centre.

(c) Non : la tranche d'âge moyen est parfaitement représentée, mais elle contribue peu parce qu'elle est proche du centre, c'est-à-dire du comportement moyen. Contribution et qualité de représentation répondent à deux questions distinctes : la contribution dit quels points construisent l'axe, la qualité dit quels points l'axe représente fidèlement. On interprète l'axe avec les points qui contribuent fortement, et l'on commente la position de tous les points bien représentés.""",
   'contributions and qualities of representation on the table (T)',
   T_EN + r""" The CA has a single axis, with eigenvalue \(\lambda=0.1414\); the age groups, with masses \(0.4\), \(0.4\) and \(0.2\), have coordinates \(0.402\), \(-0.100\) and \(-0.603\) on it, and their squared distances to the average profile are \(0.1616\), \(0.0101\) and \(0.3636\).

(a) Compute the contribution of each age group to the axis, \(f_{i\bullet}\psi_i^2/\lambda\). Which groups exceed the average threshold \(1/I\)?

(b) Compute the quality of representation \(\psi_i^2/d_i^2\) of each group. Why does it equal 1?

(c) The middle-age group has a very small contribution. Is it therefore poorly represented? What does its position mean?""",
   r"""(a) This gives \(0.4\times 0.1616/0.1414\approx 46\) % for the young, \(0.4\times 0.0101/0.1414\approx 3\) % for middle age and \(0.2\times 0.3636/0.1414\approx 51\) % for seniors; the sum is 100 %. The threshold is \(1/3\approx 33\) %: the young and seniors build the axis.

(b) This gives \(0.1616/0.1616=1\), and likewise for the other two: with a single axis, each profile lies entirely on the axis, and its projection loses nothing of its distance to the centre.

(c) No: the middle-age group is perfectly represented, but it contributes little because it is close to the centre, that is to the average behaviour. Contribution and quality of representation answer two different questions: the contribution says which points build the axis, the quality says which points the axis represents faithfully. The axis is interpreted with the points that contribute strongly, and the position of all the well-represented points is commented on.""", 1)

ex('B.5.4p2', 'projeter une tranche d’âge supplémentaire',
   T_FR + r""" Sur l'unique axe de l'AFC, de valeur propre \(\lambda=0{,}1414\), les colonnes « oui » et « non » ont pour coordonnées \(0{,}340\) et \(-0{,}416\). On dispose aussi de 30 clients retraités, non pris en compte dans l'analyse, dont 15 ont acheté en ligne.

(a) Calculer la coordonnée de la ligne supplémentaire « retraités » par la relation de transition \(\psi_s=\frac{1}{\sqrt{\lambda}}\sum_jp_{sj}\varphi_j\), où \(p_{sj}\) est son profil.

(b) Comparer à la coordonnée de la tranche d'âge moyen, \(-0{,}100\). Pourquoi sont-elles égales ?

(c) Pourquoi traiter cette catégorie en supplémentaire plutôt que l'ajouter au tableau ? Citer un piège d'interprétation de la représentation simultanée.""",
   r"""(a) Le profil des retraités vaut \((0{,}5;\,0{,}5)\). On obtient :
\[\psi_s=\dfrac{0{,}5\times 0{,}340+0{,}5\times(-0{,}416)}{\sqrt{0{,}1414}}=\dfrac{-0{,}038}{0{,}376}\approx -0{,}100\]

(b) La coordonnée est celle de l'âge moyen, dont le profil est aussi \((0{,}5;\,0{,}5)\) : la position d'une ligne ne dépend que de son profil, pas de son effectif. Les retraités se comportent comme les clients d'âge moyen.

(c) Une ligne supplémentaire est placée sur les axes sans participer à leur calcul : elle aide à les interpréter sans les modifier. C'est utile pour une catégorie d'effectif faible, qui ne doit pas peser sur l'analyse, ou d'une autre nature que les lignes actives, par exemple d'une autre enquête. Un piège classique consiste à lire la distance entre un point-ligne et un point-colonne comme une proximité : seules les positions relatives par rapport à l'origine et aux axes s'interprètent, car les deux nuages ne sont pas dans le même espace.""",
   'projecting a supplementary age group',
   T_EN + r""" On the single axis of the CA, with eigenvalue \(\lambda=0.1414\), the columns “yes” and “no” have coordinates \(0.340\) and \(-0.416\). There are also 30 retired customers, not taken into account in the analysis, 15 of whom have bought online.

(a) Compute the coordinate of the supplementary row “retired” through the transition formula \(\psi_s=\frac{1}{\sqrt{\lambda}}\sum_jp_{sj}\varphi_j\), where \(p_{sj}\) is its profile.

(b) Compare with the coordinate of the middle-age group, \(-0.100\). Why are they equal?

(c) Why treat this category as supplementary rather than add it to the table? Mention a pitfall in interpreting the simultaneous representation.""",
   r"""(a) The profile of the retired is \((0.5;\,0.5)\). This gives:
\[\psi_s=\dfrac{0.5\times 0.340+0.5\times(-0.416)}{\sqrt{0.1414}}=\dfrac{-0.038}{0.376}\approx -0.100\]

(b) The coordinate is that of middle age, whose profile is also \((0.5;\,0.5)\): the position of a row only depends on its profile, not on its count. The retired behave like middle-aged customers.

(c) A supplementary row is placed on the axes without taking part in their computation: it helps to interpret them without changing them. This is useful for a category with a small count, which should not weigh on the analysis, or of a different nature from the active rows, for instance from another survey. A classic pitfall is to read the distance between a row point and a column point as a proximity: only the relative positions with respect to the origin and the axes can be interpreted, because the two clouds are not in the same space.""", 2)

ex('B.5.4p3', 'lire une AFC à deux axes',
   r"""Une AFC croise la catégorie socioprofessionnelle de 1 000 personnes (cinq modalités) et leur loisir principal (quatre modalités). Les valeurs propres non triviales valent \(0{,}12\), \(0{,}02\) et \(0{,}004\).

(a) Combien de valeurs propres non triviales attendait-on ? Calculer l'inertie totale, la statistique du \(\chi^2\) et les parts d'inertie des axes.

(b) Sur le premier axe, les cadres et les ouvriers ont des contributions de 40 % et 35 %, et des coordonnées de signes opposés ; les loisirs « culture » et « bricolage » ont des contributions de 45 % et 38 %, aussi de signes opposés. Interpréter l'axe.

(c) Qu'apporte l'AFC par rapport au seul test du \(\chi^2\) ?""",
   r"""(a) On attend au plus \(\min(5,4)-1=3\) valeurs propres non triviales : c'est le cas. L'inertie totale vaut \(0{,}12+0{,}02+0{,}004=0{,}144\), d'où \(\chi^2=n\times 0{,}144=144\). Les parts valent \(0{,}12/0{,}144\approx 83\) %, \(14\) % et 3 %.

(b) Le premier axe, qui résume l'essentiel de la liaison, oppose les cadres aux ouvriers et, du même côté respectivement, les loisirs culturels au bricolage : il traduit un gradient social des loisirs, les cadres pratiquant davantage les loisirs culturels et les ouvriers le bricolage que la moyenne. Les autres modalités, de faibles contributions, ne servent pas à nommer l'axe ; on commente leur position si elles sont bien représentées.

(c) Le test du \(\chi^2\) dit seulement que la catégorie socioprofessionnelle et le loisir ne sont pas indépendants. L'AFC décrit la forme de cette dépendance : quelles modalités s'attirent ou se repoussent, selon combien de dimensions, et avec quelle importance relative. Elle résume ici en un axe principal un tableau de vingt cases, sans hypothèse de modèle, et fournit des coordonnées utilisables pour une classification.""",
   'reading a CA with two axes',
   r"""A CA crosses the socio-professional category of 1,000 people (five categories) and their main leisure activity (four categories). The non-trivial eigenvalues are \(0.12\), \(0.02\) and \(0.004\).

(a) How many non-trivial eigenvalues were expected? Compute the total inertia, the \(\chi^2\) statistic and the shares of inertia of the axes.

(b) On the first axis, managers and manual workers have contributions of 40 % and 35 %, and coordinates of opposite signs; the activities “culture” and “do-it-yourself” have contributions of 45 % and 38 %, also of opposite signs. Interpret the axis.

(c) What does CA bring compared with the \(\chi^2\) test alone?""",
   r"""(a) At most \(\min(5,4)-1=3\) non-trivial eigenvalues are expected: this is the case. The total inertia is \(0.12+0.02+0.004=0.144\), hence \(\chi^2=n\times 0.144=144\). The shares are \(0.12/0.144\approx 83\) %, \(14\) % and 3 %.

(b) The first axis, which sums up most of the association, contrasts managers with manual workers and, on the same side respectively, cultural activities with do-it-yourself: it expresses a social gradient in leisure, managers engaging in cultural activities and workers in do-it-yourself more than average. The other categories, with small contributions, are not used to name the axis; their position is commented on if they are well represented.

(c) The \(\chi^2\) test only says that socio-professional category and leisure are not independent. CA describes the shape of this dependence: which categories attract or repel each other, along how many dimensions, and with what relative importance. Here it sums up a twenty-cell table in one main axis, with no model assumption, and provides coordinates that can be used for a clustering.""", 1)
