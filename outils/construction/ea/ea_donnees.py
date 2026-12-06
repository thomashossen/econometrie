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

# ============================================================================ décembre 2026
# Chapitres 3 et 4 développés et découpés en pages (eclatements.ENFANTS) : les données de chaque section sont
# réparties entre ses pages, et complétées pour que chaque page ait ses points à retenir et ses questions.
# PLAN : section -> rubrique -> page d'arrivée de chaque élément, dans l'ordre (le même en anglais).
PLAN = {
    'EA.3.1': dict(retenir=['EA.3.1p1', 'EA.3.1p2', 'EA.3.1p2'], qcm=['EA.3.1p1', 'EA.3.1p3', 'EA.3.1p2'], fin=['EA.3.2p1']),
    'EA.3.2': dict(retenir=['EA.3.2p1', 'EA.3.2p2', 'EA.3.2p3', 'EA.3.2p3'], qcm=['EA.3.2p1', 'EA.3.2p2', 'EA.3.2p3', 'EA.3.2p3'],
                   fin=['EA.3.2p3']),
    'EA.3.3': dict(retenir=['EA.3.3p1', 'EA.3.3p1', 'EA.3.3p2', 'EA.3.3p2'], qcm=['EA.3.3p2', 'EA.3.3p2', 'EA.3.3p3'], fin=['EA.3.3p2']),
    'EA.3.4': dict(retenir=['EA.3.4p1', 'EA.3.4p2', 'EA.3.4p3'], qcm=['EA.3.4p2', 'EA.3.4p1', 'EA.3.4p3', 'EA.3.4p3'], fin=['EA.3.4p2']),
    'EA.4.1': dict(retenir=['EA.4.1p1', 'EA.4.1p2', 'EA.4.1p3'], qcm=['EA.4.1p1', 'EA.4.1p2', 'EA.4.1p3', 'EA.4.1p2'], fin=['EA.4.1p1']),
    'EA.4.2': dict(retenir=['EA.4.2p1', 'EA.4.2p1', 'EA.4.2p2'], qcm=['EA.4.2p1', 'EA.4.2p1', 'EA.4.2p2', 'EA.4.2p1'], fin=['EA.4.2p1']),
    'EA.4.3': dict(retenir=['EA.4.3p1', 'EA.4.3p1', 'EA.4.3p2'], qcm=['EA.4.3p1', 'EA.4.3p1', 'EA.4.3p2', 'EA.4.3p2'], fin=['EA.4.3p2']),
    'EA.4.4': dict(retenir=['EA.4.4p1', 'EA.4.4p1', 'EA.4.4p2'], qcm=['EA.4.4p1', 'EA.4.4p1', 'EA.4.4p2', 'EA.4.4p1'], fin=['EA.4.4p1']),
}


def _repartir(P_, FIN_, TITRES_):
    for sec, plan in PLAN.items():
        d = P_.pop(sec)
        for cle in ('retenir', 'qcm'):
            assert len(plan[cle]) == len(d[cle]), (sec, cle)
            for x, page in zip(d[cle], plan[cle]):
                P_.setdefault(page, dict(retenir=[], qcm=[]))[cle].append(x)
        f, t = FIN_.pop(sec), TITRES_.pop(sec)
        for x, y, page in zip(f, t, plan['fin']):
            FIN_.setdefault(page, []).append(x)
            TITRES_.setdefault(page, []).append(y)


_repartir(P, FIN, TITRES)
_repartir(P_EN, FIN_EN, TITRES_EN)


def _en(x):
    """Version anglaise : virgule décimale des formules remplacée par le point."""
    import re
    if isinstance(x, str):
        return re.sub(r'(\d)\{,\}(\d)', r'\1.\2', x)
    if isinstance(x, (list, tuple)):
        return type(x)(_en(y) for y in x)
    return x


def _ajouter(page, retenir=(), qcm=(), retenir_en=(), qcm_en=(), fin=None, fin_en=None, titre=None, titre_en=None):
    assert len(retenir) == len(retenir_en) and len(qcm) == len(qcm_en)
    retenir_en, qcm_en, fin_en = _en(list(retenir_en)), _en(list(qcm_en)), _en(fin_en)
    for P_, r, q in ((P, retenir, qcm), (P_EN, retenir_en, qcm_en)):
        d = P_.setdefault(page, dict(retenir=[], qcm=[]))
        d['retenir'].extend(r)
        d['qcm'].extend(q)
    if fin:
        FIN.setdefault(page, []).append(fin)
        FIN_EN.setdefault(page, []).append(fin_en)
        TITRES.setdefault(page, []).append(titre)
        TITRES_EN.setdefault(page, []).append(titre_en)


# ---------------------------------------------------------------------------- 3.1.1
_ajouter('EA.3.1p1',
         retenir=['Le format long consacre une ligne à chaque couple formé d’un individu et d’une date ; l’attrition, départ d’individus en cours de route, peut rendre l’échantillon non représentatif.'],
         retenir_en=['The long format devotes one row to each pair formed by an individual and a date; attrition, the departure of individuals along the way, can make the sample unrepresentative.'],
         qcm=[('La part inter-individuelle de la variabilité de la taxe sur la bière vaut 98,7 %. Pour l’estimateur à effets fixes, cela signifie que :',
               ['il est très précis', 'il ne s’appuie que sur 1,3 % de la variabilité de la taxe', 'il est biaisé', 'il ne peut pas être calculé'], 1,
               'L’estimateur à effets fixes n’utilise que la variabilité intra-individuelle, ici très faible : il sera peu précis.')],
         qcm_en=[('The between share of the variability of the beer tax is 98.7%. For the fixed effects estimator, this means that:',
                  ['it is very precise', 'it relies on only 1.3% of the variability of the tax', 'it is biased', 'it cannot be computed'], 1,
                  'The fixed effects estimator only uses within variability, very small here: it will be imprecise.')],
         fin=(r"""On observe trois entreprises pendant deux années. Leurs dépenses de formation valent 2 et 4 pour la première, 5 et 5 pour la deuxième, 8 et 6 pour la troisième.

(a) Calculer les moyennes individuelles et la moyenne générale.

(b) Calculer la somme totale des carrés des écarts à la moyenne générale, puis ses parts inter-individuelle et intra-individuelle, et vérifier la décomposition.

(c) Quelle entreprise ne contribue pas à la variabilité intra-individuelle ? Qu'en déduire pour un estimateur à effets fixes de l'effet de ces dépenses ?""",
              r"""(a) Les moyennes individuelles valent 3, 5 et 7, et la moyenne générale 5.

(b) La somme totale vaut \(9+1+0+0+9+1=20\). La part inter-individuelle vaut \(2\times\left((3-5)^2+(5-5)^2+(7-5)^2\right)=16\), la part intra-individuelle \(1+1+0+0+1+1=4\), et l'on a bien \(16+4=20\) : 80 % de la variabilité oppose les entreprises.

(c) La deuxième entreprise a des dépenses constantes : ses écarts à sa moyenne sont nuls. Elle n'apporte donc aucune information à l'estimateur à effets fixes de l'effet de ces dépenses, qui ne repose que sur les entreprises dont les dépenses varient dans le temps, et seulement sur 20 % de la variabilité totale."""),
         fin_en=(r"""Three firms are observed over two years. Their training expenditure is 2 and 4 for the first, 5 and 5 for the second, 8 and 6 for the third.

(a) Compute the individual means and the overall mean.

(b) Compute the total sum of squared deviations from the overall mean, then its between and within parts, and check the decomposition.

(c) Which firm does not contribute to within variability? What does this imply for a fixed effects estimator of the effect of this expenditure?""",
                 r"""(a) The individual means are 3, 5 and 7, and the overall mean is 5.

(b) The total sum is \(9+1+0+0+9+1=20\). The between part is \(2\times\left((3-5)^2+(5-5)^2+(7-5)^2\right)=16\), the within part \(1+1+0+0+1+1=4\), and indeed \(16+4=20\): 80% of the variability sets the firms apart.

(c) The second firm has constant expenditure: its deviations from its mean are zero. It therefore brings no information to the fixed effects estimator of the effect of this expenditure, which relies only on the firms whose expenditure varies over time, and only on 20% of the total variability."""),
         titre='décomposer la variabilité d’un panel', titre_en='decomposing the variability of a panel')

# ---------------------------------------------------------------------------- 3.1.2
_ajouter('EA.3.1p2',
         retenir=['Sous exogénéité stricte, la perturbation d’une date n’est liée aux régresseurs d’aucune date : l’hypothèse exclut les effets de rétroaction.'],
         retenir_en=['Under strict exogeneity, the disturbance at one date is related to the regressors at no date: the assumption rules out feedback effects.'],
         qcm=[('Les moindres carrés empilés convergent vers \\(b+\\text{\\textbf{Cov}}(x_{it},\\alpha_i)/\\text{\\textbf{Var}}(x_{it})\\). Avec \\(b=-1\\), une variance du régresseur de 2 et une covariance avec l’effet individuel de 3, la limite vaut :',
               ['\\(-1\\)', '\\(0{,}5\\)', '\\(-2{,}5\\)', '\\(2\\)'], 1,
               'On a \\(-1+3/2=0{,}5\\) : l’estimation change de signe.'),
              ('Avec des perturbations \\(u_{it}\\) indépendantes et de même variance, la corrélation entre deux différences premières successives vaut :',
               ['0', '0,5', '\\(-0{,}5\\)', '1'], 2,
               'Les deux différences partagent \\(u_{i,t-1}\\) avec des signes opposés : covariance \\(-\\sigma^2_u\\), variance \\(2\\sigma^2_u\\).')],
         qcm_en=[('Pooled least squares converges to \\(b+\\text{\\textbf{Cov}}(x_{it},\\alpha_i)/\\text{\\textbf{Var}}(x_{it})\\). With \\(b=-1\\), a variance of the regressor of 2 and a covariance with the individual effect of 3, the limit is:',
                  ['\\(-1\\)', '\\(0{,}5\\)', '\\(-2{,}5\\)', '\\(2\\)'], 1,
                  'We have \\(-1+3/2=0{,}5\\): the estimate changes sign.'),
                 ('With independent disturbances \\(u_{it}\\) of equal variance, the correlation between two successive first differences is:',
                  ['0', '0.5', '\\(-0{,}5\\)', '1'], 2,
                  'The two differences share \\(u_{i,t-1}\\) with opposite signs: covariance \\(-\\sigma^2_u\\), variance \\(2\\sigma^2_u\\).')],
         fin=(r"""On considère le modèle \(Y_{it}=\alpha_i+bx_{it}+u_{it}\), avec \(b=2\). Le régresseur s'écrit \(x_{it}=\alpha_i+e_{it}\), où \(\alpha_i\) et \(e_{it}\) sont indépendants, d'espérance nulle et de variances respectives 1 et 3, les \(e_{it}\) étant indépendants entre les dates ; la perturbation \(u_{it}\) est indépendante de tout le reste.

(a) Calculer \(\text{\textbf{Cov}}(x_{it},\alpha_i)\) et \(\text{\textbf{Var}}(x_{it})\), puis la limite des moindres carrés empilés.

(b) Écrire l'équation en différences premières et justifier que ses moindres carrés sont convergents.

(c) Quelle composante du régresseur l'estimateur en différences premières exploite-t-il ? Commenter.""",
              r"""(a) On a \(\text{\textbf{Cov}}(x_{it},\alpha_i)=\text{\textbf{Var}}(\alpha_i)=1\) et \(\text{\textbf{Var}}(x_{it})=1+3=4\). Les moindres carrés empilés convergent vers \(2+1/4=2{,}25\) : l'effet est surestimé, car les individus dont l'effet individuel est élevé ont aussi des régresseurs élevés.

(b) On a \(Y_{it}-Y_{i,t-1}=b\left(e_{it}-e_{i,t-1}\right)+u_{it}-u_{i,t-1}\) : l'effet individuel disparaît. Le régresseur en différences ne dépend que des \(e_{it}\), indépendants des perturbations : les moindres carrés de cette équation convergent vers \(b=2\).

(c) La composante \(\alpha_i\), qui représente le quart de la variance du régresseur, disparaît ; seule la composante \(e_{it}\), qui varie dans le temps, est utilisée. Elle représente ici les trois quarts de la variance, si bien que la perte de précision reste modérée ; si elle était faible, l'estimateur en différences serait très imprécis."""),
         fin_en=(r"""Consider the model \(Y_{it}=\alpha_i+bx_{it}+u_{it}\), with \(b=2\). The regressor is \(x_{it}=\alpha_i+e_{it}\), where \(\alpha_i\) and \(e_{it}\) are independent, with zero mean and variances 1 and 3 respectively, the \(e_{it}\) being independent across dates; the disturbance \(u_{it}\) is independent of everything else.

(a) Compute \(\text{\textbf{Cov}}(x_{it},\alpha_i)\) and \(\text{\textbf{Var}}(x_{it})\), then the limit of pooled least squares.

(b) Write the first-difference equation and explain why its least squares estimator is consistent.

(c) Which component of the regressor does the first-difference estimator exploit? Comment.""",
                 r"""(a) We have \(\text{\textbf{Cov}}(x_{it},\alpha_i)=\text{\textbf{Var}}(\alpha_i)=1\) and \(\text{\textbf{Var}}(x_{it})=1+3=4\). Pooled least squares converges to \(2+1/4=2{,}25\): the effect is overestimated, because individuals with a high individual effect also have high regressors.

(b) We have \(Y_{it}-Y_{i,t-1}=b\left(e_{it}-e_{i,t-1}\right)+u_{it}-u_{i,t-1}\): the individual effect disappears. The differenced regressor only depends on the \(e_{it}\), independent of the disturbances: least squares on this equation converges to \(b=2\).

(c) The component \(\alpha_i\), which accounts for a quarter of the variance of the regressor, disappears; only the component \(e_{it}\), which varies over time, is used. Here it accounts for three quarters of the variance, so the loss of precision remains moderate; if it were small, the first-difference estimator would be very imprecise."""),
         titre='biais des moindres carrés empilés et différences premières', titre_en='pooled least squares bias and first differences')

# ---------------------------------------------------------------------------- 3.1.3
_ajouter('EA.3.1p3',
         retenir=['Sur les données de mortalité routière, la pente de la taxe passe de positive en coupe à négative en différences : la taxe est corrélée à des caractéristiques durables des États.'],
         retenir_en=['On the road mortality data, the slope of the tax goes from positive in cross-section to negative in differences: the tax is correlated with lasting characteristics of the states.'],
         qcm=[('Entre 1982 et 1988, la régression en différences donne une pente de \\(-1{,}04\\), mais les différences annuelles une pente de 0,01. Une explication possible est que :',
               ['les différences annuelles éliminent mieux l’effet individuel', 'l’effet de la taxe met du temps à se manifester', 'le panel n’est pas cylindré', 'la taxe est constante dans le temps'], 1,
               'Un effet différé est mal saisi par les variations d’une année sur l’autre ; les erreurs de mesure, qui pèsent plus sur ces petites variations, sont une autre explication.')],
         qcm_en=[('Between 1982 and 1988, the regression in differences gives a slope of \\(-1{,}04\\), but the annual differences a slope of 0.01. A possible explanation is that:',
                  ['annual differences remove the individual effect better', 'the effect of the tax takes time to appear', 'the panel is unbalanced', 'the tax is constant over time'], 1,
                  'A delayed effect is poorly captured by year-to-year changes; measurement errors, which weigh more on these small changes, are another explanation.')])

# ---------------------------------------------------------------------------- 3.2.1
_ajouter('EA.3.2p1',
         retenir=['Le coefficient de détermination d’un modèle à indicatrices est dû aux indicatrices ; le coefficient intra-individuel mesure le pouvoir explicatif des régresseurs.'],
         retenir_en=['The coefficient of determination of a model with dummies is due to the dummies; the within coefficient measures the explanatory power of the regressors.'],
         qcm=[('Un panel cylindré compte 100 individus, 5 dates et 3 régresseurs. Dans le modèle à effets fixes, l’estimateur sans biais de la variance des perturbations divise la somme des carrés des résidus par :',
               ['497', '397', '400', '500'], 1,
               'On retire les 100 effets individuels et les 3 coefficients : \\(500-100-3=397\\).')],
         qcm_en=[('A balanced panel has 100 individuals, 5 dates and 3 regressors. In the fixed effects model, the unbiased estimator of the variance of the disturbances divides the sum of squared residuals by:',
                  ['497', '397', '400', '500'], 1,
                  'The 100 individual effects and the 3 coefficients are removed: \\(500-100-3=397\\).')])

# ---------------------------------------------------------------------------- 3.2.2
_ajouter('EA.3.2p2',
         retenir=['Les effets aléatoires appliquent les moindres carrés aux données quasi centrées, dont on retire la fraction \\(\\theta=1-\\sqrt{\\sigma^2_u/(\\sigma^2_u+T\\sigma^2_\\alpha)}\\) de la moyenne individuelle.'],
         retenir_en=['Random effects apply least squares to quasi-demeaned data, from which the fraction \\(\\theta=1-\\sqrt{\\sigma^2_u/(\\sigma^2_u+T\\sigma^2_\\alpha)}\\) of the individual mean is removed.'],
         qcm=[('Avec \\(\\sigma^2_u=1\\), \\(\\sigma^2_\\alpha=1\\) et \\(T=3\\), le paramètre \\(\\theta\\) vaut :',
               ['0,25', '0,5', '0,75', '1'], 1,
               'On a \\(\\theta=1-\\sqrt{1/(1+3)}=1-0{,}5=0{,}5\\).')],
         qcm_en=[('With \\(\\sigma^2_u=1\\), \\(\\sigma^2_\\alpha=1\\) and \\(T=3\\), the parameter \\(\\theta\\) is:',
                  ['0.25', '0.5', '0.75', '1'], 1,
                  'We have \\(\\theta=1-\\sqrt{1/(1+3)}=1-0{,}5=0{,}5\\).')],
         fin=(r"""Un modèle à effets aléatoires est estimé sur un panel de \(T=4\) dates. On obtient \(\widehat{\sigma}^2_u=0{,}5\) et \(\widehat{\sigma}^2_\alpha=1{,}5\).

(a) Calculer la corrélation entre les perturbations composées de deux dates d'un même individu.

(b) Calculer \(\theta\) et décrire la transformation appliquée aux données.

(c) Que deviendrait \(\theta\) si le panel comptait 16 dates ? Vers quel estimateur tend alors l'estimateur à effets aléatoires ?""",
              r"""(a) La corrélation intra-individuelle vaut \(1{,}5/(1{,}5+0{,}5)=0{,}75\).

(b) On a \(\theta=1-\sqrt{0{,}5/(0{,}5+4\times 1{,}5)}=1-\sqrt{0{,}077}\approx 0{,}72\). On retire à chaque observation 72 % de la moyenne de son individu, pour la variable expliquée comme pour les régresseurs, puis l'on applique les moindres carrés ordinaires.

(c) Avec 16 dates, \(\theta=1-\sqrt{0{,}5/(0{,}5+16\times 1{,}5)}=1-\sqrt{0{,}020}\approx 0{,}86\). Plus le nombre de dates augmente, plus \(\theta\) se rapproche de 1, et plus l'estimateur à effets aléatoires se rapproche de l'estimateur à effets fixes : la moyenne individuelle est alors mesurée assez précisément pour être presque entièrement retirée."""),
         fin_en=(r"""A random effects model is estimated on a panel of \(T=4\) dates. One obtains \(\widehat{\sigma}^2_u=0{,}5\) and \(\widehat{\sigma}^2_\alpha=1{,}5\).

(a) Compute the correlation between the composite disturbances of two dates of the same individual.

(b) Compute \(\theta\) and describe the transformation applied to the data.

(c) What would \(\theta\) become if the panel had 16 dates? Which estimator does the random effects estimator then approach?""",
                 r"""(a) The within-individual correlation is \(1{,}5/(1{,}5+0{,}5)=0{,}75\).

(b) We have \(\theta=1-\sqrt{0{,}5/(0{,}5+4\times 1{,}5)}=1-\sqrt{0{,}077}\approx 0{,}72\). From each observation, 72% of the mean of its individual is removed, for the dependent variable as for the regressors, and ordinary least squares are then applied.

(c) With 16 dates, \(\theta=1-\sqrt{0{,}5/(0{,}5+16\times 1{,}5)}=1-\sqrt{0{,}020}\approx 0{,}86\). The more dates there are, the closer \(\theta\) gets to 1, and the closer the random effects estimator gets to the fixed effects estimator: the individual mean is then measured precisely enough to be almost entirely removed."""),
         titre='composantes de la variance et quasi-centrage', titre_en='variance components and quasi-demeaning')

# ---------------------------------------------------------------------------- 3.2.3
_ajouter('EA.3.2p3',
         retenir=['L’approche de Mundlak ajoute au modèle les moyennes individuelles des régresseurs : leur coefficient de régresseur devient celui des effets fixes, et la nullité du coefficient des moyennes se teste avec des erreurs-types groupées.'],
         retenir_en=['The Mundlak approach adds the individual means of the regressors to the model: the coefficient of the regressors becomes the fixed effects one, and the nullity of the coefficient of the means is tested with clustered standard errors.'],
         qcm=[('Le facteur de Moulton vaut \\(1+(T-1)\\rho_x\\rho_u\\). Avec \\(T=5\\), \\(\\rho_x=0{,}5\\) et \\(\\rho_u=0{,}5\\), les écarts-types usuels sont trop faibles d’un facteur :',
               ['2', '\\(\\sqrt{2}\\)', '4', '1,5'], 1,
               'Le facteur de Moulton, \\(1+4\\times 0{,}25=2\\), porte sur les variances : les écarts-types sont trop faibles d’un facteur \\(\\sqrt{2}\\).')],
         qcm_en=[('The Moulton factor is \\(1+(T-1)\\rho_x\\rho_u\\). With \\(T=5\\), \\(\\rho_x=0{,}5\\) and \\(\\rho_u=0{,}5\\), the usual standard errors are too small by a factor of:',
                  ['2', '\\(\\sqrt{2}\\)', '4', '1.5'], 1,
                  'The Moulton factor, \\(1+4\\times 0{,}25=2\\), applies to variances: the standard errors are too small by a factor \\(\\sqrt{2}\\).')])

# ---------------------------------------------------------------------------- 3.3.1
_ajouter('EA.3.3p1',
         retenir=['Si le traitement est tiré au sort, la différence des moyennes des traités et des non-traités estime sans biais l’effet moyen du traitement.'],
         retenir_en=['If treatment is randomly assigned, the difference between the means of the treated and the untreated estimates the average treatment effect without bias.'],
         qcm=[('Le problème fondamental de l’inférence causale tient à ce que :',
               ['les échantillons sont trop petits', 'on n’observe jamais les deux résultats potentiels d’un même individu', 'les effets sont toujours hétérogènes', 'le traitement est toujours endogène'], 1,
               'Chaque individu est traité ou ne l’est pas : l’un de ses deux résultats potentiels reste contrefactuel.'),
              ('Une formation attire surtout les chômeurs les plus motivés, qui auraient de toute façon retrouvé plus vite un emploi. Le biais de sélection de la comparaison naïve est :',
               ['nul', 'positif', 'négatif', 'de signe indéterminé'], 1,
               'Sans formation, les participants auraient eu un meilleur résultat que les autres : la comparaison naïve surestime l’effet.')],
         qcm_en=[('The fundamental problem of causal inference is that:',
                  ['samples are too small', 'the two potential outcomes of the same individual are never both observed', 'effects are always heterogeneous', 'treatment is always endogenous'], 1,
                  'Each individual is either treated or not: one of their two potential outcomes remains counterfactual.'),
                 ('A training programme mainly attracts the most motivated unemployed, who would have found a job faster anyway. The selection bias of the naive comparison is:',
                  ['zero', 'positive', 'negative', 'of undetermined sign'], 1,
                  'Without training, the participants would have had a better outcome than the others: the naive comparison overestimates the effect.')],
         fin=(r"""Le tableau suivant donne, pour six individus, les deux résultats potentiels et le traitement reçu ; les trois premiers sont traités. Les résultats potentiels avec traitement valent 14, 12, 13, 9, 10 et 8, et sans traitement 10, 9, 11, 8, 9 et 7.

(a) Calculer les effets individuels, l'effet moyen du traitement (ATE), l'effet moyen sur les traités (ATT) et l'effet moyen sur les non-traités (ATU).

(b) Calculer la comparaison naïve des moyennes observées des traités et des non-traités, et la décomposer en effet sur les traités et biais de sélection.

(c) Pourquoi ces calculs sont-ils impossibles sur des données réelles ?""",
              r"""(a) Les effets individuels valent 4, 3, 2, 1, 1 et 1. On a \(\text{ATT}=(4+3+2)/3=3\), \(\text{ATU}=1\) et \(\text{ATE}=(4+3+2+1+1+1)/6=2\), qui est bien la moyenne de l'ATT et de l'ATU pondérée par les parts des deux groupes, ici égales.

(b) On observe \(Y_i(1)\) chez les traités, de moyenne \((14+12+13)/3=13\), et \(Y_i(0)\) chez les non-traités, de moyenne \((8+9+7)/3=8\). La comparaison naïve vaut 5. Sans traitement, les traités auraient eu en moyenne \((10+9+11)/3=10\), contre 8 pour les non-traités : le biais de sélection vaut 2, et l'on vérifie que \(5=3+2\).

(c) Pour chaque individu, on n'observe qu'un des deux résultats potentiels : 14, 12 et 13 pour les traités, 8, 9 et 7 pour les autres. Les effets individuels, l'ATT et le biais de sélection font intervenir les résultats contrefactuels, qui ne sont jamais observés."""),
         fin_en=(r"""The following table gives, for six individuals, the two potential outcomes and the treatment received; the first three are treated. The potential outcomes with treatment are 14, 12, 13, 9, 10 and 8, and without treatment 10, 9, 11, 8, 9 and 7.

(a) Compute the individual effects, the average treatment effect (ATE), the average effect on the treated (ATT) and the average effect on the untreated (ATU).

(b) Compute the naive comparison of the observed means of the treated and the untreated, and decompose it into effect on the treated and selection bias.

(c) Why are these computations impossible on real data?""",
                 r"""(a) The individual effects are 4, 3, 2, 1, 1 and 1. We have \(\text{ATT}=(4+3+2)/3=3\), \(\text{ATU}=1\) and \(\text{ATE}=(4+3+2+1+1+1)/6=2\), which is indeed the mean of the ATT and the ATU weighted by the shares of the two groups, equal here.

(b) We observe \(Y_i(1)\) for the treated, with mean \((14+12+13)/3=13\), and \(Y_i(0)\) for the untreated, with mean \((8+9+7)/3=8\). The naive comparison is 5. Without treatment, the treated would have had on average \((10+9+11)/3=10\), against 8 for the untreated: the selection bias is 2, and indeed \(5=3+2\).

(c) For each individual, only one of the two potential outcomes is observed: 14, 12 and 13 for the treated, 8, 9 and 7 for the others. The individual effects, the ATT and the selection bias involve the counterfactual outcomes, which are never observed."""),
         titre='résultats potentiels et biais de sélection', titre_en='potential outcomes and selection bias')

# ---------------------------------------------------------------------------- 3.3.2
_ajouter('EA.3.3p2',
         retenir=['Les tendances parallèles sont mises en défaut par des tendances déjà différentes, le creux d’Ashenfelter, des chocs propres au groupe traité ou l’anticipation ; elles dépendent de l’échelle retenue.'],
         retenir_en=['Parallel trends fail with trends that already differ, Ashenfelter’s dip, shocks specific to the treated group or anticipation; they depend on the chosen scale.'],
         qcm=[('Deux groupes ont un emploi de 100 et de 50 avant une réforme, et l’emploi de chacun aurait augmenté de 10 % sans elle. En niveau, l’hypothèse des tendances parallèles :',
               ['est vérifiée', 'est violée', 'ne dépend pas de l’échelle', 'équivaut à celle en logarithme'], 1,
               'Les hausses contrefactuelles valent 10 et 5 emplois : elles sont parallèles en logarithme, pas en niveau.')],
         qcm_en=[('Two groups have employment of 100 and 50 before a reform, and the employment of each would have risen by 10% without it. In levels, the parallel trends assumption:',
                  ['holds', 'fails', 'does not depend on the scale', 'is equivalent to the one in logarithms'], 1,
                  'The counterfactual rises are 10 and 5 jobs: they are parallel in logarithms, not in levels.')])

# ---------------------------------------------------------------------------- 3.3.3
_ajouter('EA.3.3p3',
         retenir=['Une erreur-type faible ne protège pas d’un défaut d’identification : si les tendances ne sont pas parallèles, les doubles différences sont précises mais biaisées.'],
         retenir_en=['A small standard error does not protect against an identification failure: if trends are not parallel, difference-in-differences is precise but biased.'],
         qcm=[('Dans la simulation où les entreprises aidées progressent d’un demi-point par an de plus que les autres, les doubles différences donnent 3,49 au lieu de 2 parce que :',
               ['l’échantillon est trop petit', 'l’écart de tendance s’ajoute à l’effet, sur trois ans en moyenne', 'les erreurs-types ne sont pas groupées', 'l’effet de l’aide croît avec le temps'], 1,
               'La période après est en moyenne trois ans plus tardive que la période avant : \\(2+3\\times 0{,}5=3{,}5\\).')],
         qcm_en=[('In the simulation where the subsidised firms grow by half a point a year more than the others, difference-in-differences gives 3.49 instead of 2 because:',
                  ['the sample is too small', 'the trend gap adds to the effect, over three years on average', 'the standard errors are not clustered', 'the effect of the subsidy grows over time'], 1,
                  'The after period is on average three years later than the before period: \\(2+3\\times 0{,}5=3{,}5\\).')],
         fin=(r"""Un groupe traité et un groupe de contrôle sont observés chaque année de 2016 à 2023 ; une réforme entre en vigueur en 2020. Sans la réforme, le résultat du groupe de contrôle progresserait d'une unité par an et celui du groupe traité de 1,4 unité par an. La réforme augmente le résultat du groupe traité de 3 unités à partir de 2020.

(a) Calculer l'écart moyen de date entre la période après la réforme (2020 à 2023) et la période avant (2016 à 2019).

(b) En déduire l'espérance de l'estimateur des doubles différences qui compare les moyennes des deux périodes.

(c) Dans une étude d'événement dont l'année 2019 est la référence, que vaudraient en espérance les coefficients de 2016, 2017 et 2018 ? Comment le graphique signalerait-il le problème ?""",
              r"""(a) La date moyenne de la période après vaut 2021,5, celle de la période avant 2017,5 : l'écart moyen est de 4 ans.

(b) L'écart de tendance, de 0,4 unité par an, s'ajoute à l'effet sur ces 4 ans : l'estimateur des doubles différences a pour espérance \(3+4\times 0{,}4=4{,}6\), au lieu de 3.

(c) Le coefficient de l'année \(t\) mesure l'écart entre groupes, comparé à celui de 2019 : il vaut \(0{,}4\,(t-2019)\) avant la réforme, soit \(-1{,}2\), \(-0{,}8\) et \(-0{,}4\) en 2016, 2017 et 2018. Les coefficients antérieurs à la réforme forment une droite croissante qui se prolonge après la réforme : le graphique montre que les groupes n'évoluaient pas parallèlement."""),
         fin_en=(r"""A treated group and a control group are observed every year from 2016 to 2023; a reform comes into force in 2020. Without the reform, the outcome of the control group would rise by one unit a year and that of the treated group by 1.4 units a year. The reform raises the outcome of the treated group by 3 units from 2020.

(a) Compute the average gap in dates between the period after the reform (2020 to 2023) and the period before (2016 to 2019).

(b) Deduce the expectation of the difference-in-differences estimator that compares the means of the two periods.

(c) In an event study with 2019 as reference, what would the coefficients of 2016, 2017 and 2018 be in expectation? How would the graph signal the problem?""",
                 r"""(a) The average date of the after period is 2021.5, that of the before period 2017.5: the average gap is 4 years.

(b) The trend gap, of 0.4 unit a year, adds to the effect over these 4 years: the difference-in-differences estimator has expectation \(3+4\times 0{,}4=4{,}6\), instead of 3.

(c) The coefficient of year \(t\) measures the gap between groups, compared with that of 2019: it equals \(0{,}4\,(t-2019)\) before the reform, that is \(-1{,}2\), \(-0{,}8\) and \(-0{,}4\) in 2016, 2017 and 2018. The coefficients before the reform form an increasing line that continues after the reform: the graph shows that the groups were not evolving in parallel."""),
         titre='doubles différences et écart de tendance', titre_en='difference-in-differences and trend gap')

# ---------------------------------------------------------------------------- 3.4.1
_ajouter('EA.3.4p1',
         retenir=['Avec un traitement et des perturbations persistants, les erreurs-types usuelles font détecter des effets inexistants : on groupe par individu, on agrège avant et après, ou l’on recourt au bootstrap par groupe.'],
         retenir_en=['With persistent treatment and disturbances, the usual standard errors lead to detecting non-existent effects: one clusters by individual, aggregates before and after, or uses a cluster bootstrap.'],
         qcm=[('Bertrand, Duflo et Mullainathan attribuent au hasard des lois fictives à des États américains. Avec les erreurs-types usuelles, l’effet de ces lois est significatif au niveau de 5 % :',
               ['dans environ 5 % des cas', 'dans près de la moitié des cas', 'jamais', 'toujours'], 1,
               'L’autocorrélation du traitement et des perturbations rend les erreurs-types usuelles beaucoup trop faibles.')],
         qcm_en=[('Bertrand, Duflo and Mullainathan randomly assign fictitious laws to US states. With the usual standard errors, the effect of these laws is significant at the 5% level:',
                  ['in about 5% of cases', 'in nearly half of cases', 'never', 'always'], 1,
                  'The autocorrelation of treatment and disturbances makes the usual standard errors far too small.')])

# ---------------------------------------------------------------------------- 3.4.2
_ajouter('EA.3.4p2',
         retenir=['Le coefficient de la date qui précède la réforme est fixé à zéro : chaque coefficient est une double différence entre sa date et cette date de référence.'],
         retenir_en=['The coefficient of the date preceding the reform is set to zero: each coefficient is a difference-in-differences between its date and this reference date.'],
         qcm=[('Dans une étude d’événement, les coefficients antérieurs à la réforme sont nuls, sauf un écart qui apparaît brusquement deux dates avant, au moment de l’annonce de la mesure. Cela suggère :',
               ['une différence de tendances', 'une anticipation de la réforme', 'un effet de la réforme qui s’estompe', 'des erreurs-types mal calculées'], 1,
               'Les individus réagissent à l’annonce : il faut prendre pour référence une date antérieure à l’annonce.')],
         qcm_en=[('In an event study, the coefficients before the reform are zero, except for a gap that suddenly appears two dates before, when the measure is announced. This suggests:',
                  ['a difference in trends', 'anticipation of the reform', 'an effect of the reform that fades', 'wrongly computed standard errors'], 1,
                  'Individuals react to the announcement: a date before the announcement should be taken as reference.')])

# ---------------------------------------------------------------------------- 3.4.3
_ajouter('EA.3.4p3',
         retenir=['L’estimateur de Callaway et Sant’Anna estime un effet par cohorte et par date en ne comparant qu’à des individus jamais ou pas encore traités, puis agrège ces effets avec des poids positifs.'],
         retenir_en=['The Callaway and Sant’Anna estimator estimates one effect per cohort and date by comparing only with never-treated or not-yet-treated individuals, then aggregates these effects with positive weights.'],
         fin=(r"""Trois groupes, sans tendance et de résultat nul sans traitement, sont observés aux dates 1, 2 et 3. Le groupe précoce est traité à partir de la date 2, avec un effet de 2 à la date 2 et de 4 à la date 3. Le groupe tardif est traité à la date 3, avec un effet de 2. Le troisième groupe n'est jamais traité.

(a) Calculer les doubles différences qui comparent le groupe précoce au groupe jamais traité entre les dates 1 et 2, le groupe tardif au groupe jamais traité entre les dates 2 et 3, et le groupe précoce au groupe tardif entre les dates 1 et 2.

(b) Calculer la double différence qui compare le groupe tardif au groupe précoce entre les dates 2 et 3. Commenter.

(c) Quelle comparaison un estimateur robuste, comme celui de Callaway et Sant'Anna, retiendrait-il pour estimer l'effet sur le groupe tardif à la date 3 ?""",
              r"""(a) Les résultats valent 0, 2 et 4 pour le groupe précoce, 0, 0 et 2 pour le groupe tardif, 0, 0 et 0 pour le groupe jamais traité. Le groupe précoce comparé au groupe jamais traité entre les dates 1 et 2 donne \(2-0=2\) ; le groupe tardif comparé au groupe jamais traité entre les dates 2 et 3 donne \(2-0=2\) ; le groupe précoce comparé au groupe tardif, pas encore traité, entre les dates 1 et 2 donne \(2-0=2\). Ces trois comparaisons retrouvent l'effet de première année, 2.

(b) Le groupe tardif progresse de 2 entre les dates 2 et 3, le groupe précoce de \(4-2=2\) : la double différence vaut \(2-2=0\), alors que l'effet sur le groupe tardif vaut 2. Le groupe de contrôle, déjà traité, progresse sous l'effet de son propre traitement, qui croît avec le temps, et cette progression est retranchée à tort.

(c) L'effet sur le groupe tardif à la date 3 serait estimé en comparant son évolution entre la date 2, dernière date avant son traitement, et la date 3 à celle du groupe jamais traité : \(2-0=2\). Le groupe précoce, déjà traité, n'est jamais utilisé comme contrôle."""),
         fin_en=(r"""Three groups, with no trend and a zero outcome without treatment, are observed at dates 1, 2 and 3. The early group is treated from date 2, with an effect of 2 at date 2 and of 4 at date 3. The late group is treated at date 3, with an effect of 2. The third group is never treated.

(a) Compute the differences-in-differences that compare the early group with the never-treated group between dates 1 and 2, the late group with the never-treated group between dates 2 and 3, and the early group with the late group between dates 1 and 2.

(b) Compute the difference-in-differences that compares the late group with the early group between dates 2 and 3. Comment.

(c) Which comparison would a robust estimator, such as that of Callaway and Sant'Anna, use to estimate the effect on the late group at date 3?""",
                 r"""(a) The outcomes are 0, 2 and 4 for the early group, 0, 0 and 2 for the late group, 0, 0 and 0 for the never-treated group. The early group compared with the never-treated group between dates 1 and 2 gives \(2-0=2\); the late group compared with the never-treated group between dates 2 and 3 gives \(2-0=2\); the early group compared with the late group, not yet treated, between dates 1 and 2 gives \(2-0=2\). These three comparisons recover the first-year effect, 2.

(b) The late group rises by 2 between dates 2 and 3, the early group by \(4-2=2\): the difference-in-differences is \(2-2=0\), whereas the effect on the late group is 2. The control group, already treated, rises because of its own treatment, which grows over time, and this rise is wrongly subtracted.

(c) The effect on the late group at date 3 would be estimated by comparing its change between date 2, the last date before its treatment, and date 3 with that of the never-treated group: \(2-0=2\). The early group, already treated, is never used as a control."""),
         titre='une comparaison interdite', titre_en='a forbidden comparison')

# ---------------------------------------------------------------------------- 4.1.1
_ajouter('EA.4.1p1',
         retenir=['Un instrument doit être pertinent, corrélé avec la variable endogène, et exogène, comme tiré au sort et sans effet direct sur le résultat ; la pertinence se teste, l’exogénéité se défend par le raisonnement.',
                  'Une erreur de mesure indépendante d’un régresseur biaise sa pente vers zéro : c’est le biais d’atténuation.'],
         retenir_en=['An instrument must be relevant, correlated with the endogenous variable, and exogenous, as good as randomly assigned and with no direct effect on the outcome; relevance can be tested, exogeneity must be argued.',
                     'An independent measurement error in a regressor biases its slope towards zero: this is attenuation bias.'],
         qcm=[('La moitié de la variance d’un régresseur observé est due à une erreur de mesure indépendante. Si la vraie pente vaut 2, les moindres carrés convergent vers :',
               ['2', '1', '4', '0'], 1,
               'La pente est multipliée par la part du signal dans la variance, ici 0,5.')],
         qcm_en=[('Half the variance of an observed regressor is due to an independent measurement error. If the true slope is 2, least squares converge to:',
                  ['2', '1', '4', '0'], 1,
                  'The slope is multiplied by the share of the signal in the variance, here 0.5.')])

# ---------------------------------------------------------------------------- 4.1.2
_ajouter('EA.4.1p2',
         retenir=['Les doubles moindres carrés projettent les régresseurs sur les instruments, puis appliquent les moindres carrés ; faire la seconde étape à la main donne le bon coefficient mais de faux écarts-types.'],
         retenir_en=['Two-stage least squares projects the regressors on the instruments, then applies least squares; doing the second stage by hand gives the right coefficient but wrong standard errors.'],
         qcm=[('Avec une statistique de Fisher de première étape de 9, le biais des doubles moindres carrés vaut approximativement, en proportion de celui des moindres carrés :',
               ['90 %', '10 %', '1 %', '50 %'], 1,
               'Le rapport des biais vaut approximativement \\(1/(F+1)=1/10\\).')],
         qcm_en=[('With a first-stage F statistic of 9, the bias of two-stage least squares is approximately, as a proportion of that of least squares:',
                  ['90%', '10%', '1%', '50%'], 1,
                  'The ratio of the biases is approximately \\(1/(F+1)=1/10\\).')],
         fin=(r"""Dans un échantillon, on dispose des moments empiriques suivants entre un instrument \(Z\), une variable endogène \(X\) et un résultat \(Y\) : \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=0{,}4\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})=1{,}2\), \(\widetilde{\text{\textbf{Var}}}(\textbf{Z})=2\), \(\widetilde{\text{\textbf{Var}}}(\textbf{X})=1\) et \(\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=2{,}5\).

(a) Calculer la pente des moindres carrés de \(Y\) sur \(X\), puis l'estimateur des variables instrumentales.

(b) Calculer les pentes de la première étape et de la forme réduite, et retrouver l'estimateur de (a).

(c) La statistique de Fisher de la première étape vaut 4. Que peut-on dire de l'estimation de (a) ?""",
              r"""(a) La pente des moindres carrés vaut \(2{,}5/1=2{,}5\), l'estimateur des variables instrumentales \(1{,}2/0{,}4=3\).

(b) La pente de la première étape vaut \(0{,}4/2=0{,}2\) et celle de la forme réduite \(1{,}2/2=0{,}6\). Leur rapport, \(0{,}6/0{,}2=3\), est bien l'estimateur de Wald.

(c) Une statistique de Fisher de 4, inférieure à 10, signale un instrument faible. Le biais des variables instrumentales vaut alors approximativement le cinquième de celui des moindres carrés, et l'estimation est très imprécise : il faut s'appuyer sur des intervalles de confiance robustes aux instruments faibles, comme ceux d'Anderson et Rubin, ou chercher un instrument plus fort."""),
         fin_en=(r"""In a sample, the following empirical moments between an instrument \(Z\), an endogenous variable \(X\) and an outcome \(Y\) are available: \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{X})=0{,}4\), \(\widetilde{\text{\textbf{Cov}}}(\textbf{Z},\textbf{Y})=1{,}2\), \(\widetilde{\text{\textbf{Var}}}(\textbf{Z})=2\), \(\widetilde{\text{\textbf{Var}}}(\textbf{X})=1\) and \(\widetilde{\text{\textbf{Cov}}}(\textbf{X},\textbf{Y})=2{,}5\).

(a) Compute the least squares slope of \(Y\) on \(X\), then the instrumental variables estimator.

(b) Compute the slopes of the first stage and of the reduced form, and recover the estimator of (a).

(c) The first-stage F statistic is 4. What can be said about the estimate of (a)?""",
                 r"""(a) The least squares slope is \(2{,}5/1=2{,}5\), the instrumental variables estimator \(1{,}2/0{,}4=3\).

(b) The first-stage slope is \(0{,}4/2=0{,}2\) and the reduced-form slope \(1{,}2/2=0{,}6\). Their ratio, \(0{,}6/0{,}2=3\), is indeed the Wald estimator.

(c) An F statistic of 4, below 10, signals a weak instrument. The bias of instrumental variables is then approximately a fifth of that of least squares, and the estimate is very imprecise: one should rely on confidence intervals robust to weak instruments, such as Anderson and Rubin's, or look for a stronger instrument."""),
         titre='variables instrumentales avec un instrument faible', titre_en='instrumental variables with a weak instrument')

# ---------------------------------------------------------------------------- 4.1.3
_ajouter('EA.4.1p3',
         retenir=['En l’absence de défieurs, la part des toujours-traités est la proportion de traités quand l’instrument vaut 0, et celle des complieurs le coefficient de la première étape.'],
         retenir_en=['In the absence of defiers, the share of always-takers is the proportion treated when the instrument equals 0, and the share of compliers the first-stage coefficient.'],
         qcm=[('Parmi les individus dont l’instrument vaut 0, 15 % sont traités ; parmi ceux dont il vaut 1, 55 %. Sous monotonie, la part des complieurs vaut :',
               ['15 %', '40 %', '45 %', '55 %'], 1,
               'C’est la différence des proportions de traités : \\(55-15=40\\) points.')],
         qcm_en=[('Among individuals whose instrument equals 0, 15% are treated; among those whose instrument equals 1, 55%. Under monotonicity, the share of compliers is:',
                  ['15%', '40%', '45%', '55%'], 1,
                  'It is the difference in the proportions treated: \\(55-15=40\\) points.')],
         fin=(r"""Des places dans un dispositif d'accompagnement sont proposées par tirage au sort à des demandeurs d'emploi. Parmi les personnes tirées au sort, 70 % entrent dans le dispositif ; parmi les autres, 20 % y entrent quand même, par une autre voie. Le revenu mensuel moyen un an plus tard vaut 1 150 euros chez les personnes tirées au sort et 900 euros chez les autres. Chez les personnes non tirées au sort qui sont entrées dans le dispositif, il vaut 1 400 euros.

(a) Sous l'hypothèse de monotonie, calculer les parts des toujours-traités, des jamais-traités et des complieurs.

(b) Calculer l'estimateur de Wald et l'interpréter.

(c) Le revenu de 1 400 euros est celui de quel type d'individus ? Peut-on en déduire l'effet du dispositif sur ce type ?""",
              r"""(a) La part des toujours-traités est la proportion de traités parmi les non tirés au sort, 20 % ; celle des jamais-traités la proportion de non-traités parmi les tirés au sort, 30 % ; celle des complieurs la différence des proportions de traités, \(70-20=50\) %.

(b) L'estimateur de Wald vaut \((1\,150-900)/(0{,}7-0{,}2)=500\) euros. C'est l'effet moyen du dispositif sur les complieurs, les personnes qui y entrent parce qu'elles ont été tirées au sort et n'y seraient pas entrées sinon.

(c) Parmi les personnes non tirées au sort, seuls les toujours-traités entrent dans le dispositif : 1 400 euros est le revenu moyen des toujours-traités avec traitement. On n'observe jamais ces personnes sans traitement, puisqu'elles entrent dans le dispositif quel que soit le tirage : leur résultat sans traitement, donc l'effet du dispositif sur elles, n'est pas identifié."""),
         fin_en=(r"""Places in a support scheme are offered to jobseekers by lottery. Among those drawn, 70% enter the scheme; among the others, 20% enter anyway, through another route. The average monthly income one year later is 1,150 euros among those drawn and 900 euros among the others. Among those not drawn who entered the scheme, it is 1,400 euros.

(a) Under the monotonicity assumption, compute the shares of always-takers, never-takers and compliers.

(b) Compute the Wald estimator and interpret it.

(c) Whose income is the 1,400 euros? Can the effect of the scheme on this type be deduced from it?""",
                 r"""(a) The share of always-takers is the proportion treated among those not drawn, 20%; that of never-takers the proportion untreated among those drawn, 30%; that of compliers the difference in the proportions treated, \(70-20=50\)%.

(b) The Wald estimator is \((1\,150-900)/(0{,}7-0{,}2)=500\) euros. It is the average effect of the scheme on compliers, the people who enter it because they were drawn and would not have entered otherwise.

(c) Among those not drawn, only always-takers enter the scheme: 1,400 euros is the average income of always-takers with treatment. These people are never observed without treatment, since they enter the scheme whatever the draw: their outcome without treatment, hence the effect of the scheme on them, is not identified."""),
         titre='types d’individus et effet local', titre_en='types of individuals and local effect')

# ---------------------------------------------------------------------------- 4.2.1
_ajouter('EA.4.2p1',
         retenir=['Dans un plan flou, l’effet au seuil est le rapport du saut du résultat au saut de la probabilité de traitement : c’est un estimateur de Wald local.'],
         retenir_en=['In a fuzzy design, the effect at the threshold is the ratio of the jump in the outcome to the jump in the probability of treatment: it is a local Wald estimator.'])

# ---------------------------------------------------------------------------- 4.2.2
_ajouter('EA.4.2p2',
         retenir=['On vérifie la méthode par des seuils fictifs, où aucun saut ne doit apparaître, et par la continuité de la densité du score et des caractéristiques au seuil.'],
         retenir_en=['The method is checked with placebo thresholds, where no jump should appear, and with the continuity of the density of the score and of the characteristics at the threshold.'],
         qcm=[('On préfère des droites locales à de simples moyennes calculées de part et d’autre du seuil parce que :',
               ['les droites utilisent plus d’observations', 'les moyennes sont biaisées lorsque le résultat varie avec le score', 'les moyennes ne fournissent pas d’écart-type', 'les droites éliminent la manipulation'], 1,
               'Si le résultat croît avec le score, la différence des moyennes de part et d’autre du seuil surestime le saut.')],
         qcm_en=[('Local lines are preferred to simple means computed on each side of the threshold because:',
                  ['lines use more observations', 'means are biased when the outcome varies with the score', 'means provide no standard error', 'lines remove manipulation'], 1,
                  'If the outcome increases with the score, the difference between the means on each side of the threshold overestimates the jump.')],
         fin=(r"""Le résultat moyen dépend du score \(X\), réparti uniformément, selon la relation \(\mathbb{E}[Y\,|\,X]=2+0{,}5X+D\), où le traitement \(D\) vaut 1 lorsque \(X\geq 0\). L'effet du traitement vaut donc 1.

(a) On compare les moyennes du résultat sur les intervalles \([-h,0[\) et \([0,h]\). Calculer leur différence en fonction de \(h\).

(b) Quelle est l'estimation obtenue par une droite de chaque côté du seuil, sur les mêmes intervalles ?

(c) Comment le biais de la comparaison des moyennes évolue-t-il avec la fenêtre \(h\) ? Pourquoi ne peut-on pas pour autant prendre une fenêtre aussi petite que possible ?""",
              r"""(a) Sur \([-h,0[\), le score moyen vaut \(-h/2\) et le résultat moyen \(2-0{,}25h\) ; sur \([0,h]\), le score moyen vaut \(h/2\) et le résultat moyen \(3+0{,}25h\). La différence vaut \(1+0{,}5h\).

(b) La relation est exactement linéaire de chaque côté : les deux droites ont pour valeurs au seuil 2 et 3, et l'estimation vaut 1, quelle que soit la fenêtre.

(c) Le biais de la comparaison des moyennes, \(0{,}5h\), est proportionnel à la fenêtre : il disparaît quand \(h\) tend vers 0. Mais une fenêtre très petite ne contient que peu d'observations, et l'estimation devient très imprécise ; les droites locales permettent d'utiliser une fenêtre plus large pour un biais donné."""),
         fin_en=(r"""The average outcome depends on the score \(X\), uniformly distributed, through the relation \(\mathbb{E}[Y\,|\,X]=2+0{,}5X+D\), where treatment \(D\) equals 1 when \(X\geq 0\). The effect of treatment is therefore 1.

(a) The means of the outcome on the intervals \([-h,0[\) and \([0,h]\) are compared. Compute their difference as a function of \(h\).

(b) What is the estimate obtained with one line on each side of the threshold, over the same intervals?

(c) How does the bias of the comparison of means change with the bandwidth \(h\)? Why can one not simply take the smallest possible bandwidth?""",
                 r"""(a) On \([-h,0[\), the average score is \(-h/2\) and the average outcome \(2-0{,}25h\); on \([0,h]\), the average score is \(h/2\) and the average outcome \(3+0{,}25h\). The difference is \(1+0{,}5h\).

(b) The relation is exactly linear on each side: the two lines take the values 2 and 3 at the threshold, and the estimate is 1, whatever the bandwidth.

(c) The bias of the comparison of means, \(0{,}5h\), is proportional to the bandwidth: it disappears as \(h\) tends to 0. But a very small bandwidth contains few observations, and the estimate becomes very imprecise; local lines allow a wider bandwidth for a given bias."""),
         titre='moyennes locales et droites locales', titre_en='local means and local lines')

# ---------------------------------------------------------------------------- 4.3.1
_ajouter('EA.4.3p1',
         retenir=['On peut aussi pondérer les non-traités par \\(p(\\textbf{x})/(1-p(\\textbf{x}))\\) : les non-traités qui ressemblent aux traités comptent davantage.'],
         retenir_en=['One can also weight the untreated by \\(p(\\textbf{x})/(1-p(\\textbf{x}))\\): the untreated who resemble the treated count more.'],
         qcm=[('Un non-traité a un score de propension de 0,75. Pour estimer l’effet sur les traités par pondération, son poids vaut :',
               ['0,75', '3', '1/3', '4'], 1,
               'Le poids vaut \\(0{,}75/0{,}25=3\\).')],
         qcm_en=[('An untreated individual has a propensity score of 0.75. To estimate the effect on the treated by weighting, their weight is:',
                  ['0.75', '3', '1/3', '4'], 1,
                  'The weight is \\(0{,}75/0{,}25=3\\).')],
         fin=(r"""Une population compte 100 jeunes, dont 80 bénéficient d'un programme, et 100 personnes plus âgées, dont 20 en bénéficient. Le revenu moyen vaut 1 600 euros chez les jeunes bénéficiaires et 1 000 euros chez les jeunes non-bénéficiaires, 2 300 euros chez les bénéficiaires plus âgés et 2 000 euros chez les non-bénéficiaires plus âgés. On suppose l'indépendance conditionnelle à l'âge.

(a) Calculer le score de propension de chaque classe d'âge.

(b) Calculer la comparaison naïve des revenus moyens des bénéficiaires et des non-bénéficiaires.

(c) Estimer l'effet moyen sur les traités en pondérant les non-bénéficiaires par \(p/(1-p)\), puis vérifier le résultat en comparant les bénéficiaires et les non-bénéficiaires de chaque classe d'âge.""",
              r"""(a) Le score vaut 0,8 chez les jeunes et 0,2 chez les plus âgés.

(b) Le revenu moyen des bénéficiaires vaut \((80\times 1\,600+20\times 2\,300)/100=1\,740\) euros, celui des non-bénéficiaires \((20\times 1\,000+80\times 2\,000)/100=1\,800\) euros : la comparaison naïve donne \(-60\) euros, car les bénéficiaires sont surtout des jeunes, qui gagnent moins.

(c) Les jeunes non-bénéficiaires reçoivent le poids \(0{,}8/0{,}2=4\), les plus âgés \(0{,}2/0{,}8=0{,}25\). La moyenne pondérée des non-bénéficiaires vaut \((20\times 4\times 1\,000+80\times 0{,}25\times 2\,000)/(20\times 4+80\times 0{,}25)=120\,000/100=1\,200\) euros, et l'effet sur les traités \(1\,740-1\,200=540\) euros. Par classe d'âge, l'effet vaut 600 euros chez les jeunes et 300 euros chez les plus âgés ; pondéré par la composition des bénéficiaires, il vaut bien \(0{,}8\times 600+0{,}2\times 300=540\) euros."""),
         fin_en=(r"""A population has 100 young people, 80 of whom take part in a programme, and 100 older people, 20 of whom take part. The average income is 1,600 euros among young participants and 1,000 euros among young non-participants, 2,300 euros among older participants and 2,000 euros among older non-participants. Conditional independence given age is assumed.

(a) Compute the propensity score of each age group.

(b) Compute the naive comparison of the average incomes of participants and non-participants.

(c) Estimate the average effect on the treated by weighting the non-participants by \(p/(1-p)\), then check the result by comparing participants and non-participants within each age group.""",
                 r"""(a) The score is 0.8 among the young and 0.2 among the older.

(b) The average income of participants is \((80\times 1\,600+20\times 2\,300)/100=1\,740\) euros, that of non-participants \((20\times 1\,000+80\times 2\,000)/100=1\,800\) euros: the naive comparison gives \(-60\) euros, because participants are mostly young people, who earn less.

(c) Young non-participants receive the weight \(0{,}8/0{,}2=4\), older ones \(0{,}2/0{,}8=0{,}25\). The weighted mean of non-participants is \((20\times 4\times 1\,000+80\times 0{,}25\times 2\,000)/(20\times 4+80\times 0{,}25)=120\,000/100=1\,200\) euros, and the effect on the treated \(1\,740-1\,200=540\) euros. By age group, the effect is 600 euros among the young and 300 euros among the older; weighted by the composition of participants, it is indeed \(0{,}8\times 600+0{,}2\times 300=540\) euros."""),
         titre='pondérer par le score de propension', titre_en='weighting by the propensity score')

# ---------------------------------------------------------------------------- 4.3.2
_ajouter('EA.4.3p2',
         retenir=['La différence standardisée rapporte l’écart des moyennes à l’écart-type chez les traités ; elle juge l’ampleur du déséquilibre, indépendamment de la taille de l’échantillon.'],
         retenir_en=['The standardised difference divides the gap between means by the standard deviation among the treated; it judges the size of the imbalance, independently of the sample size.'])

# ---------------------------------------------------------------------------- 4.4.2
_ajouter('EA.4.4p2',
         retenir=['Avec \\(J\\) unités témoins, la plus petite probabilité critique possible vaut \\(1/(J+1)\\) ; on complète les placebos dans l’espace par des placebos dans le temps et par l’exclusion tour à tour des unités du témoin.'],
         retenir_en=['With \\(J\\) control units, the smallest possible p-value is \\(1/(J+1)\\); placebos in space are complemented by placebos in time and by excluding the units of the control one at a time.'],
         qcm=[('Avec 9 unités témoins, la plus petite probabilité critique d’un test par placebo vaut :',
               ['0,01', '0,05', '0,1', '0,9'], 2,
               'Elle vaut \\(1/(9+1)=0{,}1\\) : on ne peut pas conclure au niveau de 5 %.')],
         qcm_en=[('With 9 control units, the smallest p-value of a placebo test is:',
                  ['0.01', '0.05', '0.1', '0.9'], 2,
                  'It is \\(1/(9+1)=0{,}1\\): no conclusion is possible at the 5% level.')],
         fin=(r"""Une politique est évaluée par contrôle synthétique sur une unité traitée et 9 unités témoins. Pour chaque unité, on calcule le rapport \(R_j\) de l'écart quadratique moyen après la politique à l'écart quadratique moyen avant. Il vaut 3,1 pour l'unité traitée et 1,2, 0,8, 2,5, 1,9, 3,4, 1,1, 0,9, 1,6 et 1,3 pour les unités témoins traitées fictivement.

(a) Calculer le rang de l'unité traitée et la probabilité critique du test par placebo.

(b) Pourquoi classe-t-on les unités par ce rapport plutôt que par l'écart quadratique moyen après la politique ?

(c) Combien d'unités témoins faudrait-il au minimum pour qu'une unité traitée classée au premier rang permette de conclure au niveau de 5 % ?""",
              r"""(a) Une seule unité, de rapport 3,4, dépasse l'unité traitée, qui se classe donc au deuxième rang parmi 10 unités : la probabilité critique vaut \(2/10=0{,}2\), et l'on ne peut pas conclure à un effet.

(b) Une unité mal reproduite avant la politique a de grands écarts après la politique, même sans effet. Diviser par l'écart avant la politique tient compte de la qualité de l'ajustement : seuls comptent les écarts qui dépassent nettement ceux que l'on observait déjà avant.

(c) La probabilité critique minimale vaut \(1/(J+1)\), qui ne descend à 0,05 que si \(J+1\geq 20\) : il faut au moins 19 unités témoins."""),
         fin_en=(r"""A policy is evaluated by synthetic control with one treated unit and 9 control units. For each unit, the ratio \(R_j\) of the root mean squared gap after the policy to the root mean squared gap before is computed. It is 3.1 for the treated unit and 1.2, 0.8, 2.5, 1.9, 3.4, 1.1, 0.9, 1.6 and 1.3 for the control units treated fictitiously.

(a) Compute the rank of the treated unit and the p-value of the placebo test.

(b) Why are units ranked by this ratio rather than by the root mean squared gap after the policy?

(c) What minimum number of control units would be needed for a treated unit ranked first to allow a conclusion at the 5% level?""",
                 r"""(a) Only one unit, with a ratio of 3.4, exceeds the treated unit, which is therefore ranked second among 10 units: the p-value is \(2/10=0{,}2\), and no effect can be concluded.

(b) A unit poorly reproduced before the policy has large gaps after the policy, even without an effect. Dividing by the gap before the policy takes the quality of the fit into account: only the gaps that clearly exceed those already observed before count.

(c) The minimum p-value is \(1/(J+1)\), which only falls to 0.05 if \(J+1\geq 20\): at least 19 control units are needed."""),
         titre='placebos et probabilité critique', titre_en='placebos and p-value')

# ---------------------------------------------------------------------------- glossaire
_PAGES_GL = {'heterogeneite-inobservee': 'EA.3.1p2', 'effets-fixes': 'EA.3.2p1', 'effets-aleatoires': 'EA.3.2p2',
             'test-hausman': 'EA.3.2p3', 'erreurs-types-groupees': 'EA.3.2p3', 'resultats-potentiels': 'EA.3.3p1',
             'etude-evenement': 'EA.3.4p2', 'effet-local-traitement': 'EA.4.1p3', 'instrument-faible': 'EA.4.1p2',
             'regression-discontinuite': 'EA.4.2p1', 'score-propension': 'EA.4.3p1', 'controle-synthetique': 'EA.4.4p1'}
GL = [g[:4] + (_PAGES_GL.get(g[0], g[4]),) + g[5:] for g in GL]
GL_EN = [g[:4] + (_PAGES_GL.get(g[0], g[4]),) + g[5:] for g in GL_EN]
GL += [
    ('exogeneite-stricte', 'Exogénéité stricte', 'strict exogeneity', ['exogénéité stricte'], 'EA.3.1p2',
     'Hypothèse d’un modèle de panel selon laquelle la perturbation de chaque date est d’espérance nulle conditionnellement aux régresseurs de toutes les dates, passées et futures. Elle exclut les effets de rétroaction et justifie les estimateurs à effets fixes et en différences premières.'),
    ('attrition', 'Attrition', 'attrition', ['attrition'], 'EA.3.1p1',
     'Départ d’individus d’un panel en cours de route. Lorsque les individus qui sortent diffèrent de ceux qui restent, l’échantillon cesse d’être représentatif et les estimations peuvent être biaisées.'),
    ('correlation-intra-individuelle', 'Corrélation intra-individuelle', 'within-individual correlation', ['corrélation intra-individuelle'], 'EA.3.2p2',
     'Dans le modèle à effets aléatoires, corrélation entre les perturbations de deux dates d’un même individu, égale à la part de la variance de la perturbation due à l’effet individuel.'),
    ('effet-moyen-traites', 'Effet moyen du traitement sur les traités', 'average treatment effect on the treated', ['effet moyen du traitement sur les traités', 'effet moyen sur les traités'], 'EA.3.3p1',
     'Moyenne, sur les individus traités, de l’écart entre leur résultat avec traitement et celui qu’ils auraient eu sans traitement, qui n’est pas observé. C’est le paramètre que vise le plus souvent l’évaluation d’une politique existante.'),
    ('experience-aleatoire', 'Expérience aléatoire', 'randomised experiment', ['expérience aléatoire', 'expériences aléatoires'], 'EA.3.3p1',
     'Évaluation dans laquelle le traitement est attribué par tirage au sort. Le traitement est alors indépendant des résultats potentiels, et la différence des moyennes des traités et des non-traités estime sans biais l’effet moyen du traitement.'),
    ('test-placebo', 'Test placebo', 'placebo test', ['tests placebo', 'test placebo'], 'EA.3.4p3',
     'Vérification qui applique une méthode d’évaluation à une situation où aucun effet ne doit apparaître : une fausse date de réforme, un groupe non concerné ou un seuil fictif. Un effet significatif signale un défaut de la méthode.'),
    ('support-commun', 'Support commun', 'common support', ['support commun'], 'EA.4.3p1',
     'Hypothèse selon laquelle, pour toutes les caractéristiques des individus traités, il existe des individus non traités : le score de propension des traités reste strictement inférieur à 1.'),
]
GL_EN += [
    ('exogeneite-stricte', 'Strict exogeneity', 'strict exogeneity', ['strict exogeneity'], 'EA.3.1p2',
     'Assumption of a panel model under which the disturbance at each date has zero mean conditional on the regressors at all dates, past and future. It rules out feedback effects and justifies fixed effects and first-difference estimators.'),
    ('attrition', 'Attrition', 'attrition', ['attrition'], 'EA.3.1p1',
     'Departure of individuals from a panel along the way. When the individuals who leave differ from those who stay, the sample ceases to be representative and estimates may be biased.'),
    ('correlation-intra-individuelle', 'Within-individual correlation', 'within-individual correlation', ['within-individual correlation'], 'EA.3.2p2',
     'In the random effects model, correlation between the disturbances of two dates of the same individual, equal to the share of the variance of the disturbance due to the individual effect.'),
    ('effet-moyen-traites', 'Average treatment effect on the treated', 'average treatment effect on the treated', ['average treatment effect on the treated', 'average effect on the treated'], 'EA.3.3p1',
     'Average, over the treated individuals, of the gap between their outcome with treatment and the one they would have had without treatment, which is not observed. It is the parameter most often targeted by the evaluation of an existing policy.'),
    ('experience-aleatoire', 'Randomised experiment', 'randomised experiment', ['randomised experiment', 'randomised experiments'], 'EA.3.3p1',
     'Evaluation in which treatment is assigned by lottery. Treatment is then independent of the potential outcomes, and the difference between the means of the treated and the untreated estimates the average treatment effect without bias.'),
    ('test-placebo', 'Placebo test', 'placebo test', ['placebo tests', 'placebo test'], 'EA.3.4p3',
     'Check that applies an evaluation method to a situation where no effect should appear: a false reform date, a group not concerned or a fictitious threshold. A significant effect signals a flaw in the method.'),
    ('support-commun', 'Common support', 'common support', ['common support'], 'EA.4.3p1',
     'Assumption that, for all the characteristics of the treated individuals, there exist untreated individuals: the propensity score of the treated remains strictly below 1.'),
]

# ---------------------------------------------------------------------------- codes Python : listings ajoutés en décembre 2026
PY['EA.3.1'][0] = CHARGER + '''
import statsmodels.formula.api as smf
print(fat["year"].value_counts().sort_index())               # 48 États chaque année : panel cylindré
print(fat[["frate", "beertax"]].describe())
def part_inter(v, g):                                         # part inter-individuelle de la variabilité
    m = v.groupby(g).transform("mean")
    return ((m - v.mean()) ** 2).sum() / ((v - v.mean()) ** 2).sum()
print(part_inter(fat["frate"], fat["state"]), part_inter(fat["beertax"], fat["state"]))
print(smf.ols("frate ~ beertax", data=fat[fat["year"] == 1982]).fit().params)   # coupe de 1982
print(smf.ols("frate ~ beertax", data=fat[fat["year"] == 1988]).fit().params)   # coupe de 1988'''
PY['EA.3.1'][1] += '''
fat = fat.sort_values(["state", "year"])
fd = fat.groupby("state")[["frate", "beertax"]].diff()        # différences d'une année sur l'autre
fd["state"] = fat["state"]
fd = fd.dropna()
res = smf.ols("frate ~ beertax", data=fd).fit(cov_type="cluster", cov_kwds={"groups": fd["state"]})
print(res.params["beertax"], res.bse["beertax"])'''
PY['EA.3.2'] = [CHARGER + '''
import statsmodels.formula.api as smf
lsdv = smf.ols("frate ~ beertax + C(state)", data=fat).fit()  # une indicatrice par État
print(lsdv.params["beertax"], lsdv.rsquared)                  # même pente que les effets fixes ; R2 du modèle à indicatrices
fat["y_c"] = fat["frate"] - fat.groupby("state")["frate"].transform("mean")    # centrage sur les moyennes des États
fat["x_c"] = fat["beertax"] - fat.groupby("state")["beertax"].transform("mean")
intra = smf.ols("y_c ~ 0 + x_c", data=fat).fit()              # effets fixes : régression des données centrées
print(intra.params["x_c"], intra.rsquared)                    # R2 intra-individuel''',
                 '''fat["mbeertax"] = fat.groupby("state")["beertax"].transform("mean")   # moyenne de la taxe de chaque État
mundlak = smf.ols("frate ~ beertax + mbeertax", data=fat).fit(cov_type="cluster", cov_kwds={"groups": fat["state"]})
print(mundlak.summary().tables[1])                            # test de la nullité de gamma'''] + PY['EA.3.2']
PY['EA.3.3'].append('''d["y2"] = d["y"] + 0.5 * d["traite"] * (d["annee"] - 2018)   # progression plus rapide des entreprises aidées
print(d.groupby(["traite", "apres"])["y2"].mean())
groupes = {"groups": d["id"]}
reg2 = smf.ols("y2 ~ traite * apres", data=d).fit(cov_type="cluster", cov_kwds=groupes)
print(reg2.params["traite:apres"], reg2.bse["traite:apres"])  # doubles différences biaisées
d["tendance"] = (d["annee"] - 2018) * d["traite"]            # tendance propre au groupe traité
reg3 = smf.ols("y2 ~ traite + C(annee) + traite:apres + tendance", data=d).fit(cov_type="cluster", cov_kwds=groupes)
print(reg3.params[["tendance", "traite:apres"]], reg3.bse[["tendance", "traite:apres"]])''')
PY['EA.3.4'][0] += '''
etude2 = PanelOLS.from_formula("y2 ~ rm3 + rm2 + r0 + r1 + r2 + EntityEffects + TimeEffects",
                               data=d.set_index(["id", "annee"])).fit(cov_type="clustered", cluster_entity=True)
print(etude2.summary.tables[1])                               # tendances non parallèles'''
PY['EA.4.1'].append('''c95["prix_predit"] = etape1.fittedvalues  # Valeurs prédites de la première étape
etape2 = smf.ols("lpacks ~ prix_predit + lincome", data=c95).fit()  # Seconde étape faite à la main
print(etape2.params["prix_predit"], etape2.bse["prix_predit"])  # Même coefficient, mais écart-type faux
dmc_u = IV2SLS.from_formula("lpacks ~ 1 + lincome + [lprice ~ salestax + cigtax]", data=c95).fit(cov_type="unadjusted")
print(dmc_u.std_errors["lprice"])  # Écart-type correct des doubles moindres carrés
fr = smf.ols("lpacks ~ cigtax", data=c95).fit()  # Forme réduite avec la seule taxe spécifique
pe = smf.ols("lprice ~ cigtax", data=c95).fit()  # Première étape avec la seule taxe spécifique
print(fr.params["cigtax"] / pe.params["cigtax"])  # Estimateur de Wald''')
PY['EA.4.2'].append('''for c0 in [7, 8, 12, 13]:  # Seuils fictifs : aucun saut attendu
    x = note - c0
    w = np.maximum(0, 1 - np.abs(x) / 2)
    garde = (w > 0) & ((note >= 10) == (c0 >= 10))  # Du côté du seuil où le traitement ne change pas
    e = pd.DataFrame({"y": y, "x": x, "fictif": (x >= 0).astype(int)})[garde]
    m = smf.wls("y ~ fictif * x", data=e, weights=w[garde]).fit(cov_type="HC1")
    print(c0, round(m.params["fictif"], 3), round(m.bse["fictif"], 3))
print(((note >= 9) & (note < 10)).sum(), ((note >= 10) & (note < 11)).sum())  # Effectifs de part et d'autre du seuil''')
PY['EA.4.3'].append('''p = smf.logit("treat ~ " + x, data=lalonde).fit(disp=0).predict()  # Score de propension estimé par un logit
print(np.quantile(p[lalonde.treat == 1], [0.1, 0.5, 0.9]), np.quantile(p[lalonde.treat == 0], [0.1, 0.5, 0.9]))  # Support commun
t0 = lalonde.treat == 0
w = p[t0] / (1 - p[t0])  # Poids des non-bénéficiaires
print(lalonde.re78[~t0].mean() - np.average(lalonde.re78[t0], weights=w))  # Effet moyen sur les traités''')
