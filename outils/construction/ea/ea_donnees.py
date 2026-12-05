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

FIN['EA.3.1'] = [(r"""On considère le modèle \(Y_{it}=\alpha_i+bX_{it}+u_{it}\), observé pour \(N\) individus à deux dates seulement, \(t=1\) et \(t=2\).

(a) Écrire la transformation intra-individuelle de \(Y_{i1}\) et de \(Y_{i2}\) en fonction de \(\Delta Y_i:=Y_{i2}-Y_{i1}\).

(b) En déduire que l'estimateur à effets fixes de \(b\) coïncide avec l'estimateur des moindres carrés de la régression de \(\Delta Y_i\) sur \(\Delta X_i\), sans constante.

(c) Dans les données de mortalité routière, la régression en différences entre 1982 et 1988 donne \(-1{,}04\), et l'estimateur à effets fixes sur les sept années \(-0{,}66\). Pourquoi ces deux estimations peuvent-elles différer ?""",
                 r"""(a) La moyenne individuelle vaut \(\overline{\textbf{Y}}_i=(Y_{i1}+Y_{i2})/2\), d'où \(Y_{i1}-\overline{\textbf{Y}}_i=-\Delta Y_i/2\) et \(Y_{i2}-\overline{\textbf{Y}}_i=\Delta Y_i/2\). De même pour \(X\).

(b) L'estimateur à effets fixes vaut :
\[\widehat{b}_{\text{EF}}=\dfrac{\sum_{i=1}^{N}\sum_{t=1}^{2}\left(X_{it}-\overline{\textbf{X}}_i\right)\left(Y_{it}-\overline{\textbf{Y}}_i\right)}{\sum_{i=1}^{N}\sum_{t=1}^{2}\left(X_{it}-\overline{\textbf{X}}_i\right)^2}=\dfrac{\sum_{i=1}^{N}2\times\dfrac{\Delta X_i\Delta Y_i}{4}}{\sum_{i=1}^{N}2\times\dfrac{\Delta X_i^2}{4}}=\dfrac{\sum_{i=1}^{N}\Delta X_i\Delta Y_i}{\sum_{i=1}^{N}\Delta X_i^2}\]
C'est l'estimateur des moindres carrés de la régression de \(\Delta Y_i\) sur \(\Delta X_i\) sans constante.

(c) Avec plus de deux dates, les deux estimateurs diffèrent : les différences premières n'utilisent ici que deux années, l'estimateur à effets fixes les écarts de chaque année à la moyenne de l'État sur les sept années. Ils estiment le même coefficient si le modèle est bien spécifié, mais pondèrent différemment les observations ; un écart important peut aussi signaler un effet qui varie dans le temps ou des erreurs de mesure, auxquelles les différences entre dates éloignées sont moins sensibles.""")]
TITRES['EA.3.1'] = ['différences premières et effets fixes avec deux dates']
FIN_EN['EA.3.1'] = [(r"""Consider the model \(Y_{it}=\alpha_i+bX_{it}+u_{it}\), observed for \(N\) individuals at two dates only, \(t=1\) and \(t=2\).

(a) Write the within transformation of \(Y_{i1}\) and \(Y_{i2}\) as a function of \(\Delta Y_i:=Y_{i2}-Y_{i1}\).

(b) Deduce that the fixed effects estimator of \(b\) coincides with the least squares estimator of the regression of \(\Delta Y_i\) on \(\Delta X_i\), without a constant.

(c) In the road mortality data, the regression in differences between 1982 and 1988 gives \(-1.04\), and the fixed effects estimator over the seven years \(-0.66\). Why can these two estimates differ?""",
                    r"""(a) The individual mean is \(\overline{\textbf{Y}}_i=(Y_{i1}+Y_{i2})/2\), hence \(Y_{i1}-\overline{\textbf{Y}}_i=-\Delta Y_i/2\) and \(Y_{i2}-\overline{\textbf{Y}}_i=\Delta Y_i/2\). Likewise for \(X\).

(b) The fixed effects estimator is:
\[\widehat{b}_{\text{FE}}=\dfrac{\sum_{i=1}^{N}\sum_{t=1}^{2}\left(X_{it}-\overline{\textbf{X}}_i\right)\left(Y_{it}-\overline{\textbf{Y}}_i\right)}{\sum_{i=1}^{N}\sum_{t=1}^{2}\left(X_{it}-\overline{\textbf{X}}_i\right)^2}=\dfrac{\sum_{i=1}^{N}2\times\dfrac{\Delta X_i\Delta Y_i}{4}}{\sum_{i=1}^{N}2\times\dfrac{\Delta X_i^2}{4}}=\dfrac{\sum_{i=1}^{N}\Delta X_i\Delta Y_i}{\sum_{i=1}^{N}\Delta X_i^2}\]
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
          'Puisque \\(\\theta=1-\\sqrt{\\sigma^2_u/(\\sigma^2_u+T\\sigma^2_\\alpha)}\\), l’estimateur se rapproche alors des effets fixes.'),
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
          'Since \\(\\theta=1-\\sqrt{\\sigma^2_u/(\\sigma^2_u+T\\sigma^2_\\alpha)}\\), the estimator then gets closer to fixed effects.'),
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
         ('Dans la régression \\(Y_{it}=b_0+b_1D_i+b_2P_t+\\delta D_iP_t+u_{it}\\), le coefficient \\(b_1\\) mesure :', ['l’effet de la politique', 'l’écart entre groupes avant la réforme', 'l’évolution du groupe de contrôle', 'le biais de sélection après la réforme'], 1,
          r"""On remarque que \(b_2\) mesure l’évolution du groupe de contrôle et \(\delta\) l’effet de la politique."""),
         ('Dans la simulation du cours, la comparaison avant-après du groupe traité surestime l’effet de l’aide parce que :', ['l’aide est mal mesurée', 'elle inclut la tendance commune à toutes les entreprises', 'le groupe de contrôle est trop petit', 'les entreprises traitées sont plus productives au départ'], 1,
          'La productivité progresse d’un point par an pour toutes les entreprises : cette tendance s’ajoute à l’effet de l’aide.')])
P_EN['EA.3.3'] = dict(
    retenir=['The average treatment effect on the treated compares the outcome of the treated with the outcome they would have had without treatment, which is not observed.',
             'The naive comparison of treated and untreated adds a selection bias to this effect.',
             'Difference-in-differences subtracts the change of the control group from that of the treated group; it identifies the effect under the parallel trends assumption.',
             'In a regression, the difference-in-differences estimator is the coefficient of the product of the treatment indicator and the period indicator.'],
    qcm=[('The parallel trends assumption requires the two groups to:', ['have the same mean level before the reform', 'have changed in the same way in the absence of the reform', 'have the same number of individuals', 'be drawn at random'], 1,
          'The levels may differ by a constant amount; only the counterfactual change must be common.'),
         ('In the regression \\(Y_{it}=b_0+b_1D_i+b_2P_t+\\delta D_iP_t+u_{it}\\), the coefficient \\(b_1\\) measures:', ['the effect of the policy', 'the gap between groups before the reform', 'the change of the control group', 'the selection bias after the reform'], 1,
          r"""Note that \(b_2\) measures the change of the control group and \(\delta\) the effect of the policy."""),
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

# ============================================================================ chapitre 4 : méthodes quasi expérimentales
# ---------------------------------------------------------------------------- 4.1
P['EA.4.1'] = dict(
    retenir=['Avec un instrument, l’estimateur des variables instrumentales rapporte l’effet de l’instrument sur le résultat (forme réduite) à son effet sur la variable endogène (première étape).',
             'Une statistique de Fisher de première étape inférieure à 10 signale des instruments faibles ; le test de Sargan vérifie la cohérence de plusieurs instruments, pas l’exogénéité d’un instrument isolé.',
             'Si l’effet varie entre individus, l’estimateur mesure, sous monotonie, l’effet moyen sur les complieurs, ceux dont l’instrument modifie le traitement (LATE).'],
    qcm=[('Une loterie augmente de 0,4 la probabilité de suivre une formation et augmente le salaire moyen de 200 euros. L’estimateur de Wald de l’effet de la formation vaut :', ['80 euros', '200 euros', '500 euros', '0,4 euro'], 2,
          'Il rapporte la forme réduite à la première étape : \\(200/0{,}4=500\\) euros.'),
         ('En première étape, la statistique de Fisher de nullité des coefficients des instruments vaut 4. On en conclut que :', ['les instruments sont exogènes', 'les instruments sont faibles', 'la variable n’est pas endogène', 'le modèle est suridentifié'], 1,
          'Une valeur inférieure à 10 signale des instruments faibles : l’estimateur est imprécis et biaisé vers les moindres carrés.'),
         ('Sous les hypothèses d’Imbens et Angrist, l’estimateur des variables instrumentales mesure :', ['l’effet moyen dans la population', 'l’effet moyen sur les traités', 'l’effet moyen sur les complieurs', 'l’effet sur les non-traités'], 2,
          'Seuls les individus dont l’instrument modifie le traitement contribuent au numérateur et au dénominateur.'),
         ('Un test de Sargan non significatif prouve que les instruments sont exogènes.', VF, 1,
          'Il vérifie seulement que les instruments donnent des estimations cohérentes entre elles : s’ils sont tous biaisés dans le même sens, il ne le détecte pas.')])
P_EN['EA.4.1'] = dict(
    retenir=['With one instrument, the instrumental variables estimator divides the effect of the instrument on the outcome (reduced form) by its effect on the endogenous variable (first stage).',
             'A first-stage F statistic below 10 signals weak instruments; Sargan’s test checks the consistency of several instruments, not the exogeneity of a single instrument.',
             'If the effect varies between individuals, the estimator measures, under monotonicity, the average effect on compliers, those whose treatment is changed by the instrument (LATE).'],
    qcm=[('A lottery increases the probability of taking a training course by 0.4 and increases the mean wage by 200 euros. The Wald estimator of the effect of training is:', ['80 euros', '200 euros', '500 euros', '0.4 euro'], 2,
          'It divides the reduced form by the first stage: \\(200/0.4=500\\) euros.'),
         ('In the first stage, the F statistic for the nullity of the coefficients of the instruments is 4. One concludes that:', ['the instruments are exogenous', 'the instruments are weak', 'the variable is not endogenous', 'the model is overidentified'], 1,
          'A value below 10 signals weak instruments: the estimator is imprecise and biased towards least squares.'),
         ('Under Imbens and Angrist’s assumptions, the instrumental variables estimator measures:', ['the average effect in the population', 'the average effect on the treated', 'the average effect on compliers', 'the effect on the untreated'], 2,
          'Only the individuals whose treatment is changed by the instrument contribute to the numerator and to the denominator.'),
         ('A non-significant Sargan test proves that the instruments are exogenous.', VF_EN, 1,
          'It only checks that the instruments give estimates consistent with each other: if they are all biased in the same direction, it does not detect it.')])
FIN['EA.4.1'] = [(r"""Pour estimer l'effet d'une année d'études sur le salaire, on utilise comme instrument la proximité d'une université dans l'enfance, \(Z_i\in\{0,1\}\). Dans l'échantillon, les individus qui ont grandi près d'une université ont fait en moyenne 13,5 années d'études, contre 12,9 pour les autres ; le logarithme de leur salaire est en moyenne supérieur de 0,072.

(a) Calculer l'estimateur de Wald de l'effet d'une année d'études sur le logarithme du salaire, et l'interpréter.

(b) La régression de la durée des études sur \(Z_i\), avec les variables de contrôle, donne une statistique de Fisher de 15 pour la nullité du coefficient de \(Z_i\). Commenter.

(c) Donner une raison pour laquelle l'exogénéité de l'instrument peut être mise en doute.

(d) À quels individus s'applique l'effet estimé ?""",
                  r"""(a) On a \(\widehat{b}=0{,}072/(13{,}5-12{,}9)=0{,}072/0{,}6=0{,}12\) : une année d'études supplémentaire augmente le salaire d'environ 12 %.

(b) La statistique dépasse 10 : l'instrument n'est pas faible selon la règle de Staiger et Stock, même si la différence de 0,6 année est modeste.

(c) Les familles qui vivent près d'une université peuvent avoir des revenus, un niveau d'éducation ou un accès à l'emploi plus élevés : la proximité affecterait alors le salaire par d'autres canaux que les études, ce qui viole l'exclusion. On contrôle donc par les caractéristiques de la famille et de la région.

(d) Aux complieurs : les individus qui ont fait des études plus longues parce qu'une université était proche, et qui ne les auraient pas faites sinon. L'effet peut différer de celui de l'ensemble de la population.""")]
FIN_EN['EA.4.1'] = [(r"""To estimate the effect of one year of schooling on wages, the proximity of a university during childhood, \(Z_i\in\{0,1\}\), is used as an instrument. In the sample, individuals who grew up near a university completed on average 13.5 years of schooling, against 12.9 for the others; the logarithm of their wage is on average higher by 0.072.

(a) Compute the Wald estimator of the effect of one year of schooling on the logarithm of the wage, and interpret it.

(b) The regression of the length of schooling on \(Z_i\), with the control variables, gives an F statistic of 15 for the nullity of the coefficient of \(Z_i\). Comment.

(c) Give a reason why the exogeneity of the instrument can be questioned.

(d) To which individuals does the estimated effect apply?""",
                     r"""(a) We have \(\widehat{b}=0.072/(13.5-12.9)=0.072/0.6=0.12\): one more year of schooling increases the wage by about 12%.

(b) The statistic exceeds 10: the instrument is not weak according to Staiger and Stock's rule, even if the difference of 0.6 year is modest.

(c) Families living near a university may have higher incomes, education levels or access to employment: proximity would then affect wages through channels other than schooling, which violates the exclusion restriction. One therefore controls for family and regional characteristics.

(d) To compliers: the individuals who studied longer because a university was nearby, and who would not have done so otherwise. The effect may differ from that of the population as a whole.""")]
TITRES['EA.4.1'] = ['estimateur de Wald et proximité d’une université']
TITRES_EN['EA.4.1'] = ['Wald estimator and proximity of a university']

# ---------------------------------------------------------------------------- 4.2
P['EA.4.2'] = dict(
    retenir=['Dans une régression sur discontinuité nette, le traitement est attribué au-dessus d’un seuil du score ; le saut de l’espérance du résultat au seuil identifie l’effet au seuil.',
             'L’hypothèse clef est la continuité des résultats potentiels au seuil ; elle échoue si les individus manipulent leur score, ce que l’on teste par la densité du score au seuil.',
             'On estime l’effet par des régressions linéaires locales de chaque côté du seuil, pour plusieurs fenêtres ; les polynômes globaux de degré élevé sont à éviter.'],
    qcm=[('Une aide est attribuée aux communes de moins de 3 500 habitants. L’effet estimé par discontinuité concerne :', ['toutes les communes', 'les communes proches de 3 500 habitants', 'les grandes villes', 'les communes non aidées'], 1,
          'L’identification repose sur la comparaison au voisinage immédiat du seuil.'),
         ('Une forte concentration de communes juste en dessous de 3 500 habitants suggère :', ['un effet important de l’aide', 'une manipulation du score', 'un plan flou', 'une fenêtre trop large'], 1,
          'Si les communes ajustent leur population déclarée pour obtenir l’aide, celles situées juste en dessous du seuil ne sont plus comparables aux autres.'),
         ('Élargir la fenêtre d’une régression locale :', ['réduit la variance et peut augmenter le biais', 'réduit le biais et la variance', 'augmente la variance', 'ne change rien'], 0,
          'Plus d’observations réduisent la variance, mais la relation est supposée linéaire sur un intervalle plus large.'),
         ('Dans un plan flou, on divise le saut du résultat au seuil par le saut de la probabilité d’être traité.', VF, 0,
          'C’est l’estimateur de Wald, avec l’indicatrice du dépassement du seuil comme instrument.')])
P_EN['EA.4.2'] = dict(
    retenir=['In a sharp regression discontinuity design, treatment is assigned above a threshold of the score; the jump of the expectation of the outcome at the threshold identifies the effect at the threshold.',
             'The key assumption is the continuity of potential outcomes at the threshold; it fails if individuals manipulate their score, which is tested by the density of the score at the threshold.',
             'The effect is estimated by local linear regressions on each side of the threshold, for several bandwidths; high-order global polynomials are to be avoided.'],
    qcm=[('A grant is given to municipalities with fewer than 3,500 inhabitants. The effect estimated by discontinuity concerns:', ['all municipalities', 'municipalities close to 3,500 inhabitants', 'large cities', 'municipalities that receive no grant'], 1,
          'Identification relies on the comparison in the immediate neighbourhood of the threshold.'),
         ('A strong concentration of municipalities just below 3,500 inhabitants suggests:', ['a large effect of the grant', 'manipulation of the score', 'a fuzzy design', 'a bandwidth that is too wide'], 1,
          'If municipalities adjust their declared population to obtain the grant, those just below the threshold are no longer comparable to the others.'),
         ('Widening the bandwidth of a local regression:', ['reduces the variance and may increase the bias', 'reduces bias and variance', 'increases the variance', 'changes nothing'], 0,
          'More observations reduce the variance, but the relationship is assumed linear over a wider interval.'),
         ('In a fuzzy design, the jump of the outcome at the threshold is divided by the jump of the probability of being treated.', VF_EN, 0,
          'This is the Wald estimator, with the indicator of crossing the threshold as the instrument.')])
FIN['EA.4.2'] = [(r"""Une bourse est attribuée aux étudiants dont la note au baccalauréat atteint 14. Juste au-dessous du seuil, 10 % des étudiants obtiennent leur licence en trois ans ; juste au-dessus, 25 %. Mais certains étudiants au-dessus du seuil ne demandent pas la bourse : la part des boursiers passe de 0 % juste au-dessous du seuil à 60 % juste au-dessus.

(a) Le plan est-il net ou flou ? Justifier.

(b) Estimer l'effet de la bourse sur la probabilité d'obtenir la licence en trois ans, et préciser à quels étudiants il s'applique.

(c) Quel serait l'effet estimé si l'on divisait par erreur par 1 au lieu de 0,6 ? Comment l'interpréter ?

(d) Les correcteurs savent que 14 donne droit à la bourse. Quel problème cela peut-il poser, et comment le détecter ?""",
                  r"""(a) Le plan est flou : franchir le seuil ne rend pas le traitement certain, il fait passer la probabilité d'être boursier de 0 à 0,6.

(b) L'estimateur de Wald vaut \((0{,}25-0{,}10)/(0{,}6-0)=0{,}25\) : la bourse augmente de 25 points la probabilité d'obtenir la licence en trois ans, pour les étudiants proches du seuil qui demandent la bourse lorsqu'ils y ont droit (les complieurs).

(c) On obtiendrait 0,15 : c'est l'effet du droit à la bourse, et non de la bourse elle-même (l'effet de l'intention de traiter), dilué par les 40 % d'ayants droit qui ne la demandent pas.

(d) Les correcteurs pourraient remonter à 14 les copies notées 13,5, ce qui fausserait la comparaison : les étudiants juste au-dessus du seuil ne seraient plus comparables à ceux juste au-dessous. On le détecte par un excès d'étudiants juste au-dessus du seuil dans l'histogramme des notes (test de McCrary), et par des discontinuités des caractéristiques observées au seuil.""")]
FIN_EN['EA.4.2'] = [(r"""A grant is given to students whose baccalauréat mark reaches 14. Just below the threshold, 10% of students obtain their bachelor's degree in three years; just above, 25%. But some students above the threshold do not apply for the grant: the share of grant holders goes from 0% just below the threshold to 60% just above.

(a) Is the design sharp or fuzzy? Justify.

(b) Estimate the effect of the grant on the probability of obtaining the degree in three years, and specify to which students it applies.

(c) What would the estimated effect be if one mistakenly divided by 1 instead of 0.6? How should it be interpreted?

(d) The examiners know that 14 entitles to the grant. What problem can this cause, and how can it be detected?""",
                     r"""(a) The design is fuzzy: crossing the threshold does not make treatment certain, it raises the probability of holding the grant from 0 to 0.6.

(b) The Wald estimator is \((0.25-0.10)/(0.6-0)=0.25\): the grant increases the probability of obtaining the degree in three years by 25 points, for students close to the threshold who apply for the grant when entitled to it (the compliers).

(c) One would obtain 0.15: this is the effect of entitlement to the grant, not of the grant itself (the intention-to-treat effect), diluted by the 40% of entitled students who do not apply.

(d) Examiners could raise to 14 papers marked 13.5, which would distort the comparison: students just above the threshold would no longer be comparable to those just below. This is detected by an excess of students just above the threshold in the histogram of marks (McCrary's test), and by discontinuities in observed characteristics at the threshold.""")]
TITRES['EA.4.2'] = ['discontinuité floue et bourse d’études']
TITRES_EN['EA.4.2'] = ['fuzzy discontinuity and study grant']

# ---------------------------------------------------------------------------- 4.3
P['EA.4.3'] = dict(
    retenir=['L’appariement suppose l’indépendance conditionnelle du résultat sans traitement et du traitement, sachant les caractéristiques observées, et un support commun.',
             'D’après Rosenbaum et Rubin, il suffit alors d’apparier sur le score de propension \\(p(\\textbf{x})=\\P(D=1\\,|\\,\\textbf{x})\\), estimé en général par une régression logistique.',
             'On vérifie l’équilibre des caractéristiques après appariement ; l’appariement ne corrige jamais les différences inobservées.'],
    qcm=[('Le score de propension d’un individu est :', ['son résultat prédit', 'sa probabilité d’être traité sachant ses caractéristiques', 'l’effet du traitement sur lui', 'son rang dans l’échantillon'], 1,
          'C’est \\(p(\\textbf{x}_i)=\\P(D_i=1\\,|\\,\\textbf{x}_i)\\).'),
         ('Un bénéficiaire a un score de propension de 0,98, et aucun non-bénéficiaire n’a un score supérieur à 0,8. Quelle hypothèse est en cause ?', ['L’indépendance conditionnelle', 'Le support commun', 'La monotonie', 'Les tendances parallèles'], 1,
          'Aucun non-bénéficiaire comparable n’existe : on l’écarte de l’analyse ou l’on restreint l’effet estimé au support commun.'),
         ('Après appariement, la différence standardisée d’une caractéristique vaut 0,05. On en conclut que :', ['l’appariement a échoué', 'les deux groupes sont équilibrés sur cette caractéristique', 'l’effet est nul', 'le score est mal estimé'], 1,
          'Une différence standardisée inférieure à 0,1 en valeur absolue est jugée satisfaisante.'),
         ('Un appariement parfaitement équilibré sur les caractéristiques observées garantit l’absence de biais.', VF, 1,
          'Un facteur inobservé, comme la motivation, peut encore différer entre les groupes.')])
P_EN['EA.4.3'] = dict(
    retenir=['Matching assumes the conditional independence of the outcome without treatment and of treatment, given the observed characteristics, and a common support.',
             'According to Rosenbaum and Rubin, it is then enough to match on the propensity score \\(p(\\textbf{x})=\\P(D=1\\,|\\,\\textbf{x})\\), generally estimated by a logistic regression.',
             'The balance of the characteristics after matching is checked; matching never corrects unobserved differences.'],
    qcm=[('The propensity score of an individual is:', ['their predicted outcome', 'their probability of being treated given their characteristics', 'the effect of treatment on them', 'their rank in the sample'], 1,
          'It is \\(p(\\textbf{x}_i)=\\P(D_i=1\\,|\\,\\textbf{x}_i)\\).'),
         ('A beneficiary has a propensity score of 0.98, and no non-beneficiary has a score above 0.8. Which assumption is at stake?', ['Conditional independence', 'Common support', 'Monotonicity', 'Parallel trends'], 1,
          'No comparable non-beneficiary exists: the beneficiary is excluded from the analysis or the estimated effect is restricted to the common support.'),
         ('After matching, the standardised difference of a characteristic is 0.05. One concludes that:', ['matching has failed', 'the two groups are balanced on this characteristic', 'the effect is zero', 'the score is poorly estimated'], 1,
          'A standardised difference below 0.1 in absolute value is considered satisfactory.'),
         ('A matching perfectly balanced on the observed characteristics guarantees the absence of bias.', VF_EN, 1,
          'An unobserved factor, such as motivation, may still differ between the groups.')])
FIN['EA.4.3'] = [(r"""On évalue un programme de formation. Trois bénéficiaires ont des scores de propension de 0,60, 0,45 et 0,30 et des revenus après le programme de 1 500, 1 300 et 1 200 euros. Cinq non-bénéficiaires ont des scores de 0,58, 0,40, 0,32, 0,15 et 0,05, et des revenus de 1 350, 1 250, 1 100, 1 000 et 900 euros.

(a) Calculer la différence naïve entre le revenu moyen des bénéficiaires et celui des non-bénéficiaires.

(b) Apparier chaque bénéficiaire au non-bénéficiaire de score le plus proche, et estimer l'effet moyen sur les traités.

(c) Pourquoi la différence naïve est-elle plus élevée ? Quelle hypothèse justifie l'estimation de la question (b) ?

(d) Deux non-bénéficiaires n'ont servi de témoin à personne. Est-ce un problème ?""",
                  r"""(a) Le revenu moyen des bénéficiaires vaut \((1\,500+1\,300+1\,200)/3\approx 1\,333\) euros, celui des non-bénéficiaires \((1\,350+1\,250+1\,100+1\,000+900)/5=1\,120\) euros : la différence naïve vaut environ 213 euros.

(b) Les témoins sont les non-bénéficiaires de scores 0,58, 0,40 et 0,32, de revenus 1 350, 1 250 et 1 100 euros. Les écarts valent 150, 50 et 100 euros, d'où un effet moyen sur les traités de 100 euros.

(c) Les non-bénéficiaires de faible score, aux revenus faibles, ressemblent peu aux bénéficiaires : la comparaison naïve attribue au programme une partie de l'écart dû aux caractéristiques. L'estimation (b) suppose que, à score égal, le revenu sans programme ne dépend pas de la participation (indépendance conditionnelle).

(d) Non : ces individus, de scores 0,15 et 0,05, ne ressemblent à aucun bénéficiaire. Les écarter est précisément ce qui corrige la comparaison ; on perd seulement un peu de précision.""")]
FIN_EN['EA.4.3'] = [(r"""A training programme is evaluated. Three beneficiaries have propensity scores of 0.60, 0.45 and 0.30 and post-programme incomes of 1,500, 1,300 and 1,200 euros. Five non-beneficiaries have scores of 0.58, 0.40, 0.32, 0.15 and 0.05, and incomes of 1,350, 1,250, 1,100, 1,000 and 900 euros.

(a) Compute the naive difference between the mean income of beneficiaries and that of non-beneficiaries.

(b) Match each beneficiary with the non-beneficiary with the closest score, and estimate the average effect on the treated.

(c) Why is the naive difference higher? Which assumption justifies the estimate of question (b)?

(d) Two non-beneficiaries served as a control for nobody. Is this a problem?""",
                     r"""(a) The mean income of beneficiaries is \((1,500+1,300+1,200)/3\approx 1,333\) euros, that of non-beneficiaries \((1,350+1,250+1,100+1,000+900)/5=1,120\) euros: the naive difference is about 213 euros.

(b) The controls are the non-beneficiaries with scores 0.58, 0.40 and 0.32, with incomes of 1,350, 1,250 and 1,100 euros. The gaps are 150, 50 and 100 euros, hence an average effect on the treated of 100 euros.

(c) The non-beneficiaries with low scores and low incomes bear little resemblance to the beneficiaries: the naive comparison attributes to the programme part of the gap due to characteristics. Estimate (b) assumes that, at equal score, income without the programme does not depend on participation (conditional independence).

(d) No: these individuals, with scores 0.15 and 0.05, resemble no beneficiary. Discarding them is precisely what corrects the comparison; only a little precision is lost.""")]
TITRES['EA.4.3'] = ['apparier sur le score de propension à la main']
TITRES_EN['EA.4.3'] = ['matching on the propensity score by hand']

# ---------------------------------------------------------------------------- 4.4
P['EA.4.4'] = dict(
    retenir=['Le contrôle synthétique estime l’effet d’une politique sur une seule unité en la comparant à une moyenne pondérée d’unités témoins, aux poids positifs et de somme 1, qui reproduit sa trajectoire avant la politique.',
             'Dans un modèle à facteur, il est sans biais si les poids reproduisent l’exposition de l’unité traitée au facteur, alors que les doubles différences sont biaisées dès que l’effet du facteur varie dans le temps.',
             'L’inférence repose sur des placebos : la probabilité critique est le rang de l’unité traitée divisé par le nombre d’unités.'],
    qcm=[('Les poids d’un contrôle synthétique sont :', ['quelconques', 'positifs et de somme 1', 'égaux', 'estimés par les moindres carrés sans contrainte'], 1,
          'Les contraintes interdisent l’extrapolation : l’unité synthétique est une moyenne d’unités existantes.'),
         ('Les doubles différences avec la moyenne des témoins correspondent à un contrôle synthétique :', ['aux poids égaux', 'aux poids nuls', 'à un seul témoin', 'aux poids négatifs'], 0,
          'Chaque témoin reçoit alors le poids \\(1/J\\).'),
         ('Avec 30 unités, l’unité traitée a le plus grand rapport des écarts après et avant la politique. La probabilité critique du test par placebo vaut :', ['1/30', '1/2', '29/30', '0,05'], 0,
          'Elle vaut le rang divisé par le nombre d’unités, \\(1/30\\approx 0{,}033\\).'),
         ('Une unité traitée dont le résultat dépasse celui de toutes les unités témoins avant la politique est bien reproduite par un contrôle synthétique.', VF, 1,
          'Une moyenne d’unités dont le résultat est plus faible ne peut pas atteindre son niveau : elle est hors de l’enveloppe des témoins.')])
P_EN['EA.4.4'] = dict(
    retenir=['The synthetic control estimates the effect of a policy on a single unit by comparing it with a weighted average of control units, with positive weights summing to 1, which reproduces its trajectory before the policy.',
             'In a factor model, it is unbiased if the weights reproduce the exposure of the treated unit to the factor, whereas difference-in-differences is biased as soon as the effect of the factor varies over time.',
             'Inference relies on placebos: the p-value is the rank of the treated unit divided by the number of units.'],
    qcm=[('The weights of a synthetic control are:', ['arbitrary', 'positive and summing to 1', 'equal', 'estimated by unconstrained least squares'], 1,
          'The constraints rule out extrapolation: the synthetic unit is an average of existing units.'),
         ('Difference-in-differences with the mean of the controls corresponds to a synthetic control:', ['with equal weights', 'with zero weights', 'with a single control', 'with negative weights'], 0,
          'Each control then receives the weight \\(1/J\\).'),
         ('With 30 units, the treated unit has the largest ratio of gaps after and before the policy. The p-value of the placebo test is:', ['1/30', '1/2', '29/30', '0.05'], 0,
          'It is the rank divided by the number of units, \\(1/30\\approx 0.033\\).'),
         ('A treated unit whose outcome exceeds that of all control units before the policy is well reproduced by a synthetic control.', VF_EN, 1,
          'An average of units with lower outcomes cannot reach its level: it lies outside the hull of the controls.')])
FIN['EA.4.4'] = [(r"""Une région adopte une politique en 2020. Avant 2020, son taux d'emploi a valu 60, 62 et 64 % en 2017, 2018 et 2019. Deux régions témoins ont eu 56, 57 et 58 % pour la région A, et 66, 69,5 et 73 % pour la région B. En 2021, les taux valent 64 % dans la région traitée, 60 % dans la région A et 80 % dans la région B.

(a) Trouver les poids \(w_A\) et \(w_B=1-w_A\) qui reproduisent exactement la région traitée de 2017 à 2019.

(b) En déduire l'effet de la politique en 2021.

(c) Calculer l'effet estimé par les doubles différences, en comparant 2021 à la moyenne de 2017 à 2019 et en prenant la moyenne simple des deux régions témoins. Expliquer l'écart avec (b).""",
                  r"""(a) En 2017, \(56w_A+66(1-w_A)=60\) donne \(w_A=0{,}6\) et \(w_B=0{,}4\). On vérifie : \(0{,}6\times 57+0{,}4\times 69{,}5=62\) et \(0{,}6\times 58+0{,}4\times 73=64\).

(b) La région synthétique vaut \(0{,}6\times 60+0{,}4\times 80=68\) % en 2021 ; l'effet estimé est \(64-68=-4\) points.

(c) La région traitée passe de 62 % en moyenne à 64 %, soit \(+2\) points ; la moyenne des témoins passe de \((57+69{,}5)/2=63{,}25\) à \((60+80)/2=70\), soit \(+6{,}75\) points. Les doubles différences donnent \(2-6{,}75=-4{,}75\) points. Elles supposent que, sans la politique, la région traitée aurait suivi la tendance moyenne des témoins, \(+2{,}25\) points par an, alors qu'elle progressait de 2 points par an, comme la combinaison \(0{,}6A+0{,}4B\) : les doubles différences surestiment ici l'effet de la politique.""")]
FIN_EN['EA.4.4'] = [(r"""A region adopts a policy in 2020. Before 2020, its employment rate was 60, 62 and 64% in 2017, 2018 and 2019. Two control regions had 56, 57 and 58% for region A, and 66, 69.5 and 73% for region B. In 2021, the rates are 64% in the treated region, 60% in region A and 80% in region B.

(a) Find the weights \(w_A\) and \(w_B=1-w_A\) that exactly reproduce the treated region from 2017 to 2019.

(b) Deduce the effect of the policy in 2021.

(c) Compute the effect estimated by difference-in-differences, comparing 2021 with the mean of 2017 to 2019 and taking the simple mean of the two control regions. Explain the gap with (b).""",
                     r"""(a) In 2017, \(56w_A+66(1-w_A)=60\) gives \(w_A=0.6\) and \(w_B=0.4\). Check: \(0.6\times 57+0.4\times 69.5=62\) and \(0.6\times 58+0.4\times 73=64\).

(b) The synthetic region is \(0.6\times 60+0.4\times 80=68\)% in 2021; the estimated effect is \(64-68=-4\) points.

(c) The treated region goes from 62% on average to 64%, that is \(+2\) points; the mean of the controls goes from \((57+69.5)/2=63.25\) to \((60+80)/2=70\), that is \(+6.75\) points. Difference-in-differences gives \(2-6.75=-4.75\) points. It assumes that, without the policy, the treated region would have followed the mean trend of the controls, \(+2.25\) points per year, whereas it was progressing by 2 points per year, like the combination \(0.6A+0.4B\): difference-in-differences overstates the effect of the policy here.""")]
TITRES['EA.4.4'] = ['construire un contrôle synthétique à deux régions']
TITRES_EN['EA.4.4'] = ['building a synthetic control with two regions']

GL += [
    ('effet-local-traitement', 'Effet local moyen du traitement', 'local average treatment effect', ['effet local moyen du traitement', 'complieurs'], 'EA.4.1',
     'Effet moyen du traitement sur les complieurs, individus dont l’instrument modifie le traitement. C’est ce que mesure l’estimateur des variables instrumentales lorsque l’effet varie entre individus, sous une hypothèse de monotonie.'),
    ('instrument-faible', 'Instrument faible', 'weak instrument', ['instruments faibles', 'instrument faible'], 'EA.4.1',
     'Instrument peu corrélé avec la variable endogène. L’estimateur des variables instrumentales est alors imprécis et biaisé vers les moindres carrés ; une statistique de Fisher de première étape inférieure à 10 en est le signe.'),
    ('regression-discontinuite', 'Régression sur discontinuité', 'regression discontinuity design', ['régression sur discontinuité'], 'EA.4.2',
     'Méthode d’évaluation qui compare les individus situés juste au-dessus et juste au-dessous d’un seuil d’attribution d’un traitement, défini sur une variable de score.'),
    ('score-propension', 'Score de propension', 'propensity score', ['score de propension'], 'EA.4.3',
     'Probabilité d’être traité sachant les caractéristiques observées. Sous indépendance conditionnelle, apparier sur ce seul nombre suffit à comparer des individus semblables.'),
    ('controle-synthetique', 'Contrôle synthétique', 'synthetic control', ['contrôle synthétique'], 'EA.4.4',
     'Méthode qui estime l’effet d’une politique sur une seule unité en la comparant à une moyenne pondérée d’unités témoins, aux poids positifs et de somme 1, qui reproduit sa trajectoire avant la politique.'),
]
GL_EN += [
    ('effet-local-traitement', 'Local average treatment effect', 'local average treatment effect', ['local average treatment effect', 'compliers'], 'EA.4.1',
     'Average effect of treatment on compliers, the individuals whose treatment is changed by the instrument. This is what the instrumental variables estimator measures when the effect varies between individuals, under a monotonicity assumption.'),
    ('instrument-faible', 'Weak instrument', 'weak instrument', ['weak instruments', 'weak instrument'], 'EA.4.1',
     'Instrument weakly correlated with the endogenous variable. The instrumental variables estimator is then imprecise and biased towards least squares; a first-stage F statistic below 10 is the sign of it.'),
    ('regression-discontinuite', 'Regression discontinuity design', 'regression discontinuity design', ['regression discontinuity'], 'EA.4.2',
     'Evaluation method that compares the individuals just above and just below a threshold for assigning a treatment, defined on a score variable.'),
    ('score-propension', 'Propensity score', 'propensity score', ['propensity score'], 'EA.4.3',
     'Probability of being treated given the observed characteristics. Under conditional independence, matching on this single number is enough to compare similar individuals.'),
    ('controle-synthetique', 'Synthetic control', 'synthetic control', ['synthetic control'], 'EA.4.4',
     'Method that estimates the effect of a policy on a single unit by comparing it with a weighted average of control units, with positive weights summing to 1, which reproduces its trajectory before the policy.'),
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
PY['EA.4.1'] = ['import numpy as np\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\nfrom linearmodels.iv import IV2SLS\ncig = sm.datasets.get_rdataset("CigarettesSW", "AER").data\nc95 = cig[cig["year"] == 1995].copy()\nc95["lprice"] = np.log(c95["price"] / c95["cpi"])  # Logarithme du prix réel du paquet\nc95["lincome"] = np.log(c95["income"] / c95["population"] / c95["cpi"])  # Logarithme du revenu réel par habitant\nc95["lpacks"] = np.log(c95["packs"])\nc95["salestax"] = (c95["taxs"] - c95["tax"]) / c95["cpi"]  # Taxe générale sur les ventes, en termes réels\nc95["cigtax"] = c95["tax"] / c95["cpi"]  # Taxe spécifique sur les cigarettes, en termes réels\nprint(smf.ols("lpacks ~ lprice + lincome", data=c95).fit().params.round(3))\netape1 = smf.ols("lprice ~ salestax + cigtax + lincome", data=c95).fit(cov_type="HC0")  # Première étape\nprint(etape1.f_test("salestax = 0, cigtax = 0"))  # Force des instruments\ndmc = IV2SLS.from_formula("lpacks ~ 1 + lincome + [lprice ~ salestax + cigtax]", data=c95).fit(cov_type="robust")\nprint(dmc.summary)  # Doubles moindres carrés\nprint(dmc.sargan, dmc.wu_hausman())  # Tests de Sargan et de Wu-Hausman']
PY['EA.4.2'] = ['import numpy as np\nimport pandas as pd\nimport statsmodels.formula.api as smf\nrng = np.random.default_rng(2)  # Tirages différents de ceux de R : estimations proches, pas identiques\nn = 1000\nnote = rng.uniform(4, 16, n)  # Note à l\'examen (variable de score), seuil à 10\nbourse = (note >= 10).astype(int)  # Bourse attribuée au-dessus du seuil : discontinuité nette\ny = 6 + 0.3 * (note - 10) + 0.02 * (note - 10) ** 3 + 1 * bourse + rng.normal(0, 1.5, n)  # Effet simulé : 1 point\nd = pd.DataFrame({"y": y, "x": note - 10, "bourse": bourse})\nprint(d.y[d.bourse == 1].mean() - d.y[d.bourse == 0].mean())  # Comparaison naïve\nfor h in [1, 2, 3, 4, 6]:  # Estimation locale pour plusieurs fenêtres\n    w = np.maximum(0, 1 - np.abs(d.x) / h)  # Noyau triangulaire de fenêtre h\n    m = smf.wls("y ~ bourse * x", data=d[w > 0], weights=w[w > 0]).fit(cov_type="HC1")\n    print(h, round(m.params["bourse"], 3), round(m.bse["bourse"], 3), int((w > 0).sum()))\nprint(smf.ols("y ~ bourse + x", data=d).fit().params["bourse"])  # Droite commune sur tout l\'échantillon']
PY['EA.4.3'] = ['import numpy as np\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\nlalonde = sm.datasets.get_rdataset("lalonde", "MatchIt").data\nprint(lalonde.groupby("treat")[["age", "educ", "married", "nodegree", "re74", "re75"]].mean())  # Moyennes avant appariement\nprint(lalonde.re78[lalonde.treat == 1].mean() - lalonde.re78[lalonde.treat == 0].mean())  # Différence naïve\nx = "age + educ + C(race) + married + nodegree + re74 + re75"\nprint(smf.ols("re78 ~ treat + " + x, data=lalonde).fit().params["treat"])  # Régression\nlalonde["ps"] = smf.logit("treat ~ " + x, data=lalonde).fit(disp=0).predict()  # Score de propension\ntraites, temoins = lalonde[lalonde.treat == 1], lalonde[lalonde.treat == 0]\nproche = np.abs(traites.ps.to_numpy()[:, None] - temoins.ps.to_numpy()[None, :]).argmin(axis=1)  # Plus proche voisin, avec remise\napparies = temoins.iloc[proche]\nprint((traites.re78.to_numpy() - apparies.re78.to_numpy()).mean())  # Effet moyen sur les traités\nfor v in ["age", "educ", "married", "nodegree", "re74", "re75"]:  # Différences standardisées après appariement\n    print(v, round((traites[v].mean() - apparies[v].mean()) / traites[v].std(), 3))']
PY['EA.4.4'] = ['import numpy as np\nfrom scipy.optimize import minimize\nrng = np.random.default_rng(3)  # Tirages différents de ceux de R : estimations proches, pas identiques\nJ, T0, T = 20, 15, 20  # 1 région traitée, 20 régions témoins, 15 années avant la politique, 5 après\nmu = rng.uniform(0, 2, J + 1)\nmu[0] = 1.9  # La région traitée est très exposée au facteur\nlam = np.linspace(0.5, 3, T)  # Effet du facteur, croissant dans le temps\ndelta = 10 + 0.2 * np.arange(1, T + 1)  # Tendance commune\nY = delta[:, None] + np.outer(lam, mu) + rng.normal(0, 0.2, (T, J + 1))\nY[T0:, 0] -= 1.5  # Effet simulé de la politique : -1,5 à partir de l\'année 16\ndef poids(y1, Y0):  # Poids positifs, de somme 1, qui reproduisent y1 avant la politique\n    k = Y0.shape[1]\n    res = minimize(lambda w: np.sum((y1 - Y0 @ w) ** 2), np.full(k, 1 / k), method="SLSQP",\n                   bounds=[(0, 1)] * k, constraints={"type": "eq", "fun": lambda w: w.sum() - 1})\n    return res.x\nw = poids(Y[:T0, 0], Y[:T0, 1:])\nprint({j + 2: round(p, 3) for j, p in enumerate(w) if p > 0.01})  # Régions qui composent la région synthétique\necart = Y[:, 0] - Y[:, 1:] @ w\nprint(np.sqrt(np.mean(ecart[:T0] ** 2)), ecart[T0:].mean())  # Ajustement avant et effet estimé\nprint((Y[T0:, 0].mean() - Y[:T0, 0].mean()) - (Y[T0:, 1:].mean() - Y[:T0, 1:].mean()))  # Doubles différences\nrapport = []\nfor j in range(J + 1):  # Placebos : chaque région traitée à tour de rôle\n    autres = [k for k in range(J + 1) if k != j]\n    e = Y[:, j] - Y[:, autres] @ poids(Y[:T0, j], Y[:T0, autres])\n    rapport.append(np.sqrt(np.mean(e[T0:] ** 2)) / np.sqrt(np.mean(e[:T0] ** 2)))\nprint(1 + sum(r > rapport[0] for r in rapport))  # Rang de la région traitée parmi les 21 régions']
