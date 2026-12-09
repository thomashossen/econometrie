"""Formulaire imprimable : les formules essentielles de chaque cours, par chapitre.

FORMULES[cours] : liste de (identifiant interne du chapitre, [entrées]) ; chaque entrée est
(libellé français, libellé anglais, formule, remarque française, remarque anglaise). La formule est du LaTeX
rendu par KaTeX à la construction ; une paire (français, anglais) donne deux versions quand la formule contient
du texte. Règles : Var et Cov en gras (\\text{\\textbf{Var}}), espérance \\mathbb{E}[·] (avec des crochets, esperance.crochets), aucune ponctuation dans les
formules. pages_common.py écrit la page formulaire.html (et sa version anglaise)."""

VAR, COV, E = r'\text{\textbf{Var}}', r'\text{\textbf{Cov}}', r'\mathbb{E}'
S = r'\displaystyle\sum'

ECO = [
    ('1', [
        ('Espérance et variance d’une transformation affine', 'Expectation and variance of an affine transformation',
         E + r'(aX+b)=a\,' + E + r'(X)+b\qquad ' + VAR + r'(aX+b)=a^2\,' + VAR + '(X)', '', ''),
        ('Variance et covariance', 'Variance and covariance',
         VAR + r'(X)=' + E + r'(X^2)-' + E + r'(X)^2\qquad ' + COV + r'(X,Y)=' + E + r'(XY)-' + E + r'(X)\,' + E + '(Y)', '', ''),
        ('Variance d’une somme', 'Variance of a sum',
         VAR + r'(X+Y)=' + VAR + r'(X)+' + VAR + r'(Y)+2\,' + COV + '(X,Y)', 'La covariance est nulle si X et Y sont indépendantes.', 'The covariance is zero if X and Y are independent.'),
        ('Coefficient de corrélation linéaire', 'Linear correlation coefficient',
         r'\rho_{X,Y}=\dfrac{' + COV + r'(X,Y)}{\sigma_X\,\sigma_Y}\in[-1\,;1]', '', ''),
        ('Moyenne et variance empiriques', 'Sample mean and variance',
         r'\overline{\textbf{X}}=\dfrac{1}{n}' + S + r'_{i=1}^nX_i\qquad S^2=\dfrac{1}{n-1}' + S + r'_{i=1}^n\left(X_i-\overline{\textbf{X}}\right)^2', 'S² est un estimateur sans biais de la variance.', 'S² is an unbiased estimator of the variance.'),
        ('Théorème central limite', 'Central limit theorem',
         r'\sqrt{n}\,\dfrac{\overline{\textbf{X}}-\mu}{\sigma}\xrightarrow[n\to+\infty]{\mathcal L}\mathcal N(0,1)', '', ''),
        ('Intervalle de confiance d’une moyenne', 'Confidence interval for a mean',
         r'\left[\overline{\textbf{X}}-t_{\alpha/2}\,\dfrac{S}{\sqrt{n}}\ ;\ \overline{\textbf{X}}+t_{\alpha/2}\,\dfrac{S}{\sqrt{n}}\right]', 'Quantile de la loi de Student à n − 1 degrés de liberté (échantillon gaussien).', 'Quantile of the Student distribution with n − 1 degrees of freedom (Gaussian sample).'),
    ]),
    ('2', [
        ('Estimateurs des moindres carrés ordinaires', 'Ordinary least squares estimators',
         r'\widehat{b}=\dfrac{' + S + r'_{i=1}^n(X_i-\overline{\textbf{X}})(Y_i-\overline{\textbf{Y}})}{' + S + r'_{i=1}^n(X_i-\overline{\textbf{X}})^2}\qquad\widehat{a}=\overline{\textbf{Y}}-\widehat{b}\,\overline{\textbf{X}}', 'Modèle Y = a + bX + u.', 'Model Y = a + bX + u.'),
        ('Décomposition de la variance', 'Variance decomposition',
         (r'\text{SCT}=\text{SCE}+\text{SCR}\qquad R^2=\dfrac{\text{SCE}}{\text{SCT}}=1-\dfrac{\text{SCR}}{\text{SCT}}', r'\text{TSS}=\text{ESS}+\text{RSS}\qquad R^2=\dfrac{\text{ESS}}{\text{TSS}}=1-\dfrac{\text{RSS}}{\text{TSS}}'), '', ''),
        ('Variance de la pente et de la perturbation', 'Variance of the slope and of the disturbance',
         (VAR + r'(\widehat{b})=\dfrac{\sigma^2}{' + S + r'_{i=1}^n(X_i-\overline{\textbf{X}})^2}\qquad\widehat{\sigma^2}=\dfrac{\text{SCR}}{n-2}', VAR + r'(\widehat{b})=\dfrac{\sigma^2}{' + S + r'_{i=1}^n(X_i-\overline{\textbf{X}})^2}\qquad\widehat{\sigma^2}=\dfrac{\text{RSS}}{n-2}'), '', ''),
        ('Test de Student d’un coefficient', 'Student test of a coefficient',
         r'T=\dfrac{\widehat{b}-b_0}{\widehat{\sigma}_{\widehat{b}}}', 'Loi de Student à n − 2 degrés de liberté sous H₀ : b = b₀.', 'Student distribution with n − 2 degrees of freedom under H₀: b = b₀.'),
        ('Élasticité et semi-élasticité', 'Elasticity and semi-elasticity',
         r'\ln Y=a+b\ln X\ \Rightarrow\ b=\dfrac{\partial\ln Y}{\partial\ln X}\qquad\ln Y=a+bX\ \Rightarrow\ b=\dfrac{\partial\ln Y}{\partial X}', 'Modèle log-log : variation de Y en % pour une hausse de 1 % de X ; modèle semi-log : 100 b % pour une unité de X.', 'Log-log model: change in Y in % for a 1% rise in X; semi-log model: 100 b % for one unit of X.'),
    ]),
    ('3', [
        ('Estimateur des moindres carrés ordinaires', 'Ordinary least squares estimator',
         r'\widehat{\textbf{b}}=\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{X}^T\textbf{Y}', 'Modèle Y = Xb + u, avec K coefficients.', 'Model Y = Xb + u, with K coefficients.'),
        ('Espérance et variance des estimateurs', 'Expectation and variance of the estimators',
         (E + r'(\widehat{\textbf{b}})=\textbf{b}\qquad ' + VAR + r'(\widehat{\textbf{b}})=\sigma^2\left(\textbf{X}^T\textbf{X}\right)^{-1}\qquad\widehat{\sigma^2}=\dfrac{\text{SCR}}{n-K}', E + r'(\widehat{\textbf{b}})=\textbf{b}\qquad ' + VAR + r'(\widehat{\textbf{b}})=\sigma^2\left(\textbf{X}^T\textbf{X}\right)^{-1}\qquad\widehat{\sigma^2}=\dfrac{\text{RSS}}{n-K}'), 'Sous les hypothèses de Gauss-Markov.', 'Under the Gauss-Markov assumptions.'),
        ('R² ajusté et critères d’information', 'Adjusted R² and information criteria',
         (r'\overline{R^2}=1-\dfrac{(1-R^2)(n-1)}{n-K}\qquad\text{AIC}=n\ln\dfrac{\text{SCR}}{n}+2K\qquad\text{BIC}=n\ln\dfrac{\text{SCR}}{n}+K\ln n', r'\overline{R^2}=1-\dfrac{(1-R^2)(n-1)}{n-K}\qquad\text{AIC}=n\ln\dfrac{\text{RSS}}{n}+2K\qquad\text{BIC}=n\ln\dfrac{\text{RSS}}{n}+K\ln n'), '', ''),
    ]),
    ('3bis', [
        ('Moindres carrés généralisés', 'Generalised least squares',
         (r'\widehat{\textbf{b}}_{\text{MCG}}=\left(\textbf{X}^T\boldsymbol{\Omega}^{-1}\textbf{X}\right)^{-1}\textbf{X}^T\boldsymbol{\Omega}^{-1}\textbf{Y}', r'\widehat{\textbf{b}}_{\text{GLS}}=\left(\textbf{X}^T\boldsymbol{\Omega}^{-1}\textbf{X}\right)^{-1}\textbf{X}^T\boldsymbol{\Omega}^{-1}\textbf{Y}'), 'Perturbations de matrice de variance-covariance σ²Ω, avec Ω connue ; quand Ω est estimée : moindres carrés quasi-généralisés.', 'Disturbances with variance-covariance matrix σ²Ω, with Ω known; when Ω is estimated: feasible generalised least squares.'),
        ('Régression ridge', 'Ridge regression',
         r'\widehat{\textbf{b}}_{\text{ridge}}=\left(\textbf{X}^T\textbf{X}+\lambda\textbf{I}\right)^{-1}\textbf{X}^T\textbf{Y}', 'Le lasso pénalise la somme des |bⱼ| et annule certains coefficients.', 'The lasso penalises the sum of the |bⱼ| and sets some coefficients to zero.'),
        ('Modèle logit et effet marginal', 'Logit model and marginal effect',
         r'p_i=\dfrac{1}{1+\mathrm{e}^{-\textbf{x}_i^T\textbf{b}}}\qquad\dfrac{\partial p_i}{\partial X_{j,i}}=p_i(1-p_i)\,b_j', 'Le rapport des cotes associé à Xⱼ vaut exp(bⱼ).', 'The odds ratio associated with Xⱼ equals exp(bⱼ).'),
    ]),
    ('4', [
        ('Lois des estimateurs (perturbations gaussiennes)', 'Distributions of the estimators (Gaussian disturbances)',
         r'\widehat{\textbf{b}}\sim\mathcal N\left(\textbf{b},\sigma^2\left(\textbf{X}^T\textbf{X}\right)^{-1}\right)\qquad\dfrac{(n-K)\,\widehat{\sigma^2}}{\sigma^2}\sim\chi^2(n-K)', '', ''),
        ('Test de Fisher de q contraintes', 'Fisher test of q constraints',
         (r'F=\dfrac{(\text{SCR}_{\text{c}}-\text{SCR}_{\text{nc}})/q}{\text{SCR}_{\text{nc}}/(n-K)}\sim\mathcal F(q,n-K)', r'F=\dfrac{(\text{RSS}_{\text{r}}-\text{RSS}_{\text{u}})/q}{\text{RSS}_{\text{u}}/(n-K)}\sim\mathcal F(q,n-K)'), 'Modèle contraint (c) et non contraint (nc).', 'Restricted (r) and unrestricted (u) model.'),
        ('Test de Chow', 'Chow test',
         (r'F=\dfrac{\left(\text{SCR}_{\text{c}}-\text{SCR}_1-\text{SCR}_2\right)/K}{\left(\text{SCR}_1+\text{SCR}_2\right)/(n-2K)}\sim\mathcal F(K,n-2K)', r'F=\dfrac{\left(\text{RSS}_{\text{p}}-\text{RSS}_1-\text{RSS}_2\right)/K}{\left(\text{RSS}_1+\text{RSS}_2\right)/(n-2K)}\sim\mathcal F(K,n-2K)'), 'SCR des régressions sur l’échantillon complet et sur chaque sous-échantillon.', 'RSS of the regressions on the pooled sample (p) and on each subsample.'),
        ('Test CUSUM', 'CUSUM test',
         r'W_t=' + S + r'_{s=K+1}^t\dfrac{w_s}{\widehat{\sigma}}\qquad\pm\,a\left(\sqrt{n-K}+\dfrac{2(t-K)}{\sqrt{n-K}}\right)', 'Résidus récursifs wₛ ; a = 0,948 au niveau de 5 %.', 'Recursive residuals wₛ; a = 0.948 at the 5% level.'),
        ('Intervalle de prévision', 'Prediction interval',
         r'\widehat{Y}_0\pm t_{\alpha/2}\,\widehat{\sigma}\sqrt{1+\textbf{x}_0^T\left(\textbf{X}^T\textbf{X}\right)^{-1}\textbf{x}_0}', 'Quantile de Student à n − K degrés de liberté.', 'Student quantile with n − K degrees of freedom.'),
        ('Tests de Jarque-Bera et de Durbin-Watson', 'Jarque-Bera and Durbin-Watson tests',
         r'\text{JB}=\dfrac{n}{6}\left(S^2+\dfrac{(K-3)^2}{4}\right)\qquad\text{DW}=\dfrac{' + S + r'_{t=2}^n\left(\widehat{u}_t-\widehat{u}_{t-1}\right)^2}{' + S + r'_{t=1}^n\widehat{u}_t^2}\approx 2(1-\widehat{\rho})', 'JB : asymétrie S et aplatissement K des résidus, loi du χ² à 2 degrés de liberté.', 'JB: skewness S and kurtosis K of the residuals, χ² distribution with 2 degrees of freedom.'),
        ('Variance robuste de White', 'White robust variance',
         r'\widehat{' + VAR + r'}(\widehat{\textbf{b}})=\left(\textbf{X}^T\textbf{X}\right)^{-1}\left(' + S + r'_{i=1}^n\widehat{u}_i^2\,\textbf{x}_i\textbf{x}_i^T\right)\left(\textbf{X}^T\textbf{X}\right)^{-1}', '', ''),
    ]),
    ('5', [
        ('Exogénéité', 'Exogeneity',
         E + r'(u_i\,|\,\textbf{X})=0\ \Longrightarrow\ ' + COV + r'(X_{j,i},u_i)=0', '', ''),
        ('Variables instrumentales et doubles moindres carrés', 'Instrumental variables and two-stage least squares',
         r'\widehat{\textbf{b}}_{\text{IV}}=\left(\textbf{Z}^T\textbf{X}\right)^{-1}\textbf{Z}^T\textbf{Y}\qquad\widehat{\textbf{b}}_{\text{2SLS}}=\left(\widehat{\textbf{X}}^T\widehat{\textbf{X}}\right)^{-1}\widehat{\textbf{X}}^T\textbf{Y}\qquad\widehat{\textbf{X}}=\textbf{Z}\left(\textbf{Z}^T\textbf{Z}\right)^{-1}\textbf{Z}^T\textbf{X}', '', ''),
        ('Normalité asymptotique', 'Asymptotic normality',
         r'\sqrt{n}\left(\widehat{\textbf{b}}-\textbf{b}\right)\xrightarrow[n\to+\infty]{\mathcal L}\mathcal N\left(\textbf{0},\textbf{V}\right)', 'Fonde les tests de Student et de Wald asymptotiques.', 'Underlies asymptotic Student and Wald tests.'),
    ]),
    ('6', [
        ('Stationnarité faible et autocorrélation', 'Weak stationarity and autocorrelation',
         E + r'(X_t)=\mu\qquad\gamma(h)=' + COV + r'(X_t,X_{t+h})\qquad\rho(h)=\dfrac{\gamma(h)}{\gamma(0)}', 'μ et γ(h) ne dépendent pas de t.', 'μ and γ(h) do not depend on t.'),
        ('Processus AR(1)', 'AR(1) process',
         r'X_t=\phi X_{t-1}+v_t\qquad\rho(h)=\phi^h\qquad\gamma(0)=\dfrac{\sigma^2}{1-\phi^2}', 'Stationnaire si |φ| < 1.', 'Stationary if |φ| < 1.'),
        ('Processus MA(1)', 'MA(1) process',
         (r'X_t=v_t+\theta v_{t-1}\qquad\rho(1)=\dfrac{\theta}{1+\theta^2}\qquad\rho(h)=0\ \text{pour}\ h\geq 2', r'X_t=v_t+\theta v_{t-1}\qquad\rho(1)=\dfrac{\theta}{1+\theta^2}\qquad\rho(h)=0\ \text{for}\ h\geq 2'), '', ''),
        ('Test de Ljung-Box', 'Ljung-Box test',
         r'Q_{\text{LB}}=n(n+2)' + S + r'_{h=1}^H\dfrac{\widehat{\rho}(h)^2}{n-h}', 'Loi du χ² à H degrés de liberté (H − p − q sur des résidus ARMA).', 'χ² distribution with H degrees of freedom (H − p − q on ARMA residuals).'),
        ('Prévision d’un AR(1)', 'Forecast of an AR(1)',
         r'\widehat{X}_T(h)=\mu+\phi^h\left(X_T-\mu\right)\qquad ' + VAR + r'\left(X_{T+h}-\widehat{X}_T(h)\right)=\sigma^2\,\dfrac{1-\phi^{2h}}{1-\phi^2}', '', ''),
        ('Test de Dickey-Fuller augmenté', 'Augmented Dickey-Fuller test',
         r'\Delta X_t=\alpha+\beta t+\gamma X_{t-1}+\delta_1\Delta X_{t-1}+\cdots+\delta_k\Delta X_{t-k}+v_t', 'H₀ : γ = 0 (racine unitaire), à comparer aux valeurs critiques de Dickey-Fuller.', 'H₀: γ = 0 (unit root), to be compared with the Dickey-Fuller critical values.'),
        ('Modèle GARCH(1, 1)', 'GARCH(1, 1) model',
         r'v_t=\sigma_t\eta_t\qquad\sigma_t^2=\omega+\alpha v_{t-1}^2+\beta\sigma_{t-1}^2\qquad\overline{\sigma}^2=\dfrac{\omega}{1-\alpha-\beta}', 'Stationnaire si α + β < 1.', 'Stationary if α + β < 1.'),
    ]),
    ('7', [
        ('Régression de Poisson', 'Poisson regression',
         r'\P(Y_i=y\,|\,\textbf{x}_i)=\dfrac{\mathrm{e}^{-\lambda_i}\lambda_i^y}{y!}\qquad\lambda_i=\exp\left(\textbf{x}_i^T\textbf{b}\right)=' + E + r'(Y_i\,|\,\textbf{x}_i)=' + VAR + r'(Y_i\,|\,\textbf{x}_i)', 'exp(bⱼ) : rapport des taux d’incidence.', 'exp(bⱼ): incidence rate ratio.'),
        ('Loi binomiale négative', 'Negative binomial distribution',
         VAR + r'(Y_i\,|\,\textbf{x}_i)=\lambda_i+\dfrac{\lambda_i^2}{\theta}', 'Surdispersion : variance supérieure à l’espérance.', 'Overdispersion: variance larger than the expectation.'),
        ('Modèle Tobit', 'Tobit model',
         E + r'(Y_i\,|\,\textbf{x}_i)=\Phi(z_i)\,\textbf{x}_i^T\textbf{b}+\sigma\varphi(z_i)\qquad z_i=\dfrac{\textbf{x}_i^T\textbf{b}}{\sigma}\qquad\dfrac{\partial ' + E + r'(Y_i\,|\,\textbf{x}_i)}{\partial x_{i,j}}=\Phi(z_i)\,b_j', '', ''),
        ('Correction de Heckman', 'Heckman correction',
         E + r'(Y_i\,|\,\textbf{x}_i,\textbf{z}_i,D_i=1)=\textbf{x}_i^T\textbf{b}+\rho\sigma\,\lambda\left(\textbf{z}_i^T\textbf{g}\right)\qquad\lambda=\dfrac{\varphi}{\Phi}', 'λ : inverse du ratio de Mills, estimé par un probit de sélection.', 'λ: inverse Mills ratio, estimated by a selection probit.'),
        ('Logit multinomial et logit ordonné', 'Multinomial and ordered logit',
         r'\P(Y_i=j\,|\,\textbf{x}_i)=\dfrac{\exp\left(\textbf{x}_i^T\textbf{b}_j\right)}{' + S + r'_{l=0}^J\exp\left(\textbf{x}_i^T\textbf{b}_l\right)}\qquad\P(Y_i\leq j\,|\,\textbf{x}_i)=\Lambda\left(c_{j+1}-\textbf{x}_i^T\textbf{b}\right)', '', ''),
        ('Régression quantile', 'Quantile regression',
         r'\rho_\tau(u)=u\left(\tau-\mathds{1}_{\{u<0\}}\right)\qquad\widehat{\textbf{b}}(\tau)\in\underset{\textbf{b}}{\text{argmin}}' + S + r'_{i=1}^n\rho_\tau\left(Y_i-\textbf{x}_i^T\textbf{b}\right)', '', ''),
        ('Survie, risque et estimateur de Kaplan-Meier', 'Survival, hazard and Kaplan-Meier estimator',
         r'S(t)=\P(T>t)=\exp\left(-\int_0^th(s)\,\mathrm{d}s\right)\qquad\widehat{S}(t)=\prod_{j\,:\,t_j\leq t}\left(1-\dfrac{d_j}{n_j}\right)', 'd_j : sorties à la date t_j ; n_j : individus encore exposés.', 'd_j: exits at date t_j; n_j: individuals still at risk.'),
        ('Modèle de Cox', 'Cox model',
         r'h(t\,|\,\textbf{x}_i)=h_0(t)\exp\left(\textbf{x}_i^T\textbf{b}\right)\qquad S(t\,|\,\textbf{x}_i)=S_0(t)^{\exp\left(\textbf{x}_i^T\textbf{b}\right)}', 'exp(b_j) : rapport des risques, constant dans le temps.', 'exp(b_j): hazard ratio, constant over time.'),
        ('Lissage de Holt-Winters additif', 'Additive Holt-Winters smoothing',
         r'\ell_t=\alpha(y_t-s_{t-m})+(1-\alpha)(\ell_{t-1}+b_{t-1})\qquad b_t=\beta(\ell_t-\ell_{t-1})+(1-\beta)b_{t-1}\qquad s_t=\gamma(y_t-\ell_t)+(1-\gamma)s_{t-m}\qquad\widehat{y}_{t+h|t}=\ell_t+hb_t+s_{t+h-m}', '', ''),
        ('Modèle du transport aérien', 'Airline model',
         r'(1-L)\left(1-L^{12}\right)\ln y_t=(1+\theta L)\left(1+\Theta L^{12}\right)v_t', 'SARIMA(0,1,1)(0,1,1) de période 12.', 'SARIMA(0,1,1)(0,1,1) with period 12.'),
    ]),
]

IA = [
    ('IAF', [
        ('Fonction softmax et température', 'Softmax function and temperature',
         r'P(i)=\dfrac{\mathrm{e}^{z_i/T}}{' + S + r'_{j}\mathrm{e}^{z_j/T}}', 'Logits zᵢ ; T < 1 concentre, T > 1 aplatit la distribution.', 'Logits zᵢ; T < 1 sharpens, T > 1 flattens the distribution.'),
        ('Attention par produit scalaire normalisé', 'Scaled dot-product attention',
         r'\text{softmax}\left(\dfrac{\textbf{Q}\textbf{K}^T}{\sqrt{d_k}}\right)\textbf{V}', '', ''),
        ('Similarité cosinus', 'Cosine similarity',
         r'\cos(\textbf{u},\textbf{v})=\dfrac{\textbf{u}^T\textbf{v}}{\Vert\textbf{u}\Vert\,\Vert\textbf{v}\Vert}', '', ''),
        ('Perte d’entropie croisée et perplexité', 'Cross-entropy loss and perplexity',
         (r'\mathcal L=-\dfrac{1}{n}' + S + r'_{t=1}^n\ln P_\theta\left(x_t\,|\,x_1,\ldots,x_{t-1}\right)\qquad\text{perplexité}=\mathrm{e}^{\mathcal L}', r'\mathcal L=-\dfrac{1}{n}' + S + r'_{t=1}^n\ln P_\theta\left(x_t\,|\,x_1,\ldots,x_{t-1}\right)\qquad\text{perplexity}=\mathrm{e}^{\mathcal L}'), '', ''),
        ('Taille et coût d’entraînement d’un Transformer', 'Size and training cost of a Transformer',
         r'N\approx 12\,L\,d^2\qquad C\approx 6\,N\,D', 'L blocs de dimension d ; D tokens d’entraînement ; C en opérations.', 'L blocks of dimension d; D training tokens; C in operations.'),
    ]),
    ('IA2', [
        ('Coût d’un appel à une API', 'Cost of an API call',
         (r'\text{coût}=\dfrac{n_{\text{entrée}}\,p_{\text{entrée}}+n_{\text{sortie}}\,p_{\text{sortie}}}{10^6}', r'\text{cost}=\dfrac{n_{\text{in}}\,p_{\text{in}}+n_{\text{out}}\,p_{\text{out}}}{10^6}'), 'Nombres de tokens et prix par million de tokens.', 'Numbers of tokens and prices per million tokens.'),
    ]),
    ('IA3', [
        ('Mémoire d’un modèle quantifié', 'Memory of a quantised model',
         (r'\text{mémoire (octets)}\approx N\times\dfrac{b}{8}', r'\text{memory (bytes)}\approx N\times\dfrac{b}{8}'), 'N paramètres codés sur b bits, plus le cache de contexte.', 'N parameters coded on b bits, plus the context cache.'),
    ]),
    ('IAR', [
        ('Ratio d’impact disparate', 'Disparate impact ratio',
         (r'\text{ratio}=\dfrac{\min\left(s_a,s_b\right)}{\max\left(s_a,s_b\right)}\qquad s_g=\P\left(\widehat{Y}=1\,|\,A=g\right)', r'\text{ratio}=\dfrac{\min\left(s_a,s_b\right)}{\max\left(s_a,s_b\right)}\qquad s_g=\P\left(\widehat{Y}=1\,|\,A=g\right)'), 'Taux de sélection des groupes ; seuil usuel de 0,8 (règle des quatre cinquièmes).', 'Selection rates of the groups; usual threshold of 0.8 (four-fifths rule).'),
        ('Taux de faux positifs et taux de base', 'False positive rate and base rate',
         (r'\text{FPR}=\dfrac{p}{1-p}\times\dfrac{1-\text{VPP}}{\text{VPP}}\times\left(1-\text{FNR}\right)', r'\text{FPR}=\dfrac{p}{1-p}\times\dfrac{1-\text{PPV}}{\text{PPV}}\times\left(1-\text{FNR}\right)'), 'p : taux de base du groupe ; à VPP et FNR égales, des taux de base différents imposent des FPR différents.', 'p: base rate of the group; with equal PPV and FNR, different base rates force different FPR.'),
        ('Plafonds des amendes du règlement sur l’IA', 'Fine caps under the AI regulation',
         (r'\max\left(35;\ 0{,}07\times\text{CA}\right)\qquad\max\left(15;\ 0{,}03\times\text{CA}\right)', r'\max\left(35,\ 0.07\times\text{turnover}\right)\qquad\max\left(15,\ 0.03\times\text{turnover}\right)'), 'En millions d’euros : pratique interdite, puis autres manquements ; le minimum pour une PME.', 'In million euros: prohibited practice, then other infringements; the minimum for an SME.'),
        ('Seuil du risque systémique', 'Systemic risk threshold',
         r'C\approx 6\,N\,D>10^{25}', 'N paramètres, D tokens d’entraînement : risque systémique présumé d’un modèle à usage général.', 'N parameters, D training tokens: presumed systemic risk of a general-purpose model.'),
    ]),
]

DM = [
    ('B.2', [
        ('Décomposition biais-variance', 'Bias-variance decomposition',
         E + r'\left[\left(Y-\widehat{f}(x)\right)^2\right]=\sigma^2+\text{biais}^2+' + VAR + r'\left(\widehat{f}(x)\right)', '', ''),
        ('Indicateurs d’une matrice de confusion', 'Indicators of a confusion matrix',
         (r'\text{sensibilité}=\dfrac{\text{VP}}{\text{VP}+\text{FN}}\qquad\text{spécificité}=\dfrac{\text{VN}}{\text{VN}+\text{FP}}\qquad\text{précision}=\dfrac{\text{VP}}{\text{VP}+\text{FP}}', r'\text{sensitivity}=\dfrac{\text{TP}}{\text{TP}+\text{FN}}\qquad\text{specificity}=\dfrac{\text{TN}}{\text{TN}+\text{FP}}\qquad\text{precision}=\dfrac{\text{TP}}{\text{TP}+\text{FP}}'), '', ''),
        ('Score F1 et réduction des variables', 'F1 score and scaling of the variables',
         (r'F_1=\dfrac{2\times\text{précision}\times\text{sensibilité}}{\text{précision}+\text{sensibilité}}\qquad z=\dfrac{x-\overline{\textbf{x}}}{s}', r'F_1=\dfrac{2\times\text{precision}\times\text{sensitivity}}{\text{precision}+\text{sensitivity}}\qquad z=\dfrac{x-\overline{\textbf{x}}}{s}'), '', ''),
        ('Régressions ridge et lasso', 'Ridge and lasso regressions',
         r'\min_{\textbf{b}}\ ' + S + r'_{i=1}^n\left(Y_i-\textbf{x}_i^T\textbf{b}\right)^2+\lambda' + S + r'_jb_j^2\qquad\min_{\textbf{b}}\ ' + S + r'_{i=1}^n\left(Y_i-\textbf{x}_i^T\textbf{b}\right)^2+\lambda' + S + r'_j|b_j|', 'λ choisi par validation croisée.', 'λ chosen by cross-validation.'),
    ]),
    ('B.2m', [
        ('Règle de Bayes', 'Bayes rule',
         r'\widehat{k}(\textbf{x})=\underset{k}{\text{argmax}}\ \pi_k\,f_k(\textbf{x})', 'πₖ probabilité a priori, fₖ densité de la classe k.', 'πₖ prior probability, fₖ density of class k.'),
        ('Impureté d’un nœud', 'Impurity of a node',
         (r'\text{Gini}=1-' + S + r'_kp_k^2\qquad\text{entropie}=-' + S + r'_kp_k\ln p_k', r'\text{Gini}=1-' + S + r'_kp_k^2\qquad\text{entropy}=-' + S + r'_kp_k\ln p_k'), '', ''),
        ('Neurone formel', 'Artificial neuron',
         r'y=\varphi\left(\textbf{w}^T\textbf{x}+b\right)\qquad\varphi(z)=\dfrac{1}{1+\mathrm{e}^{-z}}', '', ''),
        ('Importance par permutation et valeurs de Shapley', 'Permutation importance and Shapley values',
         r'I_j=e_j-e_0\qquad\varphi_j=' + S + r'_{S\subseteq N\setminus\{j\}}\dfrac{|S|!\,(p-|S|-1)!}{p!}\Big(v(S\cup\{j\})-v(S)\Big)', 'La somme des φⱼ est l’écart entre la prédiction et la prédiction moyenne.', 'The sum of the φⱼ is the gap between the prediction and the average prediction.'),
    ]),
    ('B.3', [
        ('Analyse de variance à un facteur', 'One-way analysis of variance',
         (r'F=\dfrac{\text{SCE}/(K-1)}{\text{SCR}/(n-K)}\sim\mathcal F(K-1,n-K)', r'F=\dfrac{\text{ESS}/(K-1)}{\text{RSS}/(n-K)}\sim\mathcal F(K-1,n-K)'), 'K groupes ; variation inter-groupes et intra-groupes.', 'K groups; between-group and within-group variation.'),
    ]),
    ('B.4', [
        ('Analyse en composantes principales normée', 'Standardised principal component analysis',
         r'\textbf{R}=\dfrac{1}{n}\textbf{Z}^T\textbf{Z}\qquad\textbf{R}\textbf{u}_k=\lambda_k\textbf{u}_k\qquad\textbf{F}_k=\textbf{Z}\textbf{u}_k', 'Z : données centrées réduites ; inertie totale p.', 'Z: centred and scaled data; total inertia p.'),
        ('Part d’inertie et corrélation variable-axe', 'Share of inertia and variable-axis correlation',
         r'\dfrac{\lambda_k}{' + S + r'_{l=1}^p\lambda_l}\qquad r\left(X_j,\textbf{F}_k\right)=\sqrt{\lambda_k}\,u_{j,k}', '', ''),
    ]),
    ('B.5', [
        ('Statistique du χ² et V de Cramér', 'χ² statistic and Cramér’s V',
         r'\chi^2=' + S + r'_{i,j}\dfrac{\left(n_{ij}-n_{i\cdot}n_{\cdot j}/n\right)^2}{n_{i\cdot}n_{\cdot j}/n}\qquad V=\sqrt{\dfrac{\chi^2}{n\min(I-1,J-1)}}', 'L’inertie totale de l’AFC vaut χ²/n.', 'The total inertia of CA equals χ²/n.'),
        ('Distance du χ² entre profils lignes', 'χ² distance between row profiles',
         r"d^2(i,i')=" + S + r"_{j}\dfrac{1}{f_{\cdot j}}\left(\dfrac{f_{ij}}{f_{i\cdot}}-\dfrac{f_{i'j}}{f_{i'\cdot}}\right)^2", '', ''),
    ]),
    ('B.6', [
        ('Inertie de l’ACM et correction de Benzécri', 'Inertia of MCA and Benzécri correction',
         (r'\dfrac{J-Q}{Q}\qquad\tilde{\lambda}=\left(\dfrac{Q}{Q-1}\right)^2\left(\lambda-\dfrac{1}{Q}\right)^2\ \text{si}\ \lambda>\dfrac{1}{Q}', r'\dfrac{J-Q}{Q}\qquad\tilde{\lambda}=\left(\dfrac{Q}{Q-1}\right)^2\left(\lambda-\dfrac{1}{Q}\right)^2\ \text{if}\ \lambda>\dfrac{1}{Q}'), 'J modalités, Q variables.', 'J categories, Q variables.'),
    ]),
    ('B.7', [
        ('Décomposition de l’inertie et critère de Ward', 'Decomposition of inertia and Ward criterion',
         r'I_{\text{tot}}=I_{\text{inter}}+I_{\text{intra}}\qquad\Delta(A,B)=\dfrac{n_An_B}{n_A+n_B}\,d^2\left(\textbf{g}_A,\textbf{g}_B\right)', '', ''),
        ('Indice de silhouette', 'Silhouette index',
         r's(i)=\dfrac{b(i)-a(i)}{\max\left(a(i),b(i)\right)}', 'a : distance moyenne à sa classe ; b : à la classe voisine la plus proche.', 'a: mean distance to its class; b: to the nearest neighbouring class.'),
        ('Règles d’association', 'Association rules',
         (r'\text{confiance}(A\Rightarrow B)=\dfrac{\text{support}(A\cup B)}{\text{support}(A)}\qquad\text{lift}=\dfrac{\text{confiance}(A\Rightarrow B)}{\text{support}(B)}', r'\text{confidence}(A\Rightarrow B)=\dfrac{\text{support}(A\cup B)}{\text{support}(A)}\qquad\text{lift}=\dfrac{\text{confidence}(A\Rightarrow B)}{\text{support}(B)}'), '', ''),
    ]),
]

EA = [
    ('A.5', [
        ('Lire un modèle semi-logarithmique', 'Reading a semi-logarithmic model',
         r'\ln Y=a+bX+u\qquad\dfrac{\Delta Y}{Y}=\mathrm{e}^{b}-1\approx b', 'Une unité de X fait varier Y d’environ 100 b %.', 'One unit of X changes Y by about 100 b %.'),
    ]),
    ('B.9', [
        ('Moyennes mobiles simple et exponentielle', 'Simple and exponential moving averages',
         r'\overline{\textbf{X}}_t^{(T)}=\dfrac{X_t+X_{t-1}+\cdots+X_{t-T+1}}{T}\qquad\overline{\textbf{X}}_t^{(T)}=\overline{\textbf{X}}_{t-1}^{(T)}+\alpha\left(X_t-\overline{\textbf{X}}_{t-1}^{(T)}\right)\qquad\alpha=\dfrac{2}{T+1}', 'Notations du cours ; le MACD est la différence de deux moyennes exponentielles.', 'Notation of the course; the MACD is the difference of two exponential moving averages.'),
        ('Indice de force relative', 'Relative strength index',
         r'\text{RSI}=100-\dfrac{100}{1+H_T/B_T}', 'Hausses moyennes H et baisses moyennes B sur T périodes.', 'Mean rises H and mean falls B over T periods.'),
    ]),
    ('EA.3', [
        ('Estimateur à effets fixes', 'Fixed effects estimator',
         r'Y_{it}-\overline{\textbf{Y}}_i=\left(\textbf{x}_{it}-\overline{\textbf{x}}_i\right)^T\textbf{b}+u_{it}-\overline{\textbf{u}}_i', '', ''),
        ('Effets aléatoires', 'Random effects',
         r'\theta=1-\sqrt{\dfrac{\sigma^2_u}{\sigma^2_u+T\sigma^2_\alpha}}', 'MCO sur les données quasi centrées Y − θȲᵢ.', 'OLS on the quasi-demeaned data Y − θȲᵢ.'),
        ('Test de Hausman', 'Hausman test',
         (r'H=\left(\widehat{\textbf{b}}_{\text{EF}}-\widehat{\textbf{b}}_{\text{EA}}\right)^T\left(\widehat{' + VAR + r'}(\widehat{\textbf{b}}_{\text{EF}})-\widehat{' + VAR + r'}(\widehat{\textbf{b}}_{\text{EA}})\right)^{-1}\left(\widehat{\textbf{b}}_{\text{EF}}-\widehat{\textbf{b}}_{\text{EA}}\right)', r'H=\left(\widehat{\textbf{b}}_{\text{FE}}-\widehat{\textbf{b}}_{\text{RE}}\right)^T\left(\widehat{' + VAR + r'}(\widehat{\textbf{b}}_{\text{FE}})-\widehat{' + VAR + r'}(\widehat{\textbf{b}}_{\text{RE}})\right)^{-1}\left(\widehat{\textbf{b}}_{\text{FE}}-\widehat{\textbf{b}}_{\text{RE}}\right)'), 'Loi du χ² à k degrés de liberté sous H₀.', 'χ² distribution with k degrees of freedom under H₀.'),
        ('Doubles différences', 'Differences in differences',
         (r'\widehat{\delta}=\left(\overline{\textbf{Y}}_{T,\text{après}}-\overline{\textbf{Y}}_{T,\text{avant}}\right)-\left(\overline{\textbf{Y}}_{C,\text{après}}-\overline{\textbf{Y}}_{C,\text{avant}}\right)', r'\widehat{\delta}=\left(\overline{\textbf{Y}}_{T,\text{after}}-\overline{\textbf{Y}}_{T,\text{before}}\right)-\left(\overline{\textbf{Y}}_{C,\text{after}}-\overline{\textbf{Y}}_{C,\text{before}}\right)'), 'Coefficient de Dᵢ × Pₜ dans la régression ; hypothèse des tendances parallèles.', 'Coefficient of Dᵢ × Pₜ in the regression; parallel trends assumption.'),
    ]),
    ('EA.4', [
        ('Estimateur de Wald', 'Wald estimator',
         r'\dfrac{' + E + r'(Y_i\,|\,Z_i=1)-' + E + r'(Y_i\,|\,Z_i=0)}{' + E + r'(D_i\,|\,Z_i=1)-' + E + r'(D_i\,|\,Z_i=0)}', 'Effet local moyen sur les complieurs.', 'Local average effect on the compliers.'),
        ('Régression sur discontinuité', 'Regression discontinuity',
         r'\underset{x\to c^+}{\lim}' + E + r'(Y_i\,|\,X_i=x)-\underset{x\to c^-}{\lim}' + E + r'(Y_i\,|\,X_i=x)', 'Effet au seuil c, estimé par des régressions locales.', 'Effect at the threshold c, estimated by local regressions.'),
        ('Score de propension et contrôle synthétique', 'Propensity score and synthetic control',
         r'p(\textbf{x}_i)=\P\left(D_i=1\,|\,\textbf{x}_i\right)\qquad\widehat{\tau}_t=Y_{1t}-' + S + r'_{j=2}^{J+1}w_jY_{jt}', '', ''),
    ]),
    ('EA.5', [
        ('Glissement annuel d’un indice trimestriel', 'Year-on-year change of a quarterly index',
         r'g_t=\dfrac{I_t}{I_{t-4}}-1', 'Sur une valeur provisoire, citer la date d’extraction.', 'On a provisional value, cite the extraction date.'),
        ('Écart entre prix vendeur et prix acheteur', 'Bid-ask spread',
         r's=10\,000\times\dfrac{p^{\text{vente}}-p^{\text{achat}}}{\left(p^{\text{vente}}+p^{\text{achat}}\right)/2}', 'En points de base, rapporté au cours moyen.', 'In basis points, relative to the mid price.'),
        ('Prix au mètre carré et rendement locatif brut', 'Price per square metre and gross rental yield',
         r'p_{m^2}=\dfrac{\text{valeur foncière}}{\text{surface}}\qquad r=\dfrac{12\times\text{loyer mensuel}}{\text{prix d’achat}}', 'Une seule ligne par vente d’un seul local principal.', 'One row per sale of a single main premises.'),
    ]),
]

FORMULES = {'econometrie': ECO, 'intelligence-artificielle': IA, 'data-mining': DM, 'econometrie-appliquee': EA}


def _crochets(x):
    """Espérance avec des crochets, comme dans le cours : E[X] (esperance.crochets)."""
    from esperance import crochets
    if isinstance(x, str):
        return crochets(x)
    if isinstance(x, tuple):
        return tuple(_crochets(y) for y in x)
    return x


for _L in FORMULES.values():
    for _i, (_ch, _entrees) in enumerate(_L):
        _L[_i] = (_ch, [_crochets(_e) for _e in _entrees])
