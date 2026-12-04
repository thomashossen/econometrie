"""Chapitre 6 (séries temporelles) : points à retenir et questions de compréhension, en français (FR)
et en anglais (EN), structures parallèles (même forme, même ordre)."""
VF = ['Vrai', 'Faux']
TF = ['True', 'False']

FR, EN = {}, {}

FR['6.1.1'] = dict(
    retenir=['Une série observée est une trajectoire d’un processus stochastique ; on ne dispose que d’une observation de chaque variable \\(X_t\\).',
             'Stationnarité faible : espérance constante et covariance entre deux dates ne dépendant que de leur écart.',
             'Un bruit blanc est stationnaire ; une marche aléatoire ne l’est pas, car sa variance \\(t\\sigma^2\\) croît avec le temps.'],
    qcm=[('Pourquoi a-t-on besoin de l’hypothèse de stationnarité ?', ['Pour pouvoir estimer les moments par des moyennes au cours du temps, à partir d’une seule trajectoire', 'Pour que les observations soient indépendantes', 'Pour que la série soit gaussienne', 'Pour que la série ait une tendance'], 0,
          'On n’observe qu’une réalisation de chaque \\(X_t\\) : sans stationnarité, on ne peut pas remplacer la moyenne sur les réalisations par une moyenne sur les dates.'),
         ('La marche aléatoire \\(X_t=X_{t-1}+\\varepsilon_t\\), avec \\(X_0=0\\), a une variance égale à :', ['\\(\\sigma^2\\)', '\\(t\\sigma^2\\)', '\\(\\sigma^2/(1-t)\\)', '\\(t^2\\sigma^2\\)'], 1,
          'On a \\(X_t=\\varepsilon_1+\\cdots+\\varepsilon_t\\), somme de \\(t\\) chocs non corrélés de variance \\(\\sigma^2\\).'),
         ('Un processus faiblement stationnaire est toujours strictement stationnaire.', VF, 1,
          'C’est faux en général : la stationnarité faible ne porte que sur les moments d’ordre un et deux. L’équivalence vaut pour les processus gaussiens.')])
EN['6.1.1'] = dict(
    retenir=['An observed series is one path of a stochastic process; there is only one observation of each variable \\(X_t\\).',
             'Weak stationarity: constant expectation, and covariance between two dates that depends only on the gap between them.',
             'White noise is stationary; a random walk is not, because its variance \\(t\\sigma^2\\) grows with time.'],
    qcm=[('Why is the stationarity assumption needed?', ['To estimate moments by averages over time, from a single path', 'To make the observations independent', 'To make the series Gaussian', 'To give the series a trend'], 0,
          'Only one realisation of each \\(X_t\\) is observed: without stationarity, the average over realisations cannot be replaced by an average over dates.'),
         ('The random walk \\(X_t=X_{t-1}+\\varepsilon_t\\), with \\(X_0=0\\), has variance:', ['\\(\\sigma^2\\)', '\\(t\\sigma^2\\)', '\\(\\sigma^2/(1-t)\\)', '\\(t^2\\sigma^2\\)'], 1,
          'We have \\(X_t=\\varepsilon_1+\\cdots+\\varepsilon_t\\), a sum of \\(t\\) uncorrelated shocks with variance \\(\\sigma^2\\).'),
         ('A weakly stationary process is always strictly stationary.', TF, 1,
          'False in general: weak stationarity only concerns first- and second-order moments. The two notions coincide for Gaussian processes.')])

FR['6.1.2'] = dict(
    retenir=['\\(\\rho(h)=\\gamma(h)/\\gamma(0)\\) est la corrélation entre \\(X_t\\) et \\(X_{t+h}\\) ; on a \\(\\gamma(-h)=\\gamma(h)\\) et \\(|\\rho(h)|\\leq 1\\).',
             'La fonction d’autocovariance est de type positif : les matrices \\(\\boldsymbol{\\Gamma}_k\\) sont semi-définies positives.',
             'L’autocorrélation partielle \\(r(h)\\) mesure le lien entre \\(X_t\\) et \\(X_{t-h}\\) une fois retiré l’effet des dates intermédiaires ; \\(r(2)=\\frac{\\rho(2)-\\rho(1)^2}{1-\\rho(1)^2}\\).'],
    qcm=[('Pour un processus stationnaire, on a toujours :', ['\\(\\gamma(-h)=-\\gamma(h)\\)', '\\(\\gamma(-h)=\\gamma(h)\\)', '\\(\\gamma(h)\\geq 0\\)', '\\(\\gamma(h)\\) décroissante'], 1,
          '\\(\\gamma(-h)=\\textbf{Cov}(X_{t+h},X_t)=\\textbf{Cov}(X_t,X_{t+h})=\\gamma(h)\\) : la fonction est paire. Elle peut être négative.'),
         ('Si \\(\\rho(1)=0{,}5\\) et \\(\\rho(2)=0{,}25\\), l’autocorrélation partielle d’ordre 2 vaut :', ['0,25', '0', '0,5', '0,125'], 1,
          '\\(r(2)=\\frac{0{,}25-0{,}25}{1-0{,}25}=0\\) : c’est la signature d’un AR(1), pour lequel \\(X_{t-2}\\) n’apporte rien une fois \\(X_{t-1}\\) connu.'),
         ('Il existe un processus stationnaire vérifiant \\(\\rho(1)=\\rho(2)=-0{,}9\\).', VF, 1,
          'La matrice des autocorrélations d’ordre 3 aurait un déterminant négatif : elle ne serait pas semi-définie positive.')])
EN['6.1.2'] = dict(
    retenir=['\\(\\rho(h)=\\gamma(h)/\\gamma(0)\\) is the correlation between \\(X_t\\) and \\(X_{t+h}\\); \\(\\gamma(-h)=\\gamma(h)\\) and \\(|\\rho(h)|\\leq 1\\).',
             'The autocovariance function is positive semi-definite: the matrices \\(\\boldsymbol{\\Gamma}_k\\) are positive semi-definite.',
             'The partial autocorrelation \\(r(h)\\) measures the link between \\(X_t\\) and \\(X_{t-h}\\) once the effect of the intermediate dates is removed; \\(r(2)=\\frac{\\rho(2)-\\rho(1)^2}{1-\\rho(1)^2}\\).'],
    qcm=[('For a stationary process, we always have:', ['\\(\\gamma(-h)=-\\gamma(h)\\)', '\\(\\gamma(-h)=\\gamma(h)\\)', '\\(\\gamma(h)\\geq 0\\)', '\\(\\gamma(h)\\) decreasing'], 1,
          '\\(\\gamma(-h)=\\textbf{Cov}(X_{t+h},X_t)=\\textbf{Cov}(X_t,X_{t+h})=\\gamma(h)\\): the function is even. It can be negative.'),
         ('If \\(\\rho(1)=0{,}5\\) and \\(\\rho(2)=0{,}25\\), the partial autocorrelation of order 2 equals:', ['0,25', '0', '0,5', '0,125'], 1,
          '\\(r(2)=\\frac{0{,}25-0{,}25}{1-0{,}25}=0\\): this is the signature of an AR(1), for which \\(X_{t-2}\\) adds nothing once \\(X_{t-1}\\) is known.'),
         ('There exists a stationary process with \\(\\rho(1)=\\rho(2)=-0{,}9\\).', TF, 1,
          'The autocorrelation matrix of order 3 would have a negative determinant: it would not be positive semi-definite.')])

FR['6.1.3'] = dict(
    retenir=['L’opérateur retard vérifie \\(LX_t=X_{t-1}\\) ; \\(\\Delta=1-L\\) est l’opérateur de différence.',
             'Un filtre linéaire à coefficients absolument sommables transforme un processus stationnaire en processus stationnaire.',
             'Théorème de Wold : tout processus stationnaire non déterministe est une moyenne mobile infinie de ses innovations, plus une composante déterministe.'],
    qcm=[('La relation \\(X_t=0{,}5X_{t-1}+\\varepsilon_t\\) s’écrit :', ['\\((1+0{,}5L)X_t=\\varepsilon_t\\)', '\\((1-0{,}5L)X_t=\\varepsilon_t\\)', '\\(0{,}5LX_t=\\varepsilon_t\\)', '\\(\\Delta X_t=0{,}5\\varepsilon_t\\)'], 1,
          'On fait passer \\(0{,}5X_{t-1}=0{,}5LX_t\\) à gauche : \\(X_t-0{,}5LX_t=(1-0{,}5L)X_t\\).'),
         ('Pour \\(|\\phi|<1\\), l’inverse de \\(1-\\phi L\\) est :', ['\\(1+\\phi L\\)', '\\(\\sum_{j\\geq 0}\\phi^jL^j\\)', '\\(\\sum_{j\\geq 0}(-\\phi)^jL^j\\)', '\\(1/(1-\\phi)\\)'], 1,
          'C’est la série géométrique en \\(\\phi L\\), qui converge car \\(|\\phi|<1\\).'),
         ('Le théorème de Wold affirme que tout processus stationnaire est un processus ARMA d’ordre fini.', VF, 1,
          'Il affirme une représentation en moyenne mobile infinie ; les ARMA en sont des approximations parcimonieuses.')])
EN['6.1.3'] = dict(
    retenir=['The lag operator satisfies \\(LX_t=X_{t-1}\\); \\(\\Delta=1-L\\) is the difference operator.',
             'A linear filter with absolutely summable coefficients turns a stationary process into a stationary process.',
             'Wold’s theorem: every non-deterministic stationary process is an infinite moving average of its innovations, plus a deterministic component.'],
    qcm=[('The relation \\(X_t=0{,}5X_{t-1}+\\varepsilon_t\\) can be written:', ['\\((1+0{,}5L)X_t=\\varepsilon_t\\)', '\\((1-0{,}5L)X_t=\\varepsilon_t\\)', '\\(0{,}5LX_t=\\varepsilon_t\\)', '\\(\\Delta X_t=0{,}5\\varepsilon_t\\)'], 1,
          'Move \\(0{,}5X_{t-1}=0{,}5LX_t\\) to the left-hand side: \\(X_t-0{,}5LX_t=(1-0{,}5L)X_t\\).'),
         ('For \\(|\\phi|<1\\), the inverse of \\(1-\\phi L\\) is:', ['\\(1+\\phi L\\)', '\\(\\sum_{j\\geq 0}\\phi^jL^j\\)', '\\(\\sum_{j\\geq 0}(-\\phi)^jL^j\\)', '\\(1/(1-\\phi)\\)'], 1,
          'It is the geometric series in \\(\\phi L\\), which converges because \\(|\\phi|<1\\).'),
         ('Wold’s theorem states that every stationary process is an ARMA process of finite order.', TF, 1,
          'It states an infinite moving average representation; ARMA models are parsimonious approximations of it.')])

FR['6.1.4'] = dict(
    retenir=['\\(n\\,\\textbf{Var}(\\overline{X}_n)\\) tend vers la variance de long terme \\(\\sum_h\\gamma(h)\\), plus grande que \\(\\gamma(0)\\) quand les autocorrélations sont positives.',
             'Pour un bruit blanc fort, \\(\\widehat{\\rho}(h)\\) suit approximativement la loi \\(\\mathcal N(0,1/n)\\) : bandes \\(\\pm 1{,}96/\\sqrt{n}\\).',
             'Le test de Ljung-Box teste globalement la nullité des \\(H\\) premières autocorrélations ; sur des résidus d’ARMA\\((p,q)\\), on utilise \\(H-p-q\\) degrés de liberté.'],
    qcm=[('Sur \\(n=400\\) observations d’un bruit blanc, les bandes de confiance à 95 % du corrélogramme valent environ :', ['\\(\\pm 0{,}05\\)', '\\(\\pm 0{,}098\\)', '\\(\\pm 0{,}196\\)', '\\(\\pm 1{,}96\\)'], 1,
          '\\(1{,}96/\\sqrt{400}=1{,}96/20=0{,}098\\).'),
         ('Pourquoi divise-t-on par \\(n\\), et non par \\(n-h\\), dans \\(\\widehat{\\gamma}(h)\\) ?', ['Pour obtenir un estimateur sans biais', 'Pour que la matrice des autocovariances estimées reste semi-définie positive', 'Parce que \\(h\\) est toujours nul', 'Pour accélérer le calcul'], 1,
          'Cette convention introduit un léger biais mais garantit, comme pour les vraies autocovariances, une matrice semi-définie positive.'),
         ('Avec 20 autocorrélations empiriques d’un bruit blanc, il est normal qu’environ une sorte des bandes à 95 %.', VF, 0,
          'Chacune sort des bandes avec une probabilité d’environ 5 % : sur 20, on en attend une. C’est pourquoi on utilise un test global.')])
EN['6.1.4'] = dict(
    retenir=['\\(n\\,\\textbf{Var}(\\overline{X}_n)\\) tends to the long-run variance \\(\\sum_h\\gamma(h)\\), larger than \\(\\gamma(0)\\) when autocorrelations are positive.',
             'For strong white noise, \\(\\widehat{\\rho}(h)\\) is approximately \\(\\mathcal N(0,1/n)\\): bands \\(\\pm 1{,}96/\\sqrt{n}\\).',
             'The Ljung-Box test jointly tests that the first \\(H\\) autocorrelations are zero; on the residuals of an ARMA\\((p,q)\\), use \\(H-p-q\\) degrees of freedom.'],
    qcm=[('With \\(n=400\\) observations of a white noise, the 95% confidence bands of the correlogram are about:', ['\\(\\pm 0{,}05\\)', '\\(\\pm 0{,}098\\)', '\\(\\pm 0{,}196\\)', '\\(\\pm 1{,}96\\)'], 1,
          '\\(1{,}96/\\sqrt{400}=1{,}96/20=0{,}098\\).'),
         ('Why divide by \\(n\\), rather than \\(n-h\\), in \\(\\widehat{\\gamma}(h)\\)?', ['To obtain an unbiased estimator', 'So that the matrix of estimated autocovariances remains positive semi-definite', 'Because \\(h\\) is always zero', 'To speed up the computation'], 1,
          'This convention introduces a slight bias but guarantees, as for the true autocovariances, a positive semi-definite matrix.'),
         ('With 20 sample autocorrelations of a white noise, it is normal for about one of them to fall outside the 95% bands.', TF, 0,
          'Each one falls outside with probability about 5%: out of 20, one is expected. This is why a joint test is used.')])

FR['6.2.1'] = dict(
    retenir=['Un MA\\((q)\\) est toujours stationnaire ; \\(\\gamma(h)=\\sigma^2\\sum_{j=0}^{q-h}\\theta_j\\theta_{j+h}\\) pour \\(h\\leq q\\), et 0 au-delà.',
             'Pour un MA(1), \\(\\rho(1)=\\theta/(1+\\theta^2)\\), toujours compris entre \\(-1/2\\) et \\(1/2\\).',
             'On retient la représentation inversible (racines de \\(\\Theta\\) hors du disque unité, \\(|\\theta|<1\\) pour un MA(1)), qui rend le modèle identifiable.'],
    qcm=[('Pour \\(X_t=\\varepsilon_t+0{,}5\\varepsilon_{t-1}\\), \\(\\rho(1)\\) vaut :', ['0,5', '0,4', '0,25', '0,2'], 1,
          '\\(\\rho(1)=0{,}5/(1+0{,}25)=0{,}4\\).'),
         ('L’autocorrélation d’un MA(2) est nulle :', ['à partir de l’ordre 1', 'à partir de l’ordre 2', 'à partir de l’ordre 3', 'jamais'], 2,
          '\\(\\gamma(h)=0\\) pour \\(h>q=2\\) : \\(X_t\\) et \\(X_{t+3}\\) ne partagent aucun choc.'),
         ('Les MA(1) de paramètres \\(\\theta=2\\) et \\(\\theta=0{,}5\\) ont la même autocorrélation.', VF, 0,
          '\\(\\theta/(1+\\theta^2)\\) prend la même valeur en \\(\\theta\\) et en \\(1/\\theta\\) : \\(2/5=0{,}5/1{,}25=0{,}4\\). On retient \\(\\theta=0{,}5\\), inversible.')])
EN['6.2.1'] = dict(
    retenir=['An MA\\((q)\\) is always stationary; \\(\\gamma(h)=\\sigma^2\\sum_{j=0}^{q-h}\\theta_j\\theta_{j+h}\\) for \\(h\\leq q\\), and 0 beyond.',
             'For an MA(1), \\(\\rho(1)=\\theta/(1+\\theta^2)\\), always between \\(-1/2\\) and \\(1/2\\).',
             'The invertible representation is retained (roots of \\(\\Theta\\) outside the unit disc, \\(|\\theta|<1\\) for an MA(1)), which makes the model identifiable.'],
    qcm=[('For \\(X_t=\\varepsilon_t+0{,}5\\varepsilon_{t-1}\\), \\(\\rho(1)\\) equals:', ['0,5', '0,4', '0,25', '0,2'], 1,
          '\\(\\rho(1)=0{,}5/(1+0{,}25)=0{,}4\\).'),
         ('The autocorrelation of an MA(2) is zero:', ['from order 1 onwards', 'from order 2 onwards', 'from order 3 onwards', 'never'], 2,
          '\\(\\gamma(h)=0\\) for \\(h>q=2\\): \\(X_t\\) and \\(X_{t+3}\\) share no shock.'),
         ('The MA(1) processes with \\(\\theta=2\\) and \\(\\theta=0{,}5\\) have the same autocorrelation.', TF, 0,
          '\\(\\theta/(1+\\theta^2)\\) takes the same value at \\(\\theta\\) and at \\(1/\\theta\\): \\(2/5=0{,}5/1{,}25=0{,}4\\). The invertible \\(\\theta=0{,}5\\) is retained.')])

FR['6.2.2'] = dict(
    retenir=['AR(1) avec \\(|\\phi|<1\\) : \\(\\mu=c/(1-\\phi)\\), \\(\\gamma(0)=\\sigma^2/(1-\\phi^2)\\) et \\(\\rho(h)=\\phi^h\\).',
             'Un AR\\((p)\\) est stationnaire si et seulement si toutes les racines de \\(\\Phi\\) sont de module strictement supérieur à 1.',
             'Équations de Yule-Walker : \\(\\rho(h)=\\phi_1\\rho(h-1)+\\cdots+\\phi_p\\rho(h-p)\\) ; l’autocorrélation partielle est nulle au-delà de l’ordre \\(p\\).'],
    qcm=[('Pour \\(X_t=2+0{,}6X_{t-1}+\\varepsilon_t\\), la moyenne vaut :', ['2', '3,33', '5', '1,2'], 2,
          '\\(\\mu=c/(1-\\phi)=2/0{,}4=5\\).'),
         ('Lequel de ces AR(2) est stationnaire ?', ['\\(\\phi_1=0{,}5\\), \\(\\phi_2=0{,}6\\)', '\\(\\phi_1=0{,}5\\), \\(\\phi_2=0{,}3\\)', '\\(\\phi_1=1{,}2\\), \\(\\phi_2=-0{,}1\\)', '\\(\\phi_1=0\\), \\(\\phi_2=1\\)'], 1,
          'Il faut \\(\\phi_1+\\phi_2<1\\), \\(\\phi_2-\\phi_1<1\\) et \\(|\\phi_2|<1\\) : seul \\((0{,}5\\,;0{,}3)\\) vérifie les trois.'),
         ('Pour un AR(2), l’autocorrélation partielle d’ordre 2 est égale à \\(\\phi_2\\).', VF, 0,
          'Pour un AR\\((p)\\), \\(r(p)=\\phi_p\\) et \\(r(h)=0\\) au-delà.')])
EN['6.2.2'] = dict(
    retenir=['AR(1) with \\(|\\phi|<1\\): \\(\\mu=c/(1-\\phi)\\), \\(\\gamma(0)=\\sigma^2/(1-\\phi^2)\\) and \\(\\rho(h)=\\phi^h\\).',
             'An AR\\((p)\\) is stationary if and only if all the roots of \\(\\Phi\\) have modulus strictly greater than 1.',
             'Yule-Walker equations: \\(\\rho(h)=\\phi_1\\rho(h-1)+\\cdots+\\phi_p\\rho(h-p)\\); the partial autocorrelation is zero beyond order \\(p\\).'],
    qcm=[('For \\(X_t=2+0{,}6X_{t-1}+\\varepsilon_t\\), the mean equals:', ['2', '3,33', '5', '1,2'], 2,
          '\\(\\mu=c/(1-\\phi)=2/0{,}4=5\\).'),
         ('Which of these AR(2) processes is stationary?', ['\\(\\phi_1=0{,}5\\), \\(\\phi_2=0{,}6\\)', '\\(\\phi_1=0{,}5\\), \\(\\phi_2=0{,}3\\)', '\\(\\phi_1=1{,}2\\), \\(\\phi_2=-0{,}1\\)', '\\(\\phi_1=0\\), \\(\\phi_2=1\\)'], 1,
          'We need \\(\\phi_1+\\phi_2<1\\), \\(\\phi_2-\\phi_1<1\\) and \\(|\\phi_2|<1\\): only \\((0{,}5\\,;0{,}3)\\) satisfies all three.'),
         ('For an AR(2), the partial autocorrelation of order 2 equals \\(\\phi_2\\).', TF, 0,
          'For an AR\\((p)\\), \\(r(p)=\\phi_p\\) and \\(r(h)=0\\) beyond.')])

FR['6.2.3'] = dict(
    retenir=['Un ARMA\\((p,q)\\) s’écrit \\(\\Phi(L)X_t=c+\\Theta(L)\\varepsilon_t\\), sans racine commune entre \\(\\Phi\\) et \\(\\Theta\\).',
             'Racines de \\(\\Phi\\) hors du disque unité : causalité (moyenne mobile infinie) ; racines de \\(\\Theta\\) hors du disque unité : inversibilité.',
             'AR : autocorrélation partielle coupée après \\(p\\) ; MA : autocorrélation coupée après \\(q\\) ; ARMA : les deux décroissent progressivement.'],
    qcm=[('Un corrélogramme qui décroît géométriquement et un corrélogramme partiel nul après le premier retard suggèrent :', ['un MA(1)', 'un AR(1)', 'un bruit blanc', 'une marche aléatoire'], 1,
          'Coupure de l’autocorrélation partielle après \\(p=1\\) et décroissance de l’autocorrélation : c’est la signature d’un AR(1).'),
         ('Pour un ARMA(1,1), \\(\\psi_1\\) vaut :', ['\\(\\phi\\)', '\\(\\theta\\)', '\\(\\phi+\\theta\\)', '\\(\\phi\\theta\\)'], 2,
          'En identifiant \\((1-\\phi L)\\sum\\psi_jL^j=1+\\theta L\\), on obtient \\(\\psi_1-\\phi=\\theta\\).'),
         ('Le processus \\((1-0{,}5L)X_t=(1-0{,}5L)\\varepsilon_t\\) est un ARMA(1,1).', VF, 1,
          'Les deux polynômes ont une racine commune : en simplifiant, \\(X_t=\\varepsilon_t\\) est un bruit blanc.')])
EN['6.2.3'] = dict(
    retenir=['An ARMA\\((p,q)\\) is written \\(\\Phi(L)X_t=c+\\Theta(L)\\varepsilon_t\\), with no common root between \\(\\Phi\\) and \\(\\Theta\\).',
             'Roots of \\(\\Phi\\) outside the unit disc: causality (infinite moving average); roots of \\(\\Theta\\) outside the unit disc: invertibility.',
             'AR: partial autocorrelation cut off after \\(p\\); MA: autocorrelation cut off after \\(q\\); ARMA: both decay gradually.'],
    qcm=[('A correlogram that decays geometrically and a partial correlogram that is zero after the first lag suggest:', ['an MA(1)', 'an AR(1)', 'a white noise', 'a random walk'], 1,
          'A partial autocorrelation cut off after \\(p=1\\) and a decaying autocorrelation: this is the signature of an AR(1).'),
         ('For an ARMA(1,1), \\(\\psi_1\\) equals:', ['\\(\\phi\\)', '\\(\\theta\\)', '\\(\\phi+\\theta\\)', '\\(\\phi\\theta\\)'], 2,
          'Identifying \\((1-\\phi L)\\sum\\psi_jL^j=1+\\theta L\\) gives \\(\\psi_1-\\phi=\\theta\\).'),
         ('The process \\((1-0{,}5L)X_t=(1-0{,}5L)\\varepsilon_t\\) is an ARMA(1,1).', TF, 1,
          'The two polynomials share a root: after simplification, \\(X_t=\\varepsilon_t\\) is a white noise.')])

FR['6.2.4'] = dict(
    retenir=['Méthode de Box et Jenkins : stationnarisation, identification, estimation, validation, et retour à l’identification si besoin.',
             'Un AR s’estime par les moindres carrés ; dès qu’il y a une partie MA, on utilise le maximum de vraisemblance.',
             'Pour un AR(1), \\(\\sqrt{n}(\\widehat{\\phi}-\\phi)\\) converge en loi vers \\(\\mathcal N(0,1-\\phi^2)\\) ; on choisit entre modèles valides par l’AIC ou le BIC.'],
    qcm=[('Les résidus d’un ARMA(2,1) donnent une statistique de Ljung-Box à 10 retards. Combien de degrés de liberté utiliser ?', ['10', '9', '7', '3'], 2,
          'On retire le nombre \\(p+q=3\\) de paramètres estimés : \\(10-3=7\\).'),
         ('Pour \\(\\phi=0{,}8\\) et \\(n=100\\), l’écart-type asymptotique de \\(\\widehat{\\phi}\\) vaut environ :', ['0,06', '0,08', '0,1', '0,6'], 0,
          '\\(\\sqrt{(1-0{,}64)/100}=\\sqrt{0{,}0036}=0{,}06\\).'),
         ('Le BIC conduit en général à des modèles plus parcimonieux que l’AIC.', VF, 0,
          'Sa pénalité \\(\\ln(n)\\) par paramètre dépasse 2 dès que \\(n\\geq 8\\).')])
EN['6.2.4'] = dict(
    retenir=['The Box-Jenkins method: stationarisation, identification, estimation, validation, and back to identification if needed.',
             'An AR is estimated by least squares; as soon as there is an MA part, maximum likelihood is used.',
             'For an AR(1), \\(\\sqrt{n}(\\widehat{\\phi}-\\phi)\\) converges in distribution to \\(\\mathcal N(0,1-\\phi^2)\\); valid models are compared with the AIC or the BIC.'],
    qcm=[('The residuals of an ARMA(2,1) give a Ljung-Box statistic with 10 lags. How many degrees of freedom should be used?', ['10', '9', '7', '3'], 2,
          'Subtract the number \\(p+q=3\\) of estimated parameters: \\(10-3=7\\).'),
         ('For \\(\\phi=0{,}8\\) and \\(n=100\\), the asymptotic standard error of \\(\\widehat{\\phi}\\) is about:', ['0,06', '0,08', '0,1', '0,6'], 0,
          '\\(\\sqrt{(1-0{,}64)/100}=\\sqrt{0{,}0036}=0{,}06\\).'),
         ('The BIC generally leads to more parsimonious models than the AIC.', TF, 0,
          'Its penalty \\(\\ln(n)\\) per parameter exceeds 2 as soon as \\(n\\geq 8\\).')])

FR['6.2.5'] = dict(
    retenir=['La meilleure prévision au sens de l’erreur quadratique moyenne est l’espérance conditionnelle sachant le passé.',
             'AR(1) : \\(\\widehat{X}_T(h)=\\mu+\\phi^h(X_T-\\mu)\\), et la variance de l’erreur \\(\\sigma^2(1-\\phi^{2h})/(1-\\phi^2)\\) tend vers \\(\\gamma(0)\\).',
             'En général, l’erreur à l’horizon \\(h\\) a pour variance \\(\\sigma^2(\\psi_0^2+\\cdots+\\psi_{h-1}^2)\\) ; un MA\\((q)\\) se prévoit par sa moyenne au-delà de \\(q\\).'],
    qcm=[('Pour un AR(1) de moyenne 10, avec \\(\\phi=0{,}5\\) et \\(X_T=14\\), la prévision à deux périodes vaut :', ['14', '12', '11', '10'], 2,
          '\\(10+0{,}5^2\\times(14-10)=10+1=11\\).'),
         ('Quand l’horizon tend vers l’infini, la prévision d’un processus stationnaire tend vers :', ['la dernière observation', 'sa moyenne', '0', 'l’infini'], 1,
          'Le terme \\(\\phi^h(X_T-\\mu)\\) disparaît : à long terme, le passé n’apporte plus d’information.'),
         ('La variance de l’erreur de prévision d’un AR(1) stationnaire croît sans limite avec l’horizon.', VF, 1,
          'Elle croît mais reste bornée par \\(\\gamma(0)=\\sigma^2/(1-\\phi^2)\\), qui est sa limite.')])
EN['6.2.5'] = dict(
    retenir=['The best forecast in the mean squared error sense is the conditional expectation given the past.',
             'AR(1): \\(\\widehat{X}_T(h)=\\mu+\\phi^h(X_T-\\mu)\\), and the error variance \\(\\sigma^2(1-\\phi^{2h})/(1-\\phi^2)\\) tends to \\(\\gamma(0)\\).',
             'In general, the error at horizon \\(h\\) has variance \\(\\sigma^2(\\psi_0^2+\\cdots+\\psi_{h-1}^2)\\); an MA\\((q)\\) is forecast by its mean beyond \\(q\\).'],
    qcm=[('For an AR(1) with mean 10, \\(\\phi=0{,}5\\) and \\(X_T=14\\), the two-step-ahead forecast is:', ['14', '12', '11', '10'], 2,
          '\\(10+0{,}5^2\\times(14-10)=10+1=11\\).'),
         ('As the horizon tends to infinity, the forecast of a stationary process tends to:', ['the last observation', 'its mean', '0', 'infinity'], 1,
          'The term \\(\\phi^h(X_T-\\mu)\\) vanishes: in the long run, the past no longer carries information.'),
         ('The forecast error variance of a stationary AR(1) grows without bound with the horizon.', TF, 1,
          'It grows but stays bounded by \\(\\gamma(0)=\\sigma^2/(1-\\phi^2)\\), which is its limit.')])

FR['6.3.1'] = dict(
    retenir=['Processus TS : tendance déterministe et chocs transitoires ; processus DS (marche aléatoire avec dérive) : chocs permanents et variance croissante.',
             'On retire la tendance d’un processus TS, on différencie un processus I(1) ; différencier un TS crée un MA non inversible.',
             'Régresser l’une sur l’autre deux marches aléatoires indépendantes donne une régression fallacieuse : \\(R^2\\) élevé, Student significatif, Durbin-Watson faible.'],
    qcm=[('Dans un modèle DS, l’effet d’un choc sur le niveau de la série est :', ['transitoire', 'permanent', 'nul', 'négatif'], 1,
          'Chaque choc s’ajoute définitivement : \\(X_t=X_0+bt+\\varepsilon_1+\\cdots+\\varepsilon_t\\).'),
         ('Si \\(X_t=a+bt+\\varepsilon_t\\), la série \\(\\Delta X_t\\) est :', ['un bruit blanc', 'un MA(1) de paramètre \\(-1\\)', 'une marche aléatoire', 'un AR(1)'], 1,
          '\\(\\Delta X_t=b+\\varepsilon_t-\\varepsilon_{t-1}\\) : un MA(1) non inversible.'),
         ('Selon Phillips, dans une régression fallacieuse, la statistique de Student de la pente diverge quand \\(n\\) augmente.', VF, 0,
          'Elle diverge à la vitesse \\(\\sqrt{n}\\) : le rejet à tort devient presque certain sur de longues séries.')])
EN['6.3.1'] = dict(
    retenir=['TS process: deterministic trend and transitory shocks; DS process (random walk with drift): permanent shocks and growing variance.',
             'A TS process is detrended, an I(1) process is differenced; differencing a TS process creates a non-invertible MA.',
             'Regressing two independent random walks on each other gives a spurious regression: high \\(R^2\\), significant t-statistic, low Durbin-Watson.'],
    qcm=[('In a DS model, the effect of a shock on the level of the series is:', ['transitory', 'permanent', 'zero', 'negative'], 1,
          'Each shock is added for good: \\(X_t=X_0+bt+\\varepsilon_1+\\cdots+\\varepsilon_t\\).'),
         ('If \\(X_t=a+bt+\\varepsilon_t\\), the series \\(\\Delta X_t\\) is:', ['a white noise', 'an MA(1) with parameter \\(-1\\)', 'a random walk', 'an AR(1)'], 1,
          '\\(\\Delta X_t=b+\\varepsilon_t-\\varepsilon_{t-1}\\): a non-invertible MA(1).'),
         ('According to Phillips, in a spurious regression the t-statistic of the slope diverges as \\(n\\) grows.', TF, 0,
          'It diverges at rate \\(\\sqrt{n}\\): a false rejection becomes almost certain on long series.')])

FR['6.3.2'] = dict(
    retenir=['Sous l’hypothèse de racine unitaire, \\(\\widehat{\\rho}\\) est superconvergent : c’est \\(n(\\widehat{\\rho}-1)\\) qui a une loi limite, non gaussienne.',
             'Le test de Dickey-Fuller est unilatéral à gauche ; ses valeurs critiques (\\(-1{,}94\\), \\(-2{,}86\\), \\(-3{,}41\\) à 5 %) dépendent de la spécification.',
             'Le test ADF ajoute des retards de \\(\\Delta X_t\\) pour blanchir les résidus ; le KPSS prend la stationnarité pour hypothèse nulle.'],
    qcm=[('Dans la régression avec constante, \\(t_{\\widehat{\\gamma}}=-2{,}40\\). Au niveau de 5 % :', ['on rejette la racine unitaire', 'on ne rejette pas la racine unitaire', 'on conclut à une tendance', 'le test n’est pas applicable'], 1,
          'La valeur critique est \\(-2{,}86\\) : \\(-2{,}40>-2{,}86\\), on ne rejette pas \\((H_0)\\). Avec la loi normale, on aurait rejeté à tort.'),
         ('Sous \\((H_0):\\rho=1\\), \\(\\mathbb E[\\sum_{t=1}^n X_{t-1}^2]\\) est de l’ordre de :', ['\\(n\\)', '\\(\\sqrt{n}\\)', '\\(n^2\\)', '\\(\\ln n\\)'], 2,
          'Il vaut \\(\\sigma^2n(n-1)/2\\) : c’est ce qui rend l’estimateur superconvergent.'),
         ('Ne pas rejeter la racine unitaire prouve que la série est une marche aléatoire.', VF, 1,
          'Les tests sont peu puissants contre des alternatives très persistantes ; on combine ADF et KPSS.')])
EN['6.3.2'] = dict(
    retenir=['Under the unit-root hypothesis, \\(\\widehat{\\rho}\\) is superconsistent: it is \\(n(\\widehat{\\rho}-1)\\) that has a limit distribution, which is not Gaussian.',
             'The Dickey-Fuller test is left-tailed; its critical values (\\(-1{,}94\\), \\(-2{,}86\\), \\(-3{,}41\\) at 5%) depend on the specification.',
             'The ADF test adds lags of \\(\\Delta X_t\\) to whiten the residuals; the KPSS test takes stationarity as the null hypothesis.'],
    qcm=[('In the regression with a constant, \\(t_{\\widehat{\\gamma}}=-2{,}40\\). At the 5% level:', ['the unit root is rejected', 'the unit root is not rejected', 'a trend is concluded', 'the test does not apply'], 1,
          'The critical value is \\(-2{,}86\\): \\(-2{,}40>-2{,}86\\), so \\((H_0)\\) is not rejected. With the normal distribution, it would have been wrongly rejected.'),
         ('Under \\((H_0):\\rho=1\\), \\(\\mathbb E[\\sum_{t=1}^n X_{t-1}^2]\\) is of order:', ['\\(n\\)', '\\(\\sqrt{n}\\)', '\\(n^2\\)', '\\(\\ln n\\)'], 2,
          'It equals \\(\\sigma^2n(n-1)/2\\): this is what makes the estimator superconsistent.'),
         ('Not rejecting the unit root proves that the series is a random walk.', TF, 1,
          'The tests have low power against very persistent alternatives; ADF and KPSS are combined.')])

FR['6.3.3'] = dict(
    retenir=['ARIMA\\((p,d,q)\\) : la différence d’ordre \\(d\\) est un ARMA\\((p,q)\\) stationnaire et inversible.',
             'Marche aléatoire avec dérive : \\(\\widehat{X}_T(h)=X_T+hb\\), et la variance de l’erreur \\(h\\sigma^2\\) croît sans limite.',
             'Pour une série mensuelle saisonnière, on utilise la différence \\(X_t-X_{t-12}\\) et les modèles SARIMA.'],
    qcm=[('Pour une marche aléatoire avec dérive \\(b=0{,}2\\) et \\(X_T=50\\), la prévision à 10 périodes vaut :', ['50', '50,2', '52', '60'], 2,
          '\\(X_T+hb=50+10\\times 0{,}2=52\\).'),
         ('L’intervalle de prévision d’une marche aléatoire s’élargit comme :', ['\\(h\\)', '\\(\\sqrt{h}\\)', '\\(\\ln h\\)', 'il reste constant'], 1,
          'La variance de l’erreur vaut \\(h\\sigma^2\\) : l’écart-type, donc la demi-largeur, est proportionnel à \\(\\sqrt{h}\\).'),
         ('Un processus ARIMA(1,1,0) a un polynôme autorégressif complet avec une racine égale à 1.', VF, 0,
          'Le polynôme complet est \\(\\Phi(z)(1-z)\\) : la différence introduit la racine unitaire.')])
EN['6.3.3'] = dict(
    retenir=['ARIMA\\((p,d,q)\\): the difference of order \\(d\\) is a stationary and invertible ARMA\\((p,q)\\).',
             'Random walk with drift: \\(\\widehat{X}_T(h)=X_T+hb\\), and the error variance \\(h\\sigma^2\\) grows without bound.',
             'For a seasonal monthly series, the difference \\(X_t-X_{t-12}\\) and SARIMA models are used.'],
    qcm=[('For a random walk with drift \\(b=0{,}2\\) and \\(X_T=50\\), the 10-step-ahead forecast is:', ['50', '50,2', '52', '60'], 2,
          '\\(X_T+hb=50+10\\times 0{,}2=52\\).'),
         ('The forecast interval of a random walk widens like:', ['\\(h\\)', '\\(\\sqrt{h}\\)', '\\(\\ln h\\)', 'it stays constant'], 1,
          'The error variance is \\(h\\sigma^2\\): the standard deviation, hence the half-width, is proportional to \\(\\sqrt{h}\\).'),
         ('An ARIMA(1,1,0) process has a full autoregressive polynomial with a root equal to 1.', TF, 0,
          'The full polynomial is \\(\\Phi(z)(1-z)\\): differencing introduces the unit root.')])

FR['6.4.1'] = dict(
    retenir=['Un VAR\\((p)\\) explique chaque variable par les \\(p\\) retards de toutes les variables ; il s’estime équation par équation par les MCO.',
             'Un VAR(1) est stationnaire lorsque toutes les valeurs propres de \\(\\textbf{A}\\) sont de module strictement inférieur à 1.',
             'Causalité au sens de Granger : le passé d’une variable améliore la prévision de l’autre ; elle se teste par un test de Fisher.'],
    qcm=[('Combien de coefficients compte un VAR(2) à 3 variables avec constantes ?', ['9', '18', '21', '27'], 2,
          'Chaque équation a \\(1+3\\times 2=7\\) coefficients, soit 21 pour trois équations.'),
         ('Le VAR(1) de matrice \\(\\textbf{A}=\\begin{pmatrix}0{,}5&0\\\\0&1{,}1\\end{pmatrix}\\) est :', ['stationnaire', 'non stationnaire', 'stationnaire en différence', 'un bruit blanc'], 1,
          'La valeur propre \\(1{,}1\\) est de module supérieur à 1.'),
         ('Si \\(X_2\\) cause \\(X_1\\) au sens de Granger, alors \\(X_2\\) a un effet causal sur \\(X_1\\).', VF, 1,
          'La causalité de Granger porte sur la capacité à prévoir : une variable qui anticipe l’avenir peut le prévoir sans le causer.')])
EN['6.4.1'] = dict(
    retenir=['A VAR\\((p)\\) explains each variable by \\(p\\) lags of all the variables; it is estimated equation by equation by OLS.',
             'A VAR(1) is stationary when all the eigenvalues of \\(\\textbf{A}\\) have modulus strictly less than 1.',
             'Granger causality: the past of one variable improves the forecast of the other; it is tested with a Fisher test.'],
    qcm=[('How many coefficients does a VAR(2) with 3 variables and constants have?', ['9', '18', '21', '27'], 2,
          'Each equation has \\(1+3\\times 2=7\\) coefficients, so 21 for three equations.'),
         ('The VAR(1) with matrix \\(\\textbf{A}=\\begin{pmatrix}0{,}5&0\\\\0&1{,}1\\end{pmatrix}\\) is:', ['stationary', 'non-stationary', 'difference stationary', 'a white noise'], 1,
          'The eigenvalue \\(1{,}1\\) has modulus greater than 1.'),
         ('If \\(X_2\\) Granger-causes \\(X_1\\), then \\(X_2\\) has a causal effect on \\(X_1\\).', TF, 1,
          'Granger causality concerns predictive ability: a variable that anticipates the future can predict it without causing it.')])

FR['6.4.2'] = dict(
    retenir=['Deux séries I(1) sont cointégrées si une combinaison linéaire \\(Y_t-\\beta X_t\\) est stationnaire : c’est une relation d’équilibre de long terme.',
             'Méthode d’Engle et Granger : MCO en niveau, puis ADF sur les résidus avec des valeurs critiques spécifiques (\\(-3{,}34\\) à 5 % pour deux variables).',
             'Modèle à correction d’erreur : \\(\\Delta Y_t=\\delta+\\lambda\\widehat{z}_{t-1}+\\gamma_0\\Delta X_t+\\cdots\\), avec \\(\\lambda<0\\) vitesse d’ajustement.'],
    qcm=[('Dans la méthode d’Engle et Granger, l’hypothèse nulle du test sur les résidus est :', ['la cointégration', 'l’absence de cointégration', 'la stationnarité de \\(X\\)', 'la normalité'], 1,
          'On teste une racine unitaire dans les résidus, c’est-à-dire l’absence de relation stationnaire entre les séries.'),
         ('Avec \\(\\lambda=-0{,}5\\), la demi-vie d’un écart à l’équilibre est :', ['0,5 période', '1 période', '2 périodes', '5 périodes'], 1,
          '\\(\\ln(0{,}5)/\\ln(1-0{,}5)=1\\) : la moitié de l’écart est corrigée en une période.'),
         ('Les valeurs critiques du test sur les résidus sont plus négatives que celles du test de Dickey-Fuller usuel.', VF, 0,
          'Les MCO choisissent \\(\\widehat{\\beta}\\) pour rendre les résidus aussi petits que possible : ils paraissent plus stationnaires qu’ils ne le sont.')])
EN['6.4.2'] = dict(
    retenir=['Two I(1) series are cointegrated if a linear combination \\(Y_t-\\beta X_t\\) is stationary: it is a long-run equilibrium relationship.',
             'Engle-Granger method: OLS in levels, then ADF on the residuals with specific critical values (\\(-3{,}34\\) at 5% for two variables).',
             'Error correction model: \\(\\Delta Y_t=\\delta+\\lambda\\widehat{z}_{t-1}+\\gamma_0\\Delta X_t+\\cdots\\), with \\(\\lambda<0\\) the speed of adjustment.'],
    qcm=[('In the Engle-Granger method, the null hypothesis of the test on the residuals is:', ['cointegration', 'no cointegration', 'stationarity of \\(X\\)', 'normality'], 1,
          'A unit root is tested in the residuals, that is, the absence of a stationary relationship between the series.'),
         ('With \\(\\lambda=-0{,}5\\), the half-life of a deviation from equilibrium is:', ['0.5 period', '1 period', '2 periods', '5 periods'], 1,
          '\\(\\ln(0{,}5)/\\ln(1-0{,}5)=1\\): half of the deviation is corrected in one period.'),
         ('The critical values of the test on the residuals are more negative than those of the usual Dickey-Fuller test.', TF, 0,
          'OLS chooses \\(\\widehat{\\beta}\\) to make the residuals as small as possible: they look more stationary than they are.')])

FR['6.5.1'] = dict(
    retenir=['Faits stylisés des rendements : pas d’autocorrélation, forte autocorrélation des carrés, queues épaisses.',
             'ARCH(1) : \\(\\varepsilon_t=\\sigma_t\\eta_t\\), \\(\\sigma_t^2=\\omega+\\alpha\\varepsilon_{t-1}^2\\) ; c’est un bruit blanc de variance \\(\\omega/(1-\\alpha)\\), et \\(\\varepsilon_t^2\\) suit un AR(1).',
             'Kurtosis d’un ARCH(1) : \\(3(1-\\alpha^2)/(1-3\\alpha^2)>3\\) ; le test d’Engle régresse \\(\\widehat{\\varepsilon}_t^2\\) sur ses retards (\\(nR^2\\sim\\chi^2(q)\\)).'],
    qcm=[('Pour un ARCH(1) avec \\(\\omega=0{,}2\\) et \\(\\alpha=0{,}6\\), la variance non conditionnelle vaut :', ['0,2', '0,32', '0,5', '0,8'], 2,
          '\\(\\omega/(1-\\alpha)=0{,}2/0{,}4=0{,}5\\).'),
         ('Un processus ARCH(1) stationnaire est :', ['autocorrélé', 'un bruit blanc fort', 'un bruit blanc faible mais pas fort', 'non stationnaire'], 2,
          'Ses valeurs ne sont pas corrélées, mais elles ne sont pas indépendantes : la variance dépend du choc précédent.'),
         ('Le test d’Engle de 5 retards sur 500 résidus donne \\(R^2=0{,}03\\). La statistique vaut 15, supérieure à 11,07 : on rejette l’absence d’effet ARCH.', VF, 0,
          '\\(nR^2=500\\times 0{,}03=15>11{,}07\\), quantile à 95 % de la loi du \\(\\chi^2\\) à 5 degrés de liberté.')])
EN['6.5.1'] = dict(
    retenir=['Stylised facts of returns: no autocorrelation, strong autocorrelation of squares, heavy tails.',
             'ARCH(1): \\(\\varepsilon_t=\\sigma_t\\eta_t\\), \\(\\sigma_t^2=\\omega+\\alpha\\varepsilon_{t-1}^2\\); it is a white noise with variance \\(\\omega/(1-\\alpha)\\), and \\(\\varepsilon_t^2\\) follows an AR(1).',
             'Kurtosis of an ARCH(1): \\(3(1-\\alpha^2)/(1-3\\alpha^2)>3\\); Engle’s test regresses \\(\\widehat{\\varepsilon}_t^2\\) on its lags (\\(nR^2\\sim\\chi^2(q)\\)).'],
    qcm=[('For an ARCH(1) with \\(\\omega=0{,}2\\) and \\(\\alpha=0{,}6\\), the unconditional variance equals:', ['0,2', '0,32', '0,5', '0,8'], 2,
          '\\(\\omega/(1-\\alpha)=0{,}2/0{,}4=0{,}5\\).'),
         ('A stationary ARCH(1) process is:', ['autocorrelated', 'a strong white noise', 'a weak but not strong white noise', 'non-stationary'], 2,
          'Its values are uncorrelated but not independent: the variance depends on the previous shock.'),
         ('Engle’s test with 5 lags on 500 residuals gives \\(R^2=0{,}03\\). The statistic is 15, above 11,07: the absence of ARCH effects is rejected.', TF, 0,
          '\\(nR^2=500\\times 0{,}03=15>11{,}07\\), the 95% quantile of the \\(\\chi^2\\) distribution with 5 degrees of freedom.')])

FR['6.5.2'] = dict(
    retenir=['GARCH(1,1) : \\(\\sigma_t^2=\\omega+\\alpha\\varepsilon_{t-1}^2+\\beta\\sigma_{t-1}^2\\) ; si \\(\\alpha+\\beta<1\\), variance \\(\\omega/(1-\\alpha-\\beta)\\).',
             '\\(\\alpha+\\beta\\) mesure la persistance ; les carrés suivent un ARMA(1,1) et la prévision de la variance revient vers sa moyenne au rythme \\((\\alpha+\\beta)^{h-1}\\).',
             'Estimation par (quasi-)maximum de vraisemblance ; la volatilité prévue sert au calcul de la valeur en risque.'],
    qcm=[('Pour \\(\\omega=0{,}02\\), \\(\\alpha=0{,}08\\) et \\(\\beta=0{,}9\\), la variance non conditionnelle vaut :', ['0,02', '0,1', '1', '2'], 2,
          '\\(0{,}02/(1-0{,}98)=0{,}02/0{,}02=1\\).'),
         ('Avec \\(\\alpha+\\beta=0{,}95\\), la demi-vie d’un choc de volatilité vaut environ :', ['5 jours', '13,5 jours', '20 jours', '95 jours'], 1,
          '\\(\\ln(0{,}5)/\\ln(0{,}95)\\approx 13{,}5\\).'),
         ('Dans un modèle IGARCH (\\(\\alpha+\\beta=1\\)), la variance non conditionnelle est finie.', VF, 1,
          'Elle n’existe pas : les chocs de volatilité sont permanents.')])
EN['6.5.2'] = dict(
    retenir=['GARCH(1,1): \\(\\sigma_t^2=\\omega+\\alpha\\varepsilon_{t-1}^2+\\beta\\sigma_{t-1}^2\\); if \\(\\alpha+\\beta<1\\), the variance is \\(\\omega/(1-\\alpha-\\beta)\\).',
             '\\(\\alpha+\\beta\\) measures persistence; the squares follow an ARMA(1,1) and the variance forecast reverts to its mean at rate \\((\\alpha+\\beta)^{h-1}\\).',
             'Estimation by (quasi-)maximum likelihood; the forecast volatility is used to compute value at risk.'],
    qcm=[('For \\(\\omega=0{,}02\\), \\(\\alpha=0{,}08\\) and \\(\\beta=0{,}9\\), the unconditional variance equals:', ['0,02', '0,1', '1', '2'], 2,
          '\\(0{,}02/(1-0{,}98)=0{,}02/0{,}02=1\\).'),
         ('With \\(\\alpha+\\beta=0{,}95\\), the half-life of a volatility shock is about:', ['5 days', '13.5 days', '20 days', '95 days'], 1,
          '\\(\\ln(0{,}5)/\\ln(0{,}95)\\approx 13{,}5\\).'),
         ('In an IGARCH model (\\(\\alpha+\\beta=1\\)), the unconditional variance is finite.', TF, 1,
          'It does not exist: volatility shocks are permanent.')])

FR['6.6'] = dict(
    retenir=['Avant toute modélisation, on représente la série et l’on teste son ordre d’intégration.',
             'Séries stationnaires : ARMA ou VAR ; séries I(1) cointégrées : modèle à correction d’erreur ; séries I(1) non cointégrées : modèle en différences.',
             'On valide toujours les résidus (bruit blanc, effets ARCH) et l’on évalue les prévisions hors échantillon.'],
    qcm=[('Deux séries I(1) non cointégrées doivent être modélisées :', ['en niveau', 'en différences', 'par un modèle à correction d’erreur', 'par une régression sur le temps'], 1,
          'En niveau, la régression serait fallacieuse ; sans cointégration, il n’y a pas de terme de correction d’erreur.'),
         ('Si les résidus d’un ARMA sont non corrélés mais que leurs carrés le sont, on ajoute :', ['des retards AR', 'des retards MA', 'un modèle GARCH pour la variance', 'une tendance'], 2,
          'L’autocorrélation des carrés signale une hétéroscédasticité conditionnelle.'),
         ('Un modèle qui s’ajuste très bien sur l’échantillon d’estimation prévoit nécessairement bien.', VF, 1,
          'Un modèle trop riche peut sur-ajuster : on évalue les prévisions sur des données qui n’ont pas servi à l’estimation.')])
EN['6.6'] = dict(
    retenir=['Before any modelling, plot the series and test its order of integration.',
             'Stationary series: ARMA or VAR; cointegrated I(1) series: error correction model; non-cointegrated I(1) series: model in differences.',
             'Always validate the residuals (white noise, ARCH effects) and evaluate the forecasts out of sample.'],
    qcm=[('Two non-cointegrated I(1) series should be modelled:', ['in levels', 'in differences', 'with an error correction model', 'with a regression on time'], 1,
          'In levels, the regression would be spurious; without cointegration, there is no error correction term.'),
         ('If the residuals of an ARMA are uncorrelated but their squares are correlated, one adds:', ['AR lags', 'MA lags', 'a GARCH model for the variance', 'a trend'], 2,
          'Autocorrelation of the squares signals conditional heteroskedasticity.'),
         ('A model that fits the estimation sample very well necessarily forecasts well.', TF, 1,
          'An overly rich model may overfit: forecasts are evaluated on data that were not used for estimation.')])
