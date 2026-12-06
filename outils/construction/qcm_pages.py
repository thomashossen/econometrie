"""Questions de compréhension ajoutées lors du second audit (décembre 2026) : chaque page de contenu en a au moins
trois. Format de comprehension.P : (question, options, rang de la bonne réponse, explication) ; version anglaise
dans QCM_EN, dans le même ordre. exos_pages les ajoute aux pages après l'éclatement."""

QCM, QCM_EN = {}, {}
V, F = 'Vrai', 'Faux'
T_, F_ = 'True', 'False'


def q(page, fr, en):
    QCM.setdefault(page, []).append(fr)
    QCM_EN.setdefault(page, []).append(en)


q('IA2.2.3b', (r"Une grille de décision recommande plutôt :",
               [r"une catégorie d’outil adaptée au profil de la requête", r"un produit nommé, le meilleur du moment", r"toujours le modèle le plus puissant", r"toujours le modèle le moins cher"], 0,
               r"Les produits évoluent trop vite : la grille recommande une catégorie d’outil dont les propriétés conviennent au besoin identifié."),
              (r"A decision grid rather recommends:",
               [r"a category of tool suited to the profile of the request", r"a named product, the best of the moment", r"always the most powerful model", r"always the cheapest model"], 0,
               r"Products change too fast: the grid recommends a category of tool whose properties suit the identified need."))
q('IA2.2.3b', (r"Une requête à la fois complexe, portant sur des faits récents et sur des données confidentielles :",
               [r"relève de plusieurs profils de la grille, qu’il faut concilier par un compromis explicite", r"relève d’un seul profil, le plus restrictif", r"ne peut être traitée par aucun modèle", r"doit toujours être confiée au modèle le plus récent"], 0,
               r"Une requête réelle combine souvent plusieurs profils : la grille donne alors plusieurs orientations, à concilier."),
              (r"A request that is complex, concerns recent facts and involves confidential data:",
               [r"falls under several profiles of the grid, to be reconciled through an explicit compromise", r"falls under a single profile, the most restrictive", r"cannot be handled by any model", r"must always be given to the most recent model"], 0,
               r"A real request often combines several profiles: the grid then gives several directions, to be reconciled."))


def Q(page, q_fr, o_fr, i, e_fr, q_en, o_en, e_en):
    assert len(o_fr) == len(o_en) and 0 <= i < len(o_fr)
    q(page, (q_fr, o_fr, i, e_fr), (q_en, o_en, i, e_en))


def B(page, s_fr, vrai, e_fr, s_en, e_en):
    q(page, (s_fr, [V, F], 0 if vrai else 1, e_fr), (s_en, [T_, F_], 0 if vrai else 1, e_en))


# ---------------------------------------------------------------------------- économétrie
Q('2.1.3', r"Le modèle \(Y_i=a\,X_i^{\,b}\,\mathrm{e}^{u_i}\) peut s’estimer par les MCO après :",
  [r"un passage au logarithme des deux membres", r"une dérivation par rapport à \(X_i\)", r"une élévation au carré", r"aucune transformation"], 0,
  r"En prenant le logarithme, on obtient \(\ln(Y_i)=\ln(a)+b\ln(X_i)+u_i\), modèle linéaire en les paramètres \(\ln(a)\) et \(b\).",
  r"The model \(Y_i=a\,X_i^{\,b}\,\mathrm{e}^{u_i}\) can be estimated by OLS after:",
  [r"taking the logarithm of both sides", r"differentiating with respect to \(X_i\)", r"squaring", r"no transformation"],
  r"Taking logarithms gives \(\ln(Y_i)=\ln(a)+b\ln(X_i)+u_i\), a model linear in the parameters \(\ln(a)\) and \(b\).")
B('2.1.3', r"L’hypothèse \(\mathbb{E}[u_i]=0\) signifie que chaque perturbation est nulle.", False,
  r"Elle signifie que les perturbations sont nulles en moyenne : chacune peut être positive ou négative, mais le modèle ne se trompe pas systématiquement dans un sens.",
  r"The assumption \(\mathbb{E}[u_i]=0\) means that each disturbance is zero.",
  r"It means that the disturbances are zero on average: each can be positive or negative, but the model does not err systematically in one direction.")
B('2.1.3b', r"Des perturbations corrélées entre elles rendent les estimateurs des MCO biaisés.", False,
  r"Les MCO restent sans biais ; ce sont les formules usuelles de leurs variances, donc les erreurs-types et les tests, qui deviennent fausses.",
  r"Disturbances correlated with each other make the OLS estimators biased.",
  r"OLS remain unbiased; it is the usual formulas of their variances, hence the standard errors and the tests, that become wrong.")
Q('2.1.3b', r"Dans lequel de ces cas les perturbations sont-elles probablement corrélées entre elles ?",
  [r"Les résultats d’élèves d’une même classe, soumis au même enseignant", r"Des individus tirés au hasard dans toute la population", r"Des lancers successifs d’un dé équilibré", r"Des entreprises tirées au hasard dans des pays différents"], 0,
  r"Les élèves d’une même classe partagent des facteurs communs non observés, comme l’enseignant : leurs perturbations sont liées.",
  r"In which of these cases are the disturbances probably correlated with each other?",
  [r"The results of pupils in the same class, taught by the same teacher", r"Individuals drawn at random from the whole population", r"Successive throws of a fair die", r"Firms drawn at random in different countries"],
  r"Pupils in the same class share common unobserved factors, such as the teacher: their disturbances are linked.")
Q('3.5.3b', r"Avec \(\rho=0{,}8\), la quasi-différence de \(Y_t\) s’écrit :",
  [r"\(Y_t-0{,}8\,Y_{t-1}\)", r"\(Y_t-Y_{t-1}\)", r"\(0{,}8\,Y_t-Y_{t-1}\)", r"\(Y_t/0{,}8\)"], 0,
  r"On retranche à chaque variable \(\rho\) fois sa valeur à la date précédente ; la perturbation du modèle transformé est alors le bruit blanc \(v_t\).",
  r"With \(\rho=0.8\), the quasi-difference of \(Y_t\) reads:",
  [r"\(Y_t-0.8\,Y_{t-1}\)", r"\(Y_t-Y_{t-1}\)", r"\(0.8\,Y_t-Y_{t-1}\)", r"\(Y_t/0.8\)"],
  r"Each variable is reduced by \(\rho\) times its value at the previous date; the disturbance of the transformed model is then the white noise \(v_t\).")
Q('3.5.3b', r"Dans les moindres carrés quasi généralisés, le coefficient \(\rho\) est :",
  [r"estimé à partir des résidus des MCO", r"supposé connu", r"toujours fixé à 1", r"choisi pour maximiser le \(R^2\)"], 0,
  r"On estime d’abord le modèle par les MCO, puis \(\rho\) en régressant les résidus sur leur valeur passée, avant d’appliquer les moindres carrés généralisés.",
  r"In feasible generalised least squares, the coefficient \(\rho\) is:",
  [r"estimated from the OLS residuals", r"assumed known", r"always set to 1", r"chosen to maximise the \(R^2\)"],
  r"The model is first estimated by OLS, then \(\rho\) by regressing the residuals on their past value, before applying generalised least squares.")
Q('3.6.2b', r"Avec \(n=50\) observations, une constante et \(k=4\) régresseurs, et \(p=2\) contraintes, l’estimateur sans biais de \(\sigma^2\) divise la somme des carrés des résidus contraints par :",
  [r"47", r"45", r"43", r"50"], 0,
  r"Le dénominateur vaut \(n-(k+1)+p=50-5+2=47\) : chaque contrainte rend un degré de liberté.",
  r"With \(n=50\) observations, a constant and \(k=4\) regressors, and \(p=2\) restrictions, the unbiased estimator of \(\sigma^2\) divides the restricted residual sum of squares by:",
  [r"47", r"45", r"43", r"50"],
  r"The denominator is \(n-(k+1)+p=50-5+2=47\): each restriction gives back one degree of freedom.")
B('3.6.2b', r"La somme des carrés des résidus contraints peut être inférieure à celle des MCO.", False,
  r"Les MCO minimisent la somme des carrés des résidus sans contrainte : imposer une contrainte ne peut que l’augmenter, ou la laisser inchangée.",
  r"The restricted residual sum of squares can be smaller than that of OLS.",
  r"OLS minimise the residual sum of squares without restriction: imposing a restriction can only increase it, or leave it unchanged.")
Q('3.7.2', r"Dans le modèle \(\ln(Y)=a+b\ln(X)+u\), on estime \(\widehat{b}=0{,}6\). Une hausse de 1 % de \(X\) s’accompagne d’une hausse de \(Y\) d’environ :",
  [r"0,6 %", r"60 %", r"0,006 %", r"6 %"], 0,
  r"Dans un modèle log-log, le coefficient est une élasticité : 1 % de plus pour \(X\) donne environ \(0{,}6\) % de plus pour \(Y\).",
  r"In the model \(\ln(Y)=a+b\ln(X)+u\), the estimate is \(\widehat{b}=0.6\). A 1% rise in \(X\) goes with a rise in \(Y\) of about:",
  [r"0.6%", r"60%", r"0.006%", r"6%"],
  r"In a log-log model, the coefficient is an elasticity: 1% more for \(X\) gives about \(0.6\)% more for \(Y\).")
Q('3.7.2', r"Dans le modèle \(Y=a+b\ln(X)+u\), on estime \(\widehat{b}=50\). Une hausse de 1 % de \(X\) augmente \(Y\) d’environ :",
  [r"0,5 unité", r"50 unités", r"50 %", r"0,5 %"], 0,
  r"Une hausse de 1 % de \(X\) augmente \(\ln(X)\) d’environ \(0{,}01\), donc \(Y\) d’environ \(0{,}01\times 50=0{,}5\) unité.",
  r"In the model \(Y=a+b\ln(X)+u\), the estimate is \(\widehat{b}=50\). A 1% rise in \(X\) increases \(Y\) by about:",
  [r"0.5 unit", r"50 units", r"50%", r"0.5%"],
  r"A 1% rise in \(X\) increases \(\ln(X)\) by about \(0.01\), hence \(Y\) by about \(0.01\times 50=0.5\) unit.")
Q('3.9.2', r"Dans un probit, la probabilité \(\mathbb{P}(Y_i=1)\) vaut \(0{,}5\) lorsque :",
  [r"l’indice \(\textbf{x}_i^T\textbf{b}\) est nul", r"l’indice vaut 1", r"tous les coefficients valent \(0{,}5\)", r"l’indice vaut \(0{,}5\)"], 0,
  r"La loi normale centrée réduite est symétrique : \(\Phi(0)=0{,}5\).",
  r"In a probit, the probability \(\mathbb{P}(Y_i=1)\) equals \(0.5\) when:",
  [r"the index \(\textbf{x}_i^T\textbf{b}\) is zero", r"the index equals 1", r"all coefficients equal \(0.5\)", r"the index equals \(0.5\)"],
  r"The standard normal distribution is symmetric: \(\Phi(0)=0.5\).")
B('3.9.2', r"Le modèle probit correspond à une variable latente dont la perturbation suit une loi normale.", True,
  r"On observe \(Y_i=1\) lorsque \(Y_i^*=\textbf{x}_i^T\textbf{b}+u_i\) est positive ; avec \(u_i\) de loi normale centrée réduite, on obtient \(\mathbb{P}(Y_i=1)=\Phi(\textbf{x}_i^T\textbf{b})\).",
  r"The probit model corresponds to a latent variable whose disturbance follows a normal distribution.",
  r"The value \(Y_i=1\) is observed when \(Y_i^*=\textbf{x}_i^T\textbf{b}+u_i\) is positive; with \(u_i\) standard normal, \(\mathbb{P}(Y_i=1)=\Phi(\textbf{x}_i^T\textbf{b})\).")
B('5.1.2', r"Deux variables de covariance nulle sont toujours indépendantes.", False,
  r"L’indépendance entraîne une covariance nulle, mais pas l’inverse : avec \(X\) de loi normale centrée réduite et \(Y=X^2\), on a \(\text{\textbf{Cov}}(X,Y)=\mathbb{E}[X^3]=0\), alors que \(Y\) dépend de \(X\).",
  r"Two variables with zero covariance are always independent.",
  r"Independence implies zero covariance, but not the converse: with \(X\) standard normal and \(Y=X^2\), \(\text{\textbf{Cov}}(X,Y)=\mathbb{E}[X^3]=0\), although \(Y\) depends on \(X\).")
Q('5.1.2', r"Pour un vecteur aléatoire \(\textbf{Z}\) et une matrice non aléatoire \(\textbf{A}\), la matrice \(\text{\textbf{Var}}(\textbf{A}\textbf{Z})\) vaut :",
  [r"\(\textbf{A}\,\text{\textbf{Var}}(\textbf{Z})\,\textbf{A}^T\)", r"\(\textbf{A}^T\,\text{\textbf{Var}}(\textbf{Z})\,\textbf{A}\)", r"\(\textbf{A}\,\text{\textbf{Var}}(\textbf{Z})\)", r"\(\textbf{A}^2\,\text{\textbf{Var}}(\textbf{Z})\)"], 0,
  r"C’est la généralisation de \(\text{\textbf{Var}}(aZ)=a^2\text{\textbf{Var}}(Z)\) ; c’est elle qui donne \(\text{\textbf{Var}}(\widehat{\textbf{b}})=\sigma^2(\textbf{X}^T\textbf{X})^{-1}\).",
  r"For a random vector \(\textbf{Z}\) and a non-random matrix \(\textbf{A}\), the matrix \(\text{\textbf{Var}}(\textbf{A}\textbf{Z})\) equals:",
  [r"\(\textbf{A}\,\text{\textbf{Var}}(\textbf{Z})\,\textbf{A}^T\)", r"\(\textbf{A}^T\,\text{\textbf{Var}}(\textbf{Z})\,\textbf{A}\)", r"\(\textbf{A}\,\text{\textbf{Var}}(\textbf{Z})\)", r"\(\textbf{A}^2\,\text{\textbf{Var}}(\textbf{Z})\)"],
  r"It generalises \(\text{\textbf{Var}}(aZ)=a^2\text{\textbf{Var}}(Z)\); it is what gives \(\text{\textbf{Var}}(\widehat{\textbf{b}})=\sigma^2(\textbf{X}^T\textbf{X})^{-1}\).")
B('5.1.4', r"Lorsqu’un régresseur est endogène, augmenter la taille de l’échantillon suffit à éliminer le biais des MCO.", False,
  r"L’estimateur des MCO n’est alors pas convergent : il tend vers une valeur différente du vrai paramètre, quelle que soit la taille de l’échantillon.",
  r"When a regressor is endogenous, increasing the sample size is enough to remove the OLS bias.",
  r"The OLS estimator is then not consistent: it tends to a value different from the true parameter, whatever the sample size.")
Q('5.1.4', r"Dans le modèle simple, une erreur de mesure aléatoire sur le régresseur tend à :",
  [r"rapprocher de 0 la pente estimée", r"éloigner de 0 la pente estimée", r"laisser la pente estimée sans biais", r"rendre la pente estimée plus précise"], 0,
  r"Le régresseur mesuré est corrélé avec l’erreur de mesure, qui passe dans la perturbation : la pente estimée est biaisée vers 0. C’est le biais d’atténuation.",
  r"In the simple model, a random measurement error on the regressor tends to:",
  [r"bring the estimated slope closer to 0", r"move the estimated slope away from 0", r"leave the estimated slope unbiased", r"make the estimated slope more precise"],
  r"The measured regressor is correlated with the measurement error, which goes into the disturbance: the estimated slope is biased towards 0. This is attenuation bias.")
Q('5.2.2', r"Un instrument valide doit être :",
  [r"corrélé avec le régresseur endogène et non corrélé avec la perturbation", r"non corrélé avec le régresseur endogène et avec la perturbation", r"corrélé avec la perturbation", r"égal au régresseur endogène"], 0,
  r"La première condition est la pertinence, la seconde l’exogénéité : l’instrument n’agit sur \(Y\) qu’à travers le régresseur endogène.",
  r"A valid instrument must be:",
  [r"correlated with the endogenous regressor and uncorrelated with the disturbance", r"uncorrelated with the endogenous regressor and with the disturbance", r"correlated with the disturbance", r"equal to the endogenous regressor"],
  r"The first condition is relevance, the second exogeneity: the instrument acts on \(Y\) only through the endogenous regressor.")
B('5.2.2', r"Un instrument faiblement corrélé avec le régresseur endogène donne des estimations précises.", False,
  r"Un instrument faible donne des estimations très imprécises, et le moindre défaut d’exogénéité y produit un biais important.",
  r"An instrument weakly correlated with the endogenous regressor gives precise estimates.",
  r"A weak instrument gives very imprecise estimates, and the slightest lack of exogeneity produces a large bias.")
Q('5.2.2', r"Quelle condition d’un instrument peut se vérifier directement sur les données ?",
  [r"La pertinence, en régressant le régresseur endogène sur l’instrument", r"L’exogénéité, en régressant la perturbation sur l’instrument", r"Les deux conditions", r"Aucune des deux"], 0,
  r"La perturbation n’est pas observée : l’exogénéité se justifie par un raisonnement économique, alors que la corrélation entre l’instrument et le régresseur se mesure.",
  r"Which condition on an instrument can be checked directly on the data?",
  [r"Relevance, by regressing the endogenous regressor on the instrument", r"Exogeneity, by regressing the disturbance on the instrument", r"Both conditions", r"Neither"],
  r"The disturbance is not observed: exogeneity is justified by economic reasoning, whereas the correlation between the instrument and the regressor can be measured.")
Q('5.2.2b', r"Avec un seul régresseur et un seul instrument, on a \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})=6\) et \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=3\). L’estimation de la pente par les variables instrumentales vaut :",
  [r"2", r"0,5", r"18", r"3"], 0,
  r"L’estimateur vaut \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})/\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=6/3=2\).",
  r"With a single regressor and a single instrument, \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})=6\) and \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=3\). The instrumental variables estimate of the slope is:",
  [r"2", r"0.5", r"18", r"3"],
  r"The estimator is \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})/\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=6/3=2\).")
B('5.2.2b', r"L’estimateur des variables instrumentales est sans biais en échantillon fini.", False,
  r"Il est convergent si les instruments sont exogènes et pertinents, mais biaisé en échantillon fini, d’autant plus que les instruments sont faibles.",
  r"The instrumental variables estimator is unbiased in finite samples.",
  r"It is consistent if the instruments are exogenous and relevant, but biased in finite samples, all the more as the instruments are weak.")
Q('5.2.2b', r"Si l’on prend comme instruments les régresseurs eux-mêmes, \(\textbf{Z}=\textbf{X}\), l’estimateur des variables instrumentales :",
  [r"coïncide avec l’estimateur des MCO", r"n’est pas défini", r"vaut 0", r"devient sans biais même si \(\textbf{X}\) est endogène"], 0,
  r"On a alors \((\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{Y}\) : les MCO sont le cas particulier où chaque régresseur est son propre instrument, ce qui suppose les régresseurs exogènes.",
  r"If the regressors themselves are taken as instruments, \(\textbf{Z}=\textbf{X}\), the instrumental variables estimator:",
  [r"coincides with the OLS estimator", r"is not defined", r"equals 0", r"becomes unbiased even if \(\textbf{X}\) is endogenous"],
  r"We then get \((\textbf{X}^T\textbf{X})^{-1}\textbf{X}^T\textbf{Y}\): OLS is the special case where each regressor is its own instrument, which assumes exogenous regressors.")
Q('5.3.1', r"Pour un échantillon d’observations indépendantes, la vraisemblance est :",
  [r"le produit des densités des observations", r"la somme des densités des observations", r"la densité de la moyenne des observations", r"la plus grande des densités des observations"], 0,
  r"L’indépendance permet d’écrire la densité jointe comme le produit des densités individuelles, vu comme une fonction du paramètre.",
  r"For a sample of independent observations, the likelihood is:",
  [r"the product of the densities of the observations", r"the sum of the densities of the observations", r"the density of the mean of the observations", r"the largest of the densities of the observations"],
  r"Independence allows the joint density to be written as the product of the individual densities, seen as a function of the parameter.")
Q('5.3.1', r"Pourquoi maximise-t-on la log-vraisemblance plutôt que la vraisemblance ?",
  [r"Le logarithme transforme le produit en somme sans déplacer le maximum", r"Elle donne un estimateur différent, plus précis", r"La vraisemblance n’a pas de maximum", r"La log-vraisemblance est toujours positive"], 0,
  r"Le logarithme est strictement croissant : les deux fonctions atteignent leur maximum au même point, et une somme se dérive plus facilement qu’un produit.",
  r"Why is the log-likelihood maximised rather than the likelihood?",
  [r"The logarithm turns the product into a sum without moving the maximum", r"It gives a different, more precise estimator", r"The likelihood has no maximum", r"The log-likelihood is always positive"],
  r"The logarithm is strictly increasing: both functions reach their maximum at the same point, and a sum is easier to differentiate than a product.")
B('5.3.1b', r"Sans hypothèse de normalité des perturbations, l’estimateur des MCO est asymptotiquement normal.", True,
  r"Le théorème central limite multidimensionnel donne la normalité asymptotique de \(\sqrt{n}(\widehat{\textbf{b}}-\textbf{b})\), sans hypothèse sur la loi des perturbations.",
  r"Without the normality assumption on the disturbances, the OLS estimator is asymptotically normal.",
  r"The multidimensional central limit theorem gives the asymptotic normality of \(\sqrt{n}(\widehat{\textbf{b}}-\textbf{b})\), without assumptions on the distribution of the disturbances.")
Q('5.3.1b', r"L’écart entre \(\widehat{\textbf{b}}\) et \(\textbf{b}\) diminue avec la taille de l’échantillon au rythme de :",
  [r"\(1/\sqrt{n}\)", r"\(1/n\)", r"\(1/n^2\)", r"il ne diminue pas"], 0,
  r"La quantité \(\sqrt{n}(\widehat{\textbf{b}}-\textbf{b})\) converge en loi : l’écart est donc de l’ordre de \(1/\sqrt{n}\). Quadrupler l’échantillon divise les erreurs-types par deux.",
  r"The gap between \(\widehat{\textbf{b}}\) and \(\textbf{b}\) shrinks with the sample size at the rate of:",
  [r"\(1/\sqrt{n}\)", r"\(1/n\)", r"\(1/n^2\)", r"it does not shrink"],
  r"The quantity \(\sqrt{n}(\widehat{\textbf{b}}-\textbf{b})\) converges in distribution: the gap is therefore of order \(1/\sqrt{n}\). Quadrupling the sample halves the standard errors.")
Q('5.3.2', r"Sans normalité des perturbations, on rejette au niveau 5 % la nullité d’un coefficient lorsque la valeur absolue de sa statistique dépasse environ :",
  [r"1,96", r"1,64", r"2,58", r"3,84"], 0,
  r"La statistique suit asymptotiquement la loi normale centrée réduite, dont le quantile d’ordre \(0{,}975\) vaut environ \(1{,}96\).",
  r"Without normality of the disturbances, the nullity of a coefficient is rejected at the 5% level when the absolute value of its statistic exceeds about:",
  [r"1.96", r"1.64", r"2.58", r"3.84"],
  r"The statistic asymptotically follows the standard normal distribution, whose \(0.975\) quantile is about \(1.96\).")
B('5.3.2', r"Dans un grand échantillon, les quantiles de la loi de Student et de la loi normale sont très proches.", True,
  r"La loi de Student à \(n-K\) degrés de liberté converge vers la loi normale centrée réduite : avec 100 degrés de liberté, le quantile à \(97{,}5\) % vaut environ \(1{,}98\) contre \(1{,}96\).",
  r"In a large sample, the quantiles of the Student and normal distributions are very close.",
  r"The Student distribution with \(n-K\) degrees of freedom converges to the standard normal: with 100 degrees of freedom, the \(97.5\)% quantile is about \(1.98\) against \(1.96\).")
Q('5.3.2b', r"Un test de \(p=3\) contraintes donne une statistique de Fisher égale à 4. La statistique à comparer à la loi du \(\chi^2(3)\) vaut :",
  [r"12", r"4", r"4/3", r"64"], 0,
  r"Asymptotiquement, \(p\) fois la statistique de Fisher suit une loi du \(\chi^2(p)\) : \(3\times 4=12\).",
  r"A test of \(p=3\) restrictions gives a Fisher statistic equal to 4. The statistic to compare with the \(\chi^2(3)\) distribution is:",
  [r"12", r"4", r"4/3", r"64"],
  r"Asymptotically, \(p\) times the Fisher statistic follows a \(\chi^2(p)\) distribution: \(3\times 4=12\).")
B('5.3.2b', r"Le test de Fisher généralisé exige des perturbations gaussiennes.", False,
  r"Il repose sur la normalité asymptotique des estimateurs, qui découle du théorème central limite : il vaut dans les grands échantillons, quelle que soit la loi des perturbations.",
  r"The generalised Fisher test requires Gaussian disturbances.",
  r"It relies on the asymptotic normality of the estimators, which follows from the central limit theorem: it holds in large samples, whatever the distribution of the disturbances.")
B('5.3.2c', r"Le test de Wald permet de tester une contrainte non linéaire, comme \(b_1b_2=1\).", True,
  r"Il teste des contraintes \(G(\textbf{b})=\textbf{0}\) quelconques, en mesurant l’écart de \(G(\widehat{\textbf{b}})\) à \(\textbf{0}\) rapporté à sa variance.",
  r"The Wald test can test a nonlinear restriction, such as \(b_1b_2=1\).",
  r"It tests any restrictions \(G(\textbf{b})=\textbf{0}\), by measuring the gap between \(G(\widehat{\textbf{b}})\) and \(\textbf{0}\) relative to its variance.")
Q('5.3.2c', r"La méthode delta approche la variance de \(G(\widehat{\textbf{b}})\) par :",
  [r"\(\textbf{J}\,\text{\textbf{Var}}(\widehat{\textbf{b}})\,\textbf{J}^T\), où \(\textbf{J}\) est la matrice jacobienne de \(G\) en \(\widehat{\textbf{b}}\)", r"\(G\big(\text{\textbf{Var}}(\widehat{\textbf{b}})\big)\)", r"\(\text{\textbf{Var}}(\widehat{\textbf{b}})\,\textbf{J}\)", r"\(\textbf{J}^T\textbf{J}\)"], 0,
  r"Au voisinage de \(\textbf{b}\), \(G\) est proche de son approximation linéaire \(G(\textbf{b})+\textbf{J}(\widehat{\textbf{b}}-\textbf{b})\), dont la variance est \(\textbf{J}\,\text{\textbf{Var}}(\widehat{\textbf{b}})\,\textbf{J}^T\).",
  r"The delta method approximates the variance of \(G(\widehat{\textbf{b}})\) by:",
  [r"\(\textbf{J}\,\text{\textbf{Var}}(\widehat{\textbf{b}})\,\textbf{J}^T\), where \(\textbf{J}\) is the Jacobian matrix of \(G\) at \(\widehat{\textbf{b}}\)", r"\(G\big(\text{\textbf{Var}}(\widehat{\textbf{b}})\big)\)", r"\(\text{\textbf{Var}}(\widehat{\textbf{b}})\,\textbf{J}\)", r"\(\textbf{J}^T\textbf{J}\)"],
  r"Near \(\textbf{b}\), \(G\) is close to its linear approximation \(G(\textbf{b})+\textbf{J}(\widehat{\textbf{b}}-\textbf{b})\), whose variance is \(\textbf{J}\,\text{\textbf{Var}}(\widehat{\textbf{b}})\,\textbf{J}^T\).")
Q('5.3.2c', r"Pour tester deux contraintes par le test de Wald, on compare la statistique au quantile de la loi :",
  [r"du \(\chi^2\) à 2 degrés de liberté", r"normale centrée réduite", r"de Student à 2 degrés de liberté", r"de Fisher à 2 et 2 degrés de liberté"], 0,
  r"Sous l’hypothèse nulle, la statistique de Wald suit asymptotiquement une loi du \(\chi^2\) dont le nombre de degrés de liberté est le nombre de contraintes.",
  r"To test two restrictions with the Wald test, the statistic is compared with the quantile of the distribution:",
  [r"chi-squared with 2 degrees of freedom", r"standard normal", r"Student with 2 degrees of freedom", r"Fisher with 2 and 2 degrees of freedom"],
  r"Under the null hypothesis, the Wald statistic asymptotically follows a \(\chi^2\) distribution whose number of degrees of freedom is the number of restrictions.")

# ---------------------------------------------------------------------------- économétrie appliquée
Q('A.5.1p2', r"Dans une table de données, une ligne correspond en général à :",
  [r"un individu, c’est-à-dire une observation", r"une variable", r"un type de données", r"une statistique descriptive"], 0,
  r"Les colonnes sont les variables, les lignes les individus observés : une date, une entreprise, un pays.",
  r"In a data table, a row generally corresponds to:",
  [r"an individual, that is, an observation", r"a variable", r"a data type", r"a descriptive statistic"],
  r"Columns are variables, rows are the observed individuals: a date, a firm, a country.")
Q('A.5.1p2', r"Quelle instruction pandas calcule la moyenne de la colonne Volume pour chaque valeur de la colonne Hausse ?",
  ['db.groupby("Hausse")["Volume"].mean()', 'db.mean("Hausse")', 'db["Volume"].sum() / 2', 'db.agg("Hausse")'], 0,
  r"On groupe d’abord les lignes selon la valeur de Hausse, puis l’on résume la colonne Volume dans chaque groupe ; en R, on écrirait group_by puis summarize.",
  r"Which pandas instruction computes the mean of the Volume column for each value of the Hausse column?",
  ['db.groupby("Hausse")["Volume"].mean()', 'db.mean("Hausse")', 'db["Volume"].sum() / 2', 'db.agg("Hausse")'],
  r"The rows are first grouped by the value of Hausse, then the Volume column is summarised in each group; in R, one would write group_by then summarize.")
B('A.5.1p3', r"La médiane est plus sensible aux valeurs extrêmes que la moyenne.", False,
  r"C’est l’inverse : la médiane ne dépend que du rang des observations, alors qu’une seule valeur extrême peut déplacer fortement la moyenne.",
  r"The median is more sensitive to extreme values than the mean.",
  r"It is the opposite: the median depends only on the rank of the observations, whereas a single extreme value can shift the mean strongly.")
Q('A.5.1p3', r"Pour la série 2, 3, 5, 8, 100, la médiane et la moyenne valent respectivement :",
  [r"5 et 23,6", r"23,6 et 5", r"5 et 5", r"8 et 23,6"], 0,
  r"La valeur centrale de la série ordonnée est 5 ; la moyenne vaut \(118/5=23{,}6\), tirée vers le haut par la valeur 100.",
  r"For the series 2, 3, 5, 8, 100, the median and the mean are respectively:",
  [r"5 and 23.6", r"23.6 and 5", r"5 and 5", r"8 and 23.6"],
  r"The central value of the ordered series is 5; the mean is \(118/5=23.6\), pulled upwards by the value 100.")
Q('A.5.3p1', r"Dans une étude économétrique, quelle étape précède la collecte des données ?",
  [r"La formulation de la question de recherche et la revue de la littérature", r"L’estimation du modèle", r"Les tests de significativité", r"Le calcul du \(R^2\) ajusté"], 0,
  r"La question et la littérature disent quelles variables collecter et quel modèle construire ; l’estimation et les tests viennent ensuite.",
  r"In an econometric study, which step comes before collecting the data?",
  [r"Formulating the research question and reviewing the literature", r"Estimating the model", r"Significance tests", r"Computing the adjusted \(R^2\)"],
  r"The question and the literature say which variables to collect and which model to build; estimation and tests come afterwards.")
B('A.5.3p1', r"On choisit les variables explicatives uniquement d’après leur significativité sur les données.", False,
  r"Le choix des variables se justifie d’abord par des arguments économiques, avant d’être confronté aux données : sinon, on risque de retenir des liens fortuits.",
  r"The explanatory variables are chosen only according to their significance on the data.",
  r"The choice of variables is first justified by economic arguments, before being confronted with the data: otherwise, spurious links may be retained.")
Q('A.5.3p2', r"Sur 40 observations, un modèle A a un \(R^2\) de \(0{,}62\) avec 3 régresseurs, un modèle B un \(R^2\) de \(0{,}63\) avec 8 régresseurs. Lequel retenir selon le \(R^2\) ajusté ?",
  [r"Le modèle A", r"Le modèle B", r"Les deux se valent", r"On ne peut pas conclure"], 0,
  r"Le \(R^2\) ajusté vaut \(1-0{,}38\times 39/36\approx 0{,}59\) pour A et \(1-0{,}37\times 39/31\approx 0{,}53\) pour B : le gain de \(R^2\) ne compense pas les cinq régresseurs supplémentaires.",
  r"On 40 observations, a model A has an \(R^2\) of \(0.62\) with 3 regressors, a model B an \(R^2\) of \(0.63\) with 8 regressors. Which one should be retained according to the adjusted \(R^2\)?",
  [r"Model A", r"Model B", r"They are equivalent", r"No conclusion is possible"],
  r"The adjusted \(R^2\) is \(1-0.38\times 39/36\approx 0.59\) for A and \(1-0.37\times 39/31\approx 0.53\) for B: the gain in \(R^2\) does not make up for the five additional regressors.")
B('A.5.3p2', r"On peut interpréter les coefficients avant d’avoir vérifié les hypothèses de Gauss-Markov.", False,
  r"Si les hypothèses ne sont pas vérifiées, les estimateurs ou leurs erreurs-types peuvent être faux : on vérifie d’abord, on interprète ensuite.",
  r"The coefficients can be interpreted before checking the Gauss-Markov assumptions.",
  r"If the assumptions do not hold, the estimators or their standard errors may be wrong: one checks first, then interprets.")
Q('A.5.3p3', r"Quelques pays à très grande population pèsent fortement sur les estimations. On peut :",
  [r"leur consacrer des variables indicatrices, dont on teste la significativité", r"les supprimer de l’échantillon sans le signaler", r"doubler leur poids dans la régression", r"ignorer le problème, les MCO étant robustes"], 0,
  r"Les indicatrices isolent l’effet propre de ces observations, et leur test dit si elles se comportent différemment des autres.",
  r"A few countries with a very large population weigh heavily on the estimates. One can:",
  [r"devote indicator variables to them, whose significance is tested", r"remove them from the sample without saying so", r"double their weight in the regression", r"ignore the problem, OLS being robust"],
  r"Indicators isolate the specific effect of these observations, and their test says whether they behave differently from the others.")
Q('A.5.3p3', r"Avant d’estimer le modèle, on vérifie notamment :",
  [r"l’absence de multicolinéarité entre les régresseurs", r"la significativité des coefficients", r"la valeur du \(R^2\)", r"l’autocorrélation des résidus"], 0,
  r"La multicolinéarité se repère sur les régresseurs seuls ; les trois autres éléments supposent le modèle déjà estimé.",
  r"Before estimating the model, one checks in particular:",
  [r"the absence of multicollinearity between the regressors", r"the significance of the coefficients", r"the value of the \(R^2\)", r"the autocorrelation of the residuals"],
  r"Multicollinearity is detected on the regressors alone; the other three elements assume that the model has already been estimated.")
Q('B.9.1p2', r"Le MACD est égal à :",
  [r"l’écart entre une moyenne mobile exponentielle courte et une longue du cours", r"le rapport des hausses moyennes aux baisses moyennes", r"le cours divisé par sa moyenne mobile", r"l’écart-type du cours sur une période"], 0,
  r"On retranche la moyenne mobile exponentielle longue de la courte ; la ligne de signal est une moyenne mobile exponentielle du MACD lui-même.",
  r"The MACD equals:",
  [r"the gap between a short and a long exponential moving average of the price", r"the ratio of average rises to average falls", r"the price divided by its moving average", r"the standard deviation of the price over a period"],
  r"The long exponential moving average is subtracted from the short one; the signal line is an exponential moving average of the MACD itself.")
Q('B.9.1p2', r"Le MACD passe de négatif à positif. Cela signifie que :",
  [r"la moyenne mobile courte passe au-dessus de la moyenne mobile longue", r"le cours atteint un plus haut historique", r"le volume échangé double", r"le marché est suracheté"], 0,
  r"Le MACD est la différence entre les deux moyennes : son changement de signe traduit leur croisement, interprété comme un changement de tendance.",
  r"The MACD moves from negative to positive. This means that:",
  [r"the short moving average moves above the long moving average", r"the price reaches an all-time high", r"the traded volume doubles", r"the market is overbought"],
  r"The MACD is the difference between the two averages: its change of sign reflects their crossing, interpreted as a change of trend.")
Q('B.9.1p3', r"Sur la période, la hausse moyenne vaut le double de la baisse moyenne : \(H_T/B_T=2\). Le RSI vaut environ :",
  [r"66,7", r"50", r"33,3", r"200"], 0,
  r"Le RSI vaut \(100-100/(1+2)=100-33{,}3\approx 66{,}7\).",
  r"Over the period, the average rise is twice the average fall: \(H_T/B_T=2\). The RSI is about:",
  [r"66.7", r"50", r"33.3", r"200"],
  r"The RSI equals \(100-100/(1+2)=100-33.3\approx 66.7\).")
B('B.9.1p3', r"Le RSI est toujours compris entre 0 et 100.", True,
  r"Le rapport \(H_T/B_T\) est positif, donc \(100/(1+H_T/B_T)\) est compris entre 0 et 100, et le RSI aussi.",
  r"The RSI always lies between 0 and 100.",
  r"The ratio \(H_T/B_T\) is positive, so \(100/(1+H_T/B_T)\) lies between 0 and 100, and so does the RSI.")
Q('B.9.2p1', r"Pour une stratégie de trading algorithmique, on privilégie des signaux :",
  [r"simples à encoder, comme un indicateur qui franchit un seuil", r"fondés sur la lecture visuelle de figures graphiques", r"aussi nombreux que possible, exigés simultanément", r"choisis après coup sur les données de test"], 0,
  r"Un signal simple se traduit sans ambiguïté en condition informatique ; une figure graphique laisse trop de place à l’interprétation.",
  r"For an algorithmic trading strategy, one favours signals that are:",
  [r"simple to encode, such as an indicator crossing a threshold", r"based on the visual reading of chart patterns", r"as numerous as possible, required simultaneously", r"chosen afterwards on the test data"],
  r"A simple signal translates unambiguously into a computer condition; a chart pattern leaves too much room for interpretation.")
B('B.9.2p1', r"Ajouter des conditions simultanées rend toujours une stratégie plus rentable.", False,
  r"Trop de conditions simultanées ne sont presque jamais réunies : la stratégie prend très peu de positions, et ses résultats reposent sur trop peu de cas.",
  r"Adding simultaneous conditions always makes a strategy more profitable.",
  r"Too many simultaneous conditions are almost never met: the strategy takes very few positions, and its results rest on too few cases.")
Q('B.9.2p2', r"Une stratégie gagne en moyenne \(0{,}05\) % par aller-retour avant frais, et chaque aller-retour coûte \(0{,}1\) % de frais. Après frais, elle :",
  [r"perd en moyenne 0,05 % par aller-retour", r"gagne en moyenne 0,05 % par aller-retour", r"gagne en moyenne 0,15 % par aller-retour", r"ne gagne ni ne perd"], 0,
  r"On retranche les frais du gain brut : \(0{,}05-0{,}1=-0{,}05\) %. Les frais suffisent à rendre perdante une stratégie rentable avant frais.",
  r"A strategy earns on average \(0.05\)% per round trip before fees, and each round trip costs \(0.1\)% in fees. After fees, it:",
  [r"loses on average 0.05% per round trip", r"earns on average 0.05% per round trip", r"earns on average 0.15% per round trip", r"neither gains nor loses"],
  r"Fees are subtracted from the gross gain: \(0.05-0.1=-0.05\)%. Fees are enough to make a strategy profitable before fees a losing one.")
B('B.9.2p2', r"Séparer les données de construction et les données de test d’une stratégie sert à éviter le surapprentissage.", True,
  r"Une stratégie réglée et évaluée sur les mêmes données paraît meilleure qu’elle ne l’est ; seules des données non utilisées pour la régler mesurent sa performance réelle.",
  r"Separating the construction data and the test data of a strategy serves to avoid overfitting.",
  r"A strategy tuned and assessed on the same data looks better than it is; only data not used to tune it measure its real performance.")
Q('B.9.2p3', r"Une condition d’entrée qui utilise le cours de clôture de la bougie suivante :",
  [r"fausse le backtest, car elle utilise une information future", r"améliore la précision du backtest", r"est sans conséquence si les frais sont faibles", r"est nécessaire pour les moyennes mobiles"], 0,
  r"Au moment de décider, ce cours n’est pas encore connu : le backtest prête à la stratégie une information dont elle ne disposera jamais.",
  r"An entry condition that uses the closing price of the next candle:",
  [r"distorts the backtest, because it uses future information", r"improves the precision of the backtest", r"has no consequence if fees are low", r"is necessary for moving averages"],
  r"At the time of the decision, this price is not yet known: the backtest lends the strategy information it will never have.")
Q('B.9.2p3', r"Une stratégie s’encode au minimum par :",
  [r"une condition d’entrée et une condition de sortie", r"une seule condition d’entrée", r"un objectif de rendement annuel", r"la liste des transactions passées"], 0,
  r"La condition d’entrée dit quand ouvrir une position, celle de sortie quand la fermer ; toutes deux se calculent sur les données disponibles à chaque date.",
  r"A strategy is encoded at the very least by:",
  [r"an entry condition and an exit condition", r"a single entry condition", r"an annual return target", r"the list of past transactions"],
  r"The entry condition says when to open a position, the exit condition when to close it; both are computed on the data available at each date.")
Q('B.9.3p3', r"Une stratégie gagne dans 70 % des positions, avec un gain moyen de 1 % et une perte moyenne de 4 %. Son résultat moyen par position vaut :",
  [r"\(-0{,}5\) %", r"\(+0{,}7\) %", r"\(+1{,}9\) %", r"0 %"], 0,
  r"On pondère gains et pertes par leurs fréquences : \(0{,}7\times 1-0{,}3\times 4=0{,}7-1{,}2=-0{,}5\) %. Un taux de réussite élevé ne suffit pas.",
  r"A strategy wins in 70% of positions, with an average gain of 1% and an average loss of 4%. Its average result per position is:",
  [r"\(-0.5\)%", r"\(+0.7\)%", r"\(+1.9\)%", r"0%"],
  r"Gains and losses are weighted by their frequencies: \(0.7\times 1-0.3\times 4=0.7-1.2=-0.5\)%. A high success rate is not enough.")
Q('B.9.3p3', r"Le drawdown maximal d’une stratégie mesure :",
  [r"la plus forte baisse du capital depuis un sommet atteint auparavant", r"la plus grande perte sur une seule position", r"le nombre de positions perdantes consécutives", r"l’écart-type des rendements"], 0,
  r"C’est la plus grande perte qu’aurait subie un investisseur entré au pire moment : il mesure le risque de la stratégie.",
  r"The maximum drawdown of a strategy measures:",
  [r"the largest fall in capital from a previously reached peak", r"the largest loss on a single position", r"the number of consecutive losing positions", r"the standard deviation of returns"],
  r"It is the largest loss an investor entering at the worst moment would have suffered: it measures the risk of the strategy.")

# ---------------------------------------------------------------------------- intelligence artificielle
Q('IA2.1.2b', r"Comment un modèle de langage traite-t-il une image qu’on lui soumet ?",
  [r"Il la découpe en morceaux convertis en tokens, qui occupent la fenêtre de contexte", r"Il la décrit d’abord en texte grâce à un humain", r"Il ne la prend jamais en compte", r"Il la traite gratuitement, hors fenêtre de contexte"], 0,
  r"Le token est l’unité commune de tous les contenus : une image consomme des tokens, ce qui pèse sur le coût et sur la place disponible dans le contexte.",
  r"How does a language model process an image submitted to it?",
  [r"It cuts it into pieces converted into tokens, which occupy the context window", r"It first has it described in text by a human", r"It never takes it into account", r"It processes it for free, outside the context window"],
  r"The token is the common unit of all contents: an image consumes tokens, which weighs on the cost and on the space available in the context.")
B('IA2.1.2b', r"Lire le texte d’un document scanné et générer une image relèvent du même type de modèle.", False,
  r"La compréhension d’images et la lecture de documents (OCR) relèvent des modèles multimodaux ; la génération d’images relève de modèles spécialisés.",
  r"Reading the text of a scanned document and generating an image fall under the same type of model.",
  r"Image understanding and document reading (OCR) fall under multimodal models; image generation falls under specialised models.")
Q('IA2.3.1b', r"Deux tokens ont des logits égaux à 2 et 0. Après la fonction softmax, la probabilité du premier vaut environ :",
  [r"0,88", r"1", r"0,5", r"0,67"], 0,
  r"La probabilité vaut \(\mathrm{e}^{2}/(\mathrm{e}^{2}+\mathrm{e}^{0})=7{,}39/8{,}39\approx 0{,}88\).",
  r"Two tokens have logits equal to 2 and 0. After the softmax function, the probability of the first is about:",
  [r"0.88", r"1", r"0.5", r"0.67"],
  r"The probability is \(\mathrm{e}^{2}/(\mathrm{e}^{2}+\mathrm{e}^{0})=7.39/8.39\approx 0.88\).")
B('IA2.3.1b', r"Une température supérieure à 1 rend la distribution des tokens plus uniforme.", True,
  r"Diviser les logits par \(T>1\) réduit leurs écarts : les tokens moins probables gagnent du poids, et le texte devient plus varié.",
  r"A temperature above 1 makes the token distribution more uniform.",
  r"Dividing the logits by \(T>1\) reduces their gaps: less likely tokens gain weight, and the text becomes more varied.")
B('IA2.3.1c', r"Une température nulle garantit l’exactitude des réponses.", False,
  r"Elle rend la génération plus stable et plus reproductible, mais un modèle peut halluciner à température nulle : les réglages gouvernent le style, pas la vérité.",
  r"A temperature of zero guarantees the accuracy of the answers.",
  r"It makes generation more stable and reproducible, but a model can hallucinate at zero temperature: settings govern style, not truth.")
Q('IA2.3.1c', r"Un texte long généré par un modèle répète souvent les mêmes expressions. Quel paramètre régler ?",
  [r"Les pénalités de fréquence ou de présence", r"La graine aléatoire", r"La longueur maximale de la sortie", r"Le nombre de tokens de l’entrée"], 0,
  r"Ces pénalités découragent les tokens déjà employés ; réglées trop fort, elles poussent toutefois le modèle à éviter des mots nécessaires.",
  r"A long text generated by a model often repeats the same expressions. Which parameter should be adjusted?",
  [r"The frequency or presence penalties", r"The random seed", r"The maximum output length", r"The number of input tokens"],
  r"These penalties discourage tokens already used; set too strongly, however, they push the model to avoid necessary words.")

# ---------------------------------------------------------------------------- data mining
Q('B.2.0p2', r"Avec \(Q_1=10\) et \(Q_3=20\), la règle de Tukey déclare aberrante une valeur inférieure à :",
  [r"\(-5\)", r"0", r"5", r"10"], 0,
  r"L’écart interquartile vaut 10 ; la borne inférieure vaut \(Q_1-1{,}5\times 10=-5\).",
  r"With \(Q_1=10\) and \(Q_3=20\), Tukey’s rule declares an outlier any value below:",
  [r"\(-5\)", r"0", r"5", r"10"],
  r"The interquartile range is 10; the lower bound is \(Q_1-1.5\times 10=-5\).")
B('B.2.0p2', r"Une valeur extrême mais réelle doit être supprimée des données.", False,
  r"Seule une valeur due à une erreur se corrige ; une valeur extrême réelle porte une information, et on la garde, éventuellement avec une méthode robuste.",
  r"An extreme but genuine value must be removed from the data.",
  r"Only a value due to an error is corrected; a genuine extreme value carries information, and it is kept, possibly with a robust method.")
Q('B.2.0p3', r"Une variable « couleur » à trois modalités, rouge, vert et bleu, est codée 1, 2 et 3 dans une régression linéaire. Ce codage :",
  [r"impose un ordre et des écarts égaux qui n’ont pas de sens", r"est équivalent à l’encodage disjonctif", r"est indispensable pour une variable nominale", r"ne change rien à l’estimation"], 0,
  r"Le modèle supposerait que passer de rouge à vert a le même effet que passer de vert à bleu, et que bleu est « plus » que rouge : il faut des indicatrices.",
  r"A variable “colour” with three categories, red, green and blue, is coded 1, 2 and 3 in a linear regression. This coding:",
  [r"imposes an order and equal gaps that have no meaning", r"is equivalent to one-hot encoding", r"is essential for a nominal variable", r"changes nothing in the estimation"],
  r"The model would assume that moving from red to green has the same effect as moving from green to blue, and that blue is “more” than red: indicators are needed.")
B('B.2.0p3', r"Les moyennes utilisées pour imputer ou encoder se calculent sur l’ensemble des données, jeu de test compris.", False,
  r"Elles se calculent sur le seul jeu d’entraînement, puis s’appliquent telles quelles au jeu de test : sinon, l’information du test fuit dans l’apprentissage.",
  r"The means used for imputing or encoding are computed on the whole data, test set included.",
  r"They are computed on the training set only, then applied as they are to the test set: otherwise, information from the test leaks into learning.")
Q('B.2.1ap2', r"Un classifieur qui sépare parfaitement les deux classes a une AUC égale à :",
  [r"1", r"0,5", r"0", r"100"], 0,
  r"Tous les individus de la classe 1 reçoivent alors un score plus élevé que tous ceux de la classe 0 : la probabilité correspondante vaut 1.",
  r"A classifier that perfectly separates the two classes has an AUC equal to:",
  [r"1", r"0.5", r"0", r"100"],
  r"All individuals of class 1 then receive a higher score than all those of class 0: the corresponding probability is 1.")
Q('B.2.1ap2', r"Abaisser le seuil de décision d’un classifieur :",
  [r"augmente, ou laisse inchangés, le taux de vrais positifs et le taux de faux positifs", r"diminue les deux taux", r"augmente le taux de vrais positifs et diminue celui de faux positifs", r"ne modifie aucun des deux taux"], 0,
  r"Davantage d’individus sont classés positifs : on détecte plus de vrais positifs, mais on accepte plus de faux positifs. C’est le déplacement le long de la courbe ROC.",
  r"Lowering the decision threshold of a classifier:",
  [r"increases, or leaves unchanged, both the true positive rate and the false positive rate", r"decreases both rates", r"increases the true positive rate and decreases the false positive rate", r"changes neither rate"],
  r"More individuals are classified positive: more true positives are detected, but more false positives are accepted. This is the movement along the ROC curve.")
Q('B.2.1lp2', r"Avec \(p\) variables binaires et deux classes, combien de probabilités conditionnelles le classifieur bayésien naïf estime-t-il, en plus des probabilités a priori ?",
  [r"\(2p\)", r"\(2^p\)", r"\(p^2\)", r"\(2^{p+1}\)"], 0,
  r"L’indépendance dans chaque classe ramène l’estimation à une probabilité par variable et par classe, soit \(2p\), au lieu de \(2(2^p-1)\) pour la loi jointe complète.",
  r"With \(p\) binary variables and two classes, how many conditional probabilities does the naive Bayes classifier estimate, in addition to the prior probabilities?",
  [r"\(2p\)", r"\(2^p\)", r"\(p^2\)", r"\(2^{p+1}\)"],
  r"Independence within each class reduces the estimation to one probability per variable and per class, that is \(2p\), instead of \(2(2^p-1)\) for the full joint distribution.")
B('B.2.1lp2', r"Le classifieur bayésien naïf peut bien classer même si les probabilités qu’il estime sont peu fiables.", True,
  r"Le classement ne dépend que de la classe la plus probable : il reste souvent bon même quand l’hypothèse d’indépendance fausse les probabilités elles-mêmes.",
  r"The naive Bayes classifier can classify well even if the probabilities it estimates are unreliable.",
  r"Classification depends only on the most probable class: it often remains good even when the independence assumption distorts the probabilities themselves.")
Q('B.2.2p1', r"Un nœud contient autant d’individus de chacune des deux classes. Son indice de Gini vaut :",
  [r"0,5", r"0", r"1", r"0,25"], 0,
  r"L’indice vaut \(1-0{,}5^2-0{,}5^2=0{,}5\), sa valeur maximale avec deux classes ; il vaut 0 pour un nœud pur.",
  r"A node contains as many individuals of each of the two classes. Its Gini index is:",
  [r"0.5", r"0", r"1", r"0.25"],
  r"The index is \(1-0.5^2-0.5^2=0.5\), its maximum value with two classes; it equals 0 for a pure node.")
Q('B.2.2p1', r"Dans un arbre de régression, une feuille prédit :",
  [r"la moyenne de la variable à prédire parmi les individus de la feuille", r"la moyenne de la variable à prédire sur tout l’échantillon", r"la plus grande valeur observée dans la feuille", r"la classe majoritaire de l’échantillon"], 0,
  r"C’est la valeur qui minimise la somme des carrés des écarts dans la feuille ; un arbre de classement prédit la classe majoritaire de la feuille.",
  r"In a regression tree, a leaf predicts:",
  [r"the mean of the target variable among the individuals of the leaf", r"the mean of the target variable over the whole sample", r"the largest value observed in the leaf", r"the majority class of the sample"],
  r"It is the value that minimises the sum of squared deviations in the leaf; a classification tree predicts the majority class of the leaf.")
B('B.2.4ip1', r"Une forte importance par permutation prouve que la variable a un effet causal sur la variable à prédire.", False,
  r"Elle mesure l’usage que le modèle fait de la variable : une variable peut être utile à la prédiction parce qu’elle est corrélée à la vraie cause.",
  r"A high permutation importance proves that the variable has a causal effect on the target variable.",
  r"It measures the use the model makes of the variable: a variable can be useful for prediction because it is correlated with the true cause.")
Q('B.2.4ip1', r"Deux variables très corrélées sont toutes deux utiles au modèle. L’importance par permutation de chacune risque d’être :",
  [r"sous-estimée, car le modèle peut s’appuyer sur l’autre", r"surestimée", r"exactement nulle", r"égale à celle d’une variable indépendante"], 0,
  r"Les deux variables se partagent l’information : quand on en mélange une, le modèle conserve une partie de l’information grâce à l’autre.",
  r"Two strongly correlated variables are both useful to the model. The permutation importance of each is likely to be:",
  [r"underestimated, since the model can rely on the other", r"overestimated", r"exactly zero", r"equal to that of an independent variable"],
  r"The two variables share the information: when one is shuffled, the model keeps part of the information thanks to the other.")
Q('B.2.4ip2', r"Les courbes individuelles d’une variable croissent pour la moitié des individus et décroissent autant pour l’autre moitié. La dépendance partielle est alors :",
  [r"à peu près plate, bien que la variable compte beaucoup", r"fortement croissante", r"fortement décroissante", r"impossible à calculer"], 0,
  r"La moyenne de deux effets opposés s’annule : c’est pourquoi on représente la dépendance partielle avec un échantillon de courbes individuelles.",
  r"The individual curves of a variable increase for half of the individuals and decrease as much for the other half. The partial dependence is then:",
  [r"roughly flat, although the variable matters a lot", r"strongly increasing", r"strongly decreasing", r"impossible to compute"],
  r"The mean of two opposite effects cancels out: this is why partial dependence is shown with a sample of individual curves.")
B('B.2.4ip2', r"Lorsque les variables sont corrélées, la dépendance partielle évalue le modèle en des points parfois irréalistes.", True,
  r"On remplace la variable par toutes les valeurs de la grille sans toucher aux autres : on crée des combinaisons que l’on n’observe jamais.",
  r"When the variables are correlated, partial dependence evaluates the model at sometimes unrealistic points.",
  r"The variable is replaced by all the values of the grid without touching the others: combinations that are never observed are created.")
Q('B.3.1p2', r"Dans une ANOVA à un facteur, la somme des carrés totale vaut 100 et la somme des carrés inter-groupes 40. La somme des carrés intra-groupes vaut :",
  [r"60", r"140", r"40", r"2,5"], 0,
  r"La somme des carrés totale se décompose en somme inter-groupes et somme intra-groupes : \(100-40=60\).",
  r"In a one-way ANOVA, the total sum of squares is 100 and the between-group sum of squares 40. The within-group sum of squares is:",
  [r"60", r"140", r"40", r"2.5"],
  r"The total sum of squares decomposes into between-group and within-group sums: \(100-40=60\).")
Q('B.3.1p2', r"Une statistique de Fisher élevée dans une ANOVA à un facteur signifie que :",
  [r"les moyennes des groupes diffèrent beaucoup au regard de la dispersion au sein des groupes", r"les variances des groupes sont égales", r"les données suivent une loi normale", r"les groupes ont des effectifs égaux"], 0,
  r"La statistique rapporte le carré moyen inter-groupes au carré moyen intra-groupes : elle est grande quand les groupes se distinguent nettement.",
  r"A high Fisher statistic in a one-way ANOVA means that:",
  [r"the group means differ a lot relative to the dispersion within the groups", r"the group variances are equal", r"the data follow a normal distribution", r"the groups have equal sizes"],
  r"The statistic divides the between-group mean square by the within-group mean square: it is large when the groups stand clearly apart.")
Q('B.3.1p3', r"Avant de lire la statistique de Fisher d’une ANOVA à un facteur, on vérifie :",
  [r"la normalité dans chaque groupe et l’égalité des variances", r"que les moyennes des groupes sont égales", r"que les groupes ont plus de 100 observations", r"l’absence d’interaction"], 0,
  r"Le test de Fisher suppose des observations gaussiennes de même variance dans tous les groupes ; l’égalité des moyennes est précisément ce que l’on teste.",
  r"Before reading the Fisher statistic of a one-way ANOVA, one checks:",
  [r"normality in each group and equality of variances", r"that the group means are equal", r"that the groups have more than 100 observations", r"the absence of interaction"],
  r"The Fisher test assumes Gaussian observations with the same variance in all groups; equality of the means is precisely what is tested.")
Q('B.3.1p3', r"L’ANOVA rejette l’égalité des moyennes de quatre groupes. Pour savoir lesquels diffèrent, on utilise :",
  [r"le test de Tukey, qui compare les groupes deux à deux", r"un second test de Fisher global", r"le coefficient de détermination", r"aucun test : tous les groupes diffèrent"], 0,
  r"Le rejet dit seulement qu’au moins deux moyennes diffèrent ; le test de Tukey compare toutes les paires en contrôlant le risque global.",
  r"The ANOVA rejects the equality of the means of four groups. To find out which ones differ, one uses:",
  [r"Tukey’s test, which compares the groups pairwise", r"a second global Fisher test", r"the coefficient of determination", r"no test: all groups differ"],
  r"Rejection only says that at least two means differ; Tukey’s test compares all pairs while controlling the overall risk.")
Q('B.3.2p1', r"Une ANOVA à deux facteurs croise un facteur à 3 niveaux et un facteur à 2 niveaux. Combien le plan compte-t-il de cases ?",
  [r"6", r"5", r"3", r"9"], 0,
  r"Chaque niveau du premier facteur se combine avec chaque niveau du second : \(3\times 2=6\) cases.",
  r"A two-way ANOVA crosses a factor with 3 levels and a factor with 2 levels. How many cells does the design have?",
  [r"6", r"5", r"3", r"9"],
  r"Each level of the first factor combines with each level of the second: \(3\times 2=6\) cells.")
B('B.3.2p1', r"L’effet d’interaction mesure ce qu’apporte la combinaison de deux niveaux au-delà de la somme de leurs effets principaux.", True,
  r"Sans interaction, la moyenne d’une case est la moyenne générale augmentée des deux effets principaux ; l’interaction est l’écart à cette somme.",
  r"The interaction effect measures what the combination of two levels brings beyond the sum of their main effects.",
  r"Without interaction, the mean of a cell is the overall mean plus the two main effects; the interaction is the deviation from this sum.")
Q('B.3.2p2', r"Avec un facteur à \(a\) niveaux et un facteur à \(b\) niveaux, l’interaction a pour nombre de degrés de liberté :",
  [r"\((a-1)(b-1)\)", r"\(ab\)", r"\(a+b-2\)", r"\(ab-1\)"], 0,
  r"Les \(ab\) cases ont \(ab-1\) degrés de liberté, dont \(a-1\) pour le premier facteur et \(b-1\) pour le second ; il en reste \((a-1)(b-1)\) pour l’interaction.",
  r"With a factor with \(a\) levels and a factor with \(b\) levels, the interaction has a number of degrees of freedom equal to:",
  [r"\((a-1)(b-1)\)", r"\(ab\)", r"\(a+b-2\)", r"\(ab-1\)"],
  r"The \(ab\) cells have \(ab-1\) degrees of freedom, of which \(a-1\) for the first factor and \(b-1\) for the second; \((a-1)(b-1)\) remain for the interaction.")
Q('B.3.2p2', r"Dans l’ANOVA à deux facteurs, chaque effet se teste par une statistique de Fisher qui rapporte :",
  [r"son carré moyen au carré moyen résiduel", r"sa somme des carrés à la somme des carrés totale", r"son carré moyen à celui de l’autre facteur", r"sa somme des carrés au nombre d’observations"], 0,
  r"Le carré moyen résiduel estime la variance de l’aléa ; un effet est significatif quand son carré moyen la dépasse nettement.",
  r"In a two-way ANOVA, each effect is tested by a Fisher statistic that divides:",
  [r"its mean square by the residual mean square", r"its sum of squares by the total sum of squares", r"its mean square by that of the other factor", r"its sum of squares by the number of observations"],
  r"The residual mean square estimates the variance of the error; an effect is significant when its mean square clearly exceeds it.")
Q('B.3.2p3', r"Sur le graphique des moyennes par case, avec une courbe par niveau d’un facteur, des courbes parallèles indiquent :",
  [r"l’absence d’interaction", r"une forte interaction", r"l’absence d’effet du premier facteur", r"des variances inégales"], 0,
  r"Des courbes parallèles signifient que l’effet d’un facteur est le même quel que soit le niveau de l’autre ; des courbes qui se croisent signalent une interaction.",
  r"On the plot of cell means, with one curve per level of a factor, parallel curves indicate:",
  [r"the absence of interaction", r"a strong interaction", r"the absence of effect of the first factor", r"unequal variances"],
  r"Parallel curves mean that the effect of one factor is the same whatever the level of the other; crossing curves signal an interaction.")
B('B.3.2p3', r"Lorsque l’interaction est significative, chaque effet principal s’interprète isolément.", False,
  r"L’effet d’un facteur dépend alors du niveau de l’autre : on compare les niveaux d’un facteur à l’intérieur de chaque niveau de l’autre.",
  r"When the interaction is significant, each main effect is interpreted on its own.",
  r"The effect of one factor then depends on the level of the other: the levels of one factor are compared within each level of the other.")
Q('B.4.2p1', r"Les valeurs propres de la matrice des corrélations de quatre variables sont \(2{,}4\), \(1{,}0\), \(0{,}4\) et \(0{,}2\). Le premier axe d’une ACP normée représente :",
  [r"60 % de l’inertie", r"40 % de l’inertie", r"24 % de l’inertie", r"2,4 % de l’inertie"], 0,
  r"En ACP normée, l’inertie totale est égale au nombre de variables, 4 ; la part du premier axe vaut \(2{,}4/4=0{,}6\).",
  r"The eigenvalues of the correlation matrix of four variables are \(2.4\), \(1.0\), \(0.4\) and \(0.2\). The first axis of a standardised PCA represents:",
  [r"60% of the inertia", r"40% of the inertia", r"24% of the inertia", r"2.4% of the inertia"],
  r"In standardised PCA, the total inertia equals the number of variables, 4; the share of the first axis is \(2.4/4=0.6\).")
B('B.4.2p1', r"Maximiser l’inertie projetée sur un axe revient à minimiser l’inertie résiduelle autour de cet axe.", True,
  r"Pour chaque individu, le carré de sa distance au centre est la somme du carré de sa projection et du carré de sa distance à l’axe (Pythagore) : l’inertie totale étant fixée, maximiser l’une minimise l’autre.",
  r"Maximising the projected inertia on an axis amounts to minimising the residual inertia around this axis.",
  r"For each individual, the squared distance to the centre is the sum of the squared projection and the squared distance to the axis (Pythagoras): the total inertia being fixed, maximising one minimises the other.")
Q('B.4.2p2', r"Avec les valeurs propres \(2{,}4\), \(1{,}0\), \(0{,}4\) et \(0{,}2\) d’une ACP normée, le premier plan factoriel représente :",
  [r"85 % de l’inertie", r"60 % de l’inertie", r"100 % de l’inertie", r"34 % de l’inertie"], 0,
  r"L’inertie du plan est la somme des deux premières valeurs propres : \((2{,}4+1{,}0)/4=0{,}85\).",
  r"With the eigenvalues \(2.4\), \(1.0\), \(0.4\) and \(0.2\) of a standardised PCA, the first factorial plane represents:",
  [r"85% of the inertia", r"60% of the inertia", r"100% of the inertia", r"34% of the inertia"],
  r"The inertia of the plane is the sum of the first two eigenvalues: \((2.4+1.0)/4=0.85\).")
Q('B.4.2p2', r"Le deuxième axe principal est porté par :",
  [r"le vecteur propre associé à la deuxième plus grande valeur propre", r"le vecteur propre associé à la plus petite valeur propre", r"la deuxième variable du tableau", r"la bissectrice des deux premières variables"], 0,
  r"Il maximise l’inertie projetée parmi les axes orthogonaux au premier ; la valeur propre correspondante est l’inertie projetée sur cet axe.",
  r"The second principal axis is carried by:",
  [r"the eigenvector associated with the second largest eigenvalue", r"the eigenvector associated with the smallest eigenvalue", r"the second variable of the table", r"the bisector of the first two variables"],
  r"It maximises the projected inertia among the axes orthogonal to the first; the corresponding eigenvalue is the inertia projected on this axis.")
Q('B.4.3p1', r"En ACP normée, une variable a une coordonnée de \(0{,}9\) sur le premier axe. Cela signifie que :",
  [r"sa corrélation avec la première composante principale vaut \(0{,}9\)", r"elle explique 90 % de l’inertie totale", r"90 % des individus ont une valeur positive", r"sa variance vaut \(0{,}9\)"], 0,
  r"En ACP normée, la coordonnée d’une variable sur un axe est sa corrélation avec la composante principale de cet axe.",
  r"In standardised PCA, a variable has a coordinate of \(0.9\) on the first axis. This means that:",
  [r"its correlation with the first principal component is \(0.9\)", r"it explains 90% of the total inertia", r"90% of the individuals have a positive value", r"its variance is \(0.9\)"],
  r"In standardised PCA, the coordinate of a variable on an axis is its correlation with the principal component of this axis.")
B('B.4.3p1', r"Deux variables proches l’une de l’autre et proches du cercle des corrélations sont fortement corrélées positivement.", True,
  r"Bien représentées, elles sont lisibles dans le plan : l’angle entre leurs flèches est petit, et le cosinus de cet angle approche leur corrélation.",
  r"Two variables close to each other and close to the correlation circle are strongly positively correlated.",
  r"Being well represented, they can be read in the plane: the angle between their arrows is small, and the cosine of this angle approximates their correlation.")
Q('B.4.3p2', r"En ACP normée, une variable a pour coordonnées \(0{,}6\) et \(0{,}6\) sur les deux premiers axes. Sa qualité de représentation dans le premier plan vaut :",
  [r"0,72", r"1,2", r"0,6", r"0,36"], 0,
  r"La qualité de représentation est la somme des carrés des coordonnées : \(0{,}36+0{,}36=0{,}72\).",
  r"In standardised PCA, a variable has coordinates \(0.6\) and \(0.6\) on the first two axes. Its quality of representation in the first plane is:",
  [r"0.72", r"1.2", r"0.6", r"0.36"],
  r"The quality of representation is the sum of the squared coordinates: \(0.36+0.36=0.72\).")
B('B.4.3p2', r"En ACP normée, la somme des carrés des coordonnées d’une variable sur tous les axes vaut 1.", True,
  r"Les composantes principales réduites forment une base orthonormée : la variable centrée réduite, de variance 1, se décompose entièrement sur elles.",
  r"In standardised PCA, the sum of the squared coordinates of a variable over all axes equals 1.",
  r"The standardised principal components form an orthonormal basis: the standardised variable, with variance 1, decomposes entirely on them.")
Q('B.5.1p1', r"Un tableau de contingence croise une variable à 3 modalités et une variable à 4 modalités. Il compte :",
  [r"12 cases", r"7 cases", r"3 cases", r"4 cases"], 0,
  r"Chaque case correspond à un couple de modalités : \(3\times 4=12\).",
  r"A contingency table crosses a variable with 3 categories and a variable with 4 categories. It has:",
  [r"12 cells", r"7 cells", r"3 cells", r"4 cells"],
  r"Each cell corresponds to a pair of categories: \(3\times 4=12\).")
B('B.5.1p1', r"La somme des totaux des lignes est égale à l’effectif total.", True,
  r"Chaque individu est compté une fois dans une ligne : les marges des lignes, comme celles des colonnes, ont pour somme \(n\).",
  r"The sum of the row totals equals the total count.",
  r"Each individual is counted once in a row: the row margins, like the column margins, add up to \(n\).")
Q('B.5.1p3', r"Le V de Cramér vaut 0 lorsque :",
  [r"les effectifs observés sont égaux aux effectifs attendus sous indépendance", r"la liaison est parfaite", r"le tableau a deux lignes", r"le test du \(\chi^2\) rejette l’indépendance"], 0,
  r"Le V de Cramér est proportionnel à la racine de \(\chi^2\), qui est nul quand les effectifs observés coïncident avec les effectifs attendus.",
  r"Cramér’s V equals 0 when:",
  [r"the observed counts equal the counts expected under independence", r"the association is perfect", r"the table has two rows", r"the \(\chi^2\) test rejects independence"],
  r"Cramér’s V is proportional to the square root of \(\chi^2\), which is zero when the observed counts coincide with the expected counts.")
Q('B.5.1p3', r"On multiplie par 10 tous les effectifs d’un tableau de contingence. La statistique du \(\chi^2\) :",
  [r"est multipliée par 10", r"est inchangée", r"est divisée par 10", r"est multipliée par 100"], 0,
  r"Chaque terme \((n_{i,j}-t_{i,j})^2/t_{i,j}\) est multiplié par \(100/10=10\) ; le V de Cramér, qui divise par \(n\), est inchangé. D’où l’intérêt de cet indicateur pour mesurer l’intensité de la liaison.",
  r"All the counts of a contingency table are multiplied by 10. The \(\chi^2\) statistic:",
  [r"is multiplied by 10", r"is unchanged", r"is divided by 10", r"is multiplied by 100"],
  r"Each term \((n_{i,j}-t_{i,j})^2/t_{i,j}\) is multiplied by \(100/10=10\); Cramér’s V, which divides by \(n\), is unchanged. Hence the interest of this indicator to measure the strength of the association.")
Q('B.5.2p1', r"Une ligne du tableau de contingence vaut \((20, 30, 50)\). Son profil-ligne est :",
  [r"\((0{,}2\,;0{,}3\,;0{,}5)\)", r"\((20, 30, 50)\)", r"\((0{,}4\,;0{,}6\,;1)\)", r"\((1/3\,;1/3\,;1/3)\)"], 0,
  r"On divise la ligne par son total, 100 : le profil décrit la répartition de la modalité entre les colonnes.",
  r"A row of the contingency table is \((20, 30, 50)\). Its row profile is:",
  [r"\((0.2\,;0.3\,;0.5)\)", r"\((20, 30, 50)\)", r"\((0.4\,;0.6\,;1)\)", r"\((1/3\,;1/3\,;1/3)\)"],
  r"The row is divided by its total, 100: the profile describes how the category is distributed among the columns.")
Q('B.5.2p1', r"Le profil moyen des lignes est :",
  [r"la marge des colonnes divisée par l’effectif total", r"la moyenne non pondérée des profils-lignes", r"le profil de la première ligne", r"la marge des lignes divisée par l’effectif total"], 0,
  r"C’est la répartition de l’ensemble de l’échantillon entre les colonnes ; c’est aussi la moyenne des profils-lignes pondérés par les effectifs des lignes.",
  r"The average row profile is:",
  [r"the column margin divided by the total count", r"the unweighted mean of the row profiles", r"the profile of the first row", r"the row margin divided by the total count"],
  r"It is the distribution of the whole sample among the columns; it is also the mean of the row profiles weighted by the row counts.")
B('B.5.2p1', r"Les deux variables sont indépendantes dans l’échantillon si, et seulement si, tous les profils-lignes sont égaux au profil moyen.", True,
  r"L’indépendance signifie que la répartition entre les colonnes ne dépend pas de la ligne : chaque profil-ligne est alors la répartition d’ensemble.",
  r"The two variables are independent in the sample if, and only if, all row profiles equal the average profile.",
  r"Independence means that the distribution among the columns does not depend on the row: each row profile is then the overall distribution.")
Q('B.5.2p2', r"Dans la distance du \(\chi^2\) entre deux profils-lignes, chaque carré d’écart est divisé par :",
  [r"la fréquence marginale de la colonne correspondante", r"l’effectif total", r"le total de la ligne", r"rien : c’est la distance euclidienne"], 0,
  r"Cette pondération donne plus de poids aux écarts sur les colonnes rares, qu’une distance euclidienne écraserait.",
  r"In the \(\chi^2\) distance between two row profiles, each squared gap is divided by:",
  [r"the marginal frequency of the corresponding column", r"the total count", r"the row total", r"nothing: it is the Euclidean distance"],
  r"This weighting gives more weight to gaps on rare columns, which a Euclidean distance would crush.")
B('B.5.2p2', r"Avec la distance du \(\chi^2\), un même écart compte davantage sur une colonne rare que sur une colonne fréquente.", True,
  r"L’écart est divisé par la fréquence de la colonne : un écart de \(0{,}05\) pèse quatre fois plus sur une colonne de fréquence \(0{,}1\) que sur une colonne de fréquence \(0{,}4\).",
  r"With the \(\chi^2\) distance, the same gap counts more on a rare column than on a frequent one.",
  r"The gap is divided by the frequency of the column: a gap of \(0.05\) weighs four times more on a column with frequency \(0.1\) than on a column with frequency \(0.4\).")
Q('B.5.2p3', r"Deux colonnes d’un tableau de contingence ont exactement le même profil. Les fusionner :",
  [r"ne modifie pas les distances entre profils-lignes", r"modifie toutes les distances entre profils-lignes", r"annule l’inertie du nuage", r"double l’inertie du nuage"], 0,
  r"C’est le principe d’équivalence distributionnelle, que vérifie la distance du \(\chi^2\) grâce à sa pondération par les fréquences des colonnes.",
  r"Two columns of a contingency table have exactly the same profile. Merging them:",
  [r"does not change the distances between row profiles", r"changes all the distances between row profiles", r"cancels the inertia of the cloud", r"doubles the inertia of the cloud"],
  r"This is the principle of distributional equivalence, which the \(\chi^2\) distance satisfies thanks to its weighting by the column frequencies.")
Q('B.5.2p3', r"Le principe d’équivalence distributionnelle justifie notamment :",
  [r"le choix de la distance du \(\chi^2\)", r"le recours à la distance euclidienne usuelle", r"le seuil de 5 pour les effectifs attendus", r"l’usage du V de Cramér"], 0,
  r"La distance euclidienne usuelle ne le vérifie pas : seule la pondération par les fréquences des colonnes rend l’AFC stable quand on fusionne des modalités de même profil.",
  r"The principle of distributional equivalence notably justifies:",
  [r"the choice of the \(\chi^2\) distance", r"the use of the usual Euclidean distance", r"the threshold of 5 for expected counts", r"the use of Cramér’s V"],
  r"The usual Euclidean distance does not satisfy it: only the weighting by the column frequencies makes CA stable when categories with the same profile are merged.")
Q('B.5.2p4', r"Un tableau croisant 500 individus donne \(\chi^2=40\). L’inertie totale du nuage des profils vaut :",
  [r"0,08", r"40", r"20 000", r"12,5"], 0,
  r"L’inertie du nuage des profils vaut \(\chi^2/n=40/500=0{,}08\).",
  r"A table crossing 500 individuals gives \(\chi^2=40\). The total inertia of the cloud of profiles is:",
  [r"0.08", r"40", r"20,000", r"12.5"],
  r"The inertia of the cloud of profiles is \(\chi^2/n=40/500=0.08\).")
B('B.5.2p4', r"Si les deux variables sont indépendantes dans l’échantillon, l’inertie du nuage des profils est nulle.", True,
  r"Tous les profils-lignes sont alors égaux au profil moyen : le nuage est réduit à un point, et \(\chi^2=0\).",
  r"If the two variables are independent in the sample, the inertia of the cloud of profiles is zero.",
  r"All row profiles then equal the average profile: the cloud reduces to a point, and \(\chi^2=0\).")
Q('B.5.3p1', r"Les coordonnées des modalités-lignes sur un axe factoriel de l’AFC forment :",
  [r"la composante principale de cet axe", r"le profil moyen", r"la marge des colonnes", r"la valeur propre de cet axe"], 0,
  r"Comme en ACP, la composante principale d’un axe rassemble les coordonnées des points projetés sur cet axe.",
  r"The coordinates of the row categories on a factorial axis of CA form:",
  [r"the principal component of this axis", r"the average profile", r"the column margin", r"the eigenvalue of this axis"],
  r"As in PCA, the principal component of an axis gathers the coordinates of the points projected on this axis.")
B('B.5.3p1', r"L’AFC cherche les axes sur lesquels le nuage des profils-lignes, pondérés par leurs poids, a la plus grande inertie au sens de la distance du \(\chi^2\).", True,
  r"C’est le même programme qu’en ACP, avec deux différences : les points sont pondérés par les fréquences des lignes, et les distances sont celles du \(\chi^2\).",
  r"CA looks for the axes on which the cloud of row profiles, weighted by their weights, has the largest inertia in the sense of the \(\chi^2\) distance.",
  r"It is the same programme as in PCA, with two differences: the points are weighted by the row frequencies, and the distances are those of the \(\chi^2\).")
B('B.5.3p2', r"Le nuage des profils-lignes et celui des profils-colonnes ont les mêmes valeurs propres non triviales.", True,
  r"Les deux analyses diagonalisent des matrices qui ont les mêmes valeurs propres non nulles : elles décomposent la même inertie, \(\chi^2/n\).",
  r"The cloud of row profiles and the cloud of column profiles have the same non-trivial eigenvalues.",
  r"Both analyses diagonalise matrices that have the same nonzero eigenvalues: they decompose the same inertia, \(\chi^2/n\).")
Q('B.5.3p2', r"D’après les relations de transition, une modalité-ligne se situe sur chaque axe, au facteur \(1/\sqrt{\lambda}\) près :",
  [r"au barycentre des modalités-colonnes, pondérées par son profil", r"à l’origine des axes", r"sur la modalité-colonne la plus éloignée", r"au milieu des modalités-lignes"], 0,
  r"Une modalité-ligne est attirée par les modalités-colonnes où elle est sur-représentée : c’est ce qui justifie la représentation simultanée.",
  r"According to the transition formulas, a row category lies on each axis, up to the factor \(1/\sqrt{\lambda}\):",
  [r"at the barycentre of the column categories, weighted by its profile", r"at the origin of the axes", r"on the most distant column category", r"in the middle of the row categories"],
  r"A row category is attracted by the column categories where it is over-represented: this is what justifies the simultaneous representation.")
Q('B.5.3p3', r"Dans une AFC, la valeur propre triviale vaut :",
  [r"1", r"0", r"\(\chi^2/n\)", r"\(\min(p,q)-1\)"], 0,
  r"Elle est associée au profil moyen et ne porte aucune information sur la liaison : on l’écarte.",
  r"In a CA, the trivial eigenvalue equals:",
  [r"1", r"0", r"\(\chi^2/n\)", r"\(\min(p,q)-1\)"],
  r"It is associated with the average profile and carries no information on the association: it is discarded.")
Q('B.5.3p3', r"Pour un tableau de contingence à 3 lignes et 5 colonnes, l’inertie totale du nuage ne peut pas dépasser :",
  [r"2", r"4", r"15", r"1"], 0,
  r"L’inertie est la somme des valeurs propres non triviales, au plus \(\min(3,5)-1=2\), chacune étant inférieure ou égale à 1.",
  r"For a contingency table with 3 rows and 5 columns, the total inertia of the cloud cannot exceed:",
  [r"2", r"4", r"15", r"1"],
  r"The inertia is the sum of the non-trivial eigenvalues, at most \(\min(3,5)-1=2\) of them, each less than or equal to 1.")
Q('B.5.4p1', r"Les valeurs propres non triviales d’une AFC valent \(0{,}30\), \(0{,}10\), \(0{,}05\) et \(0{,}05\). Le premier axe représente :",
  [r"60 % de l’inertie", r"30 % de l’inertie", r"50 % de l’inertie", r"75 % de l’inertie"], 0,
  r"L’inertie totale vaut \(0{,}5\) ; la part du premier axe vaut \(0{,}30/0{,}50=0{,}6\).",
  r"The non-trivial eigenvalues of a CA are \(0.30\), \(0.10\), \(0.05\) and \(0.05\). The first axis represents:",
  [r"60% of the inertia", r"30% of the inertia", r"50% of the inertia", r"75% of the inertia"],
  r"The total inertia is \(0.5\); the share of the first axis is \(0.30/0.50=0.6\).")
Q('B.5.4p1', r"Pour savoir si une modalité peut être lue sur un axe, on regarde :",
  [r"son cosinus carré sur cet axe", r"sa contribution à cet axe", r"son effectif", r"son libellé"], 0,
  r"Le cosinus carré mesure la qualité de sa représentation ; la contribution sert, elle, à interpréter l’axe.",
  r"To know whether a category can be read on an axis, one looks at:",
  [r"its squared cosine on this axis", r"its contribution to this axis", r"its count", r"its label"],
  r"The squared cosine measures the quality of its representation; the contribution, for its part, serves to interpret the axis.")
B('B.5.4p2', r"Deux modalités-lignes proches sur le graphique sont toujours de profils voisins, même si elles sont mal représentées dans le plan.", False,
  r"Deux points mal représentés peuvent se projeter au même endroit tout en étant éloignés dans l’espace : on ne lit que les modalités bien représentées.",
  r"Two row categories close on the plot always have similar profiles, even if they are poorly represented in the plane.",
  r"Two poorly represented points can project to the same place while being far apart in space: only well-represented categories are read.")
Q('B.5.4p2', r"Une modalité rare au profil très particulier :",
  [r"peut avoir une forte contribution et tirer un axe à elle seule", r"a toujours une contribution négligeable", r"est automatiquement placée en élément supplémentaire", r"ne peut pas être représentée"], 0,
  r"Son poids est faible, mais sa distance au profil moyen est grande : son inertie peut dominer un axe. On vérifie les contributions avant d’interpréter.",
  r"A rare category with a very particular profile:",
  [r"can have a large contribution and pull an axis on its own", r"always has a negligible contribution", r"is automatically placed as a supplementary element", r"cannot be represented"],
  r"Its weight is small, but its distance to the average profile is large: its inertia can dominate an axis. Contributions are checked before interpreting.")
B('B.5.4p3', r"L’AFC permet de lire d’un coup d’œil un tableau de contingence trop grand pour être lu directement.", True,
  r"Elle résume les écarts à l’indépendance en un graphique, qui montre quelles modalités s’attirent ou s’opposent.",
  r"CA allows a contingency table too large to be read directly to be read at a glance.",
  r"It sums up the departures from independence in one plot, which shows which categories attract or oppose each other.")
Q('B.5.4p3', r"Une AFC croise la catégorie socioprofessionnelle et le lieu de vacances. La modalité « cadres » est proche de la modalité « étranger », toutes deux bien représentées. Cela suggère que :",
  [r"les cadres partent plus souvent à l’étranger que l’ensemble de l’échantillon", r"tous les cadres partent à l’étranger", r"la plupart des vacanciers à l’étranger sont des cadres", r"les deux modalités ont le même effectif"], 0,
  r"La proximité traduit une sur-représentation par rapport à l’indépendance, non une majorité : les cadres peuvent rester minoritaires parmi les vacanciers à l’étranger.",
  r"A CA crosses the socio-professional category and the holiday destination. The category “executives” is close to the category “abroad”, both well represented. This suggests that:",
  [r"executives go abroad more often than the sample as a whole", r"all executives go abroad", r"most holidaymakers abroad are executives", r"the two categories have the same count"],
  r"Proximity reflects an over-representation relative to independence, not a majority: executives may remain a minority among holidaymakers abroad.")
Q('B.6.1p1', r"Trois variables qualitatives ont 2, 3 et 4 modalités. Le tableau disjonctif complet compte :",
  [r"9 colonnes", r"3 colonnes", r"24 colonnes", r"4 colonnes"], 0,
  r"Une colonne par modalité de chaque variable : \(2+3+4=9\).",
  r"Three qualitative variables have 2, 3 and 4 categories. The complete disjunctive table has:",
  [r"9 columns", r"3 columns", r"24 columns", r"4 columns"],
  r"One column per category of each variable: \(2+3+4=9\).")
B('B.6.1p1', r"L’analyse des correspondances multiples est l’AFC du tableau disjonctif complet.", True,
  r"On traite le tableau disjonctif comme un tableau de contingence croisant les individus et les modalités, avec la distance du \(\chi^2\).",
  r"Multiple correspondence analysis is the CA of the complete disjunctive table.",
  r"The disjunctive table is treated as a contingency table crossing individuals and categories, with the \(\chi^2\) distance.")
Q('B.6.1p2', r"Le tableau de Burt :",
  [r"croise toutes les variables deux à deux", r"contient une ligne par individu", r"ne concerne que deux variables", r"remplace les modalités par leurs effectifs"], 0,
  r"Il juxtapose les tableaux de contingence de tous les couples de variables, y compris chaque variable avec elle-même.",
  r"Burt’s table:",
  [r"crosses all variables pairwise", r"contains one row per individual", r"concerns only two variables", r"replaces categories by their counts"],
  r"It juxtaposes the contingency tables of all pairs of variables, including each variable with itself.")
Q('B.6.1p2', r"Pour trois variables à 2, 3 et 4 modalités, le tableau de Burt est un tableau carré de taille :",
  [r"\(9\times 9\)", r"\(3\times 3\)", r"\(24\times 24\)", r"\(4\times 4\)"], 0,
  r"Ses lignes et ses colonnes sont les \(2+3+4=9\) modalités ; c’est le produit du transposé du tableau disjonctif complet par ce tableau.",
  r"For three variables with 2, 3 and 4 categories, Burt’s table is a square table of size:",
  [r"\(9\times 9\)", r"\(3\times 3\)", r"\(24\times 24\)", r"\(4\times 4\)"],
  r"Its rows and columns are the \(2+3+4=9\) categories; it is the product of the transposed complete disjunctive table by this table.")
B('B.6.1p2', r"Dans le tableau de Burt, le bloc qui croise une variable avec elle-même est diagonal et contient les effectifs de ses modalités.", True,
  r"Un individu ne présente qu’une modalité de chaque variable : deux modalités différentes d’une même variable ne sont jamais observées ensemble.",
  r"In Burt’s table, the block crossing a variable with itself is diagonal and contains the counts of its categories.",
  r"An individual presents only one category of each variable: two different categories of the same variable are never observed together.")


# ---------------------------------------------------------------------------- compléments (pages restées à une question)
Q('B.2.1p1', r"Avec \(\mathcal Y=\{0,1\}\) et la perte qui compte la fréquence des mauvaises prédictions, un prédicteur qui se trompe sur 3 observations parmi 20 a un risque empirique égal à :",
  [r"\(0{,}15\)", r"\(3\)", r"\(0{,}85\)", r"\(0{,}3\)"], 0,
  r"La perte divise le nombre de mauvaises prédictions par le nombre d’observations : \(3/20=0{,}15\).",
  r"With \(\mathcal Y=\{0,1\}\) and the loss that counts the frequency of wrong predictions, a predictor that is wrong on 3 observations out of 20 has an empirical risk equal to:",
  [r"\(0.15\)", r"\(3\)", r"\(0.85\)", r"\(0.3\)"],
  r"The loss divides the number of wrong predictions by the number of observations: \(3/20=0.15\).")
Q('B.2.1p1', r"Pour cette même perte, le prédicteur optimal prédit 1 lorsque :",
  [r"\(\mathbb E[Y|X]\geq 1/2\)", r"\(\mathbb E[Y|X]\geq 0\)", r"la valeur 1 est majoritaire dans les données, quelle que soit \(X\)", r"\(X\geq 1/2\)"], 0,
  r"Le prédicteur optimal prédit la valeur la plus probable sachant \(X\) : 1 dès que la probabilité conditionnelle \(\mathbb E[Y|X]\) atteint \(1/2\). Comme cette probabilité est inconnue, on l’estime.",
  r"For this same loss, the optimal predictor predicts 1 when:",
  [r"\(\mathbb E[Y|X]\geq 1/2\)", r"\(\mathbb E[Y|X]\geq 0\)", r"the value 1 is the majority in the data, whatever \(X\)", r"\(X\geq 1/2\)"],
  r"The optimal predictor predicts the most likely value given \(X\): 1 as soon as the conditional probability \(\mathbb E[Y|X]\) reaches \(1/2\). As this probability is unknown, it is estimated.")
B('B.2.1p1', r"Ajouter des variables explicatives améliore toujours les prédictions sur des données nouvelles.", False,
  r"Trop de variables peut empêcher l’algorithme de se concentrer sur l’essentiel : le choix des variables reste une réflexion du modélisateur.",
  r"Adding explanatory variables always improves predictions on new data.",
  r"Too many variables can prevent the algorithm from focusing on what matters: choosing the variables remains a matter of thought for the modeller.")

Q('B.4.3p3', r"Soit \(\textbf{u}\) un vecteur propre de \(\textbf{X}^T\textbf{X}\) pour une valeur propre \(\lambda\) non nulle. Alors :",
  [r"\(\textbf{Xu}\) est vecteur propre de \(\textbf{XX}^T\) pour la même valeur propre \(\lambda\)", r"\(\textbf{u}\) est vecteur propre de \(\textbf{XX}^T\) pour \(\lambda\)", r"\(\textbf{X}^T\textbf{u}\) est vecteur propre de \(\textbf{XX}^T\) pour \(\lambda^2\)", r"\(\lambda\) n’est pas valeur propre de \(\textbf{XX}^T\)"], 0,
  r"En multipliant \(\textbf{X}^T\textbf{Xu}=\lambda\textbf{u}\) à gauche par \(\textbf{X}\), il vient \(\textbf{XX}^T(\textbf{Xu})=\lambda(\textbf{Xu})\), et \(\textbf{Xu}\) n’est pas nul puisque \(\lambda\) ne l’est pas.",
  r"Let \(\textbf{u}\) be an eigenvector of \(\textbf{X}^T\textbf{X}\) for a non-zero eigenvalue \(\lambda\). Then:",
  [r"\(\textbf{Xu}\) is an eigenvector of \(\textbf{XX}^T\) for the same eigenvalue \(\lambda\)", r"\(\textbf{u}\) is an eigenvector of \(\textbf{XX}^T\) for \(\lambda\)", r"\(\textbf{X}^T\textbf{u}\) is an eigenvector of \(\textbf{XX}^T\) for \(\lambda^2\)", r"\(\lambda\) is not an eigenvalue of \(\textbf{XX}^T\)"],
  r"Multiplying \(\textbf{X}^T\textbf{Xu}=\lambda\textbf{u}\) on the left by \(\textbf{X}\) gives \(\textbf{XX}^T(\textbf{Xu})=\lambda(\textbf{Xu})\), and \(\textbf{Xu}\) is non-zero since \(\lambda\) is non-zero.")
Q('B.4.3p3', r"Le tableau \(\textbf{X}\) a \(n=100\) lignes et \(k=5\) colonnes. Le nombre de valeurs propres non nulles communes aux deux nuages est au plus :",
  [r"5", r"100", r"105", r"95"], 0,
  r"Les deux matrices ont les mêmes valeurs propres non nulles, en nombre égal au rang de \(\textbf{X}\), qui ne dépasse pas \(\min(n,k)=5\) : au moins 95 des 100 valeurs propres de \(\textbf{XX}^T\) sont nulles.",
  r"The table \(\textbf{X}\) has \(n=100\) rows and \(k=5\) columns. The number of non-zero eigenvalues shared by the two clouds is at most:",
  [r"5", r"100", r"105", r"95"],
  r"The two matrices have the same non-zero eigenvalues, as many as the rank of \(\textbf{X}\), which does not exceed \(\min(n,k)=5\): at least 95 of the 100 eigenvalues of \(\textbf{XX}^T\) are zero.")

# ---------------------------------------------------------------------------- conclusion du cours d'IA (6.5)
Q('IA5.5', r"Selon le principe d’adéquation, une tâche simple et répétitive portant sur un gros volume se confie plutôt à :",
  [r"un petit modèle suffisant", r"le plus grand modèle disponible", r"un agent autonome", r"un modèle ajusté pour l’occasion"], 0,
  r"On mobilise toujours le moins de puissance que la tâche requiert : un petit modèle suffit aux tâches simples et répétitives, à un coût bien moindre.",
  r"According to the principle of adequacy, a simple and repetitive task on a large volume is rather given to:",
  [r"a small model that is sufficient", r"the largest model available", r"an autonomous agent", r"a model fine-tuned for the occasion"],
  r"One always uses the least power the task requires: a small model is enough for simple and repetitive tasks, at a much lower cost.")
Q('IA5.5', r"Pour adapter un modèle à un besoin, le cours recommande d’envisager les techniques dans l’ordre suivant :",
  [r"l’invite, puis la génération augmentée par récupération, puis l’ajustement fin", r"l’ajustement fin, puis la génération augmentée par récupération, puis l’invite", r"la génération augmentée par récupération, puis l’ajustement fin, puis l’invite", r"l’ajustement fin seul"], 0,
  r"L’invite et la récupération documentaire sont simples et transparentes ; l’ajustement fin, coûteux, se réserve à un style ou à un format très spécifique, en dernier recours.",
  r"To adapt a model to a need, the course recommends considering the techniques in the following order:",
  [r"the prompt, then retrieval-augmented generation, then fine-tuning", r"fine-tuning, then retrieval-augmented generation, then the prompt", r"retrieval-augmented generation, then fine-tuning, then the prompt", r"fine-tuning alone"],
  r"The prompt and document retrieval are simple and transparent; fine-tuning, which is costly, is kept for a very specific style or format, as a last resort.")
B('IA5.5', r"Un modèle génératif produit le texte le plus vrai.", False,
  r"Il produit le texte le plus vraisemblable : d’où les hallucinations et la nécessité d’ancrer les réponses dans des sources et de les vérifier.",
  r"A generative model produces the truest text.",
  r"It produces the most likely text: hence hallucinations and the need to ground answers in sources and to check them.")
Q('IA5.5', r"Les trois compétences que le cours cherche à former sont :",
  [r"formuler, encadrer et vérifier", r"coder, entraîner et déployer", r"acheter, installer et configurer", r"mémoriser, résumer et traduire"], 0,
  r"Formuler une demande claire, encadrer l’usage par des garde-fous et vérifier les sorties : trois savoir-faire qui convergent vers le jugement d’adéquation, l’humain restant dans la boucle.",
  r"The three skills that the course aims to develop are:",
  [r"formulating, framing and checking", r"coding, training and deploying", r"buying, installing and configuring", r"memorising, summarising and translating"],
  r"Formulating a clear request, framing the use with safeguards and checking the outputs: three skills that converge on judging adequacy, with the human remaining in the loop.")
Q('IA5.5', r"Un traitement dont le parcours est connu d’avance s’automatise de préférence par :",
  [r"un enchaînement fixe", r"un agent qui choisit lui-même ses étapes", r"une conversation dans l’interface en ligne", r"un modèle à température élevée"], 0,
  r"L’enchaînement fixe est prévisible et économique ; l’agent se justifie quand le parcours dépend des résultats obtenus.",
  r"A process whose path is known in advance is preferably automated by:",
  [r"a fixed sequence", r"an agent that chooses its own steps", r"a conversation in the online interface", r"a model with a high temperature"],
  r"A fixed sequence is predictable and economical; an agent is justified when the path depends on the results obtained.")

# ---------------------------------------------------------------------------- fiches d'économétrie (une question de plus)
Q('2.7', r"Sur le jeu de données (D), la pente estimée vaut \(\widehat{b}=0{,}8\). Cela signifie que :",
  [r"quand \(X\) augmente d’une unité, \(Y\) augmente en moyenne de \(0{,}8\) unité", r"\(80\) % de la variance de \(Y\) est expliquée par le modèle", r"la constante du modèle vaut \(0{,}8\)", r"\(Y\) vaut toujours \(0{,}8\) fois \(X\)"], 0,
  r"La pente est un effet marginal moyen. La part de variance expliquée est le \(R^2\), qui vaut \(0{,}64\) sur ce jeu de données, et la constante estimée vaut \(\widehat{a}=2{,}6\).",
  r"On the data set (D), the estimated slope is \(\widehat{b}=0.8\). This means that:",
  [r"when \(X\) increases by one unit, \(Y\) increases on average by \(0.8\) unit", r"\(80\) % of the variance of \(Y\) is explained by the model", r"the intercept of the model is \(0.8\)", r"\(Y\) is always \(0.8\) times \(X\)"],
  r"The slope is an average marginal effect. The share of explained variance is the \(R^2\), which is \(0.64\) on this data set, and the estimated intercept is \(\widehat{a}=2.6\).")
Q('3.6f', r"Dans le modèle \(\textbf{Y}=\textbf{Xb}+\textbf{u}\) avec une constante et \(k\) régresseurs, l’estimateur sans biais de \(\sigma^2\) est :",
  [r"\(\text{SCR}/(n-k-1)\)", r"\(\text{SCR}/n\)", r"\(\text{SCR}/(n-k)\)", r"\(\text{SCT}/(n-1)\)"], 0,
  r"Le modèle estime \(K=k+1\) coefficients : la somme des carrés des résidus se divise par \(n-K=n-k-1\) degrés de liberté.",
  r"In the model \(\textbf{Y}=\textbf{Xb}+\textbf{u}\) with a constant and \(k\) regressors, the unbiased estimator of \(\sigma^2\) is:",
  [r"\(\text{RSS}/(n-k-1)\)", r"\(\text{RSS}/n\)", r"\(\text{RSS}/(n-k)\)", r"\(\text{TSS}/(n-1)\)"],
  r"The model estimates \(K=k+1\) coefficients: the residual sum of squares is divided by \(n-K=n-k-1\) degrees of freedom.")
Q('3.10', r"Une forte quasi-multicolinéarité entre deux régresseurs :",
  [r"rend les estimateurs des MCO biaisés", r"augmente les variances des estimateurs des MCO, qui restent sans biais", r"empêche de calculer les estimateurs des MCO", r"diminue le coefficient de détermination"], 1,
  r"La matrice \(\textbf{X}^T\textbf{X}\) reste inversible, mais elle est presque singulière : les estimateurs restent sans biais et optimaux, avec des variances élevées et des estimations instables.",
  r"Strong near multicollinearity between two regressors:",
  [r"makes the OLS estimators biased", r"increases the variances of the OLS estimators, which remain unbiased", r"prevents the OLS estimators from being computed", r"lowers the coefficient of determination"],
  r"The matrix \(\textbf{X}^T\textbf{X}\) remains invertible, but it is nearly singular: the estimators remain unbiased and optimal, with high variances and unstable estimates.")
B('3.6f', r"Sous les hypothèses de Gauss-Markov, \(\widehat{\textbf{b}}\) a la plus petite variance parmi tous les estimateurs sans biais de \(\textbf{b}\).", False,
  r"Le théorème de Gauss-Markov compare \(\widehat{\textbf{b}}\) aux seuls estimateurs linéaires sans biais : c’est le meilleur estimateur linéaire sans biais.",
  r"Under the Gauss-Markov assumptions, \(\widehat{\textbf{b}}\) has the smallest variance among all unbiased estimators of \(\textbf{b}\).",
  r"The Gauss-Markov theorem compares \(\widehat{\textbf{b}}\) only with linear unbiased estimators: it is the best linear unbiased estimator.")
Q('3.6f', r"Le coefficient de détermination ajusté sert avant tout à :",
  [r"comparer des modèles qui n’ont pas le même nombre de régresseurs", r"tester la significativité d’un coefficient", r"détecter l’autocorrélation des erreurs", r"corriger l’hétéroscédasticité"], 0,
  r"Le \(R^2\) augmente mécaniquement quand on ajoute un régresseur, même inutile ; le \(R^2\) ajusté pénalise le nombre de régresseurs et permet donc de comparer des modèles de tailles différentes.",
  r"The adjusted coefficient of determination is used above all to:",
  [r"compare models that do not have the same number of regressors", r"test the significance of a coefficient", r"detect autocorrelation of the errors", r"correct heteroskedasticity"],
  r"The \(R^2\) increases mechanically when a regressor is added, even a useless one; the adjusted \(R^2\) penalises the number of regressors and therefore makes it possible to compare models of different sizes.")
Q('4.6', r"Pour tester l’homoscédasticité des perturbations, on peut utiliser :",
  [r"le test de Breusch-Pagan", r"le test de Durbin-Watson", r"le test de Farrar-Glauber", r"le test de Jarque-Bera"], 0,
  r"Breusch-Pagan, comme Goldfeld-Quandt et White, teste l’homoscédasticité ; Durbin-Watson teste l’absence d’autocorrélation, Farrar-Glauber détecte la quasi-multicolinéarité et Jarque-Bera teste la normalité.",
  r"To test the homoskedasticity of the disturbances, one can use:",
  [r"the Breusch-Pagan test", r"the Durbin-Watson test", r"the Farrar-Glauber test", r"the Jarque-Bera test"],
  r"Breusch-Pagan, like Goldfeld-Quandt and White, tests homoskedasticity; Durbin-Watson tests the absence of autocorrelation, Farrar-Glauber detects quasi-multicollinearity and Jarque-Bera tests normality.")

# ---------------------------------------------------------------------------- pages recoupées (décembre 2026)
Q('B.1.2b', r"La conscience phénoménale désigne :",
  [r"l’expérience subjective, l’effet que cela fait de vivre une sensation", r"la capacité à reconnaître une émotion sur un visage", r"la mémoire d’un système informatique", r"la vitesse de calcul d’un processeur"], 0,
  r"Elle renvoie au vécu à la première personne : voir du rouge, entendre un son, éprouver une émotion. Reconnaître une émotion chez autrui est une tâche de traitement de l’information, que les machines savent accomplir.",
  r"Phenomenal consciousness refers to:",
  [r"subjective experience, what it is like to live a sensation", r"the ability to recognise an emotion on a face", r"the memory of a computer system", r"the computing speed of a processor"],
  r"It refers to first-person experience: seeing red, hearing a sound, feeling an emotion. Recognising an emotion in others is an information-processing task, which machines can perform.")
B('B.1.2b', r"Une machine qui décrit parfaitement la couleur rouge prouve par là qu’elle en a l’expérience.", False,
  r"C’est la leçon de la chambre de Marie : une connaissance complète des faits sur le rouge ne donne pas l’expérience du rouge, et une description juste n’en est pas la preuve.",
  r"A machine that perfectly describes the colour red thereby proves that it has the experience of it.",
  r"This is the lesson of Mary's room: a complete knowledge of the facts about red does not give the experience of red, and an accurate description is no proof of it.")
Q('B.1.2c', r"Selon les travaux d’Ekman, les micro-expressions du visage permettent de reconnaître universellement :",
  [r"sept émotions de base", r"deux émotions seulement", r"toutes les émotions humaines sans exception", r"aucune émotion, car elles dépendent de la culture"], 0,
  r"Le bonheur, la surprise, le chagrin, la peur, la colère, le dégoût et le mépris s’expriment de la même façon quelle que soit l’origine : ce sont ces signaux que les réseaux de neurones apprennent à identifier.",
  r"According to Ekman's work, facial micro-expressions make it possible to recognise universally:",
  [r"seven basic emotions", r"only two emotions", r"all human emotions without exception", r"no emotion, since they depend on culture"],
  r"Happiness, surprise, sadness, fear, anger, disgust and contempt are expressed in the same way whatever one's origin: these are the signals that neural networks learn to identify.")
Q('B.1.2c', r"L’« équation médiatique » de Reeves et Nass (1996) affirme que :",
  [r"nous appliquons aux machines les règles sociales des échanges humains", r"une machine ressent ce qu’elle exprime", r"les médias sont plus fiables que les machines", r"une machine ne peut pas susciter d’émotion"], 0,
  r"Nous attendons d’une machine qui nous parle la politesse ou l’attention que nous attendrions d’une personne : c’est ce qui rend une empathie simulée convaincante, et ce qui impose de la concevoir avec précaution.",
  r"Reeves and Nass's (1996) “media equation” states that:",
  [r"we apply to machines the social rules of human exchanges", r"a machine feels what it expresses", r"the media are more reliable than machines", r"a machine cannot arouse emotion"],
  r"We expect from a machine that talks to us the politeness or attention we would expect from a person: this is what makes a simulated empathy convincing, and what requires it to be designed with care.")
Q('A.5.2p2', r"Dans la commande R lm(Y ~ X1 + X2, data = db), la formule Y ~ X1 + X2 signifie :",
  [r"que l’on régresse \(Y\) sur \(X_1\) et \(X_2\), avec une constante", r"que l’on régresse \(X_1+X_2\) sur \(Y\)", r"que l’on additionne les colonnes \(X_1\) et \(X_2\) avant la régression", r"que l’on estime un modèle sans constante"], 0,
  r"À gauche du tilde figure la variable expliquée, à droite les régresseurs ; la constante est ajoutée par défaut, et on la retire en écrivant Y ~ X1 + X2 - 1. Python suit la même syntaxe avec smf.ols.",
  r"In the R command lm(Y ~ X1 + X2, data = db), the formula Y ~ X1 + X2 means:",
  [r"that \(Y\) is regressed on \(X_1\) and \(X_2\), with an intercept", r"that \(X_1+X_2\) is regressed on \(Y\)", r"that columns \(X_1\) and \(X_2\) are added before the regression", r"that a model without intercept is estimated"],
  r"The dependent variable is on the left of the tilde, the regressors on the right; the intercept is added by default, and it is removed by writing Y ~ X1 + X2 - 1. Python follows the same syntax with smf.ols.")
B('A.5.2p2', r"Deux régresseurs très corrélés entre eux rendent les estimations des moindres carrés biaisées.", False,
  r"La quasi-multicolinéarité ne crée pas de biais : elle gonfle les variances des estimateurs, ce qui rend les estimations instables et les tests de Student peu concluants.",
  r"Two highly correlated regressors make the least squares estimates biased.",
  r"Quasi-multicollinearity does not create bias: it inflates the variances of the estimators, which makes the estimates unstable and the Student tests inconclusive.")

# ---------------------------------------------------------------------------- économétrie appliquée 1.1.4 : représentations graphiques
Q('A.5.1p4', r"Pour comparer la répartition d’une variable quantitative entre plusieurs groupes, le graphique le plus adapté est :",
  [r"une boîte à moustaches par groupe", r"un diagramme circulaire", r"une courbe", r"un diagramme en barres des effectifs"], 0,
  r"Les boîtes à moustaches placées côte à côte montrent la médiane, les quartiles et les valeurs atypiques de chaque groupe : on compare d’un coup d’œil des distributions entières.",
  r"To compare the distribution of a quantitative variable across several groups, the most suitable graph is:",
  [r"a box plot per group", r"a pie chart", r"a line chart", r"a bar chart of the frequencies"],
  r"Box plots placed side by side show the median, the quartiles and the atypical values of each group: whole distributions are compared at a glance.")
Q('A.5.1p4', r"Dans le graphique des résidus en fonction des valeurs prédites, un nuage en forme d’entonnoir, de plus en plus large, signale :",
  [r"de l’hétéroscédasticité", r"de l’autocorrélation", r"une multicolinéarité parfaite", r"un modèle parfaitement spécifié"], 0,
  r"La dispersion des résidus augmente avec les valeurs prédites : la variance des perturbations n’est pas constante. Un test de Breusch-Pagan ou de White permet de le confirmer.",
  r"In the plot of residuals against fitted values, a funnel-shaped cloud, wider and wider, signals:",
  [r"heteroskedasticity", r"autocorrelation", r"perfect multicollinearity", r"a perfectly specified model"],
  r"The dispersion of the residuals increases with the fitted values: the variance of the disturbances is not constant. A Breusch-Pagan or White test makes it possible to confirm it.")
B('A.5.1p4', r"L’axe vertical d’un diagramme en barres peut commencer à une valeur quelconque sans fausser la lecture.", False,
  r"La hauteur d’une barre représente un effectif : si l’axe ne part pas de 0, les rapports de hauteur ne correspondent plus aux rapports d’effectifs, et les écarts paraissent plus grands qu’ils ne le sont.",
  r"The vertical axis of a bar chart can start at any value without distorting the reading.",
  r"The height of a bar represents a frequency: if the axis does not start at 0, the ratios of heights no longer match the ratios of frequencies, and the differences look larger than they are.")

# ---------------------------------------------------------------------------- IA 1.3.1 (B.1.3p1)
Q('B.1.3p1', r"Le paradigme symbolique de l’intelligence artificielle consiste à :",
  [r"programmer explicitement des règles énoncées par un expert", r"faire découvrir des règles à la machine à partir d’exemples", r"générer un contenu nouveau", r"empiler des couches de neurones"], 0,
  r"Dans l’approche symbolique, un expert formule les règles et la machine les applique : c’est l’âge des systèmes experts, efficaces dans des domaines étroits mais coûteux à maintenir.",
  r"The symbolic paradigm of artificial intelligence consists in:",
  [r"explicitly programming rules stated by an expert", r"letting the machine discover rules from examples", r"generating new content", r"stacking layers of neurons"],
  r"In the symbolic approach, an expert formulates the rules and the machine applies them: this is the age of expert systems, effective in narrow fields but costly to maintain.")
B('B.1.3p1', r"L’intelligence artificielle étudiée dans ce cours est une intelligence artificielle générale, comparable à l’humain sur tous les sujets.", False,
  r"Le cours traite d’une IA étroite, spécialisée dans des tâches délimitées ; l’intelligence artificielle générale reste un horizon spéculatif.",
  r"The artificial intelligence studied in this course is an artificial general intelligence, comparable to humans on all subjects.",
  r"The course deals with narrow AI, specialised in delimited tasks; artificial general intelligence remains a speculative horizon.")

# ---------------------------------------------------------------------------- data mining 6.4 (découpage en deux pages) et fiche 6.5
Q('B.6.4p1', r"Dans le nuage des modalités d’une ACM, une modalité choisie par très peu d’individus se trouve en général :",
  [r"loin de l’origine, à la périphérie", r"près de l’origine", r"sur le premier axe uniquement", r"au barycentre de toutes les modalités"], 0,
  r"Une modalité est, à une dilatation près, au barycentre des individus qui l’ont choisie : avec peu d’individus, ce barycentre peut être très excentré. Sa distance au centre vaut d’ailleurs \((1-f_k)/f_k\), d’autant plus grande que sa fréquence \(f_k\) est faible.",
  r"In the cloud of categories of an MCA, a category chosen by very few individuals generally lies:",
  [r"far from the origin, at the periphery", r"close to the origin", r"on the first axis only", r"at the barycentre of all the categories"],
  r"A category lies, up to a dilation, at the barycentre of the individuals who chose it: with few individuals, this barycentre can be very off-centre. Its distance to the centre is moreover \((1-f_k)/f_k\), all the larger as its frequency \(f_k\) is small.")
Q('B.6.4p2', r"Une ACM sur \(s=5\) variables donne les valeurs propres \(0{,}68\), \(0{,}35\), \(0{,}21\), \(0{,}19\)… Les axes retenus pour le calcul des inerties corrigées sont :",
  [r"les trois premiers", r"les deux premiers", r"le premier seulement", r"tous les axes"], 0,
  r"On retient les axes dont la valeur propre dépasse la moyenne \(1/s=0{,}2\) : \(0{,}68\), \(0{,}35\) et \(0{,}21\). Le troisième passe de justesse, et son inertie corrigée sera presque nulle.",
  r"An MCA on \(s=5\) variables gives the eigenvalues \(0{,}68\), \(0{,}35\), \(0{,}21\), \(0{,}19\)… The axes kept for the computation of the corrected inertias are:",
  [r"the first three", r"the first two", r"the first one only", r"all the axes"],
  r"The axes whose eigenvalue exceeds the mean \(1/s=0{,}2\) are kept: \(0{,}68\), \(0{,}35\) and \(0{,}21\). The third passes narrowly, and its corrected inertia will be almost zero.")
Q('B.6.5', r"Pour décrire les liaisons entre les réponses à un questionnaire de dix questions à choix multiple, la méthode adaptée est :",
  [r"l’analyse des correspondances multiples", r"l’analyse en composantes principales", r"l’analyse de la variance", r"le test du \(\chi^2\) d’indépendance"], 0,
  r"Les variables sont qualitatives et plus de deux : l’ACM est alors l’outil principal, faute de test global simple de l’indépendance de toutes ces variables. Le test du \(\chi^2\) ne porte que sur deux variables à la fois.",
  r"To describe the links between the answers to a questionnaire of ten multiple-choice questions, the suitable method is:",
  [r"multiple correspondence analysis", r"principal component analysis", r"analysis of variance", r"the \(\chi^2\) test of independence"],
  r"The variables are qualitative and more than two: MCA is then the main tool, for lack of a simple global test of the independence of all these variables. The \(\chi^2\) test only deals with two variables at a time.")

# ---------------------------------------------------------------------------- data mining 2.5.2 : apprentissage d'un réseau
Q('B.2.4p2', r"Dans la descente de gradient \(\textbf{w}\leftarrow\textbf{w}-\eta\nabla L(\textbf{w})\), le taux d’apprentissage \(\eta\) :",
  [r"fixe la longueur du pas fait dans la direction opposée au gradient", r"est appris par la rétropropagation", r"fixe le nombre de neurones cachés", r"est la valeur minimale de la perte"], 0,
  r"Il n’est pas appris mais choisi : trop faible, il rend l’apprentissage interminable ; trop fort, il fait sauter le minimum et diverger les poids.",
  r"In gradient descent \(\textbf{w}\leftarrow\textbf{w}-\eta\nabla L(\textbf{w})\), the learning rate \(\eta\):",
  [r"sets the length of the step taken in the direction opposite to the gradient", r"is learned by backpropagation", r"sets the number of hidden neurons", r"is the minimum value of the loss"],
  r"It is not learned but chosen: too low, it makes training endless; too high, it makes the weights jump over the minimum and diverge.")
Q('B.2.4p2', r"Pour un neurone de sortie sigmoïde et la perte d’entropie croisée, l’erreur de sortie \(\delta\), dérivée de la perte par rapport à l’entrée du neurone, vaut :",
  [r"\(p-y\)", r"\(y/p\)", r"\((p-y)^2\)", r"\(\ln(p)\)"], 0,
  r"La dérivée de la sigmoïde, \(p(1-p)\), se simplifie avec celle de l’entropie croisée : il reste l’écart entre la probabilité prédite et la classe observée.",
  r"For a sigmoid output neuron and the cross-entropy loss, the output error \(\delta\), the derivative of the loss with respect to the input of the neuron, equals:",
  [r"\(p-y\)", r"\(y/p\)", r"\((p-y)^2\)", r"\(\ln(p)\)"],
  r"The derivative of the sigmoid, \(p(1-p)\), cancels out with that of the cross-entropy: what remains is the gap between the predicted probability and the observed class.")
B('B.2.4p2', r"Un neurone unique d’activation sigmoïde, entraîné à minimiser l’entropie croisée, estime le même modèle qu’une régression logit.", True,
  r"Sa sortie est \(\Lambda(\textbf{x}^T\textbf{w})\) et l’entropie croisée est l’opposé de la log-vraisemblance du logit : seuls diffèrent les algorithmes de calcul, descente de gradient d’un côté, algorithme de Newton de l’autre.",
  r"A single neuron with sigmoid activation, trained to minimise the cross-entropy, estimates the same model as a logit regression.",
  r"Its output is \(\Lambda(\textbf{x}^T\textbf{w})\) and the cross-entropy is the opposite of the logit log-likelihood: only the computing algorithms differ, gradient descent on one side, Newton's algorithm on the other.")

