"""Économétrie, chapitre 7 (compléments, cp/cp7.tex) : points à retenir et questions (P), exercices de fin de page
(FIN, TITRES), glossaire (GL) et codes Python (PY), en français et en anglais, structures parallèles. Les
traductions sont écrites par cp/gen_trad.py dans i18n/en/donnees-cp.txt. Les résultats cités dans le cours viennent
de R ; les codes Python donnent les mêmes estimations, aux tirages du bootstrap près."""

P, P_EN = {}, {}
FIN, FIN_EN, TITRES, TITRES_EN = {}, {}, {}, {}
VF = ['Vrai', 'Faux']
VF_EN = ['True', 'False']

# ---------------------------------------------------------------------------- 7.1.1 Poisson
P['7.1.1'] = dict(
    retenir=['Dans le modèle de Poisson, l’espérance conditionnelle vaut \\(\\exp(\\textbf{x}_i^T\\textbf{b})\\) et est égale à la variance ; \\(\\exp(b_j)\\) est le rapport des taux d’incidence.',
             'L’estimateur de Poisson reste convergent si seule l’espérance conditionnelle est bien spécifiée, mais il faut alors des écarts-types robustes.',
             'En cas de surdispersion, la loi binomiale négative, mélange de lois de Poisson, autorise une variance \\(\\lambda_i+\\lambda_i^2/\\theta\\) supérieure à l’espérance.'],
    qcm=[('Dans un modèle de Poisson, le coefficient d’une variable vaut 0,10. Une hausse d’une unité de cette variable multiplie le nombre moyen d’événements par :', ['0,10', '1,10', '\\(\\exp(0{,}10)\\approx 1{,}105\\)', '\\(\\ln(0{,}10)\\)'], 2,
          'Le logarithme de l’espérance augmente de 0,10 : l’espérance est multipliée par \\(\\exp(0{,}10)\\), soit une hausse d’environ 10,5 %.'),
         ('Dans le modèle de Poisson, la variance conditionnelle de \\(Y_i\\) est :', ['égale à 1', 'égale à l’espérance conditionnelle', 'égale au carré de l’espérance conditionnelle', 'libre'], 1,
          'C’est l’équidispersion, propriété de la loi de Poisson : \\(\\text{\\textbf{Var}}(Y)=\\mathbb{E}[Y]=\\lambda\\).'),
         ('Si les données sont surdispersées mais que l’espérance conditionnelle est bien spécifiée, l’estimateur de Poisson est :', ['biaisé et non convergent', 'convergent, avec des écarts-types usuels sous-estimés', 'convergent, avec des écarts-types usuels exacts', 'impossible à calculer'], 1,
          'Les équations de vraisemblance ne dépendent que de l’espérance : c’est un pseudo-maximum de vraisemblance. Les écarts-types usuels supposent l’équidispersion.'),
         ('Dans un modèle de Poisson avec constante, la moyenne des valeurs ajustées est égale à la moyenne des \\(Y_i\\).', VF, 0,
          'C’est la première équation de vraisemblance, associée à la constante.')])
P_EN['7.1.1'] = dict(
    retenir=['In the Poisson model, the conditional expectation is \\(\\exp(\\textbf{x}_i^T\\textbf{b})\\) and equals the variance; \\(\\exp(b_j)\\) is the incidence rate ratio.',
             'The Poisson estimator remains consistent if only the conditional expectation is correctly specified, but robust standard errors are then needed.',
             'In the presence of overdispersion, the negative binomial distribution, a mixture of Poisson distributions, allows a variance \\(\\lambda_i+\\lambda_i^2/\\theta\\) greater than the expectation.'],
    qcm=[('In a Poisson model, the coefficient of a variable is 0.10. A one-unit increase in this variable multiplies the mean number of events by:', ['0.10', '1.10', '\\(\\exp(0.10)\\approx 1.105\\)', '\\(\\ln(0.10)\\)'], 2,
          'The logarithm of the expectation increases by 0.10: the expectation is multiplied by \\(\\exp(0.10)\\), an increase of about 10.5%.'),
         ('In the Poisson model, the conditional variance of \\(Y_i\\) is:', ['equal to 1', 'equal to the conditional expectation', 'equal to the square of the conditional expectation', 'unrestricted'], 1,
          'This is equidispersion, a property of the Poisson distribution: \\(\\text{\\textbf{Var}}(Y)=\\mathbb{E}[Y]=\\lambda\\).'),
         ('If the data are overdispersed but the conditional expectation is correctly specified, the Poisson estimator is:', ['biased and inconsistent', 'consistent, with underestimated usual standard errors', 'consistent, with exact usual standard errors', 'impossible to compute'], 1,
          'The likelihood equations depend only on the expectation: it is a pseudo-maximum likelihood estimator. The usual standard errors assume equidispersion.'),
         ('In a Poisson model with an intercept, the mean of the fitted values equals the mean of the \\(Y_i\\).', VF_EN, 0,
          'This is the first likelihood equation, associated with the intercept.')])
FIN['7.1.1'] = [(r"""Un assureur modélise le nombre annuel de sinistres \(Y_i\) d'un assuré par un modèle de Poisson, avec une constante, l'âge du conducteur en dizaines d'années \(A_i\) et une indicatrice \(U_i\) de conduite en ville. L'estimation donne \(\widehat{b}_0=-1{,}2\), \(\widehat{b}_A=-0{,}15\) et \(\widehat{b}_U=0{,}4\).

(a) Calculer le nombre moyen de sinistres prévu pour un conducteur de 30 ans qui roule en ville.

(b) Interpréter \(\exp(\widehat{b}_U)\) et \(\exp(\widehat{b}_A)\).

(c) Calculer, pour ce conducteur, la probabilité de n'avoir aucun sinistre dans l'année.

(d) Dans l'échantillon, la moyenne de \(Y_i\) vaut 0,25 et sa variance 0,40. Qu'en conclure, et que faire ?""",
                 r"""(a) On a \(A_i=3\) et \(U_i=1\), donc \(\widehat{\lambda}=\exp(-1{,}2-0{,}15\times 3+0{,}4)=\exp(-1{,}25)\approx 0{,}287\) sinistre par an.

(b) On a \(\exp(0{,}4)\approx 1{,}49\) : à âge égal, conduire en ville multiplie le nombre moyen de sinistres par 1,49, soit une hausse de 49 %. On a \(\exp(-0{,}15)\approx 0{,}86\) : dix ans de plus réduisent le nombre moyen de sinistres de 14 %.

(c) On a \(\P(Y=0)=\mathrm{e}^{-\widehat{\lambda}}=\mathrm{e}^{-0{,}287}\approx 0{,}75\).

(d) La variance dépasse nettement la moyenne, alors que le modèle de Poisson les suppose égales (une fois les variables explicatives prises en compte) : les données semblent surdispersées. On le vérifie par le test de Cameron et Trivedi ; si la surdispersion est confirmée, on garde les coefficients mais on utilise des écarts-types robustes, ou l'on estime un modèle binomial négatif.""")]
FIN_EN['7.1.1'] = [(r"""An insurer models the annual number of claims \(Y_i\) of a policyholder with a Poisson model, with an intercept, the driver's age in decades \(A_i\) and an indicator \(U_i\) of urban driving. The estimation gives \(\widehat{b}_0=-1.2\), \(\widehat{b}_A=-0.15\) and \(\widehat{b}_U=0.4\).

(a) Compute the predicted mean number of claims for a 30-year-old driver who drives in town.

(b) Interpret \(\exp(\widehat{b}_U)\) and \(\exp(\widehat{b}_A)\).

(c) Compute, for this driver, the probability of having no claim in the year.

(d) In the sample, the mean of \(Y_i\) is 0.25 and its variance 0.40. What can be concluded, and what should be done?""",
                    r"""(a) We have \(A_i=3\) and \(U_i=1\), so \(\widehat{\lambda}=\exp(-1.2-0.15\times 3+0.4)=\exp(-1.25)\approx 0.287\) claims per year.

(b) We have \(\exp(0.4)\approx 1.49\): at equal age, driving in town multiplies the mean number of claims by 1.49, an increase of 49%. We have \(\exp(-0.15)\approx 0.86\): ten more years reduce the mean number of claims by 14%.

(c) We have \(\P(Y=0)=\mathrm{e}^{-\widehat{\lambda}}=\mathrm{e}^{-0.287}\approx 0.75\).

(d) The variance clearly exceeds the mean, whereas the Poisson model assumes they are equal (once the explanatory variables are taken into account): the data seem overdispersed. This is checked with the Cameron and Trivedi test; if overdispersion is confirmed, the coefficients are kept but robust standard errors are used, or a negative binomial model is estimated.""")]
TITRES['7.1.1'] = ['nombre de sinistres et modèle de Poisson']
TITRES_EN['7.1.1'] = ['number of claims and Poisson model']

# ---------------------------------------------------------------------------- 7.1.2 Tobit
P['7.1.2'] = dict(
    retenir=['Le modèle Tobit représente une variable nulle pour une partie de la population comme la partie positive d’une variable latente gaussienne : \\(Y_i=\\max(0,\\textbf{x}_i^T\\textbf{b}+u_i)\\).',
             'Les moindres carrés sont biaisés, sur tout l’échantillon comme sur les seules observations positives, car l’espérance conditionnelle n’est pas linéaire.',
             'Les coefficients portent sur la variable latente ; l’effet marginal sur l’espérance de la variable observée vaut \\(\\Phi(z_i)\\,b_j\\).'],
    qcm=[('Dans un modèle Tobit, la probabilité qu’une observation soit nulle vaut :', ['\\(\\Phi(z_i)\\)', '\\(1-\\Phi(z_i)\\)', '\\(\\varphi(z_i)\\)', '\\(1/2\\)'], 1,
          'On a \\(Y_i=0\\) si \\(u_i/\\sigma\\leq -z_i\\), événement de probabilité \\(\\Phi(-z_i)=1-\\Phi(z_i)\\).'),
         ('Un coefficient Tobit vaut 2, et la probabilité moyenne d’être non censuré 0,4. L’effet marginal moyen sur l’espérance de la variable observée vaut :', ['2', '0,8', '5', '0,4'], 1,
          'L’effet marginal est \\(\\Phi(z_i)\\,b_j\\) ; en moyenne, \\(0{,}4\\times 2=0{,}8\\).'),
         ('Restreindre l’échantillon aux observations strictement positives et appliquer les moindres carrés donne des estimateurs sans biais de \\(\\textbf{b}\\).', VF, 1,
          'Sur ces observations, l’espérance contient le terme \\(\\sigma\\varphi(z_i)/\\Phi(z_i)\\), corrélé aux variables explicatives : c’est une variable omise.'),
         ('Si les perturbations du modèle Tobit sont hétéroscédastiques, l’estimateur du maximum de vraisemblance :', ['reste convergent', 'n’est plus convergent', 'devient celui des moindres carrés', 'n’existe plus'], 1,
          'La vraisemblance repose sur la normalité et l’homoscédasticité ; si elles sont fausses, l’estimateur ne converge plus vers \\(\\textbf{b}\\).')])
P_EN['7.1.2'] = dict(
    retenir=['The Tobit model represents a variable that is zero for part of the population as the positive part of a Gaussian latent variable: \\(Y_i=\\max(0,\\textbf{x}_i^T\\textbf{b}+u_i)\\).',
             'Least squares are biased, on the whole sample as on the positive observations only, because the conditional expectation is not linear.',
             'The coefficients refer to the latent variable; the marginal effect on the expectation of the observed variable is \\(\\Phi(z_i)\\,b_j\\).'],
    qcm=[('In a Tobit model, the probability that an observation is zero is:', ['\\(\\Phi(z_i)\\)', '\\(1-\\Phi(z_i)\\)', '\\(\\varphi(z_i)\\)', '\\(1/2\\)'], 1,
          'We have \\(Y_i=0\\) if \\(u_i/\\sigma\\leq -z_i\\), an event of probability \\(\\Phi(-z_i)=1-\\Phi(z_i)\\).'),
         ('A Tobit coefficient is 2, and the mean probability of being uncensored is 0.4. The average marginal effect on the expectation of the observed variable is:', ['2', '0.8', '5', '0.4'], 1,
          'The marginal effect is \\(\\Phi(z_i)\\,b_j\\); on average, \\(0.4\\times 2=0.8\\).'),
         ('Restricting the sample to strictly positive observations and applying least squares gives unbiased estimators of \\(\\textbf{b}\\).', VF_EN, 1,
          'On these observations, the expectation contains the term \\(\\sigma\\varphi(z_i)/\\Phi(z_i)\\), correlated with the explanatory variables: it is an omitted variable.'),
         ('If the disturbances of the Tobit model are heteroscedastic, the maximum likelihood estimator:', ['remains consistent', 'is no longer consistent', 'becomes the least squares estimator', 'no longer exists'], 1,
          'The likelihood relies on normality and homoscedasticity; if they are false, the estimator no longer converges to \\(\\textbf{b}\\).')])
FIN['7.1.2'] = [(r"""On estime un modèle Tobit des heures hebdomadaires de bénévolat \(Y_i\), nulles pour 70 % des individus. Pour un individu donné, l'indice estimé vaut \(\textbf{x}_i^T\widehat{\textbf{b}}=-1\), avec \(\widehat{\sigma}=4\). Le coefficient de l'âge, en années, vaut \(\widehat{b}_{\text{âge}}=0{,}2\). On donne \(\Phi(-0{,}25)\approx 0{,}401\) et \(\varphi(0{,}25)\approx 0{,}387\).

(a) Calculer la probabilité que cet individu fasse du bénévolat.

(b) Calculer l'espérance de ses heures de bénévolat, puis cette espérance sachant qu'il en fait.

(c) Calculer l'effet marginal d'une année d'âge supplémentaire sur l'espérance de ses heures de bénévolat, et le comparer au coefficient.""",
                 r"""(a) On a \(z_i=-1/4=-0{,}25\) et \(\P(Y_i>0)=\Phi(z_i)\approx 0{,}401\).

(b) On a \(\mathbb{E}[Y_i]=\Phi(z_i)\,\textbf{x}_i^T\widehat{\textbf{b}}+\widehat{\sigma}\varphi(z_i)\approx 0{,}401\times(-1)+4\times 0{,}387\approx 1{,}147\) heure. Sachant qu'il fait du bénévolat, \(\mathbb{E}[Y_i\,|\,Y_i>0]=\mathbb{E}[Y_i]/\P(Y_i>0)\approx 1{,}147/0{,}401\approx 2{,}86\) heures, ce que l'on retrouve par la formule \(-1+4\times 0{,}387/0{,}401\).

(c) L'effet marginal vaut \(\Phi(z_i)\,\widehat{b}_{\text{âge}}\approx 0{,}401\times 0{,}2\approx 0{,}080\) heure par année d'âge, soit environ 40 % du coefficient : le coefficient mesure l'effet sur la variable latente, dont seule la partie positive est observée.""")]
FIN_EN['7.1.2'] = [(r"""A Tobit model of weekly volunteering hours \(Y_i\), zero for 70% of individuals, is estimated. For a given individual, the estimated index is \(\textbf{x}_i^T\widehat{\textbf{b}}=-1\), with \(\widehat{\sigma}=4\). The coefficient of age, in years, is \(\widehat{b}_{\text{age}}=0.2\). We give \(\Phi(-0.25)\approx 0.401\) and \(\varphi(0.25)\approx 0.387\).

(a) Compute the probability that this individual volunteers.

(b) Compute the expectation of his volunteering hours, then this expectation given that he volunteers.

(c) Compute the marginal effect of one more year of age on the expectation of his volunteering hours, and compare it with the coefficient.""",
                    r"""(a) We have \(z_i=-1/4=-0.25\) and \(\P(Y_i>0)=\Phi(z_i)\approx 0.401\).

(b) We have \(\mathbb{E}[Y_i]=\Phi(z_i)\,\textbf{x}_i^T\widehat{\textbf{b}}+\widehat{\sigma}\varphi(z_i)\approx 0.401\times(-1)+4\times 0.387\approx 1.147\) hours. Given that he volunteers, \(\mathbb{E}[Y_i\,|\,Y_i>0]=\mathbb{E}[Y_i]/\P(Y_i>0)\approx 1.147/0.401\approx 2.86\) hours, which is also obtained by the formula \(-1+4\times 0.387/0.401\).

(c) The marginal effect is \(\Phi(z_i)\,\widehat{b}_{\text{age}}\approx 0.401\times 0.2\approx 0.080\) hours per year of age, about 40% of the coefficient: the coefficient measures the effect on the latent variable, only the positive part of which is observed.""")]
TITRES['7.1.2'] = ['probabilité, espérance et effet marginal dans un modèle Tobit']
TITRES_EN['7.1.2'] = ['probability, expectation and marginal effect in a Tobit model']

# ---------------------------------------------------------------------------- 7.1.3 Heckman
P['7.1.3'] = dict(
    retenir=['Lorsque \\(Y_i\\) n’est observée que pour un sous-échantillon qui s’est sélectionné lui-même, l’espérance sur ce sous-échantillon contient le terme \\(\\rho\\sigma\\lambda(\\textbf{z}_i^T\\textbf{g})\\), où \\(\\lambda=\\varphi/\\Phi\\) est l’inverse du ratio de Mills.',
             'La correction de Heckman estime un probit de sélection, puis ajoute \\(\\widehat{\\lambda}_i\\) à la régression de \\(Y_i\\) sur l’échantillon sélectionné ; le test de nullité de son coefficient teste l’absence de biais de sélection.',
             'Une identification solide demande une restriction d’exclusion : une variable qui influence la sélection sans influencer directement \\(Y_i\\).'],
    qcm=[('Les moindres carrés sur l’échantillon sélectionné sont biaisés lorsque :', ['\\(\\rho=0\\)', r"""\(\rho\neq 0\) et l’inverse du ratio de Mills est corrélé aux variables explicatives""", 'l’échantillon est grand', 'l’équation de sélection est un probit'], 1,
          'Le terme omis est \\(\\rho\\sigma\\lambda(\\textbf{z}_i^T\\textbf{g})\\) : il est nul si \\(\\rho=0\\), et ne biaise les coefficients que s’il est corrélé à \\(\\textbf{x}_i\\).'),
         ('Dans la seconde étape de la méthode de Heckman, le coefficient de \\(\\widehat{\\lambda}_i\\) estime :', ['\\(\\rho\\)', '\\(\\sigma\\)', '\\(\\rho\\sigma\\)', '\\(\\textbf{g}\\)'], 2,
          'D’après l’espérance sur l’échantillon sélectionné, \\(\\lambda\\) est multipliée par \\(\\rho\\sigma\\).'),
         ('Pourquoi la variance de la perturbation de l’équation de sélection est-elle fixée à 1 ?', ['Par commodité de calcul seulement', 'Parce que seul le signe de la variable latente de sélection est observé', 'Parce que la sélection est aléatoire', 'Parce que \\(\\rho=1\\)'], 1,
          'Multiplier \\(\\textbf{g}\\) et \\(v_i\\) par la même constante positive ne change pas \\(D_i\\) : l’échelle n’est pas identifiée.'),
         ('Sans restriction d’exclusion, le modèle de Heckman n’est identifié que par la non-linéarité de \\(\\lambda\\), et les estimations sont souvent très imprécises.', VF, 0,
          r"""On remarque que \(\widehat{\lambda}_i\) est alors une fonction presque linéaire de \(\textbf{x}_i\) sur l’étendue des données, donc très corrélée avec elles.""")])
P_EN['7.1.3'] = dict(
    retenir=['When \\(Y_i\\) is observed only for a self-selected subsample, the expectation on this subsample contains the term \\(\\rho\\sigma\\lambda(\\textbf{z}_i^T\\textbf{g})\\), where \\(\\lambda=\\varphi/\\Phi\\) is the inverse Mills ratio.',
             'Heckman’s correction estimates a selection probit, then adds \\(\\widehat{\\lambda}_i\\) to the regression of \\(Y_i\\) on the selected sample; the test of nullity of its coefficient tests the absence of selection bias.',
             'Solid identification requires an exclusion restriction: a variable that influences selection without directly influencing \\(Y_i\\).'],
    qcm=[('Least squares on the selected sample are biased when:', ['\\(\\rho=0\\)', r"""\(\rho\neq 0\) and the inverse Mills ratio is correlated with the explanatory variables""", 'the sample is large', 'the selection equation is a probit'], 1,
          'The omitted term is \\(\\rho\\sigma\\lambda(\\textbf{z}_i^T\\textbf{g})\\): it is zero if \\(\\rho=0\\), and biases the coefficients only if it is correlated with \\(\\textbf{x}_i\\).'),
         ('In the second step of Heckman’s method, the coefficient of \\(\\widehat{\\lambda}_i\\) estimates:', ['\\(\\rho\\)', '\\(\\sigma\\)', '\\(\\rho\\sigma\\)', '\\(\\textbf{g}\\)'], 2,
          'From the expectation on the selected sample, \\(\\lambda\\) is multiplied by \\(\\rho\\sigma\\).'),
         ('Why is the variance of the disturbance of the selection equation set to 1?', ['For computational convenience only', 'Because only the sign of the latent selection variable is observed', 'Because selection is random', 'Because \\(\\rho=1\\)'], 1,
          'Multiplying \\(\\textbf{g}\\) and \\(v_i\\) by the same positive constant does not change \\(D_i\\): the scale is not identified.'),
         ('Without an exclusion restriction, the Heckman model is identified only by the non-linearity of \\(\\lambda\\), and the estimates are often very imprecise.', VF_EN, 0,
          r"""Note that \(\widehat{\lambda}_i\) is then an almost linear function of \(\textbf{x}_i\) over the range of the data, hence highly correlated with them.""")])
FIN['7.1.3'] = [(r"""Un chercheur estime l'effet d'une formation sur le salaire horaire, en logarithme, à partir des seules personnes en emploi. La participation à l'emploi est modélisée par un probit qui contient, outre les variables de l'équation de salaire, le nombre d'enfants de moins de six ans. La seconde étape de la méthode de Heckman donne un coefficient de 0,12 pour la formation, contre 0,18 par les moindres carrés sans correction, et un coefficient de 0,30 pour l'inverse du ratio de Mills, avec une statistique de Student de 2,5.

(a) Expliquer pourquoi l'échantillon des personnes en emploi peut conduire à un biais de sélection.

(b) Quel rôle joue le nombre d'enfants de moins de six ans ? Est-il plausible ?

(c) Que dire du signe et de la significativité du coefficient de l'inverse du ratio de Mills ? Quel est le signe de \(\rho\) ?

(d) Interpréter l'écart entre 0,18 et 0,12. Quelle précaution faut-il prendre pour les écarts-types de la seconde étape ?""",
                 r"""(a) La décision de travailler dépend du salaire que l'on peut obtenir, et donc de caractéristiques inobservées, comme la motivation, qui déterminent aussi le salaire. Les personnes en emploi ne sont pas tirées au hasard : si ces inobservables sont corrélés à la formation, la régression sur elles est biaisée.

(b) C'est la restriction d'exclusion : la présence de jeunes enfants influence la décision de travailler, mais on suppose qu'elle n'influence pas directement le salaire horaire. L'hypothèse est discutable, si les parents de jeunes enfants choisissent des emplois moins rémunérés mais plus flexibles ; elle est néanmoins courante.

(c) Le coefficient estime \(\rho\sigma\) ; comme \(\sigma>0\), \(\rho\) est positif : les inobservables qui poussent à travailler augmentent aussi le salaire. La statistique de 2,5 dépasse 1,96 : on rejette l'absence de biais de sélection au niveau de 5 %.

(d) Sans correction, l'effet de la formation est surestimé : une partie de l'écart de salaire des formés vient de leur sélection plus favorable dans l'emploi. Les écarts-types usuels de la seconde étape ne tiennent pas compte de ce que \(\widehat{\lambda}_i\) est estimée : il faut les corriger, par les formules de Heckman ou par le bootstrap.""")]
FIN_EN['7.1.3'] = [(r"""A researcher estimates the effect of training on the hourly wage, in logarithm, from employed people only. Participation in employment is modelled by a probit which contains, besides the variables of the wage equation, the number of children under six. The second step of Heckman's method gives a coefficient of 0.12 for training, against 0.18 by least squares without correction, and a coefficient of 0.30 for the inverse Mills ratio, with a t statistic of 2.5.

(a) Explain why the sample of employed people may lead to a selection bias.

(b) What role does the number of children under six play? Is it plausible?

(c) What can be said about the sign and significance of the coefficient of the inverse Mills ratio? What is the sign of \(\rho\)?

(d) Interpret the gap between 0.18 and 0.12. What precaution must be taken for the standard errors of the second step?""",
                    r"""(a) The decision to work depends on the wage one can obtain, and therefore on unobserved characteristics, such as motivation, which also determine the wage. Employed people are not drawn at random: if these unobservables are correlated with training, the regression on them is biased.

(b) It is the exclusion restriction: the presence of young children influences the decision to work, but it is assumed not to influence the hourly wage directly. The assumption is debatable, if parents of young children choose lower-paid but more flexible jobs; it is nevertheless common.

(c) The coefficient estimates \(\rho\sigma\); since \(\sigma>0\), \(\rho\) is positive: the unobservables that push people to work also raise the wage. The statistic of 2.5 exceeds 1.96: the absence of selection bias is rejected at the 5% level.

(d) Without correction, the effect of training is overestimated: part of the wage gap of the trained comes from their more favourable selection into employment. The usual standard errors of the second step do not take into account that \(\widehat{\lambda}_i\) is estimated: they must be corrected, by Heckman's formulas or by the bootstrap.""")]
TITRES['7.1.3'] = ['interpréter une correction de Heckman']
TITRES_EN['7.1.3'] = ['interpreting a Heckman correction']

# ---------------------------------------------------------------------------- 7.2.1 régression quantile
P['7.2.1'] = dict(
    retenir=['Le quantile d’ordre \\(\\tau\\) minimise l’espérance de la perte asymétrique \\(\\rho_\\tau(u)=u(\\tau-\\mathbb{1}_{\\{u<0\\}})\\) ; la médiane minimise l’espérance de la valeur absolue.',
             'La régression quantile minimise \\(\\sum_i\\rho_\\tau(Y_i-\\textbf{x}_i^T\\textbf{b})\\) par programmation linéaire ; la régression médiane est robuste aux valeurs extrêmes de \\(Y_i\\).',
             'Avec des perturbations homoscédastiques, seule la constante dépend de \\(\\tau\\) ; des pentes qui varient avec \\(\\tau\\) signalent une dispersion qui dépend des variables explicatives.'],
    qcm=[('La fonction \\(q\\mapsto\\mathbb{E}[\\rho_\\tau(Y-q)]\\) a pour dérivée :', ['\\(\\tau-F(q)\\)', '\\(F(q)-\\tau\\)', '\\(F(q)\\)', '\\(1-\\tau\\)'], 1,
          'La dérivée vaut \\(-\\tau(1-F(q))+(1-\\tau)F(q)=F(q)-\\tau\\), nulle au quantile d’ordre \\(\\tau\\).'),
         ('Dans une régression quantile, la pente vaut 0,4 pour \\(\\tau=0{,}1\\) et 0,7 pour \\(\\tau=0{,}9\\). On en déduit que :', ['la variable explicative n’a pas d’effet', 'la dispersion de \\(Y\\) augmente avec la variable explicative', 'les perturbations sont homoscédastiques', 'les moindres carrés sont sans biais'], 1,
          'L’écart entre les quantiles extrêmes augmente avec la variable : la distribution conditionnelle s’étale.'),
         ('Le coefficient d’une régression quantile d’ordre 0,9 mesure l’effet de la variable sur les individus qui se trouvent au dernier décile.', VF, 1,
          'Il mesure l’effet sur le dernier décile de la distribution conditionnelle, qui ne contient pas forcément les mêmes individus avant et après la variation.'),
         ('Le quantile conditionnel de \\(\\ln Y\\) est le logarithme du quantile conditionnel de \\(Y\\).', VF, 0,
          'Les quantiles sont conservés par les transformations strictement croissantes, contrairement à l’espérance.')])
P_EN['7.2.1'] = dict(
    retenir=['The quantile of order \\(\\tau\\) minimises the expectation of the asymmetric loss \\(\\rho_\\tau(u)=u(\\tau-\\mathbb{1}_{\\{u<0\\}})\\); the median minimises the expectation of the absolute value.',
             'Quantile regression minimises \\(\\sum_i\\rho_\\tau(Y_i-\\textbf{x}_i^T\\textbf{b})\\) by linear programming; median regression is robust to extreme values of \\(Y_i\\).',
             'With homoscedastic disturbances, only the intercept depends on \\(\\tau\\); slopes that vary with \\(\\tau\\) signal a dispersion that depends on the explanatory variables.'],
    qcm=[('The function \\(q\\mapsto\\mathbb{E}[\\rho_\\tau(Y-q)]\\) has derivative:', ['\\(\\tau-F(q)\\)', '\\(F(q)-\\tau\\)', '\\(F(q)\\)', '\\(1-\\tau\\)'], 1,
          'The derivative is \\(-\\tau(1-F(q))+(1-\\tau)F(q)=F(q)-\\tau\\), zero at the quantile of order \\(\\tau\\).'),
         ('In a quantile regression, the slope is 0.4 for \\(\\tau=0.1\\) and 0.7 for \\(\\tau=0.9\\). One concludes that:', ['the explanatory variable has no effect', 'the dispersion of \\(Y\\) increases with the explanatory variable', 'the disturbances are homoscedastic', 'least squares are unbiased'], 1,
          'The gap between the extreme quantiles increases with the variable: the conditional distribution spreads out.'),
         ('The coefficient of a quantile regression of order 0.9 measures the effect of the variable on the individuals who are in the top decile.', VF_EN, 1,
          'It measures the effect on the top decile of the conditional distribution, which does not necessarily contain the same individuals before and after the change.'),
         ('The conditional quantile of \\(\\ln Y\\) is the logarithm of the conditional quantile of \\(Y\\).', VF_EN, 0,
          'Quantiles are preserved by strictly increasing transformations, unlike the expectation.')])
FIN['7.2.1'] = [(r"""On observe les cinq valeurs \(2\), \(3\), \(5\), \(8\) et \(20\).

(a) Calculer la moyenne et la médiane de l'échantillon. Laquelle est la plus sensible à la dernière valeur ?

(b) On pose \(S(q)=\sum_{i=1}^5|y_i-q|\). Montrer que \(S\) est affine par morceaux, et déterminer sa pente sur chacun des intervalles \(]-\infty,2[\), \(]2,3[\), \(]3,5[\), \(]5,8[\), \(]8,20[\) et \(]20,+\infty[\). En déduire le point où \(S\) est minimale.

(c) Pour \(\tau=0{,}8\), on pose \(S_\tau(q)=\sum_{i=1}^5\rho_\tau(y_i-q)\). Montrer que la pente de \(S_\tau\) sur un intervalle où \(m\) observations sont inférieures à \(q\) vaut \(m-5\tau\). Où \(S_\tau\) est-elle minimale ?""",
                 r"""(a) La moyenne vaut \(38/5=7{,}6\) et la médiane 5. Si la dernière valeur passait de 20 à 200, la moyenne passerait à 43,6 alors que la médiane resterait égale à 5 : la moyenne est bien plus sensible aux valeurs extrêmes.

(b) Sur chaque intervalle qui ne contient aucune observation, chaque terme \(|y_i-q|\) est affine en \(q\), de pente \(+1\) si \(y_i<q\) et \(-1\) si \(y_i>q\). La pente de \(S\) vaut donc le nombre d'observations inférieures à \(q\) moins le nombre d'observations supérieures : \(-5\), \(-3\), \(-1\), \(+1\), \(+3\) et \(+5\) sur les six intervalles. On remarque que \(S\) décroît jusqu'à 5 puis croît : elle est minimale en \(q=5\), la médiane.

(c) Un terme \(\rho_\tau(y_i-q)\) vaut \(\tau(y_i-q)\), de pente \(-\tau\), si \(y_i>q\), et \((1-\tau)(q-y_i)\), de pente \(1-\tau\), si \(y_i<q\). Avec \(m\) observations inférieures à \(q\), la pente vaut \(m(1-\tau)-(5-m)\tau=m-5\tau=m-4\). Elle est négative tant que \(m\leq 3\) et positive dès que \(m=5\), et nulle pour \(m=4\), c'est-à-dire sur \(]8,20[\) : tout point de \([8,20]\) minimise \(S_\tau\). Le quantile empirique d'ordre 0,8 n'est pas unique ici ; la convention usuelle retient la plus petite valeur, 8.""")]
FIN_EN['7.2.1'] = [(r"""We observe the five values \(2\), \(3\), \(5\), \(8\) and \(20\).

(a) Compute the mean and the median of the sample. Which is more sensitive to the last value?

(b) Let \(S(q)=\sum_{i=1}^5|y_i-q|\). Show that \(S\) is piecewise affine, and determine its slope on each of the intervals \(]-\infty,2[\), \(]2,3[\), \(]3,5[\), \(]5,8[\), \(]8,20[\) and \(]20,+\infty[\). Deduce the point where \(S\) is minimal.

(c) For \(\tau=0.8\), let \(S_\tau(q)=\sum_{i=1}^5\rho_\tau(y_i-q)\). Show that the slope of \(S_\tau\) on an interval where \(m\) observations are below \(q\) is \(m-5\tau\). Where is \(S_\tau\) minimal?""",
                    r"""(a) The mean is \(38/5=7.6\) and the median 5. If the last value went from 20 to 200, the mean would become 43.6 while the median would remain equal to 5: the mean is much more sensitive to extreme values.

(b) On each interval that contains no observation, each term \(|y_i-q|\) is affine in \(q\), with slope \(+1\) if \(y_i<q\) and \(-1\) if \(y_i>q\). The slope of \(S\) is therefore the number of observations below \(q\) minus the number of observations above: \(-5\), \(-3\), \(-1\), \(+1\), \(+3\) and \(+5\) on the six intervals. Note that \(S\) decreases up to 5 then increases: it is minimal at \(q=5\), the median.

(c) A term \(\rho_\tau(y_i-q)\) equals \(\tau(y_i-q)\), with slope \(-\tau\), if \(y_i>q\), and \((1-\tau)(q-y_i)\), with slope \(1-\tau\), if \(y_i<q\). With \(m\) observations below \(q\), the slope is \(m(1-\tau)-(5-m)\tau=m-5\tau=m-4\). It is negative as long as \(m\leq 3\), positive when \(m=5\), and zero for \(m=4\), that is on \(]8,20[\): every point of \([8,20]\) minimises \(S_\tau\). The empirical quantile of order 0.8 is not unique here; the usual convention keeps the smallest value, 8.""")]
TITRES['7.2.1'] = ['médiane, quantile et perte asymétrique']
TITRES_EN['7.2.1'] = ['median, quantile and asymmetric loss']

# ---------------------------------------------------------------------------- 7.2.2 bootstrap
P['7.2.2'] = dict(
    retenir=['Le bootstrap remplace la loi inconnue des observations par la loi empirique : on tire \\(B\\) échantillons de taille \\(n\\) avec remise et l’on recalcule l’estimateur sur chacun.',
             'L’écart-type des estimations bootstrap estime l’écart-type de l’estimateur ; leurs quantiles d’ordres \\(\\alpha/2\\) et \\(1-\\alpha/2\\) forment l’intervalle des percentiles.',
             'Le bootstrap des couples est robuste à l’hétéroscédasticité ; le bootstrap des résidus suppose des perturbations de même loi.'],
    qcm=[('Un échantillon bootstrap est obtenu en tirant :', ['\\(n\\) observations sans remise', '\\(n\\) observations avec remise', 'la moitié des observations sans remise', 'de nouvelles données dans la population'], 1,
          'On tire \\(n\\) fois selon la loi empirique, qui donne la probabilité \\(1/n\\) à chaque observation.'),
         ('Lorsque \\(n\\) est grand, la proportion moyenne d’observations distinctes dans un échantillon bootstrap est proche de :', ['37 %', '50 %', '63 %', '100 %'], 2,
          'Une observation est absente avec la probabilité \\((1-1/n)^n\\approx \\mathrm{e}^{-1}\\approx 0{,}368\\) : il en reste environ 63 %.'),
         ('Sur des données hétéroscédastiques, l’écart-type du bootstrap des résidus est proche de :', ['l’écart-type de White', 'l’écart-type usuel des moindres carrés', 'zéro', 'l’écart-type du bootstrap des couples'], 1,
          'En tirant les résidus indépendamment des \\(\\textbf{x}_i\\), il suppose l’homoscédasticité, comme la formule usuelle.'),
         ('Le bootstrap donne une bonne approximation de la loi du maximum de l’échantillon.', VF, 1,
          'C’est un cas d’échec connu : le maximum bootstrap ne peut pas dépasser le maximum observé, et prend cette valeur avec une probabilité proche de 63 %.')])
P_EN['7.2.2'] = dict(
    retenir=['The bootstrap replaces the unknown distribution of the observations by the empirical distribution: \\(B\\) samples of size \\(n\\) are drawn with replacement and the estimator is recomputed on each.',
             'The standard deviation of the bootstrap estimates estimates the standard error of the estimator; their quantiles of orders \\(\\alpha/2\\) and \\(1-\\alpha/2\\) form the percentile interval.',
             'The pairs bootstrap is robust to heteroscedasticity; the residual bootstrap assumes identically distributed disturbances.'],
    qcm=[('A bootstrap sample is obtained by drawing:', ['\\(n\\) observations without replacement', '\\(n\\) observations with replacement', 'half of the observations without replacement', 'new data from the population'], 1,
          'One draws \\(n\\) times from the empirical distribution, which gives probability \\(1/n\\) to each observation.'),
         ('When \\(n\\) is large, the mean proportion of distinct observations in a bootstrap sample is close to:', ['37%', '50%', '63%', '100%'], 2,
          'An observation is absent with probability \\((1-1/n)^n\\approx \\mathrm{e}^{-1}\\approx 0.368\\): about 63% remain.'),
         ('On heteroscedastic data, the standard error of the residual bootstrap is close to:', ['White’s standard error', 'the usual least squares standard error', 'zero', 'the standard error of the pairs bootstrap'], 1,
          'By drawing the residuals independently of the \\(\\textbf{x}_i\\), it assumes homoscedasticity, like the usual formula.'),
         ('The bootstrap gives a good approximation of the distribution of the sample maximum.', VF_EN, 1,
          'This is a known failure: the bootstrap maximum cannot exceed the observed maximum, and takes this value with a probability close to 63%.')])
FIN['7.2.2'] = [(r"""On dispose de l'échantillon \((1, 4, 7)\).

(a) Combien existe-t-il d'échantillons bootstrap, en tenant compte de l'ordre des tirages ? Quelle est la probabilité de chacun ?

(b) Calculer l'espérance et la variance de la moyenne bootstrap \(\overline{\textbf{X}}^\star\), puis comparer cette variance à l'estimateur usuel \(s^2/n\) de la variance de la moyenne.

(c) Calculer la probabilité que la médiane bootstrap soit égale à 4.

(d) Calculer la probabilité que l'échantillon bootstrap ne contienne pas l'observation 7, et la comparer à la limite \(\mathrm{e}^{-1}\).""",
                 r"""(a) Chacun des trois tirages a trois issues équiprobables : il y a \(3^3=27\) échantillons ordonnés, de probabilité \(1/27\) chacun.

(b) Chaque tirage a pour espérance \(\overline{\textbf{x}}=4\) et pour variance \(\widehat{\sigma}^2=\frac{1}{3}(9+0+9)=6\). Donc \(\mathbb{E}^\star[\overline{\textbf{X}}^\star]=4\) et \(\text{\textbf{Var}}^\star(\overline{\textbf{X}}^\star)=6/3=2\). L'estimateur usuel vaut \(s^2/n=9/3=3\), avec \(s^2=18/2=9\) : le rapport est \((n-1)/n=2/3\).

(c) La médiane de trois tirages vaut 4 si au moins deux tirages valent 4, ou si les trois valeurs sont distinctes. Au moins deux fois 4 : \(3\times 2+1=7\) échantillons ; les trois valeurs distinctes : \(3!=6\) échantillons. La probabilité vaut \(13/27\approx 0{,}48\).

(d) On a \((2/3)^3=8/27\approx 0{,}30\), déjà proche de \(\mathrm{e}^{-1}\approx 0{,}37\) ; l'écart se réduit quand \(n\) augmente.""")]
FIN_EN['7.2.2'] = [(r"""We have the sample \((1, 4, 7)\).

(a) How many bootstrap samples are there, taking the order of the draws into account? What is the probability of each?

(b) Compute the expectation and the variance of the bootstrap mean \(\overline{\textbf{X}}^\star\), then compare this variance with the usual estimator \(s^2/n\) of the variance of the mean.

(c) Compute the probability that the bootstrap median equals 4.

(d) Compute the probability that the bootstrap sample does not contain the observation 7, and compare it with the limit \(\mathrm{e}^{-1}\).""",
                    r"""(a) Each of the three draws has three equally likely outcomes: there are \(3^3=27\) ordered samples, each with probability \(1/27\).

(b) Each draw has expectation \(\overline{\textbf{x}}=4\) and variance \(\widehat{\sigma}^2=\frac{1}{3}(9+0+9)=6\). Hence \(\mathbb{E}^\star[\overline{\textbf{X}}^\star]=4\) and \(\text{\textbf{Var}}^\star(\overline{\textbf{X}}^\star)=6/3=2\). The usual estimator is \(s^2/n=9/3=3\), with \(s^2=18/2=9\): the ratio is \((n-1)/n=2/3\).

(c) The median of three draws equals 4 if at least two draws equal 4, or if the three values are distinct. At least twice 4: \(3\times 2+1=7\) samples; three distinct values: \(3!=6\) samples. The probability is \(13/27\approx 0.48\).

(d) We have \((2/3)^3=8/27\approx 0.30\), already close to \(\mathrm{e}^{-1}\approx 0.37\); the gap narrows as \(n\) increases.""")]
TITRES['7.2.2'] = ['bootstrap d’un échantillon de trois valeurs']
TITRES_EN['7.2.2'] = ['bootstrap of a sample of three values']

# ---------------------------------------------------------------------------- 7.1.4 logit multinomial et ordonné
P['7.1.4'] = dict(
    retenir=['Dans le logit multinomial, \\(\\ln\\left(\\mathbb{P}(Y_i=j)/\\mathbb{P}(Y_i=0)\\right)=\\textbf{x}_i^T\\textbf{b}_j\\) : \\(\\exp(b_{j,m})\\) est le rapport des risques relatifs par rapport à la modalité de référence.',
             'Le logit multinomial vérifie l’indépendance des alternatives non pertinentes : le rapport des probabilités de deux modalités ne dépend pas des autres, ce qui est restrictif lorsque des modalités sont proches.',
             'Le logit ordonné repose sur une variable latente et des seuils : \\(\\mathbb{P}(Y_i\\leq j)=\\Lambda(c_{j+1}-\\textbf{x}_i^T\\textbf{b})\\), et \\(\\exp(b_m)\\) multiplie la cote de dépasser chaque seuil.'],
    qcm=[('Une variable qualitative a 4 modalités non ordonnées et le modèle comporte une constante et 3 variables explicatives. Le logit multinomial compte :', ['4 paramètres', '12 paramètres', '16 paramètres', '7 paramètres'], 1,
          'Il y a \\(J=3\\) vecteurs de \\(k+1=4\\) coefficients, la modalité de référence ayant des coefficients nuls : \\(J(k+1)=12\\).'),
         ('Dans un logit ordonné, un coefficient positif :', ['augmente la probabilité de chaque modalité', 'augmente la probabilité de la modalité la plus élevée et diminue celle de la plus basse', 'n’a d’effet que sur la modalité intermédiaire', 'diminue la probabilité de la modalité la plus élevée'], 1,
          'Il déplace la distribution vers le haut ; l’effet sur une modalité intermédiaire peut être de signe quelconque.'),
         ('Avec 3 modalités ordonnées et 5 variables explicatives, le logit ordonné compte :', ['5 paramètres', '7 paramètres', '12 paramètres', '18 paramètres'], 1,
          'Il compte \\(k+J=5+2=7\\) paramètres : un coefficient par variable et deux seuils, qui remplacent la constante.'),
         ('Dans le logit multinomial, l’ajout d’une nouvelle modalité ne change pas le rapport des probabilités de deux modalités existantes.', VF, 0,
          'C’est l’indépendance des alternatives non pertinentes : le rapport vaut \\(\\exp(\\textbf{x}_i^T(\\textbf{b}_j-\\textbf{b}_l))\\).')])
P_EN['7.1.4'] = dict(
    retenir=['In the multinomial logit, \\(\\ln\\left(\\mathbb{P}(Y_i=j)/\\mathbb{P}(Y_i=0)\\right)=\\textbf{x}_i^T\\textbf{b}_j\\): \\(\\exp(b_{j,m})\\) is the relative risk ratio with respect to the reference category.',
             'The multinomial logit satisfies the independence of irrelevant alternatives: the ratio of the probabilities of two categories does not depend on the others, which is restrictive when some categories are close substitutes.',
             'The ordered logit rests on a latent variable and thresholds: \\(\\mathbb{P}(Y_i\\leq j)=\\Lambda(c_{j+1}-\\textbf{x}_i^T\\textbf{b})\\), and \\(\\exp(b_m)\\) multiplies the odds of exceeding each threshold.'],
    qcm=[('A qualitative variable has 4 unordered categories and the model includes an intercept and 3 explanatory variables. The multinomial logit has:', ['4 parameters', '12 parameters', '16 parameters', '7 parameters'], 1,
          'There are \\(J=3\\) vectors of \\(k+1=4\\) coefficients, the reference category having zero coefficients: \\(J(k+1)=12\\).'),
         ('In an ordered logit, a positive coefficient:', ['increases the probability of every category', 'increases the probability of the highest category and decreases that of the lowest', 'only affects the intermediate category', 'decreases the probability of the highest category'], 1,
          'It shifts the distribution upwards; the effect on an intermediate category may have either sign.'),
         ('With 3 ordered categories and 5 explanatory variables, the ordered logit has:', ['5 parameters', '7 parameters', '12 parameters', '18 parameters'], 1,
          'It has \\(k+J=5+2=7\\) parameters: one coefficient per variable and two thresholds, which replace the intercept.'),
         ('In the multinomial logit, adding a new category does not change the ratio of the probabilities of two existing categories.', VF_EN, 0,
          'This is the independence of irrelevant alternatives: the ratio equals \\(\\exp(\\textbf{x}_i^T(\\textbf{b}_j-\\textbf{b}_l))\\).')])
FIN['7.1.4'] = [(r"""On étudie la satisfaction de clients, codée 0 (insatisfait), 1 (neutre) et 2 (satisfait), en fonction d'une indicatrice \(D_i\) de livraison en retard. Un logit ordonné donne \(\widehat{b}_D=-1{,}2\) et les seuils \(\widehat{c}_1=-1\) et \(\widehat{c}_2=1\). On rappelle que \(\Lambda(t)=1/(1+\mathrm{e}^{-t})\), et l'on donne \(\Lambda(-1)\approx 0{,}269\), \(\Lambda(1)\approx 0{,}731\), \(\Lambda(0{,}2)\approx 0{,}550\) et \(\Lambda(2{,}2)\approx 0{,}900\).

(a) Calculer les probabilités des trois modalités pour un client livré à l'heure (\(D_i=0\)).

(b) Même question pour un client livré en retard.

(c) Interpréter \(\exp(\widehat{b}_D)\approx 0{,}30\). Comment varie la probabilité d'être neutre ?""",
r"""(a) Pour \(D_i=0\) : \(\mathbb{P}(Y_i\leq 0)=\Lambda(-1)\approx 0{,}269\) et \(\mathbb{P}(Y_i\leq 1)=\Lambda(1)\approx 0{,}731\). D'où \(\mathbb{P}(Y_i=0)\approx 0{,}269\), \(\mathbb{P}(Y_i=1)\approx 0{,}731-0{,}269=0{,}462\) et \(\mathbb{P}(Y_i=2)\approx 0{,}269\).

(b) Pour \(D_i=1\), \(\textbf{x}_i^T\widehat{\textbf{b}}=-1{,}2\) : \(\mathbb{P}(Y_i\leq 0)=\Lambda(-1+1{,}2)=\Lambda(0{,}2)\approx 0{,}550\) et \(\mathbb{P}(Y_i\leq 1)=\Lambda(2{,}2)\approx 0{,}900\). D'où \(\mathbb{P}(Y_i=0)\approx 0{,}550\), \(\mathbb{P}(Y_i=1)\approx 0{,}350\) et \(\mathbb{P}(Y_i=2)\approx 0{,}100\).

(c) Un retard multiplie par 0,30 la cote d'être au-dessus de n'importe quel seuil : la cote d'être satisfait plutôt que neutre ou insatisfait, comme celle d'être au moins neutre plutôt qu'insatisfait, est divisée par plus de trois. La probabilité d'être neutre baisse ici, de 0,462 à 0,350 : l'effet sur une modalité intermédiaire n'est pas lu dans le signe du coefficient, il se calcule.""")]
FIN_EN['7.1.4'] = [(r"""We study customer satisfaction, coded 0 (dissatisfied), 1 (neutral) and 2 (satisfied), as a function of an indicator \(D_i\) of late delivery. An ordered logit gives \(\widehat{b}_D=-1.2\) and the thresholds \(\widehat{c}_1=-1\) and \(\widehat{c}_2=1\). Recall that \(\Lambda(t)=1/(1+\mathrm{e}^{-t})\), and we give \(\Lambda(-1)\approx 0.269\), \(\Lambda(1)\approx 0.731\), \(\Lambda(0.2)\approx 0.550\) and \(\Lambda(2.2)\approx 0.900\).

(a) Compute the probabilities of the three categories for a customer delivered on time (\(D_i=0\)).

(b) Same question for a customer delivered late.

(c) Interpret \(\exp(\widehat{b}_D)\approx 0.30\). How does the probability of being neutral change?""",
r"""(a) For \(D_i=0\): \(\mathbb{P}(Y_i\leq 0)=\Lambda(-1)\approx 0.269\) and \(\mathbb{P}(Y_i\leq 1)=\Lambda(1)\approx 0.731\). Hence \(\mathbb{P}(Y_i=0)\approx 0.269\), \(\mathbb{P}(Y_i=1)\approx 0.731-0.269=0.462\) and \(\mathbb{P}(Y_i=2)\approx 0.269\).

(b) For \(D_i=1\), \(\textbf{x}_i^T\widehat{\textbf{b}}=-1.2\): \(\mathbb{P}(Y_i\leq 0)=\Lambda(-1+1.2)=\Lambda(0.2)\approx 0.550\) and \(\mathbb{P}(Y_i\leq 1)=\Lambda(2.2)\approx 0.900\). Hence \(\mathbb{P}(Y_i=0)\approx 0.550\), \(\mathbb{P}(Y_i=1)\approx 0.350\) and \(\mathbb{P}(Y_i=2)\approx 0.100\).

(c) A late delivery multiplies by 0.30 the odds of being above any threshold: the odds of being satisfied rather than neutral or dissatisfied, like those of being at least neutral rather than dissatisfied, are divided by more than three. The probability of being neutral falls here, from 0.462 to 0.350: the effect on an intermediate category is not read from the sign of the coefficient, it must be computed.""")]
TITRES['7.1.4'] = ['probabilités prédites par un logit ordonné']
TITRES_EN['7.1.4'] = ['probabilities predicted by an ordered logit']

GL = [
    ('regression-poisson', 'Régression de Poisson', 'Poisson regression', ['régression de Poisson', 'modèle de Poisson'], '7.1.1',
     r"""Modèle d’une variable de comptage dans lequel, conditionnellement aux variables explicatives, \(Y_i\) suit une loi de Poisson de paramètre \(\exp(\textbf{x}_i^T\textbf{b})\). Ici, \(\exp(b_j)\) est le rapport des taux d’incidence."""),
    ('surdispersion', 'Surdispersion', 'overdispersion', ['surdispersion', 'surdispersées', 'surdispersé'], '7.1.1',
     'Situation où la variance conditionnelle d’un comptage dépasse son espérance conditionnelle, contrairement à l’hypothèse du modèle de Poisson. On utilise alors des écarts-types robustes ou la loi binomiale négative.'),
    ('modele-tobit', 'Modèle Tobit', 'Tobit model', ['modèle Tobit'], '7.1.2',
     'Modèle d’une variable nulle pour une partie de la population, vue comme la partie positive d’une variable latente gaussienne : \\(Y_i=\\max(0,\\textbf{x}_i^T\\textbf{b}+u_i)\\).'),
    ('inverse-ratio-mills', 'Inverse du ratio de Mills', 'inverse Mills ratio', ['inverse du ratio de Mills'], '7.1.2',
     'Fonction \\(\\lambda(c)=\\varphi(c)/\\Phi(c)\\), où \\(\\varphi\\) et \\(\\Phi\\) sont la densité et la fonction de répartition de la loi normale centrée réduite. Elle intervient dans les espérances tronquées du modèle Tobit et du modèle de Heckman.'),
    ('biais-de-selection', 'Biais de sélection', 'selection bias', ['biais de sélection'], '7.1.3',
     'Biais qui apparaît lorsque la variable expliquée n’est observée que pour un sous-échantillon qui s’est sélectionné lui-même, en fonction d’inobservables corrélés à ceux de l’équation d’intérêt.'),
    ('restriction-exclusion', 'Restriction d’exclusion', 'exclusion restriction', ['restriction d’exclusion'], '7.1.3',
     'Hypothèse selon laquelle une variable influence la sélection, ou le traitement, sans influencer directement la variable d’intérêt. Elle assure une identification solide du modèle de Heckman et des variables instrumentales.'),
    ('regression-quantile', 'Régression quantile', 'quantile regression', ['régression quantile', 'régressions quantiles'], '7.2.1',
     'Régression qui estime le quantile d’ordre \\(\\tau\\) de la variable expliquée conditionnellement aux variables explicatives, en minimisant \\(\\sum_i\\rho_\\tau(Y_i-\\textbf{x}_i^T\\textbf{b})\\).'),
    ('bootstrap', 'Bootstrap', 'bootstrap', ['bootstrap'], '7.2.2',
     'Méthode de rééchantillonnage qui estime la loi d’un estimateur en le recalculant sur des échantillons tirés avec remise parmi les observations.'),
    ('logit-multinomial', 'Logit multinomial', 'multinomial logit', ['logit multinomial'], '7.1.4',
     'Modèle d’une variable qualitative à plus de deux modalités non ordonnées, dans lequel \\(\\mathbb{P}(Y_i=j)\\) est proportionnelle à \\(\\exp(\\textbf{x}_i^T\\textbf{b}_j)\\), les coefficients d’une modalité de référence étant nuls.'),
    ('logit-ordonne', 'Logit ordonné', 'ordered logit', ['logit ordonné'], '7.1.4',
     'Modèle d’une variable qualitative à modalités ordonnées, définie par les intervalles où tombe une variable latente \\(\\textbf{x}_i^T\\textbf{b}+u_i\\) de perturbation logistique : \\(\\mathbb{P}(Y_i\\leq j)=\\Lambda(c_{j+1}-\\textbf{x}_i^T\\textbf{b})\\).'),
    ('independance-alternatives', 'Indépendance des alternatives non pertinentes', 'independence of irrelevant alternatives', ['indépendance des alternatives non pertinentes'], '7.1.4',
     'Propriété du logit multinomial selon laquelle le rapport des probabilités de deux modalités ne dépend pas des autres modalités proposées.'),
]
GL_EN = [
    ('regression-poisson', 'Poisson regression', 'Poisson regression', ['Poisson regression', 'Poisson model'], '7.1.1',
     r"""Model of a count variable in which, conditionally on the explanatory variables, \(Y_i\) follows a Poisson distribution with parameter \(\exp(\textbf{x}_i^T\textbf{b})\). Here, \(\exp(b_j)\) is the incidence rate ratio."""),
    ('surdispersion', 'Overdispersion', 'overdispersion', ['overdispersion', 'overdispersed', 'overdispersed'], '7.1.1',
     'Situation in which the conditional variance of a count exceeds its conditional expectation, contrary to the assumption of the Poisson model. Robust standard errors or the negative binomial distribution are then used.'),
    ('modele-tobit', 'Tobit model', 'Tobit model', ['Tobit model'], '7.1.2',
     'Model of a variable that is zero for part of the population, seen as the positive part of a Gaussian latent variable: \\(Y_i=\\max(0,\\textbf{x}_i^T\\textbf{b}+u_i)\\).'),
    ('inverse-ratio-mills', 'Inverse Mills ratio', 'inverse Mills ratio', ['inverse Mills ratio'], '7.1.2',
     'Function \\(\\lambda(c)=\\varphi(c)/\\Phi(c)\\), where \\(\\varphi\\) and \\(\\Phi\\) are the density and the distribution function of the standard normal distribution. It appears in the truncated expectations of the Tobit model and of the Heckman model.'),
    ('biais-de-selection', 'Selection bias', 'selection bias', ['selection bias'], '7.1.3',
     'Bias that arises when the dependent variable is observed only for a self-selected subsample, on the basis of unobservables correlated with those of the equation of interest.'),
    ('restriction-exclusion', 'Exclusion restriction', 'exclusion restriction', ['exclusion restriction'], '7.1.3',
     'Assumption that a variable influences selection, or treatment, without directly influencing the variable of interest. It ensures solid identification of the Heckman model and of instrumental variables.'),
    ('regression-quantile', 'Quantile regression', 'quantile regression', ['quantile regression', 'quantile regressions'], '7.2.1',
     'Regression that estimates the quantile of order \\(\\tau\\) of the dependent variable conditionally on the explanatory variables, by minimising \\(\\sum_i\\rho_\\tau(Y_i-\\textbf{x}_i^T\\textbf{b})\\).'),
    ('bootstrap', 'Bootstrap', 'bootstrap', ['bootstrap'], '7.2.2',
     'Resampling method that estimates the distribution of an estimator by recomputing it on samples drawn with replacement from the observations.'),
    ('logit-multinomial', 'Multinomial logit', 'multinomial logit', ['multinomial logit'], '7.1.4',
     'Model of a qualitative variable with more than two unordered categories, in which \\(\\mathbb{P}(Y_i=j)\\) is proportional to \\(\\exp(\\textbf{x}_i^T\\textbf{b}_j)\\), the coefficients of a reference category being zero.'),
    ('logit-ordonne', 'Ordered logit', 'ordered logit', ['ordered logit'], '7.1.4',
     'Model of a qualitative variable with ordered categories, defined by the intervals in which a latent variable \\(\\textbf{x}_i^T\\textbf{b}+u_i\\) with a logistic disturbance falls: \\(\\mathbb{P}(Y_i\\leq j)=\\Lambda(c_{j+1}-\\textbf{x}_i^T\\textbf{b})\\).'),
    ('independance-alternatives', 'Independence of irrelevant alternatives', 'independence of irrelevant alternatives', ['independence of irrelevant alternatives'], '7.1.4',
     'Property of the multinomial logit according to which the ratio of the probabilities of two categories does not depend on the other categories offered.'),
]

PY = {
    '7.1.1': ['import numpy as np\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\nd = sm.datasets.get_rdataset("DoctorVisits", "AER").data\nprint(d["visits"].mean(), d["visits"].var())  # Moyenne et variance des consultations\nf = \'visits ~ C(gender, Treatment("male")) + age + income + illness + reduced + health\'\nm = smf.glm(f, data=d, family=sm.families.Poisson()).fit()\nprint(m.summary())\nprint(np.exp(m.params).round(3))  # Rapports de taux d\'incidence\nmu = m.fittedvalues\naux = sm.OLS(((d["visits"] - mu) ** 2 - d["visits"]) / mu, np.ones(len(d))).fit()  # Test de surdispersion\nprint(1 + aux.params.iloc[0], aux.tvalues.iloc[0])  # Dispersion estimée et statistique de test\nprint(smf.glm(f, data=d, family=sm.families.Poisson()).fit(cov_type="HC0").summary())  # Écarts-types robustes\nnb = smf.negativebinomial(f, data=d).fit()  # Régression binomiale négative\nprint(nb.summary())\nprint(m.aic, nb.aic)'],
    '7.1.2': ['import numpy as np\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\nfrom scipy import optimize, stats\na = sm.datasets.get_rdataset("Affairs", "AER").data\nprint((a["affairs"] == 0).mean())  # Part des observations censurées en 0\nf = "affairs ~ age + yearsmarried + religiousness + occupation + rating"\nprint(smf.ols(f, data=a).fit().params.round(3))  # MCO sur l\'échantillon complet\nX = sm.add_constant(a[["age", "yearsmarried", "religiousness", "occupation", "rating"]]).to_numpy()\ny = a["affairs"].to_numpy()\ndef moins_logvrais(theta):  # Opposé de la log-vraisemblance du Tobit, theta = (b, ln sigma)\n    b, s = theta[:-1], np.exp(theta[-1])\n    xb = X @ b\n    return -np.sum(np.where(y == 0, stats.norm.logcdf(-xb / s), stats.norm.logpdf((y - xb) / s) - np.log(s)))\ndepart = np.append(np.linalg.lstsq(X, y, rcond=None)[0], np.log(y.std()))\nres = optimize.minimize(moins_logvrais, depart, method="BFGS")\nb, sigma = res.x[:-1], np.exp(res.x[-1])\nprint(b.round(5), sigma)  # Coefficients et écart-type sigma\nfacteur = stats.norm.cdf(X @ b / sigma).mean()  # Facteur d\'échelle moyen\nprint(facteur, (facteur * b).round(3))  # Effets marginaux moyens sur E(Y|x)'],
    '7.1.3': ['import numpy as np\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\nfrom scipy import stats\nd = sm.datasets.get_rdataset("PSID1976", "AER").data\nd["activite"] = (d["participation"] == "yes").astype(int)  # Participation au marché du travail\nd["enfants"] = (d["youngkids"] + d["oldkids"] > 0).astype(int)  # Présence d\'enfants dans le ménage\nd["revenu"] = d["fincome"] / 1000  # Revenu du ménage, en milliers de dollars\nprint(d["activite"].mean())\nprobit = smf.probit("activite ~ age + I(age**2) + revenu + enfants + education", data=d).fit()\nprint(probit.summary())  # Première étape : équation de sélection\nzg = probit.fittedvalues  # Indice linéaire z\'g\nd["mills"] = stats.norm.pdf(zg) / stats.norm.cdf(zg)  # Inverse du ratio de Mills\nactives = d[d["activite"] == 1].copy()\nactives["lwage"] = np.log(actives["wage"])\nnaif = smf.ols("lwage ~ experience + I(experience**2) + education + city", data=actives).fit()\nheck = smf.ols("lwage ~ experience + I(experience**2) + education + city + mills", data=actives).fit()\nprint(naif.params.round(4))\nprint(heck.params.round(4))  # Seconde étape\nprint(heck.params["mills"], heck.tvalues["mills"])'],
    '7.1.4': ['import numpy as np\nimport pandas as pd\nimport statsmodels.api as sm\nfrom statsmodels.miscmodels.ordinal_model import OrderedModel\nh = sm.datasets.get_rdataset("housing", "MASS").data\nd = h.loc[h.index.repeat(h["Freq"])].reset_index(drop=True)  # Une ligne par locataire\nd["Sat"] = pd.Categorical(d["Sat"], categories=["Low", "Medium", "High"], ordered=True)\nX = pd.get_dummies(d[["Infl", "Type", "Cont"]]).astype(float)\nX = X.drop(columns=["Infl_Low", "Type_Tower", "Cont_Low"])  # Modalités de référence\nord_ = OrderedModel(d["Sat"], X, distr="logit").fit(method="bfgs", disp=False)\nprint(ord_.summary())  # Le second seuil est paramétré par le logarithme de son écart au premier\nprint(np.exp(ord_.params[:6]).round(2))  # Rapports de cotes\nmul = sm.MNLogit(d["Sat"].cat.codes, sm.add_constant(X)).fit(disp=False)\nprint(mul.params.round(3))\nprint(ord_.aic, mul.aic)  # Critères d\'Akaike des deux modèles\nnd = pd.DataFrame(0.0, index=[0, 1], columns=X.columns)\nnd.loc[1, "Infl_High"] = 1.0  # Tour, peu de contacts ; influence faible puis élevée\nprint(ord_.predict(nd).round(3))  # Probabilités prédites, logit ordonné\nprint(mul.predict(sm.add_constant(nd, has_constant="add")).round(3))  # Probabilités prédites, logit multinomial'],
    '7.2.1': ['import numpy as np\nimport matplotlib.pyplot as plt\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\nengel = sm.datasets.engel.load_pandas().data\nmco = smf.ols("foodexp ~ income", data=engel).fit()\nprint(mco.params)\ntaus = [0.1, 0.25, 0.5, 0.75, 0.9]\ncoefs = {t: smf.quantreg("foodexp ~ income", data=engel).fit(q=t).params for t in taus}\nprint(np.round(np.column_stack([coefs[t] for t in taus]), 3))  # Une colonne par quantile\nprint(smf.quantreg("foodexp ~ income", data=engel).fit(q=0.5).summary())  # Régression médiane\nplt.scatter(engel["income"], engel["foodexp"], s=8)\nx = np.linspace(engel["income"].min(), engel["income"].max(), 50)\nfor t in taus:\n    plt.plot(x, coefs[t]["Intercept"] + coefs[t]["income"] * x, color="grey")\nplt.plot(x, mco.params["Intercept"] + mco.params["income"] * x, "r--")\nplt.xlabel("Revenu")\nplt.ylabel("Dépense alimentaire")\nplt.show()'],
    '7.2.2': ['import numpy as np\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\nengel = sm.datasets.engel.load_pandas().data\nrng = np.random.default_rng(1)\nn, B = len(engel), 2000\nrevenu = engel["income"].to_numpy()\nmed = np.array([np.median(rng.choice(revenu, n)) for _ in range(B)])  # Médianes des échantillons tirés\nprint(np.median(revenu), med.mean() - np.median(revenu), med.std(ddof=1))  # Médiane, biais et écart-type\nprint(np.percentile(med, [2.5, 97.5]))  # Intervalle des percentiles\nmco = smf.ols("foodexp ~ income", data=engel).fit()\nX, y = sm.add_constant(revenu), engel["foodexp"].to_numpy()\ncouples, residus = [], []\nfor _ in range(B):\n    i = rng.integers(0, n, n)\n    couples.append(np.linalg.lstsq(X[i], y[i], rcond=None)[0][1])  # Bootstrap des couples\n    y_etoile = mco.fittedvalues.to_numpy() + mco.resid.to_numpy()[rng.integers(0, n, n)]\n    residus.append(np.linalg.lstsq(X, y_etoile, rcond=None)[0][1])  # Bootstrap des résidus\nprint(mco.bse["income"], smf.ols("foodexp ~ income", data=engel).fit(cov_type="HC1").bse["income"],\n      np.std(couples, ddof=1), np.std(residus, ddof=1))  # Quatre écarts-types de la pente\nprint(np.percentile(couples, [2.5, 97.5]))'],
}
