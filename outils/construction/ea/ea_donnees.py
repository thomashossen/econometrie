"""Économétrie appliquée, chapitre 3 (données de panel et évaluation des politiques, ea/ea3.tex) : points à
retenir et questions (P), exercices de fin de page (FIN, TITRES), glossaire (GL) et codes Python (PY), en
français et en anglais, structures parallèles. Les traductions sont écrites par ea/gen_trad.py dans
i18n/en/donnees-ea.txt. Les résultats cités dans le cours viennent de R ; les tirages aléatoires de Python
diffèrent de ceux de R, si bien que les estimations sur données simulées sont proches, pas identiques."""

P, P_EN = {}, {}
FIN, FIN_EN, TITRES, TITRES_EN = {}, {}, {}, {}
VF = ['Vrai', 'Faux']
VF_EN = ['True', 'False']

# ---------------------------------------------------------------------------- 3.1
P['EA.3.1'] = dict(
    retenir=['Un panel suit les mêmes individus à plusieurs dates ; la variabilité totale se décompose en variabilité inter-individuelle et variabilité intra-individuelle.',
             'Un effet individuel inobservé corrélé aux régresseurs biaise les moindres carrés empilés, quelle que soit la taille de l’échantillon.',
             'Différencier entre deux dates élimine l’effet individuel, au prix de l’effet des variables constantes dans le temps.'],
    qcm=[('Dans un panel cylindré de 48 États observés pendant 7 ans, le nombre d’observations est :', ['48', '55', '336', '7'], 2,
          'Chaque État est observé à chaque date : \\(NT=48\\times 7=336\\).'),
         ('Les régressions en coupe de la mortalité routière sur la taxe sur la bière donnent une pente positive parce que :', ['la taxe augmente la mortalité', 'des caractéristiques inobservées des États sont corrélées à la taxe', 'l’échantillon est trop petit', 'la taxe est mesurée avec erreur'], 1,
          'C’est l’hétérogénéité inobservée : la régression en différences, qui l’élimine, donne une pente négative.'),
         ('Avec la régression en différences premières, on peut estimer l’effet d’une variable qui ne varie pas dans le temps.', VF, 1,
          'Sa différence est nulle pour tous les individus : son effet disparaît avec l’effet individuel.')])
P_EN['EA.3.1'] = dict(
    retenir=['A panel follows the same individuals over several dates; total variability splits into between-individual and within-individual variability.',
             'An unobserved individual effect correlated with the regressors biases pooled least squares, whatever the sample size.',
             'Differencing between two dates removes the individual effect, at the cost of the effect of time-invariant variables.'],
    qcm=[('In a balanced panel of 48 states observed over 7 years, the number of observations is:', ['48', '55', '336', '7'], 2,
          'Each state is observed at each date: \\(NT=48\\times 7=336\\).'),
         ('Cross-section regressions of road mortality on the beer tax give a positive slope because:', ['the tax increases mortality', 'unobserved characteristics of the states are correlated with the tax', 'the sample is too small', 'the tax is measured with error'], 1,
          'This is unobserved heterogeneity: the regression in differences, which removes it, gives a negative slope.'),
         ('With the first-difference regression, the effect of a time-invariant variable can be estimated.', VF_EN, 1,
          'Its difference is zero for every individual: its effect disappears with the individual effect.')])

FIN['EA.3.1'] = [(r"""On considère le modèle \(Y_{it}=\alpha_i+bX_{it}+\varepsilon_{it}\), observé pour \(N\) individus à deux dates seulement, \(t=1\) et \(t=2\).

(a) Écrire la transformation intra-individuelle de \(Y_{i1}\) et de \(Y_{i2}\) en fonction de \(\Delta Y_i:=Y_{i2}-Y_{i1}\).

(b) En déduire que l'estimateur à effets fixes de \(b\) coïncide avec l'estimateur des moindres carrés de la régression de \(\Delta Y_i\) sur \(\Delta X_i\), sans constante.

(c) Dans les données de mortalité routière, la régression en différences entre 1982 et 1988 donne \(-1{,}04\), et l'estimateur à effets fixes sur les sept années \(-0{,}66\). Pourquoi ces deux estimations peuvent-elles différer ?""",
                 r"""(a) La moyenne individuelle vaut \(\overline{Y}_i=(Y_{i1}+Y_{i2})/2\), d'où \(Y_{i1}-\overline{Y}_i=-\Delta Y_i/2\) et \(Y_{i2}-\overline{Y}_i=\Delta Y_i/2\). De même pour \(X\).

(b) L'estimateur à effets fixes vaut :
\[\widehat{b}_{\text{EF}}=\dfrac{\dsum{i=1}{N}\dsum{t=1}{2}\left(X_{it}-\overline{X}_i\right)\left(Y_{it}-\overline{Y}_i\right)}{\dsum{i=1}{N}\dsum{t=1}{2}\left(X_{it}-\overline{X}_i\right)^2}=\dfrac{\dsum{i=1}{N}2\times\dfrac{\Delta X_i\Delta Y_i}{4}}{\dsum{i=1}{N}2\times\dfrac{\Delta X_i^2}{4}}=\dfrac{\dsum{i=1}{N}\Delta X_i\Delta Y_i}{\dsum{i=1}{N}\Delta X_i^2}\]
C'est l'estimateur des moindres carrés de la régression de \(\Delta Y_i\) sur \(\Delta X_i\) sans constante.

(c) Avec plus de deux dates, les deux estimateurs diffèrent : les différences premières n'utilisent ici que deux années, l'estimateur à effets fixes les écarts de chaque année à la moyenne de l'État sur les sept années. Ils estiment le même coefficient si le modèle est bien spécifié, mais pondèrent différemment les observations ; un écart important peut aussi signaler un effet qui varie dans le temps ou des erreurs de mesure, auxquelles les différences entre dates éloignées sont moins sensibles.""")]
TITRES['EA.3.1'] = ['différences premières et effets fixes avec deux dates']
FIN_EN['EA.3.1'] = [(r"""Consider the model \(Y_{it}=\alpha_i+bX_{it}+\varepsilon_{it}\), observed for \(N\) individuals at two dates only, \(t=1\) and \(t=2\).

(a) Write the within transformation of \(Y_{i1}\) and \(Y_{i2}\) as a function of \(\Delta Y_i:=Y_{i2}-Y_{i1}\).

(b) Deduce that the fixed effects estimator of \(b\) coincides with the least squares estimator of the regression of \(\Delta Y_i\) on \(\Delta X_i\), without a constant.

(c) In the road mortality data, the regression in differences between 1982 and 1988 gives \(-1.04\), and the fixed effects estimator over the seven years \(-0.66\). Why can these two estimates differ?""",
                    r"""(a) The individual mean is \(\overline{Y}_i=(Y_{i1}+Y_{i2})/2\), hence \(Y_{i1}-\overline{Y}_i=-\Delta Y_i/2\) and \(Y_{i2}-\overline{Y}_i=\Delta Y_i/2\). Likewise for \(X\).

(b) The fixed effects estimator is:
\[\widehat{b}_{\text{FE}}=\dfrac{\dsum{i=1}{N}\dsum{t=1}{2}\left(X_{it}-\overline{X}_i\right)\left(Y_{it}-\overline{Y}_i\right)}{\dsum{i=1}{N}\dsum{t=1}{2}\left(X_{it}-\overline{X}_i\right)^2}=\dfrac{\dsum{i=1}{N}2\times\dfrac{\Delta X_i\Delta Y_i}{4}}{\dsum{i=1}{N}2\times\dfrac{\Delta X_i^2}{4}}=\dfrac{\dsum{i=1}{N}\Delta X_i\Delta Y_i}{\dsum{i=1}{N}\Delta X_i^2}\]
This is the least squares estimator of the regression of \(\Delta Y_i\) on \(\Delta X_i\) without a constant.

(c) With more than two dates, the two estimators differ: here the first differences use only two years, the fixed effects estimator the deviations of each year from the state's mean over the seven years. They estimate the same coefficient if the model is correctly specified, but weight the observations differently; a large gap may also signal an effect that varies over time or measurement errors, to which differences between distant dates are less sensitive.""")]
TITRES_EN['EA.3.1'] = ['first differences and fixed effects with two dates']

# ---------------------------------------------------------------------------- 3.2
P['EA.3.2'] = dict(
    retenir=['L’estimateur à effets fixes applique les moindres carrés aux écarts à la moyenne de chaque individu ; il coïncide avec la régression sur des indicatrices individuelles.',
             'Les effets aléatoires supposent l’effet individuel indépendant des régresseurs ; ils sont alors plus précis, mais biaisés dans le cas contraire.',
             'Le test de Hausman compare les deux estimations : un rejet conduit à retenir les effets fixes.',
             'En panel, les erreurs-types se groupent par individu, pour tenir compte de l’autocorrélation à l’intérieur de chaque individu.'],
    qcm=[('Dans un modèle à effets fixes individuels, on ne peut pas estimer l’effet :', ['d’une variable qui varie dans le temps', 'd’une variable constante dans le temps pour chaque individu', 'des effets temporels', 'de la taxe sur la bière'], 1,
          'La transformation intra-individuelle l’annule, comme l’effet individuel.'),
         ('Le paramètre \\(\\theta\\) de la quasi-différenciation des effets aléatoires tend vers 1 lorsque :', ['la variance des effets individuels est nulle', '\\(T\\) devient grand', 'les régresseurs sont constants', 'le nombre d’individus diminue'], 1,
          'Puisque \\(\\theta=1-\\sqrt{\\sigma^2_\\varepsilon/(\\sigma^2_\\varepsilon+T\\sigma^2_\\alpha)}\\), l’estimateur se rapproche alors des effets fixes.'),
         ('Le test de Hausman donne une \\(p\\)-value de \\(2\\times 10^{-5}\\). On retient :', ['les effets aléatoires', 'les effets fixes', 'les moindres carrés empilés', 'aucun modèle'], 1,
          'L’hypothèse nulle d’absence de corrélation entre effets individuels et régresseurs est rejetée : seul l’estimateur à effets fixes est convergent.'),
         ('Dans un panel, les erreurs-types usuelles des moindres carrés sont souvent :', ['trop grandes', 'trop faibles, car les perturbations d’un même individu sont corrélées', 'exactes', 'nulles'], 1,
          'On les remplace par des erreurs-types groupées par individu.')])
P_EN['EA.3.2'] = dict(
    retenir=['The fixed effects estimator applies least squares to the deviations from each individual’s mean; it coincides with the regression on individual indicators.',
             'Random effects assume the individual effect independent of the regressors; they are then more precise, but biased otherwise.',
             'The Hausman test compares the two estimates: a rejection leads to keeping fixed effects.',
             'In a panel, standard errors are clustered by individual, to account for autocorrelation within each individual.'],
    qcm=[('In a model with individual fixed effects, one cannot estimate the effect:', ['of a time-varying variable', 'of a variable that is constant over time for each individual', 'of time effects', 'of the beer tax'], 1,
          'The within transformation cancels it out, like the individual effect.'),
         ('The parameter \\(\\theta\\) of the quasi-demeaning in random effects tends to 1 when:', ['the variance of the individual effects is zero', '\\(T\\) becomes large', 'the regressors are constant', 'the number of individuals decreases'], 1,
          'Since \\(\\theta=1-\\sqrt{\\sigma^2_\\varepsilon/(\\sigma^2_\\varepsilon+T\\sigma^2_\\alpha)}\\), the estimator then gets closer to fixed effects.'),
         ('The Hausman test gives a \\(p\\)-value of \\(2\\times 10^{-5}\\). One keeps:', ['random effects', 'fixed effects', 'pooled least squares', 'no model'], 1,
          'The null hypothesis of no correlation between individual effects and regressors is rejected: only the fixed effects estimator is consistent.'),
         ('In a panel, the usual least squares standard errors are often:', ['too large', 'too small, because the disturbances of the same individual are correlated', 'exact', 'zero'], 1,
          'They are replaced by standard errors clustered by individual.')])

FIN['EA.3.2'] = [(r"""Sur les données de mortalité routière, avec des erreurs-types usuelles, l'estimateur à effets fixes du coefficient de la taxe sur la bière vaut \(-0{,}656\), d'écart-type \(0{,}188\), et l'estimateur à effets aléatoires \(-0{,}052\), d'écart-type \(0{,}124\). Les variances estimées des effets individuels et des perturbations idiosyncratiques valent \(0{,}266\) et \(0{,}036\), avec \(T=7\).

(a) Calculer la statistique de Hausman et conclure au niveau de 5 %, sachant que le quantile d'ordre 0,95 de la loi du \(\chi^2\) à un degré de liberté vaut 3,84.

(b) Calculer le paramètre \(\theta\) de la quasi-différenciation. Comment expliquer que l'estimateur à effets aléatoires reste pourtant si loin de l'estimateur à effets fixes ?

(c) Pourquoi le test de Hausman utilise-t-il ici les écarts-types usuels plutôt que des écarts-types groupés ?""",
                 r"""(a) On a :
\[H=\dfrac{\left(-0{,}656+0{,}052\right)^2}{0{,}188^2-0{,}124^2}=\dfrac{0{,}365}{0{,}0353-0{,}0154}\approx 18{,}3\]
Comme \(18{,}3>3{,}84\), on rejette l'hypothèse nulle : les effets individuels sont corrélés à la taxe, et l'on retient les effets fixes.

(b) On a \(\theta=1-\sqrt{0{,}036/(0{,}036+7\times 0{,}266)}=1-\sqrt{0{,}0190}\approx 0{,}862\). Les données ne sont donc centrées qu'à 86 % : il reste 14 % de la moyenne individuelle, et donc de la variabilité inter-individuelle, qui porte la corrélation entre la taxe et l'hétérogénéité des États. Comme la variabilité inter-individuelle de la taxe est bien plus forte que sa variabilité intra-individuelle, cette part résiduelle suffit à tirer l'estimation vers le résultat des moindres carrés empilés.

(c) La forme simple de la statistique repose sur l'efficacité de l'estimateur à effets aléatoires sous l'hypothèse nulle, qui suppose des perturbations idiosyncratiques homoscédastiques et non autocorrélées : la différence des variances est alors la variance de la différence. Avec des erreurs-types groupées, cette propriété ne tient plus ; on utilise alors une version robuste du test, par exemple la régression auxiliaire de Mundlak, avec des erreurs-types groupées.""")]
TITRES['EA.3.2'] = ['calculer et interpréter le test de Hausman']
FIN_EN['EA.3.2'] = [(r"""On the road mortality data, with the usual standard errors, the fixed effects estimator of the beer tax coefficient is \(-0.656\), with standard error \(0.188\), and the random effects estimator \(-0.052\), with standard error \(0.124\). The estimated variances of the individual effects and of the idiosyncratic disturbances are \(0.266\) and \(0.036\), with \(T=7\).

(a) Compute the Hausman statistic and conclude at the 5% level, given that the 0.95 quantile of the \(\chi^2\) distribution with one degree of freedom is 3.84.

(b) Compute the quasi-demeaning parameter \(\theta\). How can one explain that the random effects estimator nevertheless remains so far from the fixed effects estimator?

(c) Why does the Hausman test use the usual standard errors here rather than clustered standard errors?""",
                    r"""(a) We have:
\[H=\dfrac{\left(-0.656+0.052\right)^2}{0.188^2-0.124^2}=\dfrac{0.365}{0.0353-0.0154}\approx 18.3\]
Since \(18.3>3.84\), the null hypothesis is rejected: the individual effects are correlated with the tax, and fixed effects are kept.

(b) We have \(\theta=1-\sqrt{0.036/(0.036+7\times 0.266)}=1-\sqrt{0.0190}\approx 0.862\). The data are therefore only 86% demeaned: 14% of the individual mean remains, and hence of the between-individual variability, which carries the correlation between the tax and the heterogeneity of the states. Since the between variability of the tax is much larger than its within variability, this residual share is enough to pull the estimate towards the pooled least squares result.

(c) The simple form of the statistic relies on the efficiency of the random effects estimator under the null hypothesis, which assumes homoscedastic and non-autocorrelated idiosyncratic disturbances: the difference of the variances is then the variance of the difference. With clustered standard errors, this property no longer holds; a robust version of the test is then used, for instance Mundlak's auxiliary regression, with clustered standard errors.""")]
TITRES_EN['EA.3.2'] = ['computing and interpreting the Hausman test']

# ---------------------------------------------------------------------------- 3.3
P['EA.3.3'] = dict(
    retenir=['L’effet moyen du traitement sur les traités compare le résultat des traités à celui qu’ils auraient eu sans traitement, qui n’est pas observé.',
             'La comparaison naïve des traités et des non-traités ajoute à cet effet un biais de sélection.',
             'Les doubles différences retranchent à l’évolution du groupe traité celle du groupe de contrôle ; elles identifient l’effet sous l’hypothèse des tendances parallèles.',
             'En régression, l’estimateur des doubles différences est le coefficient du produit de l’indicatrice de traitement et de l’indicatrice de période.'],
    qcm=[('L’hypothèse des tendances parallèles impose que les deux groupes :', ['aient le même niveau moyen avant la réforme', 'auraient évolué de la même façon en l’absence de la réforme', 'aient le même nombre d’individus', 'soient tirés au hasard'], 1,
          'Les niveaux peuvent différer d’un montant constant ; seule l’évolution contrefactuelle doit être commune.'),
         ('Dans la régression \\(Y_{it}=b_0+b_1D_i+b_2P_t+\\delta D_iP_t+\\varepsilon_{it}\\), le coefficient \\(b_1\\) mesure :', ['l’effet de la politique', 'l’écart entre groupes avant la réforme', 'l’évolution du groupe de contrôle', 'le biais de sélection après la réforme'], 1,
          '\\(b_2\\) mesure l’évolution du groupe de contrôle et \\(\\delta\\) l’effet de la politique.'),
         ('Dans la simulation du cours, la comparaison avant-après du groupe traité surestime l’effet de l’aide parce que :', ['l’aide est mal mesurée', 'elle inclut la tendance commune à toutes les entreprises', 'le groupe de contrôle est trop petit', 'les entreprises traitées sont plus productives au départ'], 1,
          'La productivité progresse d’un point par an pour toutes les entreprises : cette tendance s’ajoute à l’effet de l’aide.')])
P_EN['EA.3.3'] = dict(
    retenir=['The average treatment effect on the treated compares the outcome of the treated with the outcome they would have had without treatment, which is not observed.',
             'The naive comparison of treated and untreated adds a selection bias to this effect.',
             'Difference-in-differences subtracts the change of the control group from that of the treated group; it identifies the effect under the parallel trends assumption.',
             'In a regression, the difference-in-differences estimator is the coefficient of the product of the treatment indicator and the period indicator.'],
    qcm=[('The parallel trends assumption requires the two groups to:', ['have the same mean level before the reform', 'have changed in the same way in the absence of the reform', 'have the same number of individuals', 'be drawn at random'], 1,
          'The levels may differ by a constant amount; only the counterfactual change must be common.'),
         ('In the regression \\(Y_{it}=b_0+b_1D_i+b_2P_t+\\delta D_iP_t+\\varepsilon_{it}\\), the coefficient \\(b_1\\) measures:', ['the effect of the policy', 'the gap between groups before the reform', 'the change of the control group', 'the selection bias after the reform'], 1,
          '\\(b_2\\) measures the change of the control group and \\(\\delta\\) the effect of the policy.'),
         ('In the course simulation, the before-after comparison of the treated group overestimates the effect of the subsidy because:', ['the subsidy is poorly measured', 'it includes the trend common to all firms', 'the control group is too small', 'the treated firms are more productive at the start'], 1,
          'Productivity rises by one point a year for all firms: this trend adds to the effect of the subsidy.')])

FIN['EA.3.3'] = [(r"""Card et Krueger (1994) étudient la hausse du salaire minimum du New Jersey d'avril 1992. Ils mesurent l'emploi moyen, en équivalents temps plein, dans des fast-foods du New Jersey et de l'est de la Pennsylvanie, où le salaire minimum ne change pas, en février-mars 1992 puis en novembre-décembre 1992. L'emploi moyen passe de 20,44 à 21,03 au New Jersey et de 23,33 à 21,17 en Pennsylvanie.

(a) Calculer la différence entre les deux États après la hausse, l'évolution au New Jersey et l'estimateur des doubles différences.

(b) Interpréter le résultat. Quelle conclusion en tire-t-on sur le modèle de concurrence parfaite, qui prédit une baisse de l'emploi ?

(c) Sous quelle hypothèse cette estimation mesure-t-elle l'effet de la hausse du salaire minimum ? Comment la rendre plus plausible ?""",
                 r"""(a) Après la hausse, l'écart entre les deux États vaut \(21{,}03-21{,}17=-0{,}14\). L'évolution au New Jersey vaut \(21{,}03-20{,}44=0{,}59\), et en Pennsylvanie \(21{,}17-23{,}33=-2{,}16\). L'estimateur des doubles différences vaut donc \(0{,}59-(-2{,}16)=2{,}75\) emplois par restaurant.

(b) Dans les restaurants du New Jersey, l'emploi a augmenté d'environ 2,75 équivalents temps plein par rapport à ce qu'il aurait été en suivant l'évolution de la Pennsylvanie, soit environ 13 % de l'emploi initial. Loin de la baisse prédite par le modèle de concurrence parfaite, on ne décèle aucun effet négatif, résultat compatible avec un marché du travail où les employeurs disposent d'un pouvoir de monopsone.

(c) Il faut supposer qu'en l'absence de la hausse, l'emploi des fast-foods du New Jersey aurait évolué comme celui de l'est de la Pennsylvanie, ce que rend plausible la proximité géographique et économique des deux zones. On le conforte en vérifiant que les deux zones évoluaient parallèlement avant 1992, à l'aide de plusieurs périodes antérieures, et en comparant les restaurants du New Jersey qui payaient déjà plus que le nouveau minimum, non concernés par la mesure.""")]
TITRES['EA.3.3'] = ['les doubles différences de Card et Krueger']
FIN_EN['EA.3.3'] = [(r"""Card and Krueger (1994) study the rise in New Jersey's minimum wage in April 1992. They measure average employment, in full-time equivalents, in fast-food restaurants in New Jersey and in eastern Pennsylvania, where the minimum wage does not change, in February-March 1992 and then in November-December 1992. Average employment goes from 20.44 to 21.03 in New Jersey and from 23.33 to 21.17 in Pennsylvania.

(a) Compute the difference between the two states after the rise, the change in New Jersey and the difference-in-differences estimator.

(b) Interpret the result. What conclusion does it suggest about the perfect competition model, which predicts a fall in employment?

(c) Under what assumption does this estimate measure the effect of the minimum wage rise? How can it be made more plausible?""",
                    r"""(a) After the rise, the gap between the two states is \(21.03-21.17=-0.14\). The change in New Jersey is \(21.03-20.44=0.59\), and in Pennsylvania \(21.17-23.33=-2.16\). The difference-in-differences estimator is therefore \(0.59-(-2.16)=2.75\) jobs per restaurant.

(b) In New Jersey restaurants, employment rose by about 2.75 full-time equivalents compared with what it would have been had it followed the change in Pennsylvania, that is about 13% of initial employment. Far from the fall predicted by the perfect competition model, no negative effect is detected, a result consistent with a labour market where employers have monopsony power.

(c) One must assume that, without the rise, employment in New Jersey fast-food restaurants would have changed like that in eastern Pennsylvania, which the geographical and economic proximity of the two areas makes plausible. This is supported by checking that the two areas were moving in parallel before 1992, using several earlier periods, and by comparing the New Jersey restaurants that already paid more than the new minimum, which were not affected by the measure.""")]
TITRES_EN['EA.3.3'] = ['Card and Krueger’s difference-in-differences']

# ---------------------------------------------------------------------------- 3.4
P['EA.3.4'] = dict(
    retenir=['Le modèle à double effet fixe généralise les doubles différences à plusieurs groupes et plusieurs dates ; ses erreurs-types se groupent par individu.',
             'L’étude d’événement estime un effet par date relative à la réforme ; les coefficients antérieurs, qui doivent être nuls, testent les tendances parallèles.',
             'Avec des adoptions échelonnées et des effets hétérogènes, le coefficient du modèle à double effet fixe mélange des comparaisons parfois inappropriées ; des estimateurs récents les évitent.'],
    qcm=[('Dans une étude d’événement, des coefficients significatifs pour les dates antérieures à la réforme signalent :', ['un effet important de la réforme', 'une anticipation ou une différence de tendances', 'des erreurs-types trop grandes', 'un panel non cylindré'], 1,
          'Ils remettent en cause l’hypothèse des tendances parallèles.'),
         ('Avec deux groupes et une seule date de réforme, le coefficient du modèle à double effet fixe est :', ['l’estimateur des doubles différences', 'la comparaison naïve', 'la comparaison avant-après', 'l’estimateur à effets aléatoires'], 0,
          'Les effets individuels et temporels jouent alors le rôle des indicatrices de groupe et de période.'),
         ('Dans l’application sur la peine de prison obligatoire, le coefficient passe de 0,35 dans la comparaison naïve à 0,09 avec le double effet fixe parce que :', ['la mesure a perdu son efficacité', 'les États qui l’adoptent sont ceux qui ont le plus d’accidents', 'les erreurs-types sont groupées', 'la taxe sur la bière est omise'], 1,
          'La comparaison naïve mêle l’effet de la mesure et un biais de sélection, que les effets fixes États éliminent.'),
         ('Les estimateurs de Callaway et Sant’Anna ou de Sun et Abraham évitent de prendre pour contrôles des individus déjà traités.', VF, 0,
          'Ils comparent chaque cohorte aux individus jamais traités ou pas encore traités, puis agrègent ces effets.')])
P_EN['EA.3.4'] = dict(
    retenir=['The two-way fixed effects model generalises difference-in-differences to several groups and several dates; its standard errors are clustered by individual.',
             'The event study estimates one effect per date relative to the reform; the earlier coefficients, which should be zero, test parallel trends.',
             'With staggered adoption and heterogeneous effects, the coefficient of the two-way fixed effects model mixes comparisons that are sometimes inappropriate; recent estimators avoid them.'],
    qcm=[('In an event study, significant coefficients for the dates before the reform signal:', ['a large effect of the reform', 'anticipation or a difference in trends', 'standard errors that are too large', 'an unbalanced panel'], 1,
          'They call the parallel trends assumption into question.'),
         ('With two groups and a single reform date, the coefficient of the two-way fixed effects model is:', ['the difference-in-differences estimator', 'the naive comparison', 'the before-after comparison', 'the random effects estimator'], 0,
          'The individual and time effects then play the role of the group and period indicators.'),
         ('In the application on mandatory jail sentences, the coefficient falls from 0.35 in the naive comparison to 0.09 with two-way fixed effects because:', ['the measure lost its effectiveness', 'the states that adopt it are those with the most accidents', 'the standard errors are clustered', 'the beer tax is omitted'], 1,
          'The naive comparison mixes the effect of the measure with a selection bias, which state fixed effects remove.'),
         ('The estimators of Callaway and Sant’Anna or of Sun and Abraham avoid using already treated individuals as controls.', VF_EN, 0,
          'They compare each cohort with never-treated or not-yet-treated individuals, then aggregate these effects.')])

FIN['EA.3.4'] = [(r"""Une étude d'événement évalue une prime à l'embauche introduite en 2019 dans certaines régions. La référence est l'année 2018, et les coefficients estimés, avec leurs erreurs-types groupées par région entre parenthèses, sont les suivants : \(-0{,}9\) (0,3) pour 2016, \(-0{,}5\) (0,3) pour 2017, puis 0,4 (0,3) pour 2019, 0,8 (0,3) pour 2020 et 1,2 (0,3) pour 2021.

(a) Que disent les coefficients de 2016 et 2017 ? Peut-on interpréter ceux de 2019 à 2021 comme l'effet de la prime ?

(b) Un collègue estime le modèle à double effet fixe avec une seule indicatrice de traitement et obtient un coefficient significatif de 0,8. Qu'en penser ?

(c) Supposons maintenant que les coefficients antérieurs soient nuls, mais que certaines régions adoptent la prime en 2019 et d'autres en 2021, avec un effet qui croît avec le temps. Pourquoi le modèle à double effet fixe pose-t-il alors problème ?""",
                 r"""(a) Les coefficients de 2016 et 2017 sont négatifs et, pour 2016, significatifs : l'écart entre régions traitées et non traitées augmentait déjà avant la prime. Les tendances ne sont pas parallèles. Les coefficients de 2019 à 2021 prolongent la même progression, d'environ 0,4 par an : ils ne peuvent pas être attribués à la prime sans corriger cette tendance préexistante.

(b) Le coefficient unique compare l'après à l'avant en moyenne ; il capte la tendance préexistante autant que l'effet éventuel de la prime. Le résultat n'est pas crédible tant que l'on n'a pas traité la différence de tendances, par exemple en choisissant un groupe de contrôle plus comparable ou en modélisant des tendances propres à chaque groupe, avec prudence.

(c) Le modèle à double effet fixe compare alors aussi les régions qui adoptent la prime en 2021 à celles qui l'ont adoptée en 2019, déjà traitées. Comme l'effet de ces dernières croît encore, l'évolution du groupe de contrôle contient une partie de l'effet du traitement, et l'estimation est biaisée, éventuellement de signe contraire à l'effet. On préfère des estimateurs qui ne comparent chaque cohorte qu'à des régions jamais traitées ou pas encore traitées.""")]
TITRES['EA.3.4'] = ['lire une étude d’événement']
FIN_EN['EA.3.4'] = [(r"""An event study evaluates a hiring bonus introduced in 2019 in some regions. The reference is the year 2018, and the estimated coefficients, with their standard errors clustered by region in brackets, are as follows: \(-0.9\) (0.3) for 2016, \(-0.5\) (0.3) for 2017, then 0.4 (0.3) for 2019, 0.8 (0.3) for 2020 and 1.2 (0.3) for 2021.

(a) What do the 2016 and 2017 coefficients say? Can those of 2019 to 2021 be interpreted as the effect of the bonus?

(b) A colleague estimates the two-way fixed effects model with a single treatment indicator and obtains a significant coefficient of 0.8. What should one think of it?

(c) Suppose now that the earlier coefficients are zero, but that some regions adopt the bonus in 2019 and others in 2021, with an effect that grows over time. Why does the two-way fixed effects model then raise a problem?""",
                    r"""(a) The 2016 and 2017 coefficients are negative and, for 2016, significant: the gap between treated and untreated regions was already increasing before the bonus. The trends are not parallel. The 2019 to 2021 coefficients extend the same progression, of about 0.4 a year: they cannot be attributed to the bonus without correcting for this pre-existing trend.

(b) The single coefficient compares after with before on average; it captures the pre-existing trend as much as any effect of the bonus. The result is not credible as long as the difference in trends has not been dealt with, for instance by choosing a more comparable control group or by modelling group-specific trends, with caution.

(c) The two-way fixed effects model then also compares the regions that adopt the bonus in 2021 with those that adopted it in 2019, which are already treated. Since the effect in the latter is still growing, the change of the control group contains part of the treatment effect, and the estimate is biased, possibly with the opposite sign to the effect. Estimators that compare each cohort only with never-treated or not-yet-treated regions are preferred.""")]
TITRES_EN['EA.3.4'] = ['reading an event study']

# ---------------------------------------------------------------------------- glossaire
GL = [
    ('heterogeneite-inobservee', 'Hétérogénéité inobservée', 'unobserved heterogeneity', ['hétérogénéité inobservée'], 'EA.3.1',
     'Ensemble des caractéristiques propres à chaque individu d’un panel qui influencent la variable expliquée sans être observées. Résumée par un effet individuel, elle biaise les moindres carrés lorsqu’elle est corrélée aux régresseurs.'),
    ('effets-fixes', 'Effets fixes (estimateur à)', 'fixed effects estimator', ['effets fixes', 'effet fixe'], 'EA.3.2',
     'Estimateur des données de panel qui applique les moindres carrés aux écarts de chaque observation à la moyenne de son individu. Il élimine l’effet individuel, même corrélé aux régresseurs, mais ne permet pas d’estimer l’effet des variables constantes dans le temps.'),
    ('effets-aleatoires', 'Effets aléatoires (estimateur à)', 'random effects estimator', ['effets aléatoires'], 'EA.3.2',
     'Estimateur des moindres carrés généralisés des données de panel, qui suppose les effets individuels indépendants des régresseurs. Il est plus précis que l’estimateur à effets fixes sous cette hypothèse, mais biaisé si elle est fausse.'),
    ('test-hausman', 'Test de Hausman', 'Hausman test', ['test de Hausman'], 'EA.3.2',
     'Test qui compare un estimateur convergent sous l’hypothèse nulle et sous l’alternative à un estimateur efficace sous l’hypothèse nulle seulement. En panel, il compare les effets fixes et les effets aléatoires : un rejet conduit à retenir les effets fixes.'),
    ('erreurs-types-groupees', 'Erreurs-types groupées', 'clustered standard errors', ['erreurs-types groupées', 'erreur-type groupée'], 'EA.3.2',
     'Erreurs-types robustes à l’hétéroscédasticité et à toute corrélation entre les perturbations d’un même groupe, par exemple d’un même individu à différentes dates. Elles supposent un grand nombre de groupes.'),
    ('resultats-potentiels', 'Résultats potentiels', 'potential outcomes', ['résultats potentiels'], 'EA.3.3',
     'Cadre d’analyse de la causalité dans lequel chaque individu a un résultat s’il est traité et un résultat s’il ne l’est pas, dont un seul est observé. L’effet du traitement est la différence entre les deux.'),
    ('etude-evenement', 'Étude d’événement', 'event study', ['étude d’événement', 'études d’événement'], 'EA.3.4',
     'Version des doubles différences qui estime un effet pour chaque date relative à la réforme. Les coefficients des dates postérieures décrivent la dynamique de l’effet ; ceux des dates antérieures, qui devraient être nuls, testent les tendances parallèles.'),
]
GL_EN = [
    ('heterogeneite-inobservee', 'Unobserved heterogeneity', 'unobserved heterogeneity', ['unobserved heterogeneity'], 'EA.3.1',
     'Set of characteristics specific to each individual in a panel that influence the dependent variable without being observed. Summarised by an individual effect, it biases least squares when it is correlated with the regressors.'),
    ('effets-fixes', 'Fixed effects (estimator)', 'fixed effects estimator', ['fixed effects', 'fixed effect'], 'EA.3.2',
     'Panel data estimator that applies least squares to the deviations of each observation from its individual’s mean. It removes the individual effect, even when correlated with the regressors, but does not allow the effect of time-invariant variables to be estimated.'),
    ('effets-aleatoires', 'Random effects (estimator)', 'random effects estimator', ['random effects'], 'EA.3.2',
     'Generalised least squares estimator for panel data, which assumes the individual effects independent of the regressors. It is more precise than the fixed effects estimator under this assumption, but biased if it is false.'),
    ('test-hausman', 'Hausman test', 'Hausman test', ['Hausman test'], 'EA.3.2',
     'Test that compares an estimator that is consistent under both the null and the alternative with an estimator that is efficient under the null only. In panel data, it compares fixed and random effects: a rejection leads to keeping fixed effects.'),
    ('erreurs-types-groupees', 'Clustered standard errors', 'clustered standard errors', ['clustered standard errors', 'clustered standard error'], 'EA.3.2',
     'Standard errors that are robust to heteroscedasticity and to any correlation between the disturbances of the same group, for instance of the same individual at different dates. They require a large number of groups.'),
    ('resultats-potentiels', 'Potential outcomes', 'potential outcomes', ['potential outcomes'], 'EA.3.3',
     'Framework for analysing causality in which each individual has one outcome if treated and one if not, only one of which is observed. The treatment effect is the difference between the two.'),
    ('etude-evenement', 'Event study', 'event study', ['event study', 'event studies'], 'EA.3.4',
     'Version of difference-in-differences that estimates one effect for each date relative to the reform. The coefficients of later dates describe the dynamics of the effect; those of earlier dates, which should be zero, test parallel trends.'),
]

# ---------------------------------------------------------------------------- codes Python
# (dans l'ordre des listings R de chaque page ; données Fatalities téléchargées depuis le dépôt Rdatasets)
CHARGER = '''import pandas as pd
import statsmodels.api as sm
fat = sm.datasets.get_rdataset("Fatalities", "AER").data      # données Fatalities (package AER de R)
fat["frate"] = fat["fatal"] / fat["pop"] * 10000              # décès pour 10 000 habitants'''

PY = {
    'EA.3.1': [CHARGER + '''
import statsmodels.formula.api as smf
print(fat["year"].value_counts().sort_index())               # 48 États chaque année : panel cylindré
print(fat[["frate", "beertax"]].describe())
print(smf.ols("frate ~ beertax", data=fat[fat["year"] == 1982]).fit().params)   # coupe de 1982
print(smf.ols("frate ~ beertax", data=fat[fat["year"] == 1988]).fit().params)   # coupe de 1988''',
               '''f82 = fat[fat["year"] == 1982].set_index("state")
f88 = fat[fat["year"] == 1988].set_index("state")             # mêmes États, alignés par leur nom
diff = pd.DataFrame({"dfrate": f88["frate"] - f82["frate"], "dbeertax": f88["beertax"] - f82["beertax"]})
print(smf.ols("dfrate ~ dbeertax", data=diff).fit().summary())   # régression en différences'''],
    'EA.3.2': ['''from linearmodels.panel import PanelOLS, PooledOLS, RandomEffects   # pip install linearmodels
panel = fat.set_index(["state", "year"])                      # individu, puis date
mco = PooledOLS.from_formula("frate ~ 1 + beertax", data=panel).fit()            # moindres carrés empilés
ef = PanelOLS.from_formula("frate ~ beertax + EntityEffects", data=panel).fit(
    cov_type="clustered", cluster_entity=True)                # effets fixes États, erreurs-types groupées
ef2 = PanelOLS.from_formula("frate ~ beertax + EntityEffects + TimeEffects", data=panel).fit(
    cov_type="clustered", cluster_entity=True)                # États et années
ea = RandomEffects.from_formula("frate ~ 1 + beertax", data=panel).fit()          # effets aléatoires
print(ef.summary.tables[1], ef2.summary.tables[1])
print(ea.params["beertax"], ea.theta.iloc[0], ea.variance_decomposition)''',
               '''import numpy as np
from scipy import stats
ef_u = PanelOLS.from_formula("frate ~ beertax + EntityEffects", data=panel).fit()  # erreurs-types usuelles
print(ef_u.f_pooled)                                          # Fisher : effets individuels nuls ?
u = mco.resids.unstack()                                      # résidus empilés, un individu par ligne
N, T = u.shape
lm = N * T / (2 * (T - 1)) * ((u.sum(axis=1) ** 2).sum() / (u ** 2).sum().sum() - 1) ** 2
print("Breusch-Pagan", lm, stats.chi2.sf(lm, 1))              # variance des effets individuels nulle ?
ecart = ef_u.params["beertax"] - ea.params["beertax"]
h = ecart ** 2 / (ef_u.cov.loc["beertax", "beertax"] - ea.cov.loc["beertax", "beertax"])
print("Hausman", h, stats.chi2.sf(h, 1))                      # effets fixes ou effets aléatoires ?'''],
    'EA.3.3': ['''import numpy as np
import pandas as pd
rng = np.random.default_rng(2025)                             # tirages différents de ceux de R
n, annees = 200, np.arange(2018, 2024)
entreprises = pd.DataFrame({"id": np.arange(1, n + 1), "traite": np.repeat([0, 1], n // 2),
                            "a": rng.normal(0, 2, n)})
d = entreprises.merge(pd.DataFrame({"annee": annees}), how="cross")   # une ligne par entreprise et par année
d["apres"] = (d["annee"] >= 2021).astype(int)
d["y"] = (50 + 3 * d["traite"] + d["a"] + (d["annee"] - 2018) + 2 * d["traite"] * d["apres"]
          + rng.normal(0, 1, len(d)))
m = d.groupby(["traite", "apres"])["y"].mean()                # moyennes des quatre cases
print(m)
print("doubles différences :", (m[1, 1] - m[1, 0]) - (m[0, 1] - m[0, 0]))''',
               '''import statsmodels.formula.api as smf
reg = smf.ols("y ~ traite * apres", data=d).fit(cov_type="cluster", cov_kwds={"groups": d["id"]})
print(reg.summary().tables[1])                                # erreurs-types groupées'''],
    'EA.3.4': ['''from linearmodels.panel import PanelOLS
d["rel"] = d["annee"] - 2021                                  # date relative à la réforme
for k in [-3, -2, 0, 1, 2]:
    d["r" + (f"m{-k}" if k < 0 else str(k))] = ((d["traite"] == 1) & (d["rel"] == k)).astype(int)
etude = PanelOLS.from_formula("y ~ rm3 + rm2 + r0 + r1 + r2 + EntityEffects + TimeEffects",
                              data=d.set_index(["id", "annee"])).fit(cov_type="clustered", cluster_entity=True)
print(etude.summary.tables[1])''',
               CHARGER + '''
import statsmodels.formula.api as smf
from linearmodels.panel import PanelOLS
fat = fat.dropna(subset=["jail"])                             # une observation sans information
fat["prison"] = (fat["jail"] == "yes").astype(int)            # peine de prison obligatoire
naif = smf.ols("frate ~ prison", data=fat).fit(cov_type="cluster", cov_kwds={"groups": fat["state"]})
print(naif.params, naif.bse)                                  # comparaison naïve
dfe = PanelOLS.from_formula("frate ~ prison + beertax + EntityEffects + TimeEffects",
                            data=fat.set_index(["state", "year"])).fit(cov_type="clustered", cluster_entity=True)
print(dfe.summary.tables[1])'''],
}
