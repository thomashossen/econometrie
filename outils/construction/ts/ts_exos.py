"""Chapitre 6 : exercices corrigés de fin de page (FR et EN, structures parallèles) et leurs titres.
Conventions de exercices_cours.py : \\( \\) dans le texte, \\[ \\] sur une ligne à part (annoncée par deux
points, sans ponctuation), une ligne vide entre deux paragraphes."""

FR, EN, TFR, TEN = {}, {}, {}, {}

# ------------------------------------------------------------------ 6.1.1
FR['6.1.1'] = [
    (r"""Soit \((\varepsilon_t)_{t\in\mathbb Z}\) un bruit blanc de variance \(\sigma^2\) et \(a\), \(b\) deux réels. Dire si chacun des processus suivants est faiblement stationnaire, en calculant son espérance et sa fonction d'autocovariance.

(a) \(X_t=a+\varepsilon_t\)

(b) \(Y_t=a+bt+\varepsilon_t\), avec \(b\neq 0\)

(c) \(Z_t=\varepsilon_t\varepsilon_{t-1}\), en supposant le bruit blanc fort""",
     r"""(a) \(\mathbb E[X_t]=a\) et \(\textbf{Cov}(X_t,X_{t+h})=\textbf{Cov}(\varepsilon_t,\varepsilon_{t+h})\), qui vaut \(\sigma^2\) si \(h=0\) et 0 sinon : le processus est stationnaire.

(b) \(\mathbb E[Y_t]=a+bt\) dépend de \(t\) : le processus n'est pas stationnaire, bien que sa fonction d'autocovariance soit celle d'un bruit blanc.

(c) Par indépendance, \(\mathbb E[Z_t]=\mathbb E[\varepsilon_t]\mathbb E[\varepsilon_{t-1}]=0\) et \(\mathbb E[Z_t^2]=\mathbb E[\varepsilon_t^2]\mathbb E[\varepsilon_{t-1}^2]=\sigma^4\). Pour \(h\geq 1\), \(\mathbb E[Z_tZ_{t+h}]=\mathbb E[\varepsilon_t\varepsilon_{t-1}\varepsilon_{t+h}\varepsilon_{t+h-1}]\) contient le facteur \(\varepsilon_{t+h}\), indépendant des trois autres et centré : il est nul. \((Z_t)\) est donc un bruit blanc de variance \(\sigma^4\), alors que ses valeurs successives ne sont pas indépendantes (elles partagent \(\varepsilon_{t}\))."""),
    (r"""Soit \((X_t)_{t\geq 0}\) la marche aléatoire \(X_0=0\), \(X_t=X_{t-1}+\varepsilon_t\), où \((\varepsilon_t)\) est un bruit blanc de variance \(\sigma^2\).

(a) Calculer le coefficient de corrélation entre \(X_t\) et \(X_{t+h}\) pour \(t\geq 1\) et \(h\geq 0\).

(b) Que vaut-il pour \(t=100\) et \(h=10\) ? Commenter.""",
     r"""(a) D'après le cours, \(\textbf{Cov}(X_t,X_{t+h})=t\sigma^2\), \(\textbf{Var}(X_t)=t\sigma^2\) et \(\textbf{Var}(X_{t+h})=(t+h)\sigma^2\). La corrélation vaut donc :
\[\dfrac{t\sigma^2}{\sqrt{t\sigma^2(t+h)\sigma^2}}=\sqrt{\dfrac{t}{t+h}}\]
(b) \(\sqrt{100/110}\approx 0{,}95\). La corrélation dépend de la date \(t\), et non seulement de l'écart \(h\), ce qui confirme la non-stationnarité ; elle tend vers 1 quand \(t\) augmente, \(h\) étant fixé. C'est pourquoi l'autocorrélogramme empirique d'une marche aléatoire décroît très lentement."""),
]
EN['6.1.1'] = [
    (r"""Let \((\varepsilon_t)_{t\in\mathbb Z}\) be a white noise with variance \(\sigma^2\) and \(a\), \(b\) two real numbers. Say whether each of the following processes is weakly stationary, by computing its expectation and its autocovariance function.

(a) \(X_t=a+\varepsilon_t\)

(b) \(Y_t=a+bt+\varepsilon_t\), with \(b\neq 0\)

(c) \(Z_t=\varepsilon_t\varepsilon_{t-1}\), assuming the white noise is strong""",
     r"""(a) \(\mathbb E[X_t]=a\) and \(\textbf{Cov}(X_t,X_{t+h})=\textbf{Cov}(\varepsilon_t,\varepsilon_{t+h})\), which equals \(\sigma^2\) if \(h=0\) and 0 otherwise: the process is stationary.

(b) \(\mathbb E[Y_t]=a+bt\) depends on \(t\): the process is not stationary, although its autocovariance function is that of a white noise.

(c) By independence, \(\mathbb E[Z_t]=\mathbb E[\varepsilon_t]\mathbb E[\varepsilon_{t-1}]=0\) and \(\mathbb E[Z_t^2]=\mathbb E[\varepsilon_t^2]\mathbb E[\varepsilon_{t-1}^2]=\sigma^4\). For \(h\geq 1\), \(\mathbb E[Z_tZ_{t+h}]=\mathbb E[\varepsilon_t\varepsilon_{t-1}\varepsilon_{t+h}\varepsilon_{t+h-1}]\) contains the factor \(\varepsilon_{t+h}\), which is independent of the other three and centred: it is zero. \((Z_t)\) is therefore a white noise with variance \(\sigma^4\), although its successive values are not independent (they share \(\varepsilon_{t}\))."""),
    (r"""Let \((X_t)_{t\geq 0}\) be the random walk \(X_0=0\), \(X_t=X_{t-1}+\varepsilon_t\), where \((\varepsilon_t)\) is a white noise with variance \(\sigma^2\).

(a) Compute the correlation coefficient between \(X_t\) and \(X_{t+h}\) for \(t\geq 1\) and \(h\geq 0\).

(b) What is its value for \(t=100\) and \(h=10\)? Comment.""",
     r"""(a) From the course, \(\textbf{Cov}(X_t,X_{t+h})=t\sigma^2\), \(\textbf{Var}(X_t)=t\sigma^2\) and \(\textbf{Var}(X_{t+h})=(t+h)\sigma^2\). The correlation is therefore:
\[\dfrac{t\sigma^2}{\sqrt{t\sigma^2(t+h)\sigma^2}}=\sqrt{\dfrac{t}{t+h}}\]
(b) \(\sqrt{100/110}\approx 0.95\). The correlation depends on the date \(t\), not only on the gap \(h\), which confirms non-stationarity; it tends to 1 as \(t\) grows, \(h\) being fixed. This is why the sample correlogram of a random walk decays very slowly."""),
]
TFR['6.1.1'] = ['stationnarité de trois processus', 'corrélation dans une marche aléatoire']
TEN['6.1.1'] = ['stationarity of three processes', 'correlation in a random walk']

# ------------------------------------------------------------------ 6.1.2
FR['6.1.2'] = [
    (r"""Un processus stationnaire a pour autocorrélations \(\rho(1)=0{,}6\) et \(\rho(2)=0{,}2\).

(a) Calculer l'autocorrélation partielle d'ordre 2.

(b) Ces valeurs sont-elles compatibles avec un processus AR(1) ?""",
     r"""(a) D'après le cours :
\[r(2)=\dfrac{\rho(2)-\rho(1)^2}{1-\rho(1)^2}=\dfrac{0{,}2-0{,}36}{1-0{,}36}=\dfrac{-0{,}16}{0{,}64}=-0{,}25\]
(b) Pour un AR(1) de paramètre \(\phi\), on aurait \(\rho(1)=\phi=0{,}6\) et \(\rho(2)=\phi^2=0{,}36\), donc \(r(2)=0\). Avec \(\rho(2)=0{,}2\), l'autocorrélation décroît plus vite qu'une suite géométrique : les valeurs ne sont pas celles d'un AR(1)."""),
    (r"""Soit \(\rho\) un réel. On cherche à quelle condition il existe un processus stationnaire vérifiant \(\rho(1)=\rho(2)=\rho\).

(a) Écrire la matrice \(\textbf{R}_3\) des corrélations entre \(X_t\), \(X_{t+1}\) et \(X_{t+2}\), et calculer son déterminant.

(b) En déduire que la condition \(\rho\geq -1/2\) est nécessaire.""",
     r"""(a) On a :
\[\textbf{R}_3=\begin{pmatrix}1&\rho&\rho\\\rho&1&\rho\\\rho&\rho&1\end{pmatrix}\]
En développant, \(\det(\textbf{R}_3)=1-3\rho^2+2\rho^3=(1-\rho)^2(1+2\rho)\).

(b) \(\textbf{R}_3\) est une matrice de variance-covariance (à un facteur \(\gamma(0)\) près) : elle est semi-définie positive, donc son déterminant, produit de ses valeurs propres, est positif ou nul. Comme \((1-\rho)^2\geq 0\), il faut \(1+2\rho\geq 0\) lorsque \(\rho\neq 1\), soit \(\rho\geq -1/2\). Des autocorrélations d'ordre 1 et 2 égales et très négatives sont donc impossibles."""),
]
EN['6.1.2'] = [
    (r"""A stationary process has autocorrelations \(\rho(1)=0.6\) and \(\rho(2)=0.2\).

(a) Compute the partial autocorrelation of order 2.

(b) Are these values compatible with an AR(1) process?""",
     r"""(a) From the course:
\[r(2)=\dfrac{\rho(2)-\rho(1)^2}{1-\rho(1)^2}=\dfrac{0.2-0.36}{1-0.36}=\dfrac{-0.16}{0.64}=-0.25\]
(b) For an AR(1) with parameter \(\phi\), we would have \(\rho(1)=\phi=0.6\) and \(\rho(2)=\phi^2=0.36\), hence \(r(2)=0\). With \(\rho(2)=0.2\), the autocorrelation decays faster than a geometric sequence: the values are not those of an AR(1)."""),
    (r"""Let \(\rho\) be a real number. We look for the condition under which there exists a stationary process with \(\rho(1)=\rho(2)=\rho\).

(a) Write the matrix \(\textbf{R}_3\) of correlations between \(X_t\), \(X_{t+1}\) and \(X_{t+2}\), and compute its determinant.

(b) Deduce that the condition \(\rho\geq -1/2\) is necessary.""",
     r"""(a) We have:
\[\textbf{R}_3=\begin{pmatrix}1&\rho&\rho\\\rho&1&\rho\\\rho&\rho&1\end{pmatrix}\]
Expanding, \(\det(\textbf{R}_3)=1-3\rho^2+2\rho^3=(1-\rho)^2(1+2\rho)\).

(b) \(\textbf{R}_3\) is a variance-covariance matrix (up to the factor \(\gamma(0)\)): it is positive semi-definite, so its determinant, the product of its eigenvalues, is non-negative. Since \((1-\rho)^2\geq 0\), we need \(1+2\rho\geq 0\) when \(\rho\neq 1\), that is \(\rho\geq -1/2\). Equal and strongly negative autocorrelations of orders 1 and 2 are therefore impossible."""),
]
TFR['6.1.2'] = ["autocorrélation partielle d'ordre 2", 'autocorrélations admissibles']
TEN['6.1.2'] = ['partial autocorrelation of order 2', 'admissible autocorrelations']

# ------------------------------------------------------------------ 6.1.3
FR['6.1.3'] = [
    (r"""Écrire à l'aide de l'opérateur retard, puis développer, les relations suivantes.

(a) \((1-0{,}5L)(1+0{,}3L)X_t=\varepsilon_t\)

(b) \(\Delta^2X_t=\varepsilon_t\)

(c) \((1-L^{4})X_t=\varepsilon_t\) : que représente cette relation pour une série trimestrielle ?""",
     r"""(a) \((1-0{,}5L)(1+0{,}3L)=1-0{,}2L-0{,}15L^2\), d'où \(X_t=0{,}2X_{t-1}+0{,}15X_{t-2}+\varepsilon_t\) : c'est un AR(2), stationnaire puisque les racines \(2\) et \(-10/3\) du polynôme sont de module supérieur à 1.

(b) \(\Delta^2=(1-L)^2=1-2L+L^2\), d'où \(X_t=2X_{t-1}-X_{t-2}+\varepsilon_t\) : la variation \(\Delta X_t\) est elle-même une marche aléatoire, et \(X_t\) est intégré d'ordre 2.

(c) \(X_t=X_{t-4}+\varepsilon_t\) : la valeur d'un trimestre est celle du même trimestre de l'année précédente, plus un choc. C'est une marche aléatoire saisonnière, que l'on stationnarise par la différence saisonnière \(X_t-X_{t-4}\)."""),
    (r"""Soit \((\varepsilon_t)\) un bruit blanc de variance \(\sigma^2\) et \(Y_t:=\frac{1}{3}(\varepsilon_{t-1}+\varepsilon_t+\varepsilon_{t+1})\) une moyenne mobile centrée.

(a) Calculer la fonction d'autocovariance de \((Y_t)\).

(b) Le lissage d'un bruit blanc par une moyenne mobile crée-t-il de l'autocorrélation ?""",
     r"""(a) C'est un filtre avec \(\psi_{-1}=\psi_0=\psi_1=\frac{1}{3}\). D'après le cours, \(\gamma_Y(h)=\sigma^2\sum_j\psi_j\psi_{j+h}\), d'où :
\[\gamma_Y(0)=\dfrac{\sigma^2}{3}\qquad\gamma_Y(1)=\dfrac{2\sigma^2}{9}\qquad\gamma_Y(2)=\dfrac{\sigma^2}{9}\]
et \(\gamma_Y(h)=0\) pour \(|h|\geq 3\).

(b) Oui : \(\rho_Y(1)=2/3\) et \(\rho_Y(2)=1/3\), alors que le bruit blanc n'était pas autocorrélé. Lisser une série crée mécaniquement des oscillations régulières (effet de Slutsky) : il faut s'en souvenir avant d'interpréter les cycles d'une série lissée."""),
]
EN['6.1.3'] = [
    (r"""Write with the lag operator, then expand, the following relations.

(a) \((1-0.5L)(1+0.3L)X_t=\varepsilon_t\)

(b) \(\Delta^2X_t=\varepsilon_t\)

(c) \((1-L^{4})X_t=\varepsilon_t\): what does this relation represent for a quarterly series?""",
     r"""(a) \((1-0.5L)(1+0.3L)=1-0.2L-0.15L^2\), hence \(X_t=0.2X_{t-1}+0.15X_{t-2}+\varepsilon_t\): this is an AR(2), stationary since the roots \(2\) and \(-10/3\) of the polynomial have modulus greater than 1.

(b) \(\Delta^2=(1-L)^2=1-2L+L^2\), hence \(X_t=2X_{t-1}-X_{t-2}+\varepsilon_t\): the change \(\Delta X_t\) is itself a random walk, and \(X_t\) is integrated of order 2.

(c) \(X_t=X_{t-4}+\varepsilon_t\): the value of a quarter is that of the same quarter of the previous year, plus a shock. This is a seasonal random walk, made stationary by the seasonal difference \(X_t-X_{t-4}\)."""),
    (r"""Let \((\varepsilon_t)\) be a white noise with variance \(\sigma^2\) and \(Y_t:=\frac{1}{3}(\varepsilon_{t-1}+\varepsilon_t+\varepsilon_{t+1})\) a centred moving average.

(a) Compute the autocovariance function of \((Y_t)\).

(b) Does smoothing a white noise with a moving average create autocorrelation?""",
     r"""(a) It is a filter with \(\psi_{-1}=\psi_0=\psi_1=\frac{1}{3}\). From the course, \(\gamma_Y(h)=\sigma^2\sum_j\psi_j\psi_{j+h}\), hence:
\[\gamma_Y(0)=\dfrac{\sigma^2}{3}\qquad\gamma_Y(1)=\dfrac{2\sigma^2}{9}\qquad\gamma_Y(2)=\dfrac{\sigma^2}{9}\]
and \(\gamma_Y(h)=0\) for \(|h|\geq 3\).

(b) Yes: \(\rho_Y(1)=2/3\) and \(\rho_Y(2)=1/3\), whereas the white noise was not autocorrelated. Smoothing a series mechanically creates regular oscillations (the Slutsky effect): this should be kept in mind before interpreting the cycles of a smoothed series."""),
]
TFR['6.1.3'] = ["calculs avec l'opérateur retard", "lissage d'un bruit blanc"]
TEN['6.1.3'] = ['computations with the lag operator', 'smoothing a white noise']

# ------------------------------------------------------------------ 6.1.4
FR['6.1.4'] = [
    (r"""On dispose de \(n=100\) observations. Les cinq premières autocorrélations empiriques valent \(0{,}25\), \(0{,}12\), \(-0{,}05\), \(0{,}08\) et \(0{,}02\).

(a) Lesquelles sortent des bandes de confiance à 95 % d'un bruit blanc ?

(b) Calculer la statistique de Ljung-Box à 5 retards et conclure au niveau de 5 % (le quantile à 95 % de la loi du \(\chi^2\) à 5 degrés de liberté vaut 11,07).""",
     r"""(a) Les bandes valent \(\pm 1{,}96/\sqrt{100}=\pm 0{,}196\) : seule la première autocorrélation, \(0{,}25\), en sort.

(b) On calcule les termes \(\widehat{\rho}(h)^2/(100-h)\) : \(0{,}0625/99\), \(0{,}0144/98\), \(0{,}0025/97\), \(0{,}0064/96\) et \(0{,}0004/95\), dont la somme vaut environ \(0{,}000875\). D'où :
\[Q_{\text{LB}}=100\times 102\times 0{,}000875\approx 8{,}92\]
Comme \(8{,}92<11{,}07\), on ne rejette pas l'hypothèse de bruit blanc au niveau de 5 %, malgré la première autocorrélation significative prise isolément : les suivantes sont trop faibles pour que l'ensemble soit significatif."""),
    (r"""Un processus AR(1) a pour paramètre \(\phi=0{,}8\) et pour variance \(\gamma(0)=1\).

(a) Calculer la variance de long terme \(\sum_{h\in\mathbb Z}\gamma(h)\).

(b) En déduire, pour \(n=400\), l'écart-type approché de la moyenne empirique, et le comparer à celui que l'on obtiendrait avec 400 observations indépendantes.""",
     r"""(a) \(\gamma(h)=0{,}8^{|h|}\), d'où :
\[\sum_{h\in\mathbb Z}\gamma(h)=1+2\sum_{h=1}^{+\infty}0{,}8^h=1+2\times\dfrac{0{,}8}{0{,}2}=9\]
(b) \(\textbf{Var}(\overline{X}_n)\approx 9/400\), soit un écart-type de \(3/20=0{,}15\), contre \(1/20=0{,}05\) pour des observations indépendantes. Tout se passe comme si l'on ne disposait que de \(400/9\approx 44\) observations indépendantes : la forte autocorrélation réduit d'autant l'information."""),
]
EN['6.1.4'] = [
    (r"""We have \(n=100\) observations. The first five sample autocorrelations are \(0.25\), \(0.12\), \(-0.05\), \(0.08\) and \(0.02\).

(a) Which ones fall outside the 95% confidence bands of a white noise?

(b) Compute the Ljung-Box statistic with 5 lags and conclude at the 5% level (the 95% quantile of the \(\chi^2\) distribution with 5 degrees of freedom is 11.07).""",
     r"""(a) The bands are \(\pm 1.96/\sqrt{100}=\pm 0.196\): only the first autocorrelation, \(0.25\), falls outside.

(b) We compute the terms \(\widehat{\rho}(h)^2/(100-h)\): \(0.0625/99\), \(0.0144/98\), \(0.0025/97\), \(0.0064/96\) and \(0.0004/95\), whose sum is about \(0.000875\). Hence:
\[Q_{\text{LB}}=100\times 102\times 0.000875\approx 8.92\]
Since \(8.92<11.07\), the white noise hypothesis is not rejected at the 5% level, despite the first autocorrelation being significant on its own: the others are too small for the whole set to be significant."""),
    (r"""An AR(1) process has parameter \(\phi=0.8\) and variance \(\gamma(0)=1\).

(a) Compute the long-run variance \(\sum_{h\in\mathbb Z}\gamma(h)\).

(b) Deduce, for \(n=400\), the approximate standard deviation of the sample mean, and compare it with the one obtained with 400 independent observations.""",
     r"""(a) \(\gamma(h)=0.8^{|h|}\), hence:
\[\sum_{h\in\mathbb Z}\gamma(h)=1+2\sum_{h=1}^{+\infty}0.8^h=1+2\times\dfrac{0.8}{0.2}=9\]
(b) \(\textbf{Var}(\overline{X}_n)\approx 9/400\), a standard deviation of \(3/20=0.15\), against \(1/20=0.05\) for independent observations. Everything happens as if only \(400/9\approx 44\) independent observations were available: strong autocorrelation reduces the information accordingly."""),
]
TFR['6.1.4'] = ['bandes de confiance et test de Ljung-Box', 'variance de long terme et précision de la moyenne']
TEN['6.1.4'] = ['confidence bands and Ljung-Box test', 'long-run variance and precision of the mean']

# ------------------------------------------------------------------ 6.2.1
FR['6.2.1'] = [
    (r"""On considère \(X_t=10+\varepsilon_t+0{,}4\varepsilon_{t-1}-0{,}3\varepsilon_{t-2}\), où \((\varepsilon_t)\) est un bruit blanc de variance 4.

(a) Calculer \(\mathbb E[X_t]\), \(\gamma(0)\), \(\gamma(1)\), \(\gamma(2)\) et \(\gamma(3)\).

(b) En déduire \(\rho(1)\) et \(\rho(2)\).""",
     r"""(a) \(\mathbb E[X_t]=10\). Avec \(\theta_0=1\), \(\theta_1=0{,}4\) et \(\theta_2=-0{,}3\) :
\[\gamma(0)=4(1+0{,}16+0{,}09)=5\qquad\gamma(1)=4(0{,}4-0{,}12)=1{,}12\qquad\gamma(2)=4\times(-0{,}3)=-1{,}2\]
et \(\gamma(3)=0\), puisque \(3>q=2\).

(b) \(\rho(1)=1{,}12/5=0{,}224\) et \(\rho(2)=-1{,}2/5=-0{,}24\)."""),
    (r"""Un corrélogramme empirique, calculé sur un grand nombre d'observations, ne présente qu'une seule autocorrélation significative : \(\widehat{\rho}(1)=-0{,}4\).

(a) Quel modèle proposer ? Estimer son paramètre en retenant la solution inversible.

(b) Que conclure si l'on avait obtenu \(\widehat{\rho}(1)=-0{,}6\) ?""",
     r"""(a) Une autocorrélation coupée après le premier retard suggère un MA(1). On résout \(\theta/(1+\theta^2)=-0{,}4\), soit \(0{,}4\theta^2+\theta+0{,}4=0\), dont les racines sont \(\theta=-0{,}5\) et \(\theta=-2\) (leur produit vaut 1). On retient la solution inversible \(\widehat{\theta}=-0{,}5\).

(b) Pour un MA(1), \(|\rho(1)|\leq 1/2\) : l'équation n'aurait pas de solution réelle (son discriminant \(1-4\times 0{,}36\) est négatif). Un MA(1) ne peut pas produire cette valeur ; il faut envisager un autre modèle, ou mettre en doute la significativité des autocorrélations suivantes."""),
]
EN['6.2.1'] = [
    (r"""Consider \(X_t=10+\varepsilon_t+0.4\varepsilon_{t-1}-0.3\varepsilon_{t-2}\), where \((\varepsilon_t)\) is a white noise with variance 4.

(a) Compute \(\mathbb E[X_t]\), \(\gamma(0)\), \(\gamma(1)\), \(\gamma(2)\) and \(\gamma(3)\).

(b) Deduce \(\rho(1)\) and \(\rho(2)\).""",
     r"""(a) \(\mathbb E[X_t]=10\). With \(\theta_0=1\), \(\theta_1=0.4\) and \(\theta_2=-0.3\):
\[\gamma(0)=4(1+0.16+0.09)=5\qquad\gamma(1)=4(0.4-0.12)=1.12\qquad\gamma(2)=4\times(-0.3)=-1.2\]
and \(\gamma(3)=0\), since \(3>q=2\).

(b) \(\rho(1)=1.12/5=0.224\) and \(\rho(2)=-1.2/5=-0.24\)."""),
    (r"""A sample correlogram, computed on a large number of observations, shows a single significant autocorrelation: \(\widehat{\rho}(1)=-0.4\).

(a) Which model should be proposed? Estimate its parameter, keeping the invertible solution.

(b) What would be concluded if \(\widehat{\rho}(1)=-0.6\) had been obtained?""",
     r"""(a) An autocorrelation cut off after the first lag suggests an MA(1). Solve \(\theta/(1+\theta^2)=-0.4\), that is \(0.4\theta^2+\theta+0.4=0\), whose roots are \(\theta=-0.5\) and \(\theta=-2\) (their product is 1). The invertible solution \(\widehat{\theta}=-0.5\) is retained.

(b) For an MA(1), \(|\rho(1)|\leq 1/2\): the equation would have no real solution (its discriminant \(1-4\times 0.36\) is negative). An MA(1) cannot produce this value; another model must be considered, or the significance of the following autocorrelations questioned."""),
]
TFR['6.2.1'] = ["moments d'un MA(2)", "identifier et estimer un MA(1)"]
TEN['6.2.1'] = ['moments of an MA(2)', 'identifying and estimating an MA(1)']

# ------------------------------------------------------------------ 6.2.2
FR['6.2.2'] = [
    (r"""On considère l'AR(2) \(X_t=0{,}5X_{t-1}+0{,}3X_{t-2}+\varepsilon_t\), où \((\varepsilon_t)\) est un bruit blanc de variance 1.

(a) Vérifier qu'il est stationnaire.

(b) Calculer \(\rho(1)\), \(\rho(2)\) et \(\rho(3)\) à l'aide des équations de Yule-Walker.

(c) Calculer \(\gamma(0)\) et les autocorrélations partielles \(r(1)\), \(r(2)\) et \(r(3)\).""",
     r"""(a) \(\phi_1+\phi_2=0{,}8<1\), \(\phi_2-\phi_1=-0{,}2<1\) et \(|\phi_2|=0{,}3<1\) : les trois conditions sont vérifiées.

(b) Pour \(h=1\), \(\rho(1)=\phi_1+\phi_2\rho(1)\), d'où \(\rho(1)=0{,}5/0{,}7\approx 0{,}714\). Puis :
\[\rho(2)=0{,}5\rho(1)+0{,}3\approx 0{,}657\qquad\rho(3)=0{,}5\rho(2)+0{,}3\rho(1)\approx 0{,}543\]
(c) La seconde équation de Yule-Walker donne \(\gamma(0)=\phi_1\gamma(1)+\phi_2\gamma(2)+\sigma^2\), soit \(\gamma(0)(1-0{,}5\rho(1)-0{,}3\rho(2))=1\), d'où \(\gamma(0)\approx 1/(1-0{,}357-0{,}197)\approx 2{,}24\). Enfin \(r(1)=\rho(1)\approx 0{,}714\), \(r(2)=\phi_2=0{,}3\) et \(r(3)=0\)."""),
    (r"""On considère l'AR(2) \(X_t=\phi_1X_{t-1}+\phi_2X_{t-2}+\varepsilon_t\), de polynôme \(\Phi(z)=1-\phi_1z-\phi_2z^2\). On note \(\lambda_1\) et \(\lambda_2\) les inverses de ses racines, de sorte que \(\Phi(z)=(1-\lambda_1z)(1-\lambda_2z)\).

(a) Exprimer \(\phi_1\) et \(\phi_2\) en fonction de \(\lambda_1\) et \(\lambda_2\).

(b) On suppose \(\lambda_1\) et \(\lambda_2\) réels. Montrer que la condition de stationnarité \(|\lambda_1|<1\) et \(|\lambda_2|<1\) entraîne \(\phi_1+\phi_2<1\) et \(\phi_2-\phi_1<1\).""",
     r"""(a) En développant, \((1-\lambda_1z)(1-\lambda_2z)=1-(\lambda_1+\lambda_2)z+\lambda_1\lambda_2z^2\), d'où \(\phi_1=\lambda_1+\lambda_2\) et \(\phi_2=-\lambda_1\lambda_2\).

(b) On a \(1-\phi_1-\phi_2=\Phi(1)=(1-\lambda_1)(1-\lambda_2)\), produit de deux nombres strictement positifs lorsque \(|\lambda_1|<1\) et \(|\lambda_2|<1\) : donc \(\phi_1+\phi_2<1\). De même, \(1+\phi_1-\phi_2=\Phi(-1)=(1+\lambda_1)(1+\lambda_2)>0\), d'où \(\phi_2-\phi_1<1\). Enfin, \(|\phi_2|=|\lambda_1||\lambda_2|<1\) : on retrouve les trois conditions du triangle de stationnarité."""),
]
EN['6.2.2'] = [
    (r"""Consider the AR(2) \(X_t=0.5X_{t-1}+0.3X_{t-2}+\varepsilon_t\), where \((\varepsilon_t)\) is a white noise with variance 1.

(a) Check that it is stationary.

(b) Compute \(\rho(1)\), \(\rho(2)\) and \(\rho(3)\) with the Yule-Walker equations.

(c) Compute \(\gamma(0)\) and the partial autocorrelations \(r(1)\), \(r(2)\) and \(r(3)\).""",
     r"""(a) \(\phi_1+\phi_2=0.8<1\), \(\phi_2-\phi_1=-0.2<1\) and \(|\phi_2|=0.3<1\): the three conditions hold.

(b) For \(h=1\), \(\rho(1)=\phi_1+\phi_2\rho(1)\), hence \(\rho(1)=0.5/0.7\approx 0.714\). Then:
\[\rho(2)=0.5\rho(1)+0.3\approx 0.657\qquad\rho(3)=0.5\rho(2)+0.3\rho(1)\approx 0.543\]
(c) The second Yule-Walker equation gives \(\gamma(0)=\phi_1\gamma(1)+\phi_2\gamma(2)+\sigma^2\), that is \(\gamma(0)(1-0.5\rho(1)-0.3\rho(2))=1\), hence \(\gamma(0)\approx 1/(1-0.357-0.197)\approx 2.24\). Finally \(r(1)=\rho(1)\approx 0.714\), \(r(2)=\phi_2=0.3\) and \(r(3)=0\)."""),
    (r"""Consider the AR(2) \(X_t=\phi_1X_{t-1}+\phi_2X_{t-2}+\varepsilon_t\), with polynomial \(\Phi(z)=1-\phi_1z-\phi_2z^2\). Let \(\lambda_1\) and \(\lambda_2\) be the inverses of its roots, so that \(\Phi(z)=(1-\lambda_1z)(1-\lambda_2z)\).

(a) Express \(\phi_1\) and \(\phi_2\) in terms of \(\lambda_1\) and \(\lambda_2\).

(b) Assume \(\lambda_1\) and \(\lambda_2\) are real. Show that the stationarity condition \(|\lambda_1|<1\) and \(|\lambda_2|<1\) implies \(\phi_1+\phi_2<1\) and \(\phi_2-\phi_1<1\).""",
     r"""(a) Expanding, \((1-\lambda_1z)(1-\lambda_2z)=1-(\lambda_1+\lambda_2)z+\lambda_1\lambda_2z^2\), hence \(\phi_1=\lambda_1+\lambda_2\) and \(\phi_2=-\lambda_1\lambda_2\).

(b) We have \(1-\phi_1-\phi_2=\Phi(1)=(1-\lambda_1)(1-\lambda_2)\), a product of two strictly positive numbers when \(|\lambda_1|<1\) and \(|\lambda_2|<1\): hence \(\phi_1+\phi_2<1\). Likewise, \(1+\phi_1-\phi_2=\Phi(-1)=(1+\lambda_1)(1+\lambda_2)>0\), hence \(\phi_2-\phi_1<1\). Finally, \(|\phi_2|=|\lambda_1||\lambda_2|<1\): the three conditions of the stationarity triangle are recovered."""),
]
TFR['6.2.2'] = ["autocorrélations d'un AR(2)", 'le triangle de stationnarité']
TEN['6.2.2'] = ['autocorrelations of an AR(2)', 'the stationarity triangle']

# ------------------------------------------------------------------ 6.2.3
FR['6.2.3'] = [
    (r"""On considère l'ARMA(1,1) \(X_t=0{,}8X_{t-1}+\varepsilon_t-0{,}3\varepsilon_{t-1}\), avec \(\sigma^2=1\).

(a) Le processus est-il stationnaire ? inversible ?

(b) Calculer \(\psi_1\), \(\psi_2\) et \(\psi_3\), puis \(\gamma(0)\), \(\rho(1)\) et \(\rho(2)\).""",
     r"""(a) Oui pour les deux : \(|\phi|=0{,}8<1\) et \(|\theta|=0{,}3<1\), et il n'y a pas de racine commune puisque \(\phi\neq-\theta\).

(b) \(\psi_j=(\phi+\theta)\phi^{j-1}\) avec \(\phi+\theta=0{,}5\) : \(\psi_1=0{,}5\), \(\psi_2=0{,}4\) et \(\psi_3=0{,}32\). Ensuite :
\[\gamma(0)=\dfrac{1+2\times 0{,}8\times(-0{,}3)+0{,}09}{1-0{,}64}=\dfrac{0{,}61}{0{,}36}\approx 1{,}694\]
\[\rho(1)=\dfrac{0{,}5\times(1-0{,}24)}{0{,}61}=\dfrac{0{,}38}{0{,}61}\approx 0{,}623\qquad\rho(2)=0{,}8\rho(1)\approx 0{,}498\]"""),
    (r"""Pour chacun des cas suivants, observés sur un grand échantillon, proposer un modèle.

(a) Autocorrélations significatives aux ordres 1 et 2 seulement ; autocorrélations partielles décroissant en alternant de signe.

(b) Autocorrélations décroissant lentement et régulièrement ; autocorrélations partielles significatives aux ordres 1 et 2 seulement.

(c) Les deux autocorrélogrammes décroissent progressivement, sans coupure nette.""",
     r"""(a) Coupure de l'autocorrélation après 2 retards : un MA(2).

(b) Coupure de l'autocorrélation partielle après 2 retards : un AR(2).

(c) Aucune coupure : un ARMA\((p,q)\), en commençant par l'ARMA(1,1). On estime plusieurs candidats et l'on compare leurs critères d'information et leurs résidus."""),
]
EN['6.2.3'] = [
    (r"""Consider the ARMA(1,1) \(X_t=0.8X_{t-1}+\varepsilon_t-0.3\varepsilon_{t-1}\), with \(\sigma^2=1\).

(a) Is the process stationary? Invertible?

(b) Compute \(\psi_1\), \(\psi_2\) and \(\psi_3\), then \(\gamma(0)\), \(\rho(1)\) and \(\rho(2)\).""",
     r"""(a) Yes to both: \(|\phi|=0.8<1\) and \(|\theta|=0.3<1\), and there is no common root since \(\phi\neq-\theta\).

(b) \(\psi_j=(\phi+\theta)\phi^{j-1}\) with \(\phi+\theta=0.5\): \(\psi_1=0.5\), \(\psi_2=0.4\) and \(\psi_3=0.32\). Then:
\[\gamma(0)=\dfrac{1+2\times 0.8\times(-0.3)+0.09}{1-0.64}=\dfrac{0.61}{0.36}\approx 1.694\]
\[\rho(1)=\dfrac{0.5\times(1-0.24)}{0.61}=\dfrac{0.38}{0.61}\approx 0.623\qquad\rho(2)=0.8\rho(1)\approx 0.498\]"""),
    (r"""For each of the following cases, observed on a large sample, propose a model.

(a) Significant autocorrelations at lags 1 and 2 only; partial autocorrelations decaying with alternating signs.

(b) Autocorrelations decaying slowly and steadily; partial autocorrelations significant at lags 1 and 2 only.

(c) Both correlograms decay gradually, without a sharp cut-off.""",
     r"""(a) The autocorrelation is cut off after 2 lags: an MA(2).

(b) The partial autocorrelation is cut off after 2 lags: an AR(2).

(c) No cut-off: an ARMA\((p,q)\), starting with the ARMA(1,1). Several candidates are estimated and their information criteria and residuals compared."""),
]
TFR['6.2.3'] = ["moments d'un ARMA(1,1)", 'identifier un modèle à partir des corrélogrammes']
TEN['6.2.3'] = ['moments of an ARMA(1,1)', 'identifying a model from the correlograms']

# ------------------------------------------------------------------ 6.2.4
FR['6.2.4'] = [
    (r"""Sur \(n=200\) observations centrées, on obtient \(\sum X_tX_{t-1}=144\) et \(\sum X_{t-1}^2=240\) (sommes pour \(t\) de 2 à 200), et \(\widehat{\rho}(1)=0{,}6\).

(a) Calculer l'estimateur des moindres carrés de \(\phi\) dans un AR(1) et le comparer à l'estimateur de Yule-Walker.

(b) Construire un intervalle de confiance asymptotique à 95 % pour \(\phi\).""",
     r"""(a) \(\widehat{\phi}=144/240=0{,}6\). L'estimateur de Yule-Walker d'un AR(1) est \(\widehat{\rho}(1)=0{,}6\) : les deux estimateurs ne diffèrent que par des termes de bord, négligeables quand \(n\) est grand.

(b) L'écart-type asymptotique vaut \(\sqrt{(1-\widehat{\phi}^2)/n}=\sqrt{0{,}64/200}\approx 0{,}0566\), d'où l'intervalle :
\[\left[0{,}6-1{,}96\times 0{,}0566\,;\,0{,}6+1{,}96\times 0{,}0566\right]\approx[0{,}489\,;\,0{,}711]\]"""),
    (r"""Trois modèles ont été estimés sur \(n=150\) observations. On note \(k\) le nombre de coefficients estimés (constante comprise) et \(\widehat{\sigma}^2\) la variance résiduelle : AR(1), \(k=2\), \(\widehat{\sigma}^2=1{,}20\) ; AR(2), \(k=3\), \(\widehat{\sigma}^2=1{,}10\) ; ARMA(2,1), \(k=4\), \(\widehat{\sigma}^2=1{,}09\).

(a) Calculer l'AIC et le BIC de chaque modèle, avec \(\text{AIC}=n\ln\widehat{\sigma}^2+2k\) et \(\text{BIC}=n\ln\widehat{\sigma}^2+k\ln(n)\).

(b) Quel modèle retenir ? Que faut-il encore vérifier ?""",
     r"""(a) Avec \(\ln(150)\approx 5{,}01\), on obtient : AR(1), \(\text{AIC}\approx 27{,}35+4=31{,}35\) et \(\text{BIC}\approx 37{,}37\) ; AR(2), \(\text{AIC}\approx 14{,}30+6=20{,}30\) et \(\text{BIC}\approx 29{,}33\) ; ARMA(2,1), \(\text{AIC}\approx 12{,}93+8=20{,}93\) et \(\text{BIC}\approx 32{,}97\).

(b) Les deux critères retiennent l'AR(2) : le gain d'ajustement de l'ARMA(2,1) ne compense pas son paramètre supplémentaire. Il faut encore vérifier que ses résidus forment un bruit blanc (Ljung-Box avec \(H-2\) degrés de liberté) et que ses coefficients sont significatifs."""),
]
EN['6.2.4'] = [
    (r"""On \(n=200\) centred observations, we obtain \(\sum X_tX_{t-1}=144\) and \(\sum X_{t-1}^2=240\) (sums for \(t\) from 2 to 200), and \(\widehat{\rho}(1)=0.6\).

(a) Compute the least squares estimator of \(\phi\) in an AR(1) and compare it with the Yule-Walker estimator.

(b) Build an asymptotic 95% confidence interval for \(\phi\).""",
     r"""(a) \(\widehat{\phi}=144/240=0.6\). The Yule-Walker estimator of an AR(1) is \(\widehat{\rho}(1)=0.6\): the two estimators differ only by boundary terms, negligible when \(n\) is large.

(b) The asymptotic standard error is \(\sqrt{(1-\widehat{\phi}^2)/n}=\sqrt{0.64/200}\approx 0.0566\), hence the interval:
\[\left[0.6-1.96\times 0.0566\,;\,0.6+1.96\times 0.0566\right]\approx[0.489\,;\,0.711]\]"""),
    (r"""Three models were estimated on \(n=150\) observations. Let \(k\) be the number of estimated coefficients (including the constant) and \(\widehat{\sigma}^2\) the residual variance: AR(1), \(k=2\), \(\widehat{\sigma}^2=1.20\); AR(2), \(k=3\), \(\widehat{\sigma}^2=1.10\); ARMA(2,1), \(k=4\), \(\widehat{\sigma}^2=1.09\).

(a) Compute the AIC and BIC of each model, with \(\text{AIC}=n\ln\widehat{\sigma}^2+2k\) and \(\text{BIC}=n\ln\widehat{\sigma}^2+k\ln(n)\).

(b) Which model should be retained? What still needs to be checked?""",
     r"""(a) With \(\ln(150)\approx 5.01\), we obtain: AR(1), \(\text{AIC}\approx 27.35+4=31.35\) and \(\text{BIC}\approx 37.37\); AR(2), \(\text{AIC}\approx 14.30+6=20.30\) and \(\text{BIC}\approx 29.33\); ARMA(2,1), \(\text{AIC}\approx 12.93+8=20.93\) and \(\text{BIC}\approx 32.97\).

(b) Both criteria retain the AR(2): the improvement in fit of the ARMA(2,1) does not offset its extra parameter. It remains to check that its residuals form a white noise (Ljung-Box with \(H-2\) degrees of freedom) and that its coefficients are significant."""),
]
TFR['6.2.4'] = ["estimer un AR(1) et son intervalle de confiance", "choisir un modèle par l'AIC et le BIC"]
TEN['6.2.4'] = ['estimating an AR(1) and its confidence interval', 'choosing a model with the AIC and the BIC']

# ------------------------------------------------------------------ 6.2.5
FR['6.2.5'] = [
    (r"""Le taux de chômage trimestriel suit l'AR(1) \(X_t=1+0{,}875X_{t-1}+\varepsilon_t\), avec \(\sigma=0{,}2\) point. Le dernier taux observé vaut \(X_T=9\) %.

(a) Calculer la moyenne de long terme du processus.

(b) Prévoir le taux aux horizons de 1, 4 et 8 trimestres.

(c) Donner l'intervalle de prévision à 95 % à l'horizon d'un trimestre, puis l'écart-type de l'erreur à l'horizon de 4 trimestres.""",
     r"""(a) \(\mu=1/(1-0{,}875)=8\) %.

(b) \(\widehat{X}_T(h)=8+0{,}875^h\times(9-8)\) : \(8{,}875\) % à un trimestre, \(8+0{,}586=8{,}586\) % à quatre trimestres et \(8+0{,}344=8{,}344\) % à huit trimestres. La prévision revient progressivement vers 8 %.

(c) À l'horizon 1, l'erreur a pour écart-type \(\sigma=0{,}2\), d'où l'intervalle \([8{,}875-0{,}392\,;\,8{,}875+0{,}392]=[8{,}48\,;\,9{,}27]\). À l'horizon 4, la variance de l'erreur vaut :
\[0{,}04\times\dfrac{1-0{,}875^8}{1-0{,}875^2}\approx 0{,}04\times\dfrac{0{,}656}{0{,}234}\approx 0{,}112\]
soit un écart-type d'environ \(0{,}335\) point."""),
    (r"""Soit \(X_t=\mu+\varepsilon_t+\theta\varepsilon_{t-1}\) un MA(1) inversible, et l'on suppose connus les chocs passés.

(a) Calculer \(\widehat{X}_T(1)\) et \(\widehat{X}_T(2)\).

(b) Calculer les variances des erreurs de prévision correspondantes.""",
     r"""(a) \(X_{T+1}=\mu+\varepsilon_{T+1}+\theta\varepsilon_T\), où \(\varepsilon_T\) est connu : \(\widehat{X}_T(1)=\mu+\theta\varepsilon_T\). \(X_{T+2}=\mu+\varepsilon_{T+2}+\theta\varepsilon_{T+1}\) ne dépend que de chocs futurs : \(\widehat{X}_T(2)=\mu\).

(b) L'erreur à un pas est \(\varepsilon_{T+1}\), de variance \(\sigma^2\) ; l'erreur à deux pas est \(\varepsilon_{T+2}+\theta\varepsilon_{T+1}\), de variance \(\sigma^2(1+\theta^2)=\gamma(0)\). Au-delà d'un pas, la prévision est la moyenne et l'incertitude est celle de la série elle-même."""),
]
EN['6.2.5'] = [
    (r"""The quarterly unemployment rate follows the AR(1) \(X_t=1+0.875X_{t-1}+\varepsilon_t\), with \(\sigma=0.2\) point. The last observed rate is \(X_T=9\)%.

(a) Compute the long-run mean of the process.

(b) Forecast the rate at horizons of 1, 4 and 8 quarters.

(c) Give the 95% forecast interval at a one-quarter horizon, then the standard deviation of the error at a four-quarter horizon.""",
     r"""(a) \(\mu=1/(1-0.875)=8\)%.

(b) \(\widehat{X}_T(h)=8+0.875^h\times(9-8)\): \(8.875\)% at one quarter, \(8+0.586=8.586\)% at four quarters and \(8+0.344=8.344\)% at eight quarters. The forecast gradually reverts to 8%.

(c) At horizon 1, the error has standard deviation \(\sigma=0.2\), hence the interval \([8.875-0.392\,;\,8.875+0.392]=[8.48\,;\,9.27]\). At horizon 4, the error variance is:
\[0.04\times\dfrac{1-0.875^8}{1-0.875^2}\approx 0.04\times\dfrac{0.656}{0.234}\approx 0.112\]
a standard deviation of about \(0.335\) point."""),
    (r"""Let \(X_t=\mu+\varepsilon_t+\theta\varepsilon_{t-1}\) be an invertible MA(1), and assume the past shocks are known.

(a) Compute \(\widehat{X}_T(1)\) and \(\widehat{X}_T(2)\).

(b) Compute the variances of the corresponding forecast errors.""",
     r"""(a) \(X_{T+1}=\mu+\varepsilon_{T+1}+\theta\varepsilon_T\), where \(\varepsilon_T\) is known: \(\widehat{X}_T(1)=\mu+\theta\varepsilon_T\). \(X_{T+2}=\mu+\varepsilon_{T+2}+\theta\varepsilon_{T+1}\) depends only on future shocks: \(\widehat{X}_T(2)=\mu\).

(b) The one-step error is \(\varepsilon_{T+1}\), with variance \(\sigma^2\); the two-step error is \(\varepsilon_{T+2}+\theta\varepsilon_{T+1}\), with variance \(\sigma^2(1+\theta^2)=\gamma(0)\). Beyond one step, the forecast is the mean and the uncertainty is that of the series itself."""),
]
TFR['6.2.5'] = ['prévoir un taux de chômage', "prévoir un MA(1)"]
TEN['6.2.5'] = ['forecasting an unemployment rate', 'forecasting an MA(1)']

# ------------------------------------------------------------------ 6.3.1
FR['6.3.1'] = [
    (r"""Soit \(X_t=X_0+bt+\varepsilon_1+\cdots+\varepsilon_t\) (processus DS) et \(Y_t=a+bt+\varepsilon_t\) (processus TS), où \((\varepsilon_t)\) est un bruit blanc de variance \(\sigma^2\).

(a) Un choc \(\varepsilon_s=1\) survient à la date \(s\). Quel est son effet sur \(X_{s+h}\) et sur \(Y_{s+h}\), pour \(h\geq 1\) ?

(b) On régresse \(X_t\) sur une constante et \(t\) par les moindres carrés. Les résidus sont-ils stationnaires ?""",
     r"""(a) Le choc \(\varepsilon_s\) figure dans tous les \(X_{s+h}\) : son effet est permanent, égal à 1 à tous les horizons. Il ne figure dans \(Y_{s+h}\) que pour \(h=0\) : son effet est nul dès la date suivante.

(b) Non : la régression retire la tendance \(bt\), mais pas la somme \(\varepsilon_1+\cdots+\varepsilon_t\), dont la variance croît avec \(t\). Les résidus restent une marche aléatoire (à un ajustement près) : retirer une tendance ne suffit pas à stationnariser un processus DS."""),
    (r"""On régresse l'une sur l'autre deux séries trimestrielles sur 30 ans : \(R^2=0{,}82\), statistique de Student de la pente égale à 23, statistique de Durbin-Watson égale à 0,15.

(a) Que penser de cette régression ?

(b) Quelle démarche adopter ?""",
     r"""(a) Le \(R^2\) dépasse nettement la statistique de Durbin-Watson, très proche de 0 : les résidus sont très fortement autocorrélés, et la régression est vraisemblablement fallacieuse. La statistique de Student, calculée comme si les résidus formaient un bruit blanc, n'a aucune valeur.

(b) On teste d'abord la racine unitaire de chaque série. Si elles sont I(1), on teste leur cointégration (sous-section 6.4.2) : si elles sont cointégrées, la relation en niveau a un sens, et l'on estime un modèle à correction d'erreur ; sinon, on régresse leurs différences."""),
]
EN['6.3.1'] = [
    (r"""Let \(X_t=X_0+bt+\varepsilon_1+\cdots+\varepsilon_t\) (DS process) and \(Y_t=a+bt+\varepsilon_t\) (TS process), where \((\varepsilon_t)\) is a white noise with variance \(\sigma^2\).

(a) A shock \(\varepsilon_s=1\) occurs at date \(s\). What is its effect on \(X_{s+h}\) and on \(Y_{s+h}\), for \(h\geq 1\)?

(b) \(X_t\) is regressed on a constant and \(t\) by least squares. Are the residuals stationary?""",
     r"""(a) The shock \(\varepsilon_s\) appears in every \(X_{s+h}\): its effect is permanent, equal to 1 at all horizons. It appears in \(Y_{s+h}\) only for \(h=0\): its effect is zero from the next date onwards.

(b) No: the regression removes the trend \(bt\), but not the sum \(\varepsilon_1+\cdots+\varepsilon_t\), whose variance grows with \(t\). The residuals remain a random walk (up to an adjustment): removing a trend is not enough to make a DS process stationary."""),
    (r"""Two quarterly series over 30 years are regressed on each other: \(R^2=0.82\), t-statistic of the slope equal to 23, Durbin-Watson statistic equal to 0.15.

(a) What should be thought of this regression?

(b) What approach should be adopted?""",
     r"""(a) The \(R^2\) clearly exceeds the Durbin-Watson statistic, which is very close to 0: the residuals are very strongly autocorrelated, and the regression is probably spurious. The t-statistic, computed as if the residuals were a white noise, is worthless.

(b) First test each series for a unit root. If they are I(1), test their cointegration (subsection 6.4.2): if they are cointegrated, the relationship in levels makes sense, and an error correction model is estimated; otherwise, their differences are regressed."""),
]
TFR['6.3.1'] = ['effet d’un choc : tendance déterministe ou stochastique', 'diagnostiquer une régression fallacieuse']
TEN['6.3.1'] = ['effect of a shock: deterministic or stochastic trend', 'diagnosing a spurious regression']

# ------------------------------------------------------------------ 6.3.2
FR['6.3.2'] = [
    (r"""Le logarithme du PIB trimestriel d'un pays, sur 120 trimestres, donne la régression de Dickey-Fuller augmentée avec constante et tendance suivante (erreurs-types entre parenthèses) :
\[\widehat{\Delta X_t}=\underset{(0{,}021)}{0{,}052}+\underset{(0{,}0001)}{0{,}0002\,t}-\underset{(0{,}0185)}{0{,}0518}X_{t-1}+\underset{(0{,}09)}{0{,}31}\Delta X_{t-1}\]
(a) Calculer la statistique de test et conclure au niveau de 5 %.

(b) Pourquoi ne pas comparer la statistique au quantile de la loi de Student ?""",
     r"""(a) \(t_{\widehat{\gamma}}=-0{,}0518/0{,}0185=-2{,}80\). Dans la régression avec constante et tendance, la valeur critique à 5 % vaut environ \(-3{,}41\) (un peu moins en petit échantillon). Comme \(-2{,}80>-3{,}41\), on ne rejette pas la racine unitaire : le logarithme du PIB est compatible avec un processus I(1), et les chocs y ont un effet durable.

(b) Sous l'hypothèse nulle, la statistique ne suit pas une loi de Student, même asymptotiquement : sa loi, tabulée par Dickey et Fuller, est décalée vers la gauche. Avec le quantile \(-1{,}64\), on aurait rejeté à tort la racine unitaire."""),
    (r"""Sous l'hypothèse \(\rho=1\), avec \(X_0=0\) et un bruit blanc fort de variance \(\sigma^2\), on a montré que \(\sum_{t=1}^nX_{t-1}\varepsilon_t=\frac{1}{2}\left(X_n^2-\sum_{t=1}^n\varepsilon_t^2\right)\).

(a) Calculer l'espérance des deux membres et vérifier qu'ils sont égaux.

(b) En déduire que \(\frac{1}{n\sigma^2}\sum_{t=1}^nX_{t-1}\varepsilon_t\) est minoré par \(-\frac{1}{2n\sigma^2}\sum_{t=1}^n\varepsilon_t^2\), qui tend vers \(-\frac{1}{2}\). Que dire du signe le plus fréquent de \(\widehat{\rho}-1\) ?""",
     r"""(a) À gauche, chaque terme est d'espérance nulle (\(\varepsilon_t\) est indépendant de \(X_{t-1}\)). À droite, \(\mathbb E[X_n^2]=n\sigma^2\) et \(\mathbb E[\sum\varepsilon_t^2]=n\sigma^2\) : la différence est d'espérance nulle.

(b) Comme \(X_n^2\geq 0\), on a \(\sum X_{t-1}\varepsilon_t\geq-\frac{1}{2}\sum\varepsilon_t^2\) ; divisé par \(n\sigma^2\), le minorant tend vers \(-\frac{1}{2}\) par la loi des grands nombres. Le numérateur normalisé converge vers \((Z^2-1)/2\), qui est négatif dès que \(|Z|<1\), c'est-à-dire avec une probabilité d'environ 68 %. Le dénominateur étant positif, \(\widehat{\rho}-1\) est négatif environ deux fois sur trois : sous la racine unitaire, l'estimateur tend à sous-estimer \(\rho\)."""),
]
EN['6.3.2'] = [
    (r"""The logarithm of a country's quarterly GDP, over 120 quarters, gives the following augmented Dickey-Fuller regression with constant and trend (standard errors in parentheses):
\[\widehat{\Delta X_t}=\underset{(0.021)}{0.052}+\underset{(0.0001)}{0.0002\,t}-\underset{(0.0185)}{0.0518}X_{t-1}+\underset{(0.09)}{0.31}\Delta X_{t-1}\]
(a) Compute the test statistic and conclude at the 5% level.

(b) Why not compare the statistic with the quantile of the Student distribution?""",
     r"""(a) \(t_{\widehat{\gamma}}=-0.0518/0.0185=-2.80\). In the regression with constant and trend, the 5% critical value is about \(-3.41\) (slightly lower in small samples). Since \(-2.80>-3.41\), the unit root is not rejected: log GDP is compatible with an I(1) process, and shocks have a lasting effect on it.

(b) Under the null hypothesis, the statistic does not follow a Student distribution, even asymptotically: its distribution, tabulated by Dickey and Fuller, is shifted to the left. With the quantile \(-1.64\), the unit root would have been wrongly rejected."""),
    (r"""Under the hypothesis \(\rho=1\), with \(X_0=0\) and a strong white noise with variance \(\sigma^2\), we showed that \(\sum_{t=1}^nX_{t-1}\varepsilon_t=\frac{1}{2}\left(X_n^2-\sum_{t=1}^n\varepsilon_t^2\right)\).

(a) Compute the expectation of both sides and check that they are equal.

(b) Deduce that \(\frac{1}{n\sigma^2}\sum_{t=1}^nX_{t-1}\varepsilon_t\) is bounded below by \(-\frac{1}{2n\sigma^2}\sum_{t=1}^n\varepsilon_t^2\), which tends to \(-\frac{1}{2}\). What is the most frequent sign of \(\widehat{\rho}-1\)?""",
     r"""(a) On the left, each term has zero expectation (\(\varepsilon_t\) is independent of \(X_{t-1}\)). On the right, \(\mathbb E[X_n^2]=n\sigma^2\) and \(\mathbb E[\sum\varepsilon_t^2]=n\sigma^2\): the difference has zero expectation.

(b) Since \(X_n^2\geq 0\), \(\sum X_{t-1}\varepsilon_t\geq-\frac{1}{2}\sum\varepsilon_t^2\); divided by \(n\sigma^2\), the lower bound tends to \(-\frac{1}{2}\) by the law of large numbers. The normalised numerator converges to \((Z^2-1)/2\), which is negative as soon as \(|Z|<1\), that is with probability about 68%. Since the denominator is positive, \(\widehat{\rho}-1\) is negative about two times out of three: under the unit root, the estimator tends to underestimate \(\rho\)."""),
]
TFR['6.3.2'] = ['test de Dickey-Fuller augmenté sur le PIB', "asymétrie de l'estimateur sous la racine unitaire"]
TEN['6.3.2'] = ['augmented Dickey-Fuller test on GDP', 'asymmetry of the estimator under the unit root']

# ------------------------------------------------------------------ 6.3.3
FR['6.3.3'] = [
    (r"""Le logarithme d'un indice boursier suit une marche aléatoire avec dérive : \(\Delta X_t=0{,}0004+\varepsilon_t\) (données quotidiennes), avec \(\sigma=0{,}012\).

(a) Prévoir le logarithme de l'indice dans 250 jours de bourse, sachant \(X_T=8\).

(b) Calculer l'écart-type de l'erreur de prévision et l'intervalle de prévision à 95 % pour le logarithme de l'indice, puis pour l'indice lui-même.""",
     r"""(a) \(\widehat{X}_T(250)=8+250\times 0{,}0004=8{,}1\).

(b) L'écart-type vaut \(0{,}012\sqrt{250}\approx 0{,}190\), d'où l'intervalle \([8{,}1-0{,}372\,;\,8{,}1+0{,}372]=[7{,}728\,;\,8{,}472]\) pour le logarithme. En passant à l'exponentielle, fonction croissante, l'intervalle pour l'indice est \([\mathrm{e}^{7{,}728}\,;\,\mathrm{e}^{8{,}472}]\approx[2\,270\,;\,4\,780]\), autour d'une valeur centrale \(\mathrm{e}^{8{,}1}\approx 3\,290\) : à un an, l'incertitude est considérable."""),
    (r"""Une série mensuelle \(X_t\) vérifie \((1-L)(1-L^{12})X_t=(1-0{,}4L)(1-0{,}6L^{12})\varepsilon_t\).

(a) Quelles transformations rendent la série stationnaire ?

(b) Développer le membre de droite et écrire \(W_t:=(1-L)(1-L^{12})X_t\) en fonction des chocs.

(c) Pour quels retards l'autocorrélation de \(W_t\) est-elle non nulle ?""",
     r"""(a) Une différence première et une différence saisonnière d'ordre 12 : c'est le modèle du transport aérien de Box et Jenkins.

(b) \((1-0{,}4L)(1-0{,}6L^{12})=1-0{,}4L-0{,}6L^{12}+0{,}24L^{13}\), d'où :
\[W_t=\varepsilon_t-0{,}4\varepsilon_{t-1}-0{,}6\varepsilon_{t-12}+0{,}24\varepsilon_{t-13}\]
(c) \(W_t\) est un MA(13) dont seuls les coefficients d'ordres 0, 1, 12 et 13 sont non nuls. Les autocovariances non nulles sont celles des retards \(h\) pour lesquels deux de ces ordres diffèrent de \(h\) : \(h=1\), 11, 12 et 13."""),
]
EN['6.3.3'] = [
    (r"""The logarithm of a stock index follows a random walk with drift: \(\Delta X_t=0.0004+\varepsilon_t\) (daily data), with \(\sigma=0.012\).

(a) Forecast the log of the index in 250 trading days, given \(X_T=8\).

(b) Compute the standard deviation of the forecast error and the 95% forecast interval for the log of the index, then for the index itself.""",
     r"""(a) \(\widehat{X}_T(250)=8+250\times 0.0004=8.1\).

(b) The standard deviation is \(0.012\sqrt{250}\approx 0.190\), hence the interval \([8.1-0.372\,;\,8.1+0.372]=[7.728\,;\,8.472]\) for the log. Taking the exponential, an increasing function, the interval for the index is \([\mathrm{e}^{7.728}\,;\,\mathrm{e}^{8.472}]\approx[2\,270\,;\,4\,780]\), around a central value \(\mathrm{e}^{8.1}\approx 3\,290\): one year ahead, the uncertainty is considerable."""),
    (r"""A monthly series \(X_t\) satisfies \((1-L)(1-L^{12})X_t=(1-0.4L)(1-0.6L^{12})\varepsilon_t\).

(a) Which transformations make the series stationary?

(b) Expand the right-hand side and write \(W_t:=(1-L)(1-L^{12})X_t\) in terms of the shocks.

(c) At which lags is the autocorrelation of \(W_t\) non-zero?""",
     r"""(a) A first difference and a seasonal difference of order 12: this is the Box-Jenkins airline model.

(b) \((1-0.4L)(1-0.6L^{12})=1-0.4L-0.6L^{12}+0.24L^{13}\), hence:
\[W_t=\varepsilon_t-0.4\varepsilon_{t-1}-0.6\varepsilon_{t-12}+0.24\varepsilon_{t-13}\]
(c) \(W_t\) is an MA(13) whose only non-zero coefficients are those of orders 0, 1, 12 and 13. The non-zero autocovariances are those of the lags \(h\) at which two of these orders differ by \(h\): \(h=1\), 11, 12 and 13."""),
]
TFR['6.3.3'] = ['prévoir un indice boursier à un an', 'le modèle du transport aérien']
TEN['6.3.3'] = ['forecasting a stock index one year ahead', 'the airline model']

# ------------------------------------------------------------------ 6.4.1
FR['6.4.1'] = [
    (r"""On considère le VAR(1) \(\textbf{X}_t=\textbf{A}\textbf{X}_{t-1}+\boldsymbol{\varepsilon}_t\) avec :
\[\textbf{A}=\begin{pmatrix}0{,}5&0{,}2\\0&0{,}8\end{pmatrix}\]
(a) Le processus est-il stationnaire ?

(b) La variable \(X_1\) cause-t-elle \(X_2\) au sens de Granger ? Et \(X_2\), \(X_1\) ?

(c) Calculer la réponse de \(X_1\), une et deux périodes plus tard, à un choc unitaire sur \(\varepsilon_2\) (sans orthogonalisation).""",
     r"""(a) \(\textbf{A}\) est triangulaire : ses valeurs propres sont ses termes diagonaux, \(0{,}5\) et \(0{,}8\), de module inférieur à 1 ; le processus est stationnaire.

(b) Dans l'équation de \(X_2\), le coefficient de \(X_{1,t-1}\) est nul : \(X_1\) ne cause pas \(X_2\) au sens de Granger. Dans l'équation de \(X_1\), le coefficient de \(X_{2,t-1}\) vaut \(0{,}2\) : \(X_2\) cause \(X_1\).

(c) Les réponses sont données par la deuxième colonne de \(\textbf{A}^j\). On a :
\[\textbf{A}^2=\begin{pmatrix}0{,}25&0{,}26\\0&0{,}64\end{pmatrix}\]
La réponse de \(X_1\) vaut \(0{,}2\) au bout d'une période et \(0{,}26\) au bout de deux : elle croît d'abord, parce que le choc persiste dans \(X_2\), qui continue d'agir sur \(X_1\)."""),
    (r"""Pour tester si \(X_2\) cause \(X_1\) au sens de Granger dans un VAR(4) estimé sur \(n=200\) observations, on compare l'équation de \(X_1\) complète (9 coefficients) à l'équation sans les retards de \(X_2\) (5 coefficients). Les sommes des carrés des résidus valent \(\text{SCR}_C=520\) pour l'équation contrainte et \(\text{SCR}_{NC}=490\) pour l'équation complète.

(a) Calculer la statistique de Fisher.

(b) Conclure au niveau de 5 %, sachant que le quantile à 95 % de la loi de Fisher à 4 et 191 degrés de liberté vaut environ 2,42.""",
     r"""(a) Avec \(q=4\) contraintes et \(n-k=200-9=191\) degrés de liberté :
\[F=\dfrac{(520-490)/4}{490/191}=\dfrac{7{,}5}{2{,}565}\approx 2{,}92\]
(b) Comme \(2{,}92>2{,}42\), on rejette l'hypothèse de non-causalité : le passé de \(X_2\) améliore significativement la prévision de \(X_1\). Cela ne prouve pas que \(X_2\) a un effet causal sur \(X_1\)."""),
]
EN['6.4.1'] = [
    (r"""Consider the VAR(1) \(\textbf{X}_t=\textbf{A}\textbf{X}_{t-1}+\boldsymbol{\varepsilon}_t\) with:
\[\textbf{A}=\begin{pmatrix}0.5&0.2\\0&0.8\end{pmatrix}\]
(a) Is the process stationary?

(b) Does \(X_1\) Granger-cause \(X_2\)? And \(X_2\), \(X_1\)?

(c) Compute the response of \(X_1\), one and two periods later, to a unit shock on \(\varepsilon_2\) (without orthogonalisation).""",
     r"""(a) \(\textbf{A}\) is triangular: its eigenvalues are its diagonal terms, \(0.5\) and \(0.8\), with modulus less than 1; the process is stationary.

(b) In the equation of \(X_2\), the coefficient of \(X_{1,t-1}\) is zero: \(X_1\) does not Granger-cause \(X_2\). In the equation of \(X_1\), the coefficient of \(X_{2,t-1}\) is \(0.2\): \(X_2\) Granger-causes \(X_1\).

(c) The responses are given by the second column of \(\textbf{A}^j\). We have:
\[\textbf{A}^2=\begin{pmatrix}0.25&0.26\\0&0.64\end{pmatrix}\]
The response of \(X_1\) is \(0.2\) after one period and \(0.26\) after two: it first increases, because the shock persists in \(X_2\), which keeps acting on \(X_1\)."""),
    (r"""To test whether \(X_2\) Granger-causes \(X_1\) in a VAR(4) estimated on \(n=200\) observations, the full equation of \(X_1\) (9 coefficients) is compared with the equation without the lags of \(X_2\) (5 coefficients). The residual sums of squares are \(\text{SCR}_C=520\) for the restricted equation and \(\text{SCR}_{NC}=490\) for the full equation.

(a) Compute the Fisher statistic.

(b) Conclude at the 5% level, given that the 95% quantile of the Fisher distribution with 4 and 191 degrees of freedom is about 2.42.""",
     r"""(a) With \(q=4\) restrictions and \(n-k=200-9=191\) degrees of freedom:
\[F=\dfrac{(520-490)/4}{490/191}=\dfrac{7.5}{2.565}\approx 2.92\]
(b) Since \(2.92>2.42\), the non-causality hypothesis is rejected: the past of \(X_2\) significantly improves the forecast of \(X_1\). This does not prove that \(X_2\) has a causal effect on \(X_1\)."""),
]
TFR['6.4.1'] = ['stationnarité, causalité et réponses dans un VAR(1)', 'tester la causalité au sens de Granger']
TEN['6.4.1'] = ['stationarity, causality and responses in a VAR(1)', 'testing Granger causality']

# ------------------------------------------------------------------ 6.4.2
FR['6.4.2'] = [
    (r"""On étudie le prix d'un même produit sur deux marchés, \(P_{1,t}\) et \(P_{2,t}\), tous deux I(1). La régression de \(P_1\) sur \(P_2\) donne \(\widehat{P}_{1,t}=0{,}4+0{,}97P_{2,t}\), et le test de Dickey-Fuller augmenté sans constante sur les résidus donne une statistique de \(-4{,}2\).

(a) Les deux prix sont-ils cointégrés au niveau de 5 % ?

(b) Interpréter économiquement la relation estimée.""",
     r"""(a) Pour deux variables avec constante, la valeur critique asymptotique à 5 % du test d'Engle et Granger vaut \(-3{,}34\). Comme \(-4{,}2<-3{,}34\), on rejette l'absence de cointégration : les deux prix sont cointégrés.

(b) À long terme, \(P_1\approx 0{,}4+0{,}97P_2\) : les deux prix évoluent ensemble, avec un écart à peu près constant (coût de transport ou de transaction). L'arbitrage entre les deux marchés empêche leur écart de dériver durablement : c'est la loi du prix unique."""),
    (r"""Le modèle à correction d'erreur estimé entre la consommation \(C_t\) et le revenu \(R_t\) (en logarithmes, données trimestrielles) s'écrit :
\[\widehat{\Delta C_t}=0{,}002+0{,}35\Delta R_t-0{,}15\left(C_{t-1}-0{,}9R_{t-1}\right)\]
(a) Interpréter les coefficients 0,35, \(-0{,}15\) et 0,9.

(b) Calculer la demi-vie d'un écart à l'équilibre.""",
     r"""(a) 0,9 est l'élasticité de long terme de la consommation au revenu. 0,35 est l'élasticité de court terme : une hausse de 1 % du revenu augmente la consommation de 0,35 % dans le trimestre. \(-0{,}15\) est la vitesse d'ajustement : chaque trimestre, 15 % de l'écart à l'équilibre est corrigé ; si la consommation est au-dessus de son niveau d'équilibre, elle ralentit.

(b) \(\ln(0{,}5)/\ln(0{,}85)\approx 4{,}3\) trimestres, soit un peu plus d'un an."""),
]
EN['6.4.2'] = [
    (r"""We study the price of the same product on two markets, \(P_{1,t}\) and \(P_{2,t}\), both I(1). Regressing \(P_1\) on \(P_2\) gives \(\widehat{P}_{1,t}=0.4+0.97P_{2,t}\), and the augmented Dickey-Fuller test without constant on the residuals gives a statistic of \(-4.2\).

(a) Are the two prices cointegrated at the 5% level?

(b) Give an economic interpretation of the estimated relationship.""",
     r"""(a) For two variables with a constant, the asymptotic 5% critical value of the Engle-Granger test is \(-3.34\). Since \(-4.2<-3.34\), the absence of cointegration is rejected: the two prices are cointegrated.

(b) In the long run, \(P_1\approx 0.4+0.97P_2\): the two prices move together, with a roughly constant gap (transport or transaction cost). Arbitrage between the two markets prevents their gap from drifting durably: this is the law of one price."""),
    (r"""The error correction model estimated between consumption \(C_t\) and income \(R_t\) (in logarithms, quarterly data) is:
\[\widehat{\Delta C_t}=0.002+0.35\Delta R_t-0.15\left(C_{t-1}-0.9R_{t-1}\right)\]
(a) Interpret the coefficients 0.35, \(-0.15\) and 0.9.

(b) Compute the half-life of a deviation from equilibrium.""",
     r"""(a) 0.9 is the long-run elasticity of consumption with respect to income. 0.35 is the short-run elasticity: a 1% rise in income raises consumption by 0.35% within the quarter. \(-0.15\) is the speed of adjustment: each quarter, 15% of the deviation from equilibrium is corrected; if consumption is above its equilibrium level, it slows down.

(b) \(\ln(0.5)/\ln(0.85)\approx 4.3\) quarters, a little over a year."""),
]
TFR['6.4.2'] = ['cointégration de deux prix', "lire un modèle à correction d'erreur"]
TEN['6.4.2'] = ['cointegration of two prices', 'reading an error correction model']

# ------------------------------------------------------------------ 6.5.1
FR['6.5.1'] = [
    (r"""On considère un ARCH(1) avec \(\omega=0{,}4\) et \(\alpha=0{,}5\).

(a) Calculer la variance non conditionnelle et le coefficient d'aplatissement.

(b) Le choc de la veille vaut \(\varepsilon_{t-1}=3\). Calculer la variance conditionnelle de \(\varepsilon_t\) et un intervalle à 95 % pour \(\varepsilon_t\) conditionnellement au passé.""",
     r"""(a) \(\textbf{Var}(\varepsilon_t)=0{,}4/0{,}5=0{,}8\). Comme \(3\alpha^2=0{,}75<1\), le moment d'ordre quatre est fini, et :
\[3\,\dfrac{1-0{,}25}{1-0{,}75}=3\times\dfrac{0{,}75}{0{,}25}=9\]
les queues sont beaucoup plus épaisses que celles d'une loi normale.

(b) \(\sigma_t^2=0{,}4+0{,}5\times 9=4{,}9\), soit \(\sigma_t\approx 2{,}21\). Conditionnellement au passé, \(\varepsilon_t\) suit la loi \(\mathcal N(0\,;4{,}9)\), d'où l'intervalle \([-4{,}34\,;\,4{,}34]\), plus de deux fois plus large qu'en période calme, où \(\sigma_t^2\) est proche de \(\omega=0{,}4\)."""),
    (r"""Sur 1 000 rendements quotidiens, on régresse le carré des résidus sur ses trois premiers retards et l'on obtient \(R^2=0{,}024\).

(a) Mener le test d'Engle au niveau de 5 %, sachant que le quantile à 95 % de la loi du \(\chi^2\) à 3 degrés de liberté vaut 7,81.

(b) Les rendements peuvent-ils être non autocorrélés et pourtant dépendants ?""",
     r"""(a) \(nR^2=1\,000\times 0{,}024=24>7{,}81\) : on rejette l'absence d'effet ARCH.

(b) Oui : dans un modèle ARCH, les rendements forment un bruit blanc (aucune autocorrélation), mais leur variance dépend du passé, si bien que leurs carrés sont autocorrélés. L'absence de corrélation n'implique pas l'indépendance."""),
]
EN['6.5.1'] = [
    (r"""Consider an ARCH(1) with \(\omega=0.4\) and \(\alpha=0.5\).

(a) Compute the unconditional variance and the kurtosis.

(b) Yesterday's shock is \(\varepsilon_{t-1}=3\). Compute the conditional variance of \(\varepsilon_t\) and a 95% interval for \(\varepsilon_t\) conditional on the past.""",
     r"""(a) \(\textbf{Var}(\varepsilon_t)=0.4/0.5=0.8\). Since \(3\alpha^2=0.75<1\), the fourth moment is finite, and:
\[3\,\dfrac{1-0.25}{1-0.75}=3\times\dfrac{0.75}{0.25}=9\]
the tails are much heavier than those of a normal distribution.

(b) \(\sigma_t^2=0.4+0.5\times 9=4.9\), so \(\sigma_t\approx 2.21\). Conditional on the past, \(\varepsilon_t\) follows \(\mathcal N(0\,;4.9)\), hence the interval \([-4.34\,;\,4.34]\), more than twice as wide as in a calm period, when \(\sigma_t^2\) is close to \(\omega=0.4\)."""),
    (r"""On 1,000 daily returns, the squared residuals are regressed on their first three lags, giving \(R^2=0.024\).

(a) Carry out Engle's test at the 5% level, given that the 95% quantile of the \(\chi^2\) distribution with 3 degrees of freedom is 7.81.

(b) Can returns be uncorrelated and yet dependent?""",
     r"""(a) \(nR^2=1\,000\times 0.024=24>7.81\): the absence of ARCH effects is rejected.

(b) Yes: in an ARCH model, returns form a white noise (no autocorrelation), but their variance depends on the past, so their squares are autocorrelated. Absence of correlation does not imply independence."""),
]
TFR['6.5.1'] = ["variance et aplatissement d'un ARCH(1)", "test d'Engle sur des rendements"]
TEN['6.5.1'] = ['variance and kurtosis of an ARCH(1)', "Engle's test on returns"]

# ------------------------------------------------------------------ 6.5.2
FR['6.5.2'] = [
    (r"""Un GARCH(1,1) estimé sur des rendements quotidiens (en %) donne \(\omega=0{,}02\), \(\alpha=0{,}09\) et \(\beta=0{,}89\).

(a) Calculer la variance non conditionnelle et la volatilité annuelle correspondante (250 jours).

(b) Calculer la demi-vie d'un choc de volatilité.

(c) La variance prévue pour demain vaut \(\sigma_{T+1}^2=3\). Prévoir la variance dans 10 jours.""",
     r"""(a) \(\overline{\sigma}^2=0{,}02/(1-0{,}98)=1\), soit une volatilité quotidienne de 1 % et une volatilité annuelle de \(\sqrt{250}\approx 15{,}8\) %.

(b) \(\ln(0{,}5)/\ln(0{,}98)\approx 34{,}3\) jours.

(c) \(\mathbb E[\sigma_{T+10}^2|\mathcal F_T]=1+0{,}98^9\times(3-1)\approx 1+0{,}834\times 2\approx 2{,}67\) : la variance revient lentement vers 1."""),
    (r"""On reprend le GARCH précédent. Un portefeuille de 10 millions d'euros a, conditionnellement au passé, un rendement quotidien de loi \(\mathcal N(0,\sigma_{T+1}^2)\), en %.

(a) Calculer la valeur en risque à 99 % à un jour lorsque \(\sigma_{T+1}^2=3\), puis lorsque \(\sigma_{T+1}^2=1\).

(b) Pourquoi une volatilité historique calculée sur cinq ans donnerait-elle une mesure moins réactive ?""",
     r"""(a) Avec le quantile \(2{,}33\) : \(2{,}33\times\sqrt{3}\times 0{,}01\times 10\) millions, soit environ \(404\,000\) euros en période agitée, contre \(2{,}33\times 1\times 0{,}01\times 10\) millions, soit \(233\,000\) euros en période normale.

(b) Une moyenne sur cinq ans donne le même poids aux observations anciennes et récentes : elle réagit peu à une montée soudaine des turbulences. Le GARCH pondère davantage les chocs récents (\(\alpha\)) et la volatilité de la veille (\(\beta\)), et ajuste immédiatement la mesure du risque."""),
]
EN['6.5.2'] = [
    (r"""A GARCH(1,1) estimated on daily returns (in %) gives \(\omega=0.02\), \(\alpha=0.09\) and \(\beta=0.89\).

(a) Compute the unconditional variance and the corresponding annual volatility (250 days).

(b) Compute the half-life of a volatility shock.

(c) The forecast variance for tomorrow is \(\sigma_{T+1}^2=3\). Forecast the variance in 10 days.""",
     r"""(a) \(\overline{\sigma}^2=0.02/(1-0.98)=1\), a daily volatility of 1% and an annual volatility of \(\sqrt{250}\approx 15.8\)%.

(b) \(\ln(0.5)/\ln(0.98)\approx 34.3\) days.

(c) \(\mathbb E[\sigma_{T+10}^2|\mathcal F_T]=1+0.98^9\times(3-1)\approx 1+0.834\times 2\approx 2.67\): the variance slowly reverts to 1."""),
    (r"""Take the previous GARCH again. A 10-million-euro portfolio has, conditional on the past, a daily return with distribution \(\mathcal N(0,\sigma_{T+1}^2)\), in %.

(a) Compute the one-day 99% value at risk when \(\sigma_{T+1}^2=3\), then when \(\sigma_{T+1}^2=1\).

(b) Why would a historical volatility computed over five years give a less responsive measure?""",
     r"""(a) With the quantile \(2.33\): \(2.33\times\sqrt{3}\times 0.01\times 10\) million, about \(404\,000\) euros in a turbulent period, against \(2.33\times 1\times 0.01\times 10\) million, that is \(233\,000\) euros in a normal period.

(b) An average over five years gives the same weight to old and recent observations: it reacts little to a sudden rise in turbulence. The GARCH gives more weight to recent shocks (\(\alpha\)) and to yesterday's volatility (\(\beta\)), and adjusts the risk measure immediately."""),
]
TFR['6.5.2'] = ["persistance et prévision d'un GARCH(1,1)", 'valeur en risque conditionnelle']
TEN['6.5.2'] = ['persistence and forecasting of a GARCH(1,1)', 'conditional value at risk']

# ------------------------------------------------------------------ 6.6
FR['6.6'] = [
    (r"""Pour chacune des séries suivantes, indiquer la démarche de modélisation à suivre.

(a) Le nombre mensuel de nuitées dans les hôtels d'une région, sur quinze ans.

(b) Les taux d'intérêt à trois mois et à dix ans, mensuels, sur trente ans.

(c) Les rendements quotidiens d'une action, sur dix ans.""",
     r"""(a) Série saisonnière, probablement avec tendance : logarithme, différence saisonnière (et éventuellement différence première), puis identification d'un modèle SARIMA, validé par les résidus et évalué en prévision sur les dernières années.

(b) Deux séries probablement I(1) : on teste leur racine unitaire, puis leur cointégration (théorie de la structure par terme). Si elles sont cointégrées, on estime un modèle à correction d'erreur ; sinon, un VAR sur leurs différences.

(c) Les rendements sont généralement stationnaires et peu autocorrélés : on vérifie l'absence d'autocorrélation, puis on teste les effets ARCH sur leurs carrés et l'on estime un GARCH pour la volatilité."""),
]
EN['6.6'] = [
    (r"""For each of the following series, state the modelling approach to follow.

(a) The monthly number of hotel nights in a region, over fifteen years.

(b) The three-month and ten-year interest rates, monthly, over thirty years.

(c) The daily returns of a stock, over ten years.""",
     r"""(a) A seasonal series, probably with a trend: logarithm, seasonal difference (and possibly a first difference), then identification of a SARIMA model, validated on the residuals and evaluated by forecasting the last years.

(b) Two probably I(1) series: test their unit root, then their cointegration (term structure theory). If they are cointegrated, estimate an error correction model; otherwise, a VAR on their differences.

(c) Returns are generally stationary and weakly autocorrelated: check the absence of autocorrelation, then test for ARCH effects on their squares and estimate a GARCH for the volatility."""),
]
TFR['6.6'] = ['choisir une démarche de modélisation']
TEN['6.6'] = ['choosing a modelling approach']
