"""Équivalents Python des codes R du chapitre 6 (séries temporelles).

Même convention que python_r.py : pour chaque page, les blocs sont dans l'ordre des blocs R du
LaTeX (un bloc par page ici), et le n-ième bloc Python s'affiche à la place du n-ième bloc R quand
le lecteur bascule l'encadré sur Python. Bibliothèques : numpy, pandas, matplotlib, statsmodels et
arch (pip install arch) pour les modèles GARCH. Les tirages aléatoires diffèrent de ceux de R : les
estimations sont proches, pas identiques.
"""

TS = [
    ('6.1.4', ['''import numpy as np
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.stats.diagnostic import acorr_ljungbox

rng = np.random.default_rng(123)
n = 200
eps = rng.normal(size=n)     # Bruit blanc gaussien
marche = np.cumsum(eps)      # Marche aléatoire
fig, ax = plt.subplots(2, 2, figsize=(10, 7))
plot_acf(eps, ax=ax[0, 0], title="Bruit blanc")
plot_pacf(eps, ax=ax[0, 1], title="Bruit blanc")
plot_acf(marche, ax=ax[1, 0], title="Marche aléatoire")
plot_pacf(marche, ax=ax[1, 1], title="Marche aléatoire")
plt.show()
print(acorr_ljungbox(eps, lags=[10]))     # On ne rejette pas le bruit blanc
print(acorr_ljungbox(marche, lags=[10]))  # On rejette très nettement''']),
    ('6.2.4', ['''import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima_process import ArmaProcess
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.stats.diagnostic import acorr_ljungbox

np.random.seed(2026)
# Polynômes AR et MA : (1 - 0,7L) X = (1 + 0,4L) eps
x = ArmaProcess(ar=[1, -0.7], ma=[1, 0.4]).generate_sample(nsample=300)
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
plot_acf(x, ax=ax[0]); plot_pacf(x, ax=ax[1]); plt.show()   # Identification
m1 = ARIMA(x, order=(1, 0, 0)).fit()       # AR(1)
m2 = ARIMA(x, order=(1, 0, 1)).fit()       # ARMA(1,1)
m3 = ARIMA(x, order=(2, 0, 0)).fit()       # AR(2)
print([m.aic for m in (m1, m2, m3)])       # On retient le plus faible
print([m.bic for m in (m1, m2, m3)])
print(m2.summary())                        # Coefficients et erreurs-types
print(acorr_ljungbox(m2.resid, lags=[12], model_df=2))''']),
    ('6.2.5', ['''pred = m2.get_forecast(steps=12)          # Modèle ARMA(1,1) estimé ci-dessus
prev = pred.predicted_mean
bornes = pred.conf_int(alpha=0.05)         # Intervalle de prévision à 95 %
t = np.arange(len(x), len(x) + 12)
plt.plot(x, color="black")
plt.plot(t, prev, color="red")
plt.plot(t, bornes[:, 0], "b--"); plt.plot(t, bornes[:, 1], "b--")
plt.show()''']),
    ('6.3.2', ['''import numpy as np
from statsmodels.tsa.arima_process import ArmaProcess
from statsmodels.tsa.stattools import adfuller, kpss

rng = np.random.default_rng(7)
n = 200
ds = np.cumsum(0.3 + rng.normal(size=n))                       # Marche aléatoire avec dérive
ts_ = 5 + 0.3 * np.arange(1, n + 1) + ArmaProcess(ar=[1, -0.6]).generate_sample(n)  # Tendance déterministe
for nom, serie, reg in [("ds", ds, "ct"), ("ts", ts_, "ct"), ("diff(ds)", np.diff(ds), "c")]:
    stat, pval, lags, nobs, crit, _ = adfuller(serie, regression=reg, autolag="AIC")
    print(nom, "statistique :", round(stat, 3), "valeurs critiques :", crit)
print(kpss(ds, regression="ct"))           # Test KPSS (hypothèse nulle : stationnarité)''']),
    ('6.3.3', ['''import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima_process import ArmaProcess
from statsmodels.tsa.arima.model import ARIMA

np.random.seed(11)
y = np.cumsum(ArmaProcess(ar=[1, -0.5]).generate_sample(200))  # Série I(1) dont la différence est un AR(1)
m = ARIMA(y, order=(1, 1, 0)).fit()
print(m.summary())
pred = m.get_forecast(steps=24)
bornes = pred.conf_int(alpha=0.05)
t = np.arange(200, 224)
plt.plot(y, color="black")
plt.plot(t, pred.predicted_mean, color="red")
plt.plot(t, bornes[:, 0], "b--"); plt.plot(t, bornes[:, 1], "b--")  # L'intervalle s'élargit sans limite
plt.show()''']),
    ('6.4.1', ['''import numpy as np
import pandas as pd
from statsmodels.tsa.api import VAR

rng = np.random.default_rng(3)
n = 300
x1 = np.zeros(n); x2 = np.zeros(n)
for t in range(1, n):
    x1[t] = 0.5 * x1[t - 1] + 0.3 * x2[t - 1] + rng.normal()
    x2[t] = 0.6 * x2[t - 1] + rng.normal()                 # x1 n'influence pas x2
donnees = pd.DataFrame({"x1": x1, "x2": x2})
print(VAR(donnees).select_order(maxlags=8).summary())      # Choix du nombre de retards
modele = VAR(donnees).fit(1)
print(modele.summary())
print(modele.test_causality("x1", ["x2"], kind="f").summary())  # x2 cause x1 au sens de Granger ?
print(modele.test_causality("x2", ["x1"], kind="f").summary())  # x1 cause x2 au sens de Granger ?
modele.irf(10).plot(impulse="x2", response="x1", orth=True)''']),
    ('6.4.2', ['''import numpy as np
import statsmodels.api as sm
from statsmodels.tsa.arima_process import ArmaProcess
from statsmodels.tsa.stattools import adfuller

rng = np.random.default_rng(5)
n = 250
x = np.cumsum(rng.normal(size=n))                         # Série I(1)
y = 2 + 0.8 * x + ArmaProcess(ar=[1, -0.5]).generate_sample(n)   # Cointégrée avec x
etape1 = sm.OLS(y, sm.add_constant(x)).fit()
z = etape1.resid
print(adfuller(z, maxlag=1, regression="n", autolag=None)[0])  # Comparer à -3,34 (5 %), et non à -1,95
dy, dx, z1 = np.diff(y), np.diff(x), z[:-1]
mce = sm.OLS(dy, sm.add_constant(np.column_stack([z1, dx]))).fit()
print(mce.summary())                                      # Le coefficient de z1 doit être négatif''']),
    ('6.5.2', ['''import numpy as np
from statsmodels.stats.diagnostic import acorr_ljungbox
from arch import arch_model                               # pip install arch

rng = np.random.default_rng(42)
n = 2000
omega, alpha, beta = 0.05, 0.08, 0.9
eps = np.zeros(n); sig2 = np.zeros(n); sig2[0] = omega / (1 - alpha - beta)
for t in range(1, n):
    sig2[t] = omega + alpha * eps[t - 1]**2 + beta * sig2[t - 1]
    eps[t] = np.sqrt(sig2[t]) * rng.normal()
print(acorr_ljungbox(eps, lags=[10]))       # Pas d'autocorrélation des rendements
print(acorr_ljungbox(eps**2, lags=[10]))    # Forte autocorrélation des carrés
fit = arch_model(eps, mean="Zero", vol="GARCH", p=1, q=1).fit(disp="off")
print(fit.params)                           # Estimations de omega, alpha et beta
print(fit.forecast(horizon=10).variance)    # Prévision de la variance''']),
]

BLOCS = TS
