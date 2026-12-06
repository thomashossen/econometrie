"""Second exercice corrigé des pages du chapitre 2 d'économétrie (décembre 2026). Le jeu de données (E) sert de
fil rouge : cinq magasins, X dépenses mensuelles de publicité en milliers d'euros, Y ventes mensuelles en dizaines
de milliers d'euros, X = (2, 4, 6, 8, 10) et Y = (4, 10, 16, 12, 18) ; on trouve a = 3, b = 1,5, SCR = 30,
R² = 0,75 et une variance estimée des perturbations égale à 10."""
from exos_denses import ex

E_FR = (r"On considère le jeu de données (E) : dans cinq magasins, \(X_i\) désigne les dépenses mensuelles de publicité, "
        r"en milliers d'euros, et \(Y_i\) les ventes mensuelles, en dizaines de milliers d'euros, avec "
        r"\(\textbf{X}=(2,4,6,8,10)\) et \(\textbf{Y}=(4,10,16,12,18)\). On étudie le modèle \(Y_i=a+bX_i+u_i\) "
        r"sous les hypothèses de Gauss-Markov.")
E_EN = (r"Consider the data set (E): in five shops, \(X_i\) denotes the monthly advertising expenditure, in thousands "
        r"of euros, and \(Y_i\) the monthly sales, in tens of thousands of euros, with \(\textbf{X}=(2,4,6,8,10)\) and "
        r"\(\textbf{Y}=(4,10,16,12,18)\). The model \(Y_i=a+bX_i+u_i\) is studied under the Gauss-Markov assumptions.")

# ---------------------------------------------------------------------------------------------- 2.1.1
ex('2.1.1', 'lire un modèle en logarithme du salaire',
   r"""On estime, sur des salariés, le modèle \(\ln(Y_i)=a+bX_i+u_i\), où \(Y_i\) est le salaire horaire en euros et \(X_i\) le nombre d'années d'études. On obtient \(\widehat{a}=1{,}6\) et \(\widehat{b}=0{,}08\).

(a) Pourquoi un modèle en logarithme du salaire est-il souvent préféré au modèle \(Y_i=a+bX_i+u_i\) ?

(b) Interpréter \(\widehat{b}\), d'abord de manière approchée, puis de manière exacte.

(c) Calculer le salaire horaire prédit pour 12 et pour 16 années d'études, puis l'écart relatif entre les deux.""",
   r"""(a) Dans le modèle en niveau, chaque année d'études ajoute le même nombre d'euros au salaire, quel que soit le niveau déjà atteint. Les données montrent plutôt des écarts de salaire qui grandissent avec le niveau d'études : une année supplémentaire augmente le salaire d'un pourcentage à peu près constant. Le modèle log-niveau traduit précisément cet effet proportionnel. Il atténue en outre l'asymétrie de la distribution des salaires, très étalée vers la droite.

(b) Ici, une année d'études supplémentaire augmente \(\ln(Y)\) de \(0{,}08\). Une petite variation du logarithme est approximativement une variation relative : une année d'études supplémentaire est associée à un salaire plus élevé d'environ 8 %. De manière exacte, le salaire est multiplié par \(e^{0{,}08}\approx 1{,}083\), soit une hausse de \(8{,}3\) %. L'approximation est bonne parce que \(0{,}08\) est petit devant 1.

(c) On prend l'exponentielle de la valeur prédite du logarithme. Pour 12 années d'études, on trouve \(e^{1{,}6+0{,}08\times 12}=e^{2{,}56}\approx 12{,}94\) euros ; pour 16 années, \(e^{1{,}6+0{,}08\times 16}=e^{2{,}88}\approx 17{,}81\) euros. Le rapport des deux salaires vaut \(e^{0{,}08\times 4}=e^{0{,}32}\approx 1{,}377\) : quatre années d'études de plus sont associées à un salaire plus élevé de \(37{,}7\) %, et non de \(4\times 8=32\) %, car les hausses de \(8{,}3\) % se composent d'une année sur l'autre.""",
   'reading a model in the logarithm of the wage',
   r"""The model \(\ln(Y_i)=a+bX_i+u_i\) is estimated on employees, where \(Y_i\) is the hourly wage in euros and \(X_i\) the number of years of education. The estimates are \(\widehat{a}=1.6\) and \(\widehat{b}=0.08\).

(a) Why is a model in the logarithm of the wage often preferred to the model \(Y_i=a+bX_i+u_i\)?

(b) Interpret \(\widehat{b}\), first approximately, then exactly.

(c) Compute the predicted hourly wage for 12 and for 16 years of education, then the relative gap between the two.""",
   r"""(a) In the level model, each year of education adds the same number of euros to the wage, whatever the level already reached. The data rather show wage gaps that widen with the level of education: an additional year raises the wage by a roughly constant percentage. The log-level model expresses exactly this proportional effect. It also reduces the skewness of the wage distribution, which is strongly stretched to the right.

(b) Here, an additional year of education raises \(\ln(Y)\) by \(0.08\). A small change in the logarithm is approximately a relative change: an additional year of education is associated with a wage about 8 % higher. Exactly, the wage is multiplied by \(e^{0.08}\approx 1.083\), that is a rise of \(8.3\) %. The approximation is good because \(0.08\) is small compared with 1.

(c) The exponential of the predicted value of the logarithm is taken. For 12 years of education, this gives \(e^{1.6+0.08\times 12}=e^{2.56}\approx 12.94\) euros; for 16 years, \(e^{1.6+0.08\times 16}=e^{2.88}\approx 17.81\) euros. The ratio of the two wages is \(e^{0.08\times 4}=e^{0.32}\approx 1.377\): four more years of education are associated with a wage \(37.7\) % higher, and not \(4\times 8=32\) %, because the rises of \(8.3\) % compound from one year to the next.""", 1)

# ---------------------------------------------------------------------------------------------- 2.1.2
ex('2.1.2', 'comparer trois droites d’ajustement',
   r"""Un nuage compte quatre points : \((0,1)\), \((1,3)\), \((2,2)\) et \((3,4)\). On compare trois droites : \(D_1\) d'équation \(y=1+x\), \(D_2\) d'équation \(y=1{,}5+0{,}8x\) et \(D_3\) d'équation \(y=1{,}3+0{,}8x\).

(a) Pour \(D_1\) et \(D_2\), calculer les écarts entre les observations et la droite, leur somme et la somme de leurs carrés.

(b) Laquelle de ces deux droites le critère des moindres carrés préfère-t-il ? Pourquoi le critère « somme des écarts nulle » ne suffit-il pas à choisir une droite ?

(c) Faire les mêmes calculs pour \(D_3\). Que constate-t-on ?""",
   r"""(a) L'écart d'une observation est la différence entre son ordonnée et celle de la droite au même \(x\). Pour \(D_1\), les ordonnées de la droite valent 1, 2, 3 et 4, d'où les écarts \(0\), \(1\), \(-1\) et \(0\) : leur somme est nulle, et la somme de leurs carrés vaut \(0+1+1+0=2\). Pour \(D_2\), les ordonnées valent \(1{,}5\), \(2{,}3\), \(3{,}1\) et \(3{,}9\), d'où les écarts \(-0{,}5\), \(0{,}7\), \(-1{,}1\) et \(0{,}1\) : leur somme vaut \(-0{,}8\), et la somme de leurs carrés \(0{,}25+0{,}49+1{,}21+0{,}01=1{,}96\).

(b) Le critère des moindres carrés préfère \(D_2\), dont la somme des carrés des écarts est la plus petite (\(1{,}96<2\)), bien que ses écarts ne se compensent pas. La somme des écarts est nulle pour toute droite qui passe par le point moyen du nuage, ici \((1{,}5;2{,}5)\) : c'est le cas de \(D_1\), puisque \(1+1{,}5=2{,}5\), mais aussi d'une infinité d'autres droites de pentes quelconques. Ce critère ne détermine donc pas une droite.

(c) Pour \(D_3\), les ordonnées valent \(1{,}3\), \(2{,}1\), \(2{,}9\) et \(3{,}7\), d'où les écarts \(-0{,}3\), \(0{,}9\), \(-0{,}9\) et \(0{,}3\). Leur somme est nulle, car \(D_3\) passe par le point moyen (\(1{,}3+0{,}8\times 1{,}5=2{,}5\)), et la somme de leurs carrés vaut \(0{,}09+0{,}81+0{,}81+0{,}09=1{,}8\), plus petite que pour \(D_1\) et \(D_2\). On verra à la page suivante que \(D_3\) est la droite des moindres carrés : parmi toutes les droites, elle minimise la somme des carrés des écarts, et cette droite passe toujours par le point moyen.""",
   'comparing three fitted lines',
   r"""A scatter plot has four points: \((0,1)\), \((1,3)\), \((2,2)\) and \((3,4)\). Three lines are compared: \(D_1\) with equation \(y=1+x\), \(D_2\) with equation \(y=1.5+0.8x\) and \(D_3\) with equation \(y=1.3+0.8x\).

(a) For \(D_1\) and \(D_2\), compute the deviations between the observations and the line, their sum and the sum of their squares.

(b) Which of these two lines does the least squares criterion prefer? Why is the criterion “zero sum of deviations” not enough to choose a line?

(c) Do the same computations for \(D_3\). What do you notice?""",
   r"""(a) The deviation of an observation is the difference between its ordinate and that of the line at the same \(x\). For \(D_1\), the ordinates of the line are 1, 2, 3 and 4, hence the deviations \(0\), \(1\), \(-1\) and \(0\): their sum is zero, and the sum of their squares is \(0+1+1+0=2\). For \(D_2\), the ordinates are \(1.5\), \(2.3\), \(3.1\) and \(3.9\), hence the deviations \(-0.5\), \(0.7\), \(-1.1\) and \(0.1\): their sum is \(-0.8\), and the sum of their squares \(0.25+0.49+1.21+0.01=1.96\).

(b) The least squares criterion prefers \(D_2\), whose sum of squared deviations is the smallest (\(1.96<2\)), although its deviations do not offset each other. The sum of the deviations is zero for any line going through the mean point of the cloud, here \((1.5;2.5)\): this is the case of \(D_1\), since \(1+1.5=2.5\), but also of infinitely many other lines with any slope. This criterion therefore does not determine a line.

(c) For \(D_3\), the ordinates are \(1.3\), \(2.1\), \(2.9\) and \(3.7\), hence the deviations \(-0.3\), \(0.9\), \(-0.9\) and \(0.3\). Their sum is zero, because \(D_3\) goes through the mean point (\(1.3+0.8\times 1.5=2.5\)), and the sum of their squares is \(0.09+0.81+0.81+0.09=1.8\), smaller than for \(D_1\) and \(D_2\). The next page shows that \(D_3\) is the least squares line: among all lines, it minimises the sum of squared deviations, and this line always goes through the mean point.""", 1)

# ---------------------------------------------------------------------------------------------- 2.1.3
ex('2.1.3', 'une erreur systématique de mesure',
   r"""On étudie la consommation \(C_i\) de ménages en fonction de leur revenu \(R_i\), en euros, par le modèle \(C_i=a+bR_i+u_i\). Les dépenses sont relevées par un questionnaire qui oublie certaines petites dépenses : en moyenne, la consommation déclarée est inférieure de 50 euros à la consommation réelle, si bien que \(\mathbb{E}[u_i]=-50\).

(a) Réécrire le modèle avec une perturbation d'espérance nulle. Qu'estiment alors les moindres carrés ?

(b) On suppose maintenant que l'oubli est proportionnel au revenu : \(\mathbb{E}[u_i]=-0{,}02R_i\). Réécrire le modèle de la même manière. Quel coefficient est affecté ?

(c) Lequel des deux cas est le plus gênant pour qui veut mesurer la propension marginale à consommer ?""",
   r"""(a) On pose \(v_i:=u_i+50\), qui est d'espérance nulle. En remplaçant \(u_i\) par \(v_i-50\), on obtient :
\[C_i=(a-50)+bR_i+v_i\]
Ce modèle vérifie l'hypothèse d'absence d'erreur en moyenne, avec la constante \(a-50\) et la même pente \(b\). Les moindres carrés estiment donc sans biais \(a-50\) et \(b\) : l'erreur systématique est absorbée par la constante, et la pente n'est pas touchée. C'est pourquoi l'hypothèse \(\mathbb{E}[u_i]=0\) ne restreint pas le modèle lorsqu'il contient une constante.

(b) Ici, on pose \(v_i:=u_i+0{,}02R_i\), d'espérance nulle. En remplaçant \(u_i\) par \(v_i-0{,}02R_i\), on obtient :
\[C_i=a+(b-0{,}02)R_i+v_i\]
C'est cette fois la pente qui est modifiée : les moindres carrés estiment \(b-0{,}02\) au lieu de \(b\).

(c) La propension marginale à consommer est la pente \(b\). Dans le premier cas, elle est estimée sans biais ; dans le second, elle est sous-estimée de \(0{,}02\), soit 2 centimes par euro de revenu supplémentaire. Une erreur moyenne constante est donc inoffensive pour la pente, alors qu'une erreur moyenne qui dépend du régresseur la biaise. L'hypothèse réellement exigeante est que l'espérance de la perturbation ne dépende pas du régresseur.""",
   'a systematic measurement error',
   r"""The consumption \(C_i\) of households is studied as a function of their income \(R_i\), in euros, through the model \(C_i=a+bR_i+u_i\). Expenditures are recorded by a questionnaire that forgets some small expenses: on average, the declared consumption is 50 euros lower than the actual consumption, so that \(\mathbb{E}[u_i]=-50\).

(a) Rewrite the model with a disturbance of zero mean. What do least squares then estimate?

(b) Now assume that the omission is proportional to income: \(\mathbb{E}[u_i]=-0.02R_i\). Rewrite the model in the same way. Which coefficient is affected?

(c) Which of the two cases is the more troublesome for someone who wants to measure the marginal propensity to consume?""",
   r"""(a) Let \(v_i:=u_i+50\), which has zero mean. Replacing \(u_i\) by \(v_i-50\) gives:
\[C_i=(a-50)+bR_i+v_i\]
This model satisfies the assumption of no error on average, with the constant \(a-50\) and the same slope \(b\). Least squares therefore estimate \(a-50\) and \(b\) without bias: the systematic error is absorbed by the constant, and the slope is not affected. This is why the assumption \(\mathbb{E}[u_i]=0\) does not restrict the model when it contains a constant.

(b) Here, let \(v_i:=u_i+0.02R_i\), with zero mean. Replacing \(u_i\) by \(v_i-0.02R_i\) gives:
\[C_i=a+(b-0.02)R_i+v_i\]
This time the slope is modified: least squares estimate \(b-0.02\) instead of \(b\).

(c) The marginal propensity to consume is the slope \(b\). In the first case, it is estimated without bias; in the second, it is underestimated by \(0.02\), that is 2 cents per additional euro of income. A constant mean error is therefore harmless for the slope, whereas a mean error that depends on the regressor biases it. The truly demanding assumption is that the expectation of the disturbance does not depend on the regressor.""", 2)

# ---------------------------------------------------------------------------------------------- 2.1.3b
ex('2.1.3b', 'un choc qui dure deux mois',
   r"""On régresse les ventes mensuelles d'une enseigne sur ses dépenses de publicité. Un événement imprévu, comme une grève ou une promotion d'un concurrent, affecte les ventes du mois où il survient et, à moitié, celles du mois suivant : la perturbation s'écrit \(u_t=v_t+0{,}5v_{t-1}\), où les chocs \(v_t\) sont centrés, de variance 1 et non corrélés entre eux.

(a) Calculer \(\text{\textbf{Var}}(u_t)\).

(b) Calculer \(\text{\textbf{Cov}}(u_t,u_{t-1})\) et \(\text{\textbf{Cov}}(u_t,u_{t-2})\), puis la corrélation entre deux perturbations successives.

(c) Quelle hypothèse de Gauss-Markov est violée ? Quelles en sont les conséquences pour les moindres carrés ?""",
   r"""(a) Les chocs \(v_t\) et \(v_{t-1}\) ne sont pas corrélés, si bien que la variance de leur somme est la somme de leurs variances :
\[\text{\textbf{Var}}(u_t)=\text{\textbf{Var}}(v_t)+0{,}5^2\,\text{\textbf{Var}}(v_{t-1})=1+0{,}25=1{,}25\]
Cette variance ne dépend pas de \(t\) : l'homoscédasticité est respectée.

(b) Par bilinéarité de la covariance, on développe \(\text{\textbf{Cov}}(v_t+0{,}5v_{t-1},\,v_{t-1}+0{,}5v_{t-2})\). Seul le choc \(v_{t-1}\) est commun aux deux perturbations, d'où :
\[\text{\textbf{Cov}}(u_t,u_{t-1})=0{,}5\,\text{\textbf{Var}}(v_{t-1})=0{,}5\]
En revanche, \(u_t\) fait intervenir \(v_t\) et \(v_{t-1}\), et \(u_{t-2}\) fait intervenir \(v_{t-2}\) et \(v_{t-3}\) : aucun choc n'est commun, et \(\text{\textbf{Cov}}(u_t,u_{t-2})=0\). La corrélation entre deux perturbations successives vaut \(0{,}5/1{,}25=0{,}4\).

(c) L'hypothèse d'absence de corrélation entre les erreurs est violée : l'erreur d'un mois renseigne sur celle du mois suivant. Les estimateurs des moindres carrés restent sans biais, car cette propriété n'utilise que \(\mathbb{E}[u_t]=0\). En revanche, les formules usuelles de leurs variances, établies sous l'hypothèse de non-corrélation, sont fausses, et les tests qui en découlent ne sont plus fiables. Le chapitre 3 montrera comment en tenir compte.""",
   'a shock that lasts two months',
   r"""The monthly sales of a retail chain are regressed on its advertising expenditure. An unforeseen event, such as a strike or a competitor's promotion, affects the sales of the month in which it occurs and, by half, those of the following month: the disturbance is \(u_t=v_t+0.5v_{t-1}\), where the shocks \(v_t\) are centred, with variance 1 and uncorrelated with one another.

(a) Compute \(\text{\textbf{Var}}(u_t)\).

(b) Compute \(\text{\textbf{Cov}}(u_t,u_{t-1})\) and \(\text{\textbf{Cov}}(u_t,u_{t-2})\), then the correlation between two successive disturbances.

(c) Which Gauss-Markov assumption is violated? What are the consequences for least squares?""",
   r"""(a) The shocks \(v_t\) and \(v_{t-1}\) are uncorrelated, so that the variance of their sum is the sum of their variances:
\[\text{\textbf{Var}}(u_t)=\text{\textbf{Var}}(v_t)+0.5^2\,\text{\textbf{Var}}(v_{t-1})=1+0.25=1.25\]
This variance does not depend on \(t\): homoskedasticity holds.

(b) By bilinearity of the covariance, \(\text{\textbf{Cov}}(v_t+0.5v_{t-1},\,v_{t-1}+0.5v_{t-2})\) is expanded. Only the shock \(v_{t-1}\) is common to the two disturbances, hence:
\[\text{\textbf{Cov}}(u_t,u_{t-1})=0.5\,\text{\textbf{Var}}(v_{t-1})=0.5\]
On the other hand, \(u_t\) involves \(v_t\) and \(v_{t-1}\), and \(u_{t-2}\) involves \(v_{t-2}\) and \(v_{t-3}\): no shock is common, and \(\text{\textbf{Cov}}(u_t,u_{t-2})=0\). The correlation between two successive disturbances is \(0.5/1.25=0.4\).

(c) The assumption of no correlation between the errors is violated: the error of one month gives information on that of the next month. The least squares estimators remain unbiased, because this property only uses \(\mathbb{E}[u_t]=0\). However, the usual formulas for their variances, derived under the no-correlation assumption, are wrong, and the tests based on them are no longer reliable. Chapter 3 shows how to take this into account.""", 2)

# ---------------------------------------------------------------------------------------------- 2.1.3c
ex('2.1.3c', 'une variance qui croît avec le revenu',
   r"""On régresse la dépense de loisirs \(Y_i\) de ménages sur leur revenu \(X_i\), en milliers d'euros par mois. On admet que \(\text{\textbf{Var}}(u_i)=2X_i\). L'échantillon compte trois ménages, de revenus 1, 4 et 9.

(a) Calculer la variance et l'écart-type de la perturbation de chacun des trois ménages. Quelle hypothèse est violée ?

(b) Diviser l'équation \(Y_i=a+bX_i+u_i\) par \(\sqrt{X_i}\). Quelle est la variance de la nouvelle perturbation ?

(c) Lequel des trois ménages renseigne le mieux sur la position de la droite ? Que reprocher aux moindres carrés ordinaires ?""",
   r"""(a) On remplace \(X_i\) par sa valeur. Les variances valent \(2\times 1=2\), \(2\times 4=8\) et \(2\times 9=18\), et les écarts-types \(\sqrt{2}\approx 1{,}41\), \(\sqrt{8}\approx 2{,}83\) et \(\sqrt{18}\approx 4{,}24\) : l'écart-type est proportionnel à \(\sqrt{X_i}\), il triple quand le revenu est multiplié par 9. La variance de la perturbation n'est pas la même pour tous les ménages : l'hypothèse d'homoscédasticité est violée.

(b) En divisant chaque terme par \(\sqrt{X_i}\), on obtient :
\[\dfrac{Y_i}{\sqrt{X_i}}=a\,\dfrac{1}{\sqrt{X_i}}+b\sqrt{X_i}+\dfrac{u_i}{\sqrt{X_i}}\]
La variance de la nouvelle perturbation vaut \(\text{\textbf{Var}}(u_i)/X_i=2X_i/X_i=2\) pour tous les ménages : le modèle transformé est homoscédastique, et il a les mêmes coefficients \(a\) et \(b\).

(c) Le ménage de revenu 1 est le mieux renseigné : sa perturbation a la plus petite dispersion, si bien que son observation s'écarte en moyenne le moins de la droite. Les moindres carrés ordinaires donnent pourtant le même poids aux trois ménages, et laissent le plus bruité peser autant que le plus précis. Ils restent sans biais, mais ne sont plus les plus précis, et leurs variances usuelles sont fausses. Le modèle transformé de la question (b) revient à pondérer chaque observation par l'inverse de son écart-type : c'est l'idée des moindres carrés pondérés, étudiés au chapitre 3.""",
   'a variance that grows with income',
   r"""The leisure expenditure \(Y_i\) of households is regressed on their income \(X_i\), in thousands of euros per month. Assume that \(\text{\textbf{Var}}(u_i)=2X_i\). The sample has three households, with incomes 1, 4 and 9.

(a) Compute the variance and the standard deviation of the disturbance of each of the three households. Which assumption is violated?

(b) Divide the equation \(Y_i=a+bX_i+u_i\) by \(\sqrt{X_i}\). What is the variance of the new disturbance?

(c) Which of the three households gives the best information on the position of the line? What can be held against ordinary least squares?""",
   r"""(a) The regressor \(X_i\) is replaced by its value. The variances are \(2\times 1=2\), \(2\times 4=8\) and \(2\times 9=18\), and the standard deviations \(\sqrt{2}\approx 1.41\), \(\sqrt{8}\approx 2.83\) and \(\sqrt{18}\approx 4.24\): the standard deviation is proportional to \(\sqrt{X_i}\), it triples when income is multiplied by 9. The variance of the disturbance is not the same for all households: the homoskedasticity assumption is violated.

(b) Dividing each term by \(\sqrt{X_i}\) gives:
\[\dfrac{Y_i}{\sqrt{X_i}}=a\,\dfrac{1}{\sqrt{X_i}}+b\sqrt{X_i}+\dfrac{u_i}{\sqrt{X_i}}\]
The variance of the new disturbance is \(\text{\textbf{Var}}(u_i)/X_i=2X_i/X_i=2\) for all households: the transformed model is homoskedastic, and it has the same coefficients \(a\) and \(b\).

(c) The household with income 1 is the best informed: its disturbance has the smallest dispersion, so that its observation deviates least from the line on average. Ordinary least squares nevertheless give the same weight to the three households, and let the noisiest weigh as much as the most precise. They remain unbiased, but are no longer the most precise, and their usual variances are wrong. The transformed model of question (b) amounts to weighting each observation by the inverse of its standard deviation: this is the idea of weighted least squares, studied in chapter 3.""", 2)

# ---------------------------------------------------------------------------------------------- 2.2.1
ex('2.2.1', 'statistiques descriptives et changement d’unités',
   r"""On relève le prix \(X_i\), en euros, et la quantité vendue \(Y_i\), en centaines d'unités, d'un produit sur quatre marchés : \(\textbf{X}=(2,4,6,8)\) et \(\textbf{Y}=(9,7,6,2)\).

(a) Calculer les moyennes empiriques, les variances empiriques \(\widetilde{\text{\textbf{Var}}}(\textbf{X})\) et \(\widetilde{\text{\textbf{Var}}}(\textbf{Y})\), et la covariance empirique \(\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})\). Interpréter son signe.

(b) On exprime désormais le prix en centimes. Que deviennent la moyenne et la variance du prix, et la covariance ?

(c) Calculer le coefficient de corrélation linéaire, avant et après le changement d'unité.""",
   r"""(a) Les moyennes valent \(\overline{\textbf{X}}=(2+4+6+8)/4=5\) et \(\overline{\textbf{Y}}=(9+7+6+2)/4=6\). Les écarts à la moyenne valent \((-3,-1,1,3)\) pour \(\textbf{X}\) et \((3,1,0,-4)\) pour \(\textbf{Y}\). La variance empirique est la moyenne des carrés des écarts :
\[\widetilde{\text{\textbf{Var}}}(\textbf{X})=\dfrac{9+1+1+9}{4}=5\qquad\widetilde{\text{\textbf{Var}}}(\textbf{Y})=\dfrac{9+1+0+16}{4}=6{,}5\]
La covariance empirique est la moyenne des produits des écarts :
\[\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=\dfrac{(-3)\times 3+(-1)\times 1+1\times 0+3\times(-4)}{4}=\dfrac{-22}{4}=-5{,}5\]
Elle est négative : les marchés où le prix est au-dessus de sa moyenne sont ceux où la quantité est au-dessous de la sienne, comme le veut une courbe de demande.

(b) Le prix en centimes vaut \(100X_i\). Une dilatation multiplie la moyenne par 100, la variance par \(100^2\) et la covariance par 100 : la moyenne devient 500, la variance \(10~000\times 5=50~000\) et la covariance \(100\times(-5{,}5)=-550\). Variance et covariance dépendent donc des unités, ce qui interdit de juger l'intensité d'une liaison par la seule covariance.

(c) Le coefficient de corrélation divise la covariance par le produit des écarts-types :
\[r=\dfrac{-5{,}5}{\sqrt{5\times 6{,}5}}=\dfrac{-5{,}5}{\sqrt{32{,}5}}\approx -0{,}965\]
Après le changement d'unité, on trouve \(-550/\sqrt{50~000\times 6{,}5}=-550/570{,}1\approx -0{,}965\) : le facteur 100 apparaît au numérateur et au dénominateur, et le coefficient est inchangé. La liaison, très forte et négative, ne dépend pas des unités choisies.""",
   'descriptive statistics and change of units',
   r"""The price \(X_i\), in euros, and the quantity sold \(Y_i\), in hundreds of units, of a product are recorded on four markets: \(\textbf{X}=(2,4,6,8)\) and \(\textbf{Y}=(9,7,6,2)\).

(a) Compute the sample means, the sample variances \(\widetilde{\text{\textbf{Var}}}(\textbf{X})\) and \(\widetilde{\text{\textbf{Var}}}(\textbf{Y})\), and the sample covariance \(\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})\). Interpret its sign.

(b) The price is now expressed in cents. What become the mean and the variance of the price, and the covariance?

(c) Compute the linear correlation coefficient, before and after the change of unit.""",
   r"""(a) The means are \(\overline{\textbf{X}}=(2+4+6+8)/4=5\) and \(\overline{\textbf{Y}}=(9+7+6+2)/4=6\). The deviations from the mean are \((-3,-1,1,3)\) for \(\textbf{X}\) and \((3,1,0,-4)\) for \(\textbf{Y}\). The sample variance is the mean of the squared deviations:
\[\widetilde{\text{\textbf{Var}}}(\textbf{X})=\dfrac{9+1+1+9}{4}=5\qquad\widetilde{\text{\textbf{Var}}}(\textbf{Y})=\dfrac{9+1+0+16}{4}=6.5\]
The sample covariance is the mean of the products of the deviations:
\[\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=\dfrac{(-3)\times 3+(-1)\times 1+1\times 0+3\times(-4)}{4}=\dfrac{-22}{4}=-5.5\]
It is negative: the markets where the price is above its mean are those where the quantity is below its own, as a demand curve implies.

(b) The price in cents is \(100X_i\). A dilation multiplies the mean by 100, the variance by \(100^2\) and the covariance by 100: the mean becomes 500, the variance \(10~000\times 5=50~000\) and the covariance \(100\times(-5.5)=-550\). Variance and covariance therefore depend on the units, which rules out judging the strength of a relationship by the covariance alone.

(c) The correlation coefficient divides the covariance by the product of the standard deviations:
\[r=\dfrac{-5.5}{\sqrt{5\times 6.5}}=\dfrac{-5.5}{\sqrt{32.5}}\approx -0.965\]
After the change of unit, this gives \(-550/\sqrt{50~000\times 6.5}=-550/570.1\approx -0.965\): the factor 100 appears in the numerator and in the denominator, and the coefficient is unchanged. The relationship, very strong and negative, does not depend on the chosen units.""", 1)

# ---------------------------------------------------------------------------------------------- 2.2.2
ex('2.2.2', 'estimer la droite des moindres carrés sur le jeu de données (E)',
   E_FR + r"""

(a) Calculer les moyennes, la variance empirique de \(\textbf{X}\) et la covariance empirique de \(\textbf{X}\) et \(\textbf{Y}\).

(b) En déduire les estimateurs \(\widehat{a}\) et \(\widehat{b}\) des moindres carrés ordinaires.

(c) Interpréter \(\widehat{b}\) en euros. Quelles ventes le modèle prédit-il pour un magasin qui dépense 7 000 euros de publicité par mois ?""",
   r"""(a) On a \(\overline{\textbf{X}}=30/5=6\) et \(\overline{\textbf{Y}}=60/5=12\). Les écarts à la moyenne valent \((-4,-2,0,2,4)\) pour \(\textbf{X}\) et \((-8,-2,4,0,6)\) pour \(\textbf{Y}\), d'où :
\[\widetilde{\text{\textbf{Var}}}(\textbf{X})=\dfrac{16+4+0+4+16}{5}=8\qquad\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=\dfrac{32+4+0+0+24}{5}=12\]

(b) La pente estimée est le rapport de la covariance à la variance du régresseur, et la constante s'en déduit par le point moyen :
\[\widehat{b}=\dfrac{\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})}{\widetilde{\text{\textbf{Var}}}(\textbf{X})}=\dfrac{12}{8}=1{,}5\qquad\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}=12-1{,}5\times 6=3\]
La droite estimée est donc \(\widehat{Y}=3+1{,}5X\).

(c) Ici, \(X\) est en milliers d'euros et \(Y\) en dizaines de milliers d'euros. Mille euros de publicité supplémentaires sont associés à \(1{,}5\) dizaine de milliers d'euros de ventes supplémentaires, soit 15 000 euros : chaque euro de publicité est associé à 15 euros de ventes. Pour \(X=7\), le modèle prédit \(3+1{,}5\times 7=13{,}5\), soit 135 000 euros de ventes mensuelles. Cette lecture décrit une association dans l'échantillon ; y voir l'effet causal de la publicité supposerait qu'aucun autre facteur, comme la taille du magasin, ne varie avec elle.""",
   'estimating the least squares line on the data set (E)',
   E_EN + r"""

(a) Compute the means, the sample variance of \(\textbf{X}\) and the sample covariance of \(\textbf{X}\) and \(\textbf{Y}\).

(b) Deduce the ordinary least squares estimators \(\widehat{a}\) and \(\widehat{b}\).

(c) Interpret \(\widehat{b}\) in euros. What sales does the model predict for a shop that spends 7,000 euros a month on advertising?""",
   r"""(a) We have \(\overline{\textbf{X}}=30/5=6\) and \(\overline{\textbf{Y}}=60/5=12\). The deviations from the mean are \((-4,-2,0,2,4)\) for \(\textbf{X}\) and \((-8,-2,4,0,6)\) for \(\textbf{Y}\), hence:
\[\widetilde{\text{\textbf{Var}}}(\textbf{X})=\dfrac{16+4+0+4+16}{5}=8\qquad\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=\dfrac{32+4+0+0+24}{5}=12\]

(b) The estimated slope is the ratio of the covariance to the variance of the regressor, and the constant follows from the mean point:
\[\widehat{b}=\dfrac{\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})}{\widetilde{\text{\textbf{Var}}}(\textbf{X})}=\dfrac{12}{8}=1.5\qquad\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}=12-1.5\times 6=3\]
The estimated line is therefore \(\widehat{Y}=3+1.5X\).

(c) Here, \(X\) is in thousands of euros and \(Y\) in tens of thousands of euros. A thousand euros of additional advertising are associated with \(1.5\) tens of thousands of euros of additional sales, that is 15,000 euros: each euro of advertising is associated with 15 euros of sales. For \(X=7\), the model predicts \(3+1.5\times 7=13.5\), that is 135,000 euros of monthly sales. This reading describes an association in the sample; seeing in it the causal effect of advertising would assume that no other factor, such as the size of the shop, varies with it.""", 1)

# ---------------------------------------------------------------------------------------------- 2.2.3
ex('2.2.3', 'le poids de chaque magasin dans la pente',
   E_FR + r""" On a trouvé \(\widehat{a}=3\) et \(\widehat{b}=1{,}5\).

(a) Vérifier que la droite estimée passe par le point moyen.

(b) Écrire \(\widehat{b}=\sum_i w_iY_i\) avec \(w_i:=(X_i-\overline{\textbf{X}})/\sum_j(X_j-\overline{\textbf{X}})^2\). Calculer les poids \(w_i\) et retrouver \(\widehat{b}\). Quel magasin n'a aucun poids dans la pente ?

(c) Les ventes du cinquième magasin étaient en réalité de 19 et non de 18. De combien la pente et la constante estimées changent-elles ? Même question pour le troisième magasin, avec 17 au lieu de 16.""",
   r"""(a) Le point moyen est \((\overline{\textbf{X}},\overline{\textbf{Y}})=(6,12)\). En \(X=6\), la droite donne \(3+1{,}5\times 6=12\) : elle passe bien par le point moyen, comme toute droite des moindres carrés avec constante.

(b) On a \(\sum_j(X_j-6)^2=40\), d'où :
\[w=\dfrac{(-4,-2,0,2,4)}{40}=(-0{,}1;\,-0{,}05;\,0;\,0{,}05;\,0{,}1)\]
On retrouve la pente : \(-0{,}1\times 4-0{,}05\times 10+0\times 16+0{,}05\times 12+0{,}1\times 18=-0{,}4-0{,}5+0+0{,}6+1{,}8=1{,}5\). Le troisième magasin, dont la publicité est égale à la moyenne, a un poids nul : ses ventes n'influencent pas la pente, bien que son écart à la droite (\(16-12=4\)) soit le plus grand de l'échantillon.

(c) La pente est linéaire en \(\textbf{Y}\) : une hausse de 1 des ventes du magasin \(i\) la modifie de \(w_i\). Pour le cinquième magasin, la pente augmente de \(0{,}1\) et passe à \(1{,}6\) ; la moyenne des ventes augmente de \(1/5=0{,}2\), et la constante devient \(\widehat{a}=12{,}2-1{,}6\times 6=2{,}6\), soit une baisse de \(0{,}4\). Pour le troisième magasin, la pente ne change pas ; la moyenne des ventes augmente de \(0{,}2\), et la constante aussi : \(\widehat{a}=12{,}2-1{,}5\times 6=3{,}2\). Les points éloignés de la moyenne des \(X_i\) font tourner la droite, les points proches de la moyenne la translatent.""",
   'the weight of each shop in the slope',
   E_EN + r""" The estimates are \(\widehat{a}=3\) and \(\widehat{b}=1.5\).

(a) Check that the estimated line goes through the mean point.

(b) Write \(\widehat{b}=\sum_i w_iY_i\) with \(w_i:=(X_i-\overline{\textbf{X}})/\sum_j(X_j-\overline{\textbf{X}})^2\). Compute the weights \(w_i\) and recover \(\widehat{b}\). Which shop has no weight in the slope?

(c) The sales of the fifth shop were actually 19 and not 18. By how much do the estimated slope and constant change? Same question for the third shop, with 17 instead of 16.""",
   r"""(a) The mean point is \((\overline{\textbf{X}},\overline{\textbf{Y}})=(6,12)\). At \(X=6\), the line gives \(3+1.5\times 6=12\): it does go through the mean point, like any least squares line with a constant.

(b) We have \(\sum_j(X_j-6)^2=40\), hence:
\[w=\dfrac{(-4,-2,0,2,4)}{40}=(-0.1;\,-0.05;\,0;\,0.05;\,0.1)\]
The slope is recovered: \(-0.1\times 4-0.05\times 10+0\times 16+0.05\times 12+0.1\times 18=-0.4-0.5+0+0.6+1.8=1.5\). The third shop, whose advertising equals the mean, has a zero weight: its sales do not influence the slope, although its deviation from the line (\(16-12=4\)) is the largest in the sample.

(c) The slope is linear in \(\textbf{Y}\): a rise of 1 in the sales of shop \(i\) changes it by \(w_i\). For the fifth shop, the slope rises by \(0.1\) and becomes \(1.6\); the mean of the sales rises by \(1/5=0.2\), and the constant becomes \(\widehat{a}=12.2-1.6\times 6=2.6\), a fall of \(0.4\). For the third shop, the slope does not change; the mean of the sales rises by \(0.2\), and so does the constant: \(\widehat{a}=12.2-1.5\times 6=3.2\). Points far from the mean of the \(X_i\) rotate the line, points close to the mean shift it.""", 2)

# ---------------------------------------------------------------------------------------------- 2.3.1
ex('2.3.1', 'valeurs ajustées, résidus et théorème de Pythagore',
   E_FR + r""" La droite estimée est \(\widehat{Y}=3+1{,}5X\).

(a) Calculer le vecteur des valeurs ajustées \(\widehat{\textbf{Y}}\) et celui des résidus \(\widehat{\textbf{u}}\).

(b) Vérifier que \(\widehat{\textbf{u}}\) est orthogonal au vecteur \(\textbf{1}\), au vecteur \(\textbf{X}\) et au vecteur \(\widehat{\textbf{Y}}\).

(c) Vérifier que \(\lVert\textbf{Y}\rVert^2=\lVert\widehat{\textbf{Y}}\rVert^2+\lVert\widehat{\textbf{u}}\rVert^2\). Quelle interprétation géométrique en donner ?""",
   r"""(a) On a \(\widehat{Y}_i=3+1{,}5X_i\), d'où \(\widehat{\textbf{Y}}=(6,9,12,15,18)\), et \(\widehat{\textbf{u}}=\textbf{Y}-\widehat{\textbf{Y}}=(-2,1,4,-3,0)\).

(b) On calcule les trois produits scalaires. Avec \(\textbf{1}\), on obtient \(-2+1+4-3+0=0\) ; avec \(\textbf{X}\), \(-4+4+24-24+0=0\) ; avec \(\widehat{\textbf{Y}}\), \(-12+9+48-45+0=0\). Les deux premières égalités sont les équations normales des moindres carrés ; la troisième s'en déduit, puisque \(\widehat{\textbf{Y}}=3\cdot\textbf{1}+1{,}5\textbf{X}\) est une combinaison linéaire de \(\textbf{1}\) et de \(\textbf{X}\).

(c) On a \(\lVert\textbf{Y}\rVert^2=16+100+256+144+324=840\), \(\lVert\widehat{\textbf{Y}}\rVert^2=36+81+144+225+324=810\) et \(\lVert\widehat{\textbf{u}}\rVert^2=4+1+16+9+0=30\). On vérifie que \(810+30=840\). Les moindres carrés projettent orthogonalement \(\textbf{Y}\) sur le plan engendré par \(\textbf{1}\) et \(\textbf{X}\) : \(\widehat{\textbf{Y}}\) est la projection et \(\widehat{\textbf{u}}\) le côté perpendiculaire, si bien que \(\textbf{Y}\), \(\widehat{\textbf{Y}}\) et \(\widehat{\textbf{u}}\) forment un triangle rectangle, auquel s'applique le théorème de Pythagore.""",
   'fitted values, residuals and Pythagoras’ theorem',
   E_EN + r""" The estimated line is \(\widehat{Y}=3+1.5X\).

(a) Compute the vector of fitted values \(\widehat{\textbf{Y}}\) and that of the residuals \(\widehat{\textbf{u}}\).

(b) Check that \(\widehat{\textbf{u}}\) is orthogonal to the vector \(\textbf{1}\), to the vector \(\textbf{X}\) and to the vector \(\widehat{\textbf{Y}}\).

(c) Check that \(\lVert\textbf{Y}\rVert^2=\lVert\widehat{\textbf{Y}}\rVert^2+\lVert\widehat{\textbf{u}}\rVert^2\). What geometric interpretation can be given?""",
   r"""(a) We have \(\widehat{Y}_i=3+1.5X_i\), hence \(\widehat{\textbf{Y}}=(6,9,12,15,18)\), and \(\widehat{\textbf{u}}=\textbf{Y}-\widehat{\textbf{Y}}=(-2,1,4,-3,0)\).

(b) The three scalar products are computed. With \(\textbf{1}\), this gives \(-2+1+4-3+0=0\); with \(\textbf{X}\), \(-4+4+24-24+0=0\); with \(\widehat{\textbf{Y}}\), \(-12+9+48-45+0=0\). The first two equalities are the least squares normal equations; the third follows from them, since \(\widehat{\textbf{Y}}=3\cdot\textbf{1}+1.5\textbf{X}\) is a linear combination of \(\textbf{1}\) and \(\textbf{X}\).

(c) We have \(\lVert\textbf{Y}\rVert^2=16+100+256+144+324=840\), \(\lVert\widehat{\textbf{Y}}\rVert^2=36+81+144+225+324=810\) and \(\lVert\widehat{\textbf{u}}\rVert^2=4+1+16+9+0=30\). Indeed \(810+30=840\). Least squares project \(\textbf{Y}\) orthogonally onto the plane spanned by \(\textbf{1}\) and \(\textbf{X}\): \(\widehat{\textbf{Y}}\) is the projection and \(\widehat{\textbf{u}}\) the perpendicular side, so that \(\textbf{Y}\), \(\widehat{\textbf{Y}}\) and \(\widehat{\textbf{u}}\) form a right-angled triangle, to which Pythagoras’ theorem applies.""", 2)

# ---------------------------------------------------------------------------------------------- 2.3.2
ex('2.3.2', 'analyse de la variance sur le jeu de données (E)',
   E_FR + r""" Les valeurs ajustées valent \((6,9,12,15,18)\) et les résidus \((-2,1,4,-3,0)\).

(a) Calculer la somme des carrés totale et la somme des carrés des résidus.

(b) Calculer la somme des carrés expliquée de deux manières : à partir des valeurs ajustées, puis par la formule \(\widehat{b}^2\sum_i(X_i-\overline{\textbf{X}})^2\). Vérifier l'équation d'analyse de la variance.

(c) Calculer le coefficient de détermination et l'interpréter.""",
   r"""(a) On a \(\overline{\textbf{Y}}=12\), d'où :
\[\text{SCT}=\sum_i(Y_i-12)^2=64+4+16+0+36=120\qquad\text{SCR}=\sum_i\widehat{u}_i^2=4+1+16+9+0=30\]

(b) À partir des valeurs ajustées, dont la moyenne vaut aussi 12, on trouve \(\text{SCE}=\sum_i(\widehat{Y}_i-12)^2=36+9+0+9+36=90\). Par la formule, comme \(\widehat{Y}_i-12=1{,}5(X_i-6)\), on trouve \(1{,}5^2\times 40=2{,}25\times 40=90\). L'équation d'analyse de la variance est vérifiée : \(\text{SCT}=\text{SCE}+\text{SCR}\), soit \(120=90+30\).

(c) Le coefficient de détermination vaut \(R^2=\text{SCE}/\text{SCT}=90/120=0{,}75\). Les différences de dépenses de publicité rendent compte de 75 % de la dispersion des ventes autour de leur moyenne ; les 25 % restants tiennent à d'autres facteurs, résumés dans la perturbation. Un \(R^2\) élevé ne dit rien du sens de la causalité, et sur cinq observations il reste fragile.""",
   'analysis of variance on the data set (E)',
   E_EN + r""" The fitted values are \((6,9,12,15,18)\) and the residuals \((-2,1,4,-3,0)\).

(a) Compute the total sum of squares and the residual sum of squares.

(b) Compute the explained sum of squares in two ways: from the fitted values, then by the formula \(\widehat{b}^2\sum_i(X_i-\overline{\textbf{X}})^2\). Check the analysis of variance equation.

(c) Compute the coefficient of determination and interpret it.""",
   r"""(a) We have \(\overline{\textbf{Y}}=12\), hence:
\[\text{SCT}=\sum_i(Y_i-12)^2=64+4+16+0+36=120\qquad\text{SCR}=\sum_i\widehat{u}_i^2=4+1+16+9+0=30\]

(b) From the fitted values, whose mean is also 12, this gives \(\text{SCE}=\sum_i(\widehat{Y}_i-12)^2=36+9+0+9+36=90\). By the formula, since \(\widehat{Y}_i-12=1.5(X_i-6)\), this gives \(1.5^2\times 40=2.25\times 40=90\). The analysis of variance equation holds: \(\text{SCT}=\text{SCE}+\text{SCR}\), that is \(120=90+30\).

(c) The coefficient of determination is \(R^2=\text{SCE}/\text{SCT}=90/120=0.75\). The differences in advertising expenditure account for 75 % of the dispersion of sales around their mean; the remaining 25 % are due to other factors, summed up in the disturbance. A high \(R^2\) says nothing about the direction of causality, and with five observations it remains fragile.""", 1)

# ---------------------------------------------------------------------------------------------- 2.3.3
ex('2.3.3', 'corrélation, coefficient de détermination et régression inverse',
   E_FR + r""" On a trouvé \(\widetilde{\text{\textbf{Var}}}(\textbf{X})=8\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=12\) et \(R^2=0{,}75\).

(a) Calculer \(\widetilde{\text{\textbf{Var}}}(\textbf{Y})\), puis le coefficient de corrélation linéaire \(r\) entre \(\textbf{X}\) et \(\textbf{Y}\). Vérifier que \(r^2=R^2\).

(b) On régresse maintenant \(\textbf{X}\) sur \(\textbf{Y}\). Calculer la pente \(\widehat{b}'\) de cette régression, puis le produit \(\widehat{b}\,\widehat{b}'\). Commenter.

(c) Quel angle les vecteurs centrés \(\textbf{X}-\overline{\textbf{X}}\textbf{1}\) et \(\textbf{Y}-\overline{\textbf{Y}}\textbf{1}\) forment-ils ?""",
   r"""(a) Les écarts de \(\textbf{Y}\) à sa moyenne valent \((-8,-2,4,0,6)\), d'où \(\widetilde{\text{\textbf{Var}}}(\textbf{Y})=(64+4+16+0+36)/5=24\). Le coefficient de corrélation vaut :
\[r=\dfrac{\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})}{\sqrt{\widetilde{\text{\textbf{Var}}}(\textbf{X})\,\widetilde{\text{\textbf{Var}}}(\textbf{Y})}}=\dfrac{12}{\sqrt{8\times 24}}=\dfrac{12}{\sqrt{192}}\approx 0{,}866\]
On a bien \(r^2=144/192=0{,}75=R^2\) : dans le modèle linéaire simple avec constante, le coefficient de détermination est le carré du coefficient de corrélation.

(b) La pente de la régression de \(\textbf{X}\) sur \(\textbf{Y}\) vaut \(\widehat{b}'=\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})/\widetilde{\text{\textbf{Var}}}(\textbf{Y})=12/24=0{,}5\). Le produit vaut \(1{,}5\times 0{,}5=0{,}75=r^2\). Les deux droites de régression ne sont donc pas réciproques l'une de l'autre : la pente inverse \(0{,}5\) n'est pas \(1/1{,}5\approx 0{,}67\). Elles ne coïncident que si \(r^2=1\), c'est-à-dire si les points sont alignés. Régresser \(\textbf{Y}\) sur \(\textbf{X}\) ou \(\textbf{X}\) sur \(\textbf{Y}\) n'est pas indifférent : le choix de la variable expliquée fait partie du modèle.

(c) Le cosinus de l'angle entre les deux vecteurs centrés est le coefficient de corrélation : \(\cos\theta=0{,}866\), d'où \(\theta=30\) degrés. Plus les vecteurs centrés sont proches de la colinéarité, plus la corrélation est proche de 1 en valeur absolue.""",
   'correlation, coefficient of determination and reverse regression',
   E_EN + r""" The results are \(\widetilde{\text{\textbf{Var}}}(\textbf{X})=8\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=12\) and \(R^2=0.75\).

(a) Compute \(\widetilde{\text{\textbf{Var}}}(\textbf{Y})\), then the linear correlation coefficient \(r\) between \(\textbf{X}\) and \(\textbf{Y}\). Check that \(r^2=R^2\).

(b) The variable \(\textbf{X}\) is now regressed on \(\textbf{Y}\). Compute the slope \(\widehat{b}'\) of this regression, then the product \(\widehat{b}\,\widehat{b}'\). Comment.

(c) What angle do the centred vectors \(\textbf{X}-\overline{\textbf{X}}\textbf{1}\) and \(\textbf{Y}-\overline{\textbf{Y}}\textbf{1}\) form?""",
   r"""(a) The deviations of \(\textbf{Y}\) from its mean are \((-8,-2,4,0,6)\), hence \(\widetilde{\text{\textbf{Var}}}(\textbf{Y})=(64+4+16+0+36)/5=24\). The correlation coefficient is:
\[r=\dfrac{\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})}{\sqrt{\widetilde{\text{\textbf{Var}}}(\textbf{X})\,\widetilde{\text{\textbf{Var}}}(\textbf{Y})}}=\dfrac{12}{\sqrt{8\times 24}}=\dfrac{12}{\sqrt{192}}\approx 0.866\]
Indeed \(r^2=144/192=0.75=R^2\): in the simple linear model with a constant, the coefficient of determination is the square of the correlation coefficient.

(b) The slope of the regression of \(\textbf{X}\) on \(\textbf{Y}\) is \(\widehat{b}'=\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})/\widetilde{\text{\textbf{Var}}}(\textbf{Y})=12/24=0.5\). The product is \(1.5\times 0.5=0.75=r^2\). The two regression lines are therefore not the inverse of each other: the reverse slope \(0.5\) is not \(1/1.5\approx 0.67\). They coincide only if \(r^2=1\), that is if the points are aligned. Regressing \(\textbf{Y}\) on \(\textbf{X}\) or \(\textbf{X}\) on \(\textbf{Y}\) is not indifferent: the choice of the dependent variable is part of the model.

(c) The cosine of the angle between the two centred vectors is the correlation coefficient: \(\cos\theta=0.866\), hence \(\theta=30\) degrees. The closer the centred vectors are to collinearity, the closer the correlation is to 1 in absolute value.""", 1)

# ---------------------------------------------------------------------------------------------- 2.4.1
ex('2.4.1', 'l’absence de biais sur deux échantillons possibles',
   r"""On reprend les dépenses de publicité du jeu de données (E), \(\textbf{X}=(2,4,6,8,10)\), qui ne sont pas aléatoires. Le vrai modèle est \(Y_i=3+1{,}5X_i+u_i\). On suppose que le vecteur des perturbations ne peut prendre que deux valeurs, avec probabilité \(1/2\) chacune : \(\textbf{u}^{(1)}=(-1,0,0,1,2)\) et \(\textbf{u}^{(2)}=-\textbf{u}^{(1)}\).

(a) Vérifier que \(\mathbb{E}[u_i]=0\) pour tout \(i\). En utilisant \(\widehat{b}=b+\sum_iw_iu_i\), avec \(w=(-0{,}1;-0{,}05;0;0{,}05;0{,}1)\), calculer la pente estimée dans chacun des deux cas.

(b) Calculer la constante estimée dans chacun des deux cas, puis les espérances de \(\widehat{a}\) et de \(\widehat{b}\). Conclure.

(c) On suppose maintenant que \(\textbf{u}^{(1)}\) survient avec probabilité \(0{,}8\). Que devient \(\mathbb{E}[\widehat{b}]\) ? Quelle hypothèse n'est plus satisfaite ?""",
   r"""(a) Pour chaque \(i\), on a \(\mathbb{E}[u_i]=\frac{1}{2}u^{(1)}_i+\frac{1}{2}(-u^{(1)}_i)=0\). Dans le premier cas :
\[\sum_iw_iu^{(1)}_i=(-0{,}1)(-1)+0+0+0{,}05\times 1+0{,}1\times 2=0{,}35\]
d'où \(\widehat{b}^{(1)}=1{,}5+0{,}35=1{,}85\). Dans le second, les perturbations sont opposées et \(\widehat{b}^{(2)}=1{,}5-0{,}35=1{,}15\).

(b) La constante estimée vaut \(\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}\), avec \(\overline{\textbf{Y}}=3+1{,}5\times 6+\overline{\textbf{u}}\). Dans le premier cas, \(\overline{\textbf{u}}=2/5=0{,}4\), d'où \(\widehat{a}^{(1)}=3+0{,}4-0{,}35\times 6=1{,}3\) ; dans le second, \(\widehat{a}^{(2)}=3-0{,}4+0{,}35\times 6=4{,}7\). Les espérances valent \(\mathbb{E}[\widehat{b}]=(1{,}85+1{,}15)/2=1{,}5\) et \(\mathbb{E}[\widehat{a}]=(1{,}3+4{,}7)/2=3\). Aucun échantillon ne donne les vraies valeurs, mais les erreurs se compensent en moyenne : c'est le sens de l'absence de biais.

(c) Ici, \(\mathbb{E}[\widehat{b}]=0{,}8\times 1{,}85+0{,}2\times 1{,}15=1{,}48+0{,}23=1{,}71\neq 1{,}5\). L'espérance des perturbations vaut désormais \(\mathbb{E}[u_i]=0{,}8u^{(1)}_i-0{,}2u^{(1)}_i=0{,}6u^{(1)}_i\), soit \((-0{,}6;0;0;0{,}6;1{,}2)\) : elle n'est pas nulle et elle croît avec \(X_i\). L'hypothèse \(\mathbb{E}[u_i]=0\) est violée, et la pente est biaisée vers le haut : les magasins qui dépensent le plus ont, en moyenne, des perturbations positives qui gonflent l'effet apparent de la publicité.""",
   'unbiasedness on two possible samples',
   r"""The advertising expenditures of the data set (E), \(\textbf{X}=(2,4,6,8,10)\), which are not random, are used again. The true model is \(Y_i=3+1.5X_i+u_i\). Assume that the vector of disturbances can take only two values, each with probability \(1/2\): \(\textbf{u}^{(1)}=(-1,0,0,1,2)\) and \(\textbf{u}^{(2)}=-\textbf{u}^{(1)}\).

(a) Check that \(\mathbb{E}[u_i]=0\) for all \(i\). Using \(\widehat{b}=b+\sum_iw_iu_i\), with \(w=(-0.1;-0.05;0;0.05;0.1)\), compute the estimated slope in each of the two cases.

(b) Compute the estimated constant in each of the two cases, then the expectations of \(\widehat{a}\) and \(\widehat{b}\). Conclude.

(c) Now assume that \(\textbf{u}^{(1)}\) occurs with probability \(0.8\). What becomes of \(\mathbb{E}[\widehat{b}]\)? Which assumption no longer holds?""",
   r"""(a) For each \(i\), \(\mathbb{E}[u_i]=\frac{1}{2}u^{(1)}_i+\frac{1}{2}(-u^{(1)}_i)=0\). In the first case:
\[\sum_iw_iu^{(1)}_i=(-0.1)(-1)+0+0+0.05\times 1+0.1\times 2=0.35\]
hence \(\widehat{b}^{(1)}=1.5+0.35=1.85\). In the second, the disturbances are opposite and \(\widehat{b}^{(2)}=1.5-0.35=1.15\).

(b) The estimated constant is \(\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}\), with \(\overline{\textbf{Y}}=3+1.5\times 6+\overline{\textbf{u}}\). In the first case, \(\overline{\textbf{u}}=2/5=0.4\), hence \(\widehat{a}^{(1)}=3+0.4-0.35\times 6=1.3\); in the second, \(\widehat{a}^{(2)}=3-0.4+0.35\times 6=4.7\). The expectations are \(\mathbb{E}[\widehat{b}]=(1.85+1.15)/2=1.5\) and \(\mathbb{E}[\widehat{a}]=(1.3+4.7)/2=3\). No sample gives the true values, but the errors offset each other on average: this is the meaning of unbiasedness.

(c) Here, \(\mathbb{E}[\widehat{b}]=0.8\times 1.85+0.2\times 1.15=1.48+0.23=1.71\neq 1.5\). The expectation of the disturbances is now \(\mathbb{E}[u_i]=0.8u^{(1)}_i-0.2u^{(1)}_i=0.6u^{(1)}_i\), that is \((-0.6;0;0;0.6;1.2)\): it is not zero and it grows with \(X_i\). The assumption \(\mathbb{E}[u_i]=0\) is violated, and the slope is biased upwards: the shops that spend the most have, on average, positive disturbances that inflate the apparent effect of advertising.""", 2)

# ---------------------------------------------------------------------------------------------- 2.4.2
ex('2.4.2', 'où placer les observations pour estimer une pente',
   r"""Une enseigne veut mesurer l'effet de la publicité sur les ventes par le modèle \(Y_i=a+bX_i+u_i\), avec \(\text{\textbf{Var}}(u_i)=\sigma^2=10\). Elle peut fixer elle-même les dépenses \(X_i\), entre 2 et 10 milliers d'euros, dans cinq magasins.

(a) Calculer \(\text{\textbf{Var}}(\widehat{b})\) pour le dispositif du jeu de données (E), \(\textbf{X}=(2,4,6,8,10)\).

(b) Faire le même calcul pour les dispositifs \((2,2,2,10,10)\) et \((5,6,6,6,7)\). Lequel est préférable ?

(c) Pour le dispositif (E), calculer \(\text{\textbf{Var}}(\widehat{a})\) et \(\text{\textbf{Cov}}(\widehat{a},\widehat{b})\). Expliquer le signe de la covariance.""",
   r"""(a) La variance de la pente vaut \(\sigma^2/\sum_i(X_i-\overline{\textbf{X}})^2\). Ici, \(\overline{\textbf{X}}=6\) et \(\sum_i(X_i-6)^2=16+4+0+4+16=40\), d'où \(\text{\textbf{Var}}(\widehat{b})=10/40=0{,}25\), soit un écart-type de \(0{,}5\).

(b) Pour \((2,2,2,10,10)\), on a \(\overline{\textbf{X}}=26/5=5{,}2\) et \(\sum_i(X_i-5{,}2)^2=3\times 3{,}2^2+2\times 4{,}8^2=30{,}72+46{,}08=76{,}8\), d'où \(\text{\textbf{Var}}(\widehat{b})=10/76{,}8\approx 0{,}130\). Pour \((5,6,6,6,7)\), on a \(\overline{\textbf{X}}=6\) et \(\sum_i(X_i-6)^2=1+0+0+0+1=2\), d'où \(\text{\textbf{Var}}(\widehat{b})=10/2=5\). Le dispositif aux extrémités est de loin le plus précis, et le dispositif resserré est vingt fois moins précis que (E). Une pente se mesure d'autant mieux que le régresseur est dispersé. Placer toutes les observations aux deux extrémités a toutefois un prix : on ne peut plus vérifier que la relation est linéaire entre les deux.

(c) On a :
\[\text{\textbf{Var}}(\widehat{a})=\sigma^2\left(\dfrac{1}{n}+\dfrac{\overline{\textbf{X}}^2}{\sum_i(X_i-\overline{\textbf{X}})^2}\right)=10\left(0{,}2+\dfrac{36}{40}\right)=11\qquad\text{\textbf{Cov}}(\widehat{a},\widehat{b})=-\dfrac{\overline{\textbf{X}}\,\sigma^2}{\sum_i(X_i-\overline{\textbf{X}})^2}=-\dfrac{6\times 10}{40}=-1{,}5\]
Ici, la constante est mal estimée, avec un écart-type de \(\sqrt{11}\approx 3{,}3\), car elle correspond à \(X=0\), loin des données. La covariance est négative parce que la droite estimée passe toujours par le point moyen, situé à droite de l'axe des ordonnées : si la pente est surestimée, la droite pivote autour de ce point et coupe l'axe plus bas, si bien que la constante est sous-estimée.""",
   'where to place the observations to estimate a slope',
   r"""A retail chain wants to measure the effect of advertising on sales through the model \(Y_i=a+bX_i+u_i\), with \(\text{\textbf{Var}}(u_i)=\sigma^2=10\). It can itself set the expenditures \(X_i\), between 2 and 10 thousand euros, in five shops.

(a) Compute \(\text{\textbf{Var}}(\widehat{b})\) for the design of the data set (E), \(\textbf{X}=(2,4,6,8,10)\).

(b) Do the same computation for the designs \((2,2,2,10,10)\) and \((5,6,6,6,7)\). Which one is preferable?

(c) For the design (E), compute \(\text{\textbf{Var}}(\widehat{a})\) and \(\text{\textbf{Cov}}(\widehat{a},\widehat{b})\). Explain the sign of the covariance.""",
   r"""(a) The variance of the slope is \(\sigma^2/\sum_i(X_i-\overline{\textbf{X}})^2\). Here, \(\overline{\textbf{X}}=6\) and \(\sum_i(X_i-6)^2=16+4+0+4+16=40\), hence \(\text{\textbf{Var}}(\widehat{b})=10/40=0.25\), that is a standard deviation of \(0.5\).

(b) For \((2,2,2,10,10)\), \(\overline{\textbf{X}}=26/5=5.2\) and \(\sum_i(X_i-5.2)^2=3\times 3.2^2+2\times 4.8^2=30.72+46.08=76.8\), hence \(\text{\textbf{Var}}(\widehat{b})=10/76.8\approx 0.130\). For \((5,6,6,6,7)\), \(\overline{\textbf{X}}=6\) and \(\sum_i(X_i-6)^2=1+0+0+0+1=2\), hence \(\text{\textbf{Var}}(\widehat{b})=10/2=5\). The design at the extremes is by far the most precise, and the narrow design is twenty times less precise than (E). A slope is measured all the better as the regressor is dispersed. Placing all observations at the two extremes has a price, however: it is no longer possible to check that the relationship is linear in between.

(c) We have:
\[\text{\textbf{Var}}(\widehat{a})=\sigma^2\left(\dfrac{1}{n}+\dfrac{\overline{\textbf{X}}^2}{\sum_i(X_i-\overline{\textbf{X}})^2}\right)=10\left(0.2+\dfrac{36}{40}\right)=11\qquad\text{\textbf{Cov}}(\widehat{a},\widehat{b})=-\dfrac{\overline{\textbf{X}}\,\sigma^2}{\sum_i(X_i-\overline{\textbf{X}})^2}=-\dfrac{6\times 10}{40}=-1.5\]
Here, the constant is poorly estimated, with a standard deviation of \(\sqrt{11}\approx 3.3\), because it corresponds to \(X=0\), far from the data. The covariance is negative because the estimated line always goes through the mean point, located to the right of the vertical axis: if the slope is overestimated, the line pivots around this point and crosses the axis lower, so that the constant is underestimated.""", 2)

# ---------------------------------------------------------------------------------------------- 2.4.3
ex('2.4.3', 'la pente des deux points extrêmes',
   E_FR + r""" On considère l'estimateur de la pente qui n'utilise que les deux magasins extrêmes : \(\widetilde{b}:=(Y_5-Y_1)/(X_5-X_1)\).

(a) Calculer \(\widetilde{b}\) sur les données. Montrer que \(\widetilde{b}\) est un estimateur linéaire sans biais de \(b\).

(b) Calculer \(\text{\textbf{Var}}(\widetilde{b})\) en fonction de \(\sigma^2\) et la comparer à \(\text{\textbf{Var}}(\widehat{b})=\sigma^2/40\).

(c) En quoi ce résultat illustre-t-il le théorème de Gauss-Markov ? Écrire \(\widetilde{b}\) sous la forme \(\sum_ic_iY_i\) et comparer \(\sum_ic_i^2\) à \(\sum_iw_i^2\).""",
   r"""(a) Sur les données, \(\widetilde{b}=(18-4)/(10-2)=14/8=1{,}75\), contre \(\widehat{b}=1{,}5\) pour les moindres carrés. On a \(Y_5-Y_1=b(X_5-X_1)+u_5-u_1\), d'où :
\[\widetilde{b}=b+\dfrac{u_5-u_1}{X_5-X_1}\]
Comme \(\mathbb{E}[u_5]=\mathbb{E}[u_1]=0\), on a \(\mathbb{E}[\widetilde{b}]=b\) : l'estimateur est sans biais. Il est linéaire en \(\textbf{Y}\), car c'est une combinaison linéaire de \(Y_1\) et de \(Y_5\).

(b) Les perturbations étant non corrélées et de même variance, on obtient :
\[\text{\textbf{Var}}(\widetilde{b})=\dfrac{\text{\textbf{Var}}(u_5)+\text{\textbf{Var}}(u_1)}{8^2}=\dfrac{2\sigma^2}{64}=\dfrac{\sigma^2}{32}\]
Ici, \(\sigma^2/32>\sigma^2/40\) : la variance de \(\widetilde{b}\) dépasse celle de \(\widehat{b}\) de 25 %. Avec \(\sigma^2=10\), l'écart-type passe de \(0{,}50\) à \(0{,}56\).

(c) Le théorème de Gauss-Markov affirme que, parmi les estimateurs linéaires sans biais, celui des moindres carrés a la plus petite variance : \(\widetilde{b}\) en est un exemple. On a \(\widetilde{b}=\sum_ic_iY_i\) avec \(c=(-1/8,0,0,0,1/8)\), d'où \(\sum_ic_i^2=2/64=0{,}03125\), alors que \(\sum_iw_i^2=0{,}01+0{,}0025+0+0{,}0025+0{,}01=0{,}025\). La variance d'un estimateur linéaire est \(\sigma^2\sum_ic_i^2\), et les poids des moindres carrés sont ceux qui la minimisent sous les contraintes d'absence de biais \(\sum_ic_i=0\) et \(\sum_ic_iX_i=1\). En négligeant les trois magasins du milieu, \(\widetilde{b}\) perd de l'information.""",
   'the slope of the two extreme points',
   E_EN + r""" Consider the slope estimator that only uses the two extreme shops: \(\widetilde{b}:=(Y_5-Y_1)/(X_5-X_1)\).

(a) Compute \(\widetilde{b}\) on the data. Show that \(\widetilde{b}\) is a linear unbiased estimator of \(b\).

(b) Compute \(\text{\textbf{Var}}(\widetilde{b})\) as a function of \(\sigma^2\) and compare it with \(\text{\textbf{Var}}(\widehat{b})=\sigma^2/40\).

(c) How does this result illustrate the Gauss-Markov theorem? Write \(\widetilde{b}\) in the form \(\sum_ic_iY_i\) and compare \(\sum_ic_i^2\) with \(\sum_iw_i^2\).""",
   r"""(a) On the data, \(\widetilde{b}=(18-4)/(10-2)=14/8=1.75\), against \(\widehat{b}=1.5\) for least squares. We have \(Y_5-Y_1=b(X_5-X_1)+u_5-u_1\), hence:
\[\widetilde{b}=b+\dfrac{u_5-u_1}{X_5-X_1}\]
Since \(\mathbb{E}[u_5]=\mathbb{E}[u_1]=0\), \(\mathbb{E}[\widetilde{b}]=b\): the estimator is unbiased. It is linear in \(\textbf{Y}\), as a linear combination of \(Y_1\) and \(Y_5\).

(b) The disturbances being uncorrelated and with the same variance:
\[\text{\textbf{Var}}(\widetilde{b})=\dfrac{\text{\textbf{Var}}(u_5)+\text{\textbf{Var}}(u_1)}{8^2}=\dfrac{2\sigma^2}{64}=\dfrac{\sigma^2}{32}\]
Here, \(\sigma^2/32>\sigma^2/40\): the variance of \(\widetilde{b}\) exceeds that of \(\widehat{b}\) by 25 %. With \(\sigma^2=10\), the standard deviation goes from \(0.50\) to \(0.56\).

(c) The Gauss-Markov theorem states that, among linear unbiased estimators, the least squares one has the smallest variance: \(\widetilde{b}\) is an example. We have \(\widetilde{b}=\sum_ic_iY_i\) with \(c=(-1/8,0,0,0,1/8)\), hence \(\sum_ic_i^2=2/64=0.03125\), whereas \(\sum_iw_i^2=0.01+0.0025+0+0.0025+0.01=0.025\). The variance of a linear estimator is \(\sigma^2\sum_ic_i^2\), and the least squares weights are those that minimise it under the unbiasedness constraints \(\sum_ic_i=0\) and \(\sum_ic_iX_i=1\). By neglecting the three middle shops, \(\widetilde{b}\) loses information.""", 2)

# ---------------------------------------------------------------------------------------------- 2.5.1
ex('2.5.1', 'estimer la variance des perturbations sur le jeu de données (E)',
   E_FR + r""" Les résidus de la régression valent \((-2,1,4,-3,0)\).

(a) Calculer la somme des carrés des résidus et l'estimateur sans biais \(\widehat{\sigma^2}\) de la variance des perturbations.

(b) Quel estimateur obtiendrait-on en divisant par \(n\) ? Quelle est son espérance, en fonction de \(\sigma^2\) ?

(c) Interpréter \(\sqrt{\widehat{\sigma^2}}\) dans les unités du problème.""",
   r"""(a) On a \(\text{SCR}=4+1+16+9+0=30\). L'estimateur sans biais divise par le nombre de degrés de liberté, \(n-2=3\), car deux paramètres ont été estimés :
\[\widehat{\sigma^2}=\dfrac{\text{SCR}}{n-2}=\dfrac{30}{3}=10\]

(b) En divisant par \(n=5\), on obtiendrait \(30/5=6\). Comme \(\mathbb{E}[\text{SCR}]=(n-2)\sigma^2\), l'espérance de cet estimateur vaut \((n-2)\sigma^2/n=3\sigma^2/5=0{,}6\sigma^2\) : il sous-estime la variance de 40 % en moyenne. Les résidus sont en effet plus petits que les perturbations, car la droite a été ajustée sur ces mêmes données ; diviser par \(n-2\) corrige exactement cet effet. Le biais disparaît quand \(n\) devient grand, mais il est considérable sur cinq observations.

(c) On a \(\sqrt{10}\approx 3{,}16\). Les ventes étant en dizaines de milliers d'euros, l'écart typique entre les ventes d'un magasin et la droite est d'environ 31 600 euros par mois, pour des ventes moyennes de 120 000 euros.""",
   'estimating the variance of the disturbances on the data set (E)',
   E_EN + r""" The residuals of the regression are \((-2,1,4,-3,0)\).

(a) Compute the residual sum of squares and the unbiased estimator \(\widehat{\sigma^2}\) of the variance of the disturbances.

(b) Which estimator would be obtained by dividing by \(n\)? What is its expectation, as a function of \(\sigma^2\)?

(c) Interpret \(\sqrt{\widehat{\sigma^2}}\) in the units of the problem.""",
   r"""(a) We have \(\text{SCR}=4+1+16+9+0=30\). The unbiased estimator divides by the number of degrees of freedom, \(n-2=3\), because two parameters have been estimated:
\[\widehat{\sigma^2}=\dfrac{\text{SCR}}{n-2}=\dfrac{30}{3}=10\]

(b) Dividing by \(n=5\) would give \(30/5=6\). Since \(\mathbb{E}[\text{SCR}]=(n-2)\sigma^2\), the expectation of this estimator is \((n-2)\sigma^2/n=3\sigma^2/5=0.6\sigma^2\): it underestimates the variance by 40 % on average. The residuals are indeed smaller than the disturbances, because the line has been fitted on these same data; dividing by \(n-2\) corrects exactly for this effect. The bias vanishes when \(n\) becomes large, but it is considerable with five observations.

(c) We have \(\sqrt{10}\approx 3.16\). Sales being in tens of thousands of euros, the typical gap between the sales of a shop and the line is about 31,600 euros a month, for average sales of 120,000 euros.""", 1)

# ---------------------------------------------------------------------------------------------- 2.5.2
ex('2.5.2', 'erreurs-types et intervalles de confiance sur le jeu de données (E)',
   E_FR + r""" On a trouvé \(\widehat{a}=3\), \(\widehat{b}=1{,}5\) et \(\widehat{\sigma^2}=10\). Le quantile d'ordre \(97{,}5\) % de la loi de Student à 3 degrés de liberté vaut \(3{,}182\).

(a) Calculer les erreurs-types \(\widehat{\sigma}_{\widehat{b}}\) et \(\widehat{\sigma}_{\widehat{a}}\).

(b) Construire l'intervalle de confiance à 95 % de \(b\). Contient-il 0 ? Qu'en conclure ?

(c) Combien de magasins faudrait-il, avec la même dispersion des dépenses de publicité et la même variance des perturbations, pour diviser l'erreur-type de la pente par deux ?""",
   r"""(a) Avec \(\sum_i(X_i-6)^2=40\), on obtient :
\[\widehat{\sigma}_{\widehat{b}}=\sqrt{\dfrac{\widehat{\sigma^2}}{\sum_i(X_i-\overline{\textbf{X}})^2}}=\sqrt{\dfrac{10}{40}}=0{,}5\qquad\widehat{\sigma}_{\widehat{a}}=\sqrt{\widehat{\sigma^2}\left(\dfrac{1}{n}+\dfrac{\overline{\textbf{X}}^2}{\sum_i(X_i-\overline{\textbf{X}})^2}\right)}=\sqrt{10\times 1{,}1}\approx 3{,}32\]

(b) L'intervalle vaut \(\widehat{b}\pm 3{,}182\times 0{,}5=1{,}5\pm 1{,}591\), soit \([-0{,}09;\,3{,}09]\). Il contient 0 : au niveau de confiance de 95 %, les données ne permettent pas d'exclure que la publicité soit sans lien avec les ventes, malgré un \(R^2\) de \(0{,}75\). Cinq observations et trois degrés de liberté donnent un quantile de Student élevé et un intervalle très large. Pour la constante, l'intervalle \(3\pm 3{,}182\times 3{,}32\), soit \([-7{,}55;\,13{,}55]\), est plus large encore.

(c) L'erreur-type de la pente vaut \(\sigma/\sqrt{n\,\widetilde{\text{\textbf{Var}}}(\textbf{X})}\) : à dispersion constante des dépenses, elle décroît comme \(1/\sqrt{n}\). Pour la diviser par deux, il faut multiplier \(n\) par 4, soit 20 magasins. Le gain serait même un peu plus grand en pratique, car avec 18 degrés de liberté le quantile de Student tombe à \(2{,}101\).""",
   'standard errors and confidence intervals on the data set (E)',
   E_EN + r""" The estimates are \(\widehat{a}=3\), \(\widehat{b}=1.5\) and \(\widehat{\sigma^2}=10\). The quantile of order \(97.5\) % of the Student distribution with 3 degrees of freedom is \(3.182\).

(a) Compute the standard errors \(\widehat{\sigma}_{\widehat{b}}\) and \(\widehat{\sigma}_{\widehat{a}}\).

(b) Build the 95 % confidence interval of \(b\). Does it contain 0? What can be concluded?

(c) How many shops would be needed, with the same dispersion of advertising expenditure and the same variance of the disturbances, to halve the standard error of the slope?""",
   r"""(a) With \(\sum_i(X_i-6)^2=40\):
\[\widehat{\sigma}_{\widehat{b}}=\sqrt{\dfrac{\widehat{\sigma^2}}{\sum_i(X_i-\overline{\textbf{X}})^2}}=\sqrt{\dfrac{10}{40}}=0.5\qquad\widehat{\sigma}_{\widehat{a}}=\sqrt{\widehat{\sigma^2}\left(\dfrac{1}{n}+\dfrac{\overline{\textbf{X}}^2}{\sum_i(X_i-\overline{\textbf{X}})^2}\right)}=\sqrt{10\times 1.1}\approx 3.32\]

(b) The interval is \(\widehat{b}\pm 3.182\times 0.5=1.5\pm 1.591\), that is \([-0.09;\,3.09]\). It contains 0: at the 95 % confidence level, the data do not rule out that advertising is unrelated to sales, despite an \(R^2\) of \(0.75\). Five observations and three degrees of freedom give a high Student quantile and a very wide interval. For the constant, the interval \(3\pm 3.182\times 3.32\), that is \([-7.55;\,13.55]\), is even wider.

(c) The standard error of the slope is \(\sigma/\sqrt{n\,\widetilde{\text{\textbf{Var}}}(\textbf{X})}\): for a constant dispersion of the expenditures, it decreases like \(1/\sqrt{n}\). To halve it, \(n\) must be multiplied by 4, that is 20 shops. The gain would even be a little larger in practice, because with 18 degrees of freedom the Student quantile falls to \(2.101\).""", 2)

# ---------------------------------------------------------------------------------------------- 2.5.3
ex('2.5.3', 'leviers et résidus standardisés sur le jeu de données (E)',
   E_FR + r""" Les résidus valent \((-2,1,4,-3,0)\) et \(\widehat{\sigma^2}=10\). Le levier de l'observation \(i\) est \(h_{ii}:=\frac{1}{n}+\frac{(X_i-\overline{\textbf{X}})^2}{\sum_j(X_j-\overline{\textbf{X}})^2}\), et \(\text{\textbf{Var}}(\widehat{u}_i)=\sigma^2(1-h_{ii})\).

(a) Calculer les cinq leviers et vérifier que leur somme vaut 2.

(b) Calculer la variance estimée de chaque résidu, puis les résidus standardisés \(\widehat{u}_i/\sqrt{\widehat{\sigma^2}(1-h_{ii})}\).

(c) Le cinquième magasin a un résidu nul. Faut-il en conclure qu'il est parfaitement conforme au modèle ?""",
   r"""(a) On a \(\overline{\textbf{X}}=6\) et \(\sum_j(X_j-6)^2=40\), d'où \(h_{11}=0{,}2+16/40=0{,}6\), \(h_{22}=0{,}2+4/40=0{,}3\), \(h_{33}=0{,}2+0=0{,}2\), \(h_{44}=0{,}3\) et \(h_{55}=0{,}6\). Leur somme vaut \(0{,}6+0{,}3+0{,}2+0{,}3+0{,}6=2\), le nombre de paramètres estimés : c'est la trace de la matrice de projection.

(b) Les variances estimées valent \(10(1-h_{ii})\), soit 4, 7, 8, 7 et 4. Les résidus standardisés valent \(-2/\sqrt{4}=-1\), \(1/\sqrt{7}\approx 0{,}38\), \(4/\sqrt{8}\approx 1{,}41\), \(-3/\sqrt{7}\approx -1{,}13\) et \(0\). Aucun ne dépasse 2 en valeur absolue : aucun magasin n'apparaît comme atypique. Le troisième a le plus grand résidu brut, et il garde le plus grand résidu standardisé.

(c) Non. Le cinquième magasin a le plus grand levier, \(0{,}6\) : situé à l'extrémité de l'échantillon, il attire la droite vers lui, et son résidu est mécaniquement petit. La variance de son résidu ne vaut que \(0{,}4\sigma^2\), contre \(0{,}8\sigma^2\) pour le magasin central. Un point influent peut ainsi avoir un petit résidu précisément parce qu'il a déplacé la droite ; pour juger son influence, on refait l'estimation sans lui, ou l'on calcule la distance de Cook.""",
   'leverages and standardised residuals on the data set (E)',
   E_EN + r""" The residuals are \((-2,1,4,-3,0)\) and \(\widehat{\sigma^2}=10\). The leverage of observation \(i\) is \(h_{ii}:=\frac{1}{n}+\frac{(X_i-\overline{\textbf{X}})^2}{\sum_j(X_j-\overline{\textbf{X}})^2}\), and \(\text{\textbf{Var}}(\widehat{u}_i)=\sigma^2(1-h_{ii})\).

(a) Compute the five leverages and check that their sum is 2.

(b) Compute the estimated variance of each residual, then the standardised residuals \(\widehat{u}_i/\sqrt{\widehat{\sigma^2}(1-h_{ii})}\).

(c) The fifth shop has a zero residual. Should one conclude that it perfectly fits the model?""",
   r"""(a) We have \(\overline{\textbf{X}}=6\) and \(\sum_j(X_j-6)^2=40\), hence \(h_{11}=0.2+16/40=0.6\), \(h_{22}=0.2+4/40=0.3\), \(h_{33}=0.2+0=0.2\), \(h_{44}=0.3\) and \(h_{55}=0.6\). Their sum is \(0.6+0.3+0.2+0.3+0.6=2\), the number of estimated parameters: it is the trace of the projection matrix.

(b) The estimated variances are \(10(1-h_{ii})\), that is 4, 7, 8, 7 and 4. The standardised residuals are \(-2/\sqrt{4}=-1\), \(1/\sqrt{7}\approx 0.38\), \(4/\sqrt{8}\approx 1.41\), \(-3/\sqrt{7}\approx -1.13\) and \(0\). None exceeds 2 in absolute value: no shop appears atypical. The third has the largest raw residual, and it keeps the largest standardised residual.

(c) No. The fifth shop has the largest leverage, \(0.6\): located at the end of the sample, it pulls the line towards itself, and its residual is mechanically small. The variance of its residual is only \(0.4\sigma^2\), against \(0.8\sigma^2\) for the central shop. An influential point can thus have a small residual precisely because it has moved the line; to judge its influence, the estimation is redone without it, or Cook's distance is computed.""", 2)

# ---------------------------------------------------------------------------------------------- 2.6.1
ex('2.6.1', 'supprimer la constante sur le jeu de données (E)',
   E_FR + r""" Avec constante, on a trouvé \(\widehat{a}=3\), \(\widehat{b}=1{,}5\), \(\text{SCR}=30\) et \(R^2=0{,}75\). On estime maintenant le modèle sans constante \(Y_i=bX_i+u_i\).

(a) Calculer l'estimateur \(\widetilde{b}=\sum_iX_iY_i/\sum_iX_i^2\).

(b) Calculer les résidus, leur somme et la somme de leurs carrés. Comparer au modèle avec constante.

(c) Calculer le coefficient de détermination non centré \(1-\text{SCR}/\sum_iY_i^2\). Peut-on le comparer au \(R^2\) du modèle avec constante ? Faut-il retirer la constante ?""",
   r"""(a) On a \(\sum_iX_iY_i=8+40+96+96+180=420\) et \(\sum_iX_i^2=4+16+36+64+100=220\), d'où \(\widetilde{b}=420/220=21/11\approx 1{,}909\). La pente est plus forte qu'avec constante : forcée à passer par l'origine, la droite doit se redresser pour rejoindre le nuage.

(b) Les résidus valent \(Y_i-\frac{21}{11}X_i\), soit \(\frac{2}{11}\), \(\frac{26}{11}\), \(\frac{50}{11}\), \(-\frac{36}{11}\) et \(-\frac{12}{11}\), c'est-à-dire environ \(0{,}18\), \(2{,}36\), \(4{,}55\), \(-3{,}27\) et \(-1{,}09\). Leur somme vaut \(30/11\approx 2{,}73\) : sans constante, les résidus ne sont plus de somme nulle. La somme de leurs carrés vaut \(\sum_iY_i^2-\widetilde{b}\sum_iX_iY_i=840-\frac{21}{11}\times 420=\frac{420}{11}\approx 38{,}2\), contre 30 avec constante : retirer une variable ne peut qu'augmenter la somme des carrés des résidus.

(c) On trouve \(1-38{,}2/840=21/22\approx 0{,}955\), bien plus que \(0{,}75\), alors que l'ajustement est moins bon. Ce coefficient mesure la part de \(\sum_iY_i^2\) expliquée, et non celle de la dispersion autour de la moyenne : les deux ne sont pas comparables. Quant à la constante, son erreur-type vaut \(3{,}3\) et elle n'est pas significativement différente de 0 ; mais l'économie du problème ne justifie pas de l'imposer à 0, car rien n'indique que les ventes seraient nulles sans publicité. On garde donc la constante.""",
   'removing the constant on the data set (E)',
   E_EN + r""" With a constant, the results were \(\widehat{a}=3\), \(\widehat{b}=1.5\), \(\text{SCR}=30\) and \(R^2=0.75\). The model without a constant \(Y_i=bX_i+u_i\) is now estimated.

(a) Compute the estimator \(\widetilde{b}=\sum_iX_iY_i/\sum_iX_i^2\).

(b) Compute the residuals, their sum and the sum of their squares. Compare with the model with a constant.

(c) Compute the uncentred coefficient of determination \(1-\text{SCR}/\sum_iY_i^2\). Can it be compared with the \(R^2\) of the model with a constant? Should the constant be removed?""",
   r"""(a) We have \(\sum_iX_iY_i=8+40+96+96+180=420\) and \(\sum_iX_i^2=4+16+36+64+100=220\), hence \(\widetilde{b}=420/220=21/11\approx 1.909\). The slope is steeper than with a constant: forced through the origin, the line has to rise more steeply to reach the cloud.

(b) The residuals are \(Y_i-\frac{21}{11}X_i\), that is \(\frac{2}{11}\), \(\frac{26}{11}\), \(\frac{50}{11}\), \(-\frac{36}{11}\) and \(-\frac{12}{11}\), or about \(0.18\), \(2.36\), \(4.55\), \(-3.27\) and \(-1.09\). Their sum is \(30/11\approx 2.73\): without a constant, the residuals no longer sum to zero. The sum of their squares is \(\sum_iY_i^2-\widetilde{b}\sum_iX_iY_i=840-\frac{21}{11}\times 420=\frac{420}{11}\approx 38.2\), against 30 with a constant: removing a variable can only increase the residual sum of squares.

(c) This gives \(1-38.2/840=21/22\approx 0.955\), far more than \(0.75\), whereas the fit is worse. This coefficient measures the share of \(\sum_iY_i^2\) that is explained, not that of the dispersion around the mean: the two are not comparable. As for the constant, its standard error is \(3.3\) and it is not significantly different from 0; but the economics of the problem does not justify setting it to 0, since nothing suggests that sales would be zero without advertising. The constant is therefore kept.""", 2)

# ---------------------------------------------------------------------------------------------- 2.6.2
ex('2.6.2', 'changer les unités du jeu de données (E)',
   E_FR + r""" On a trouvé \(\widehat{Y}=3+1{,}5X\), avec une erreur-type de \(0{,}5\) pour la pente et \(R^2=0{,}75\).

(a) On exprime les ventes en milliers d'euros au lieu de dizaines de milliers. Que deviennent \(\widehat{a}\), \(\widehat{b}\), l'erreur-type de la pente et \(R^2\) ?

(b) On exprime maintenant la publicité en euros, les ventes restant en dizaines de milliers d'euros. Mêmes questions.

(c) On mesure les ventes par leur écart à un objectif de 10, c'est-à-dire par \(Y_i-10\). Que deviennent les estimations ? La statistique de Student de la pente change-t-elle dans l'un des trois cas ?""",
   r"""(a) Les ventes en milliers d'euros valent \(10Y_i\). Multiplier la variable expliquée par 10 multiplie les deux coefficients et les erreurs-types par 10 : \(\widehat{a}=30\), \(\widehat{b}=15\) et une erreur-type de 5 pour la pente. Le coefficient de détermination, rapport de deux sommes de carrés toutes deux multipliées par 100, reste égal à \(0{,}75\). Le sens économique est inchangé : mille euros de publicité sont associés à quinze milliers d'euros de ventes.

(b) La publicité en euros vaut \(1~000X_i\). Multiplier le régresseur par 1 000 divise la pente et son erreur-type par 1 000 : \(\widehat{b}=0{,}0015\), soit 15 euros de ventes, exprimés en dizaines de milliers, par euro de publicité, avec une erreur-type de \(0{,}0005\). La constante, valeur prédite pour une publicité nulle, ne change pas, et \(R^2\) non plus.

(c) Une translation de la variable expliquée ne modifie que la constante, qui devient \(3-10=-7\) ; la pente, son erreur-type et \(R^2\) sont inchangés, puisque les écarts à la moyenne ne bougent pas. Dans les trois cas, la statistique de Student de la pente, \(\widehat{b}/\widehat{\sigma}_{\widehat{b}}=3\), est la même : un changement d'unité modifie les valeurs des coefficients, jamais les conclusions des tests.""",
   'changing the units of the data set (E)',
   E_EN + r""" The estimated line is \(\widehat{Y}=3+1.5X\), with a standard error of \(0.5\) for the slope and \(R^2=0.75\).

(a) Sales are expressed in thousands of euros instead of tens of thousands. What become \(\widehat{a}\), \(\widehat{b}\), the standard error of the slope and \(R^2\)?

(b) Advertising is now expressed in euros, sales remaining in tens of thousands of euros. Same questions.

(c) Sales are measured by their gap to a target of 10, that is by \(Y_i-10\). What become the estimates? Does the Student statistic of the slope change in any of the three cases?""",
   r"""(a) Sales in thousands of euros are \(10Y_i\). Multiplying the dependent variable by 10 multiplies the two coefficients and the standard errors by 10: \(\widehat{a}=30\), \(\widehat{b}=15\) and a standard error of 5 for the slope. The coefficient of determination, a ratio of two sums of squares both multiplied by 100, remains equal to \(0.75\). The economic meaning is unchanged: a thousand euros of advertising are associated with fifteen thousand euros of sales.

(b) Advertising in euros is \(1~000X_i\). Multiplying the regressor by 1,000 divides the slope and its standard error by 1,000: \(\widehat{b}=0.0015\), that is 15 euros of sales, expressed in tens of thousands, per euro of advertising, with a standard error of \(0.0005\). The constant, the predicted value for zero advertising, does not change, nor does \(R^2\).

(c) A shift of the dependent variable only modifies the constant, which becomes \(3-10=-7\); the slope, its standard error and \(R^2\) are unchanged, since the deviations from the mean do not move. In the three cases, the Student statistic of the slope, \(\widehat{b}/\widehat{\sigma}_{\widehat{b}}=3\), is the same: a change of unit modifies the values of the coefficients, never the conclusions of the tests.""", 1)

# ---------------------------------------------------------------------------------------------- 2.6.3
ex('2.6.3', 'élasticité-prix et recette d’un producteur',
   r"""On estime la demande d'un bien par le modèle log-log \(\ln(Q_i)=4-1{,}2\ln(P_i)+u_i\), où \(Q_i\) est la quantité demandée et \(P_i\) le prix.

(a) Interpréter le coefficient \(-1{,}2\). Que vaut la variation approchée de la quantité demandée après une hausse de 1 % du prix ?

(b) Calculer la variation exacte de la quantité demandée après une hausse de 10 % du prix.

(c) La recette du producteur vaut \(P\times Q\). Comment varie-t-elle après une hausse de 10 % du prix ? Le producteur a-t-il intérêt à augmenter son prix ?""",
   r"""(a) Dans un modèle log-log, la pente est une élasticité : une hausse de 1 % du prix est associée à une baisse d'environ \(1{,}2\) % de la quantité demandée. L'élasticité est la même quel que soit le niveau du prix, ce qui est l'hypothèse propre à cette forme de modèle. Elle dépasse 1 en valeur absolue : la demande est élastique.

(b) Le modèle s'écrit \(Q=e^{4}P^{-1{,}2}e^{u}\). Si le prix est multiplié par \(1{,}1\), la quantité est multipliée par \(1{,}1^{-1{,}2}=e^{-1{,}2\ln(1{,}1)}=e^{-0{,}1144}\approx 0{,}892\) : elle baisse de \(10{,}8\) %. L'approximation \(10\times 1{,}2=12\) % surestime la baisse, car une hausse de 10 % n'est plus une petite variation.

(c) La recette vaut \(PQ=e^{4}P^{-0{,}2}e^{u}\). Si le prix est multiplié par \(1{,}1\), elle est multipliée par \(1{,}1\times 0{,}892=1{,}1^{-0{,}2}\approx 0{,}981\) : elle baisse de \(1{,}9\) %. Avec une demande élastique, la baisse des quantités l'emporte sur la hausse du prix, et augmenter le prix fait baisser la recette. Le producteur pourrait au contraire accroître sa recette en baissant son prix, à condition que ses coûts le permettent, car son profit dépend aussi de ce que coûtent les quantités supplémentaires.""",
   'price elasticity and a producer’s revenue',
   r"""The demand for a good is estimated by the log-log model \(\ln(Q_i)=4-1.2\ln(P_i)+u_i\), where \(Q_i\) is the quantity demanded and \(P_i\) the price.

(a) Interpret the coefficient \(-1.2\). What is the approximate change in the quantity demanded after a 1 % rise in the price?

(b) Compute the exact change in the quantity demanded after a 10 % rise in the price.

(c) The producer's revenue is \(P\times Q\). How does it change after a 10 % rise in the price? Does the producer gain from raising the price?""",
   r"""(a) In a log-log model, the slope is an elasticity: a 1 % rise in the price is associated with a fall of about \(1.2\) % in the quantity demanded. The elasticity is the same whatever the level of the price, which is the assumption specific to this form of model. It exceeds 1 in absolute value: demand is elastic.

(b) The model can be written \(Q=e^{4}P^{-1.2}e^{u}\). If the price is multiplied by \(1.1\), the quantity is multiplied by \(1.1^{-1.2}=e^{-1.2\ln(1.1)}=e^{-0.1144}\approx 0.892\): it falls by \(10.8\) %. The approximation \(10\times 1.2=12\) % overestimates the fall, because a rise of 10 % is no longer a small change.

(c) The revenue is \(PQ=e^{4}P^{-0.2}e^{u}\). If the price is multiplied by \(1.1\), it is multiplied by \(1.1\times 0.892=1.1^{-0.2}\approx 0.981\): it falls by \(1.9\) %. With an elastic demand, the fall in quantities outweighs the rise in the price, and raising the price lowers the revenue. The producer could on the contrary increase revenue by lowering the price, provided that costs allow it, since profit also depends on what the additional quantities cost.""", 2)
