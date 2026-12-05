"""Équivalents Python des codes R du chapitre « Apprendre à coder en R ».

Les blocs sont dans l'ordre des blocs R du LaTeX (sous-sections « Prise en main du langage R »
puis « Régressions linéaires et séries temporelles sous R ») : le n-ième bloc Python s'affiche
à la place du n-ième bloc R quand le lecteur bascule l'encadré sur Python.
Bibliothèques : numpy, pandas, matplotlib, scipy, statsmodels (et pmdarima pour le choix
automatique d'un modèle ARMA). Les calculs sur ozone.txt ont été vérifiés : mêmes résultats
qu'en R (statistique de Farrar-Glauber, tests de Student, Shapiro-Wilk, White, Breusch-Godfrey).
"""

PAGES = {'A.5.1': (0, 13), 'A.5.2': (13, 37)}   # page -> blocs [début, fin[

PY = [
# 0 — types
'''type(2)          # int : un entier
type(2.0)        # float : un réel (nombre à virgule flottante)
type("bonjour")  # str : une chaîne de caractères
type(2 < 3)      # bool : un booléen
type([1, 2, 3])  # list : une liste (numpy.array([1, 2, 3]) pour un vecteur numérique)''',
# 1 — arithmétique
'''import math
a = 2 + 2  # Somme
print("La somme de 2 et 2 est", a)  # On affiche la valeur de a
b = 3 - 2  # Différence
print("La différence entre 3 et 2 est", b)
c = 3 / 2  # Quotient
print("Le quotient de 3 par 2 est", c)
d = 3 * 2  # Produit
print("Le produit de 3 et 2 est", d)
e = 3 ** 4  # Puissance
print("Le nombre 3 élevé à la puissance 4 vaut", e)
f = math.sqrt(2)  # Racine carrée
print("La racine carrée de 2 vaut", f)
g = math.floor(-3.4)  # Partie entière
print("La partie entière de -3.4 vaut", g)''',
# 2 — types mêlés
'''h = 4.0 + True  # On additionne un réel et un booléen (True vaut 1)
print("La valeur de h = 4.0 + True est", h, "et son type est", type(h).__name__)
a = 4 / 3  # Division : la valeur précédente de a est écrasée
print("La valeur de 4/3 arrondie au centième est", round(a, 2))''',
# 3 — booléens
'''A = (4 == 4)  # Assertion vraie
print("L'assertion A est", A)  # Valeur de vérité de l'assertion A
B = (4 != 4)  # Assertion fausse
print("L'assertion B est", B)
print("La valeur de vérité de A et B est", A and B)  # Conjonction
print("La valeur de vérité de A ou B est", A or B)   # Disjonction
print("La valeur de vérité de non A est", not A)     # Négation''',
# 4 — chaînes
'''prenom = "Jean"               # On définit une variable textuelle prénom
nom = "Dupont"                # On définit une variable textuelle nom
NOM = nom.upper()             # On met la chaîne de caractères en majuscules
complet = prenom + " " + NOM  # On concatène le prénom et le nom
print(complet)                # On affiche le nom complet''',
# 5 — vecteurs
'''import numpy as np
x = np.array([2, 4, 6])       # Un vecteur numérique
print(x)
y = np.array([1, 3, 5])
print(y)
z = np.repeat(0, 10)          # Répète 10 fois la valeur 0
print(z)
a = np.concatenate([x, y, z]) # Concaténation de vecteurs
print(len(a))                 # Longueur du vecteur a
u = np.arange(3, 16)          # Entiers de 3 à 15 (la borne de droite est exclue)
print(u)
v = np.arange(1, 5.5, 0.5)    # De 1 à 5 avec un pas de 0.5
print(v)
w = np.linspace(1, 5, 10)     # 10 nombres régulièrement espacés de 1 à 5
print(w)
print(w[1])                   # Deuxième terme : en Python, les indices commencent à 0''',
# 6 — répertoire de travail
'''import os
repertoire = "~/Documents/donnees"
os.chdir(os.path.expanduser(repertoire))  # Fixe le répertoire de travail''',
# 7 — import et audit
'''import pandas as pd
db = pd.read_csv("ETHUSDT_1h.csv", sep=",", decimal=".")  # Les en-têtes sont lus par défaut
type(db)     # DataFrame : le tableau de données de pandas
db.info()    # Audit (nom des colonnes, type des variables, valeurs manquantes)
db.shape     # Dimension : (nombre de lignes, nombre de colonnes)
db.shape[0]  # Nombre de lignes (observations « individuelles »)
db.shape[1]  # Nombre de colonnes (variables)''',
# 8 — opérations élémentaires
'''Close = db["Close"]          # On extrait la colonne Close...
type(Close)                  # ... et on obtient une série (pandas.Series)
Close.iloc[-1]               # Dernier cours de clôture de l'ETH
Close.iloc[db.shape[0] - 1]  # Commande équivalente à la ligne précédente
db = db.iloc[:, 1:7]         # On supprime la 1re colonne (on garde les colonnes 2 à 7)
db10 = db.iloc[:10, :]       # Les dix premières lignes de la BDD
db["Date"] = pd.to_datetime(db["Date"], format="%Y-%m-%d %H:%M")  # Conversion des dates
db["Date"].iloc[0]           # Première date d'observation
db["Date"].iloc[-1]          # Dernière date d'observation
db.info()                    # On ré-audite le fichier''',
# 9 — nouvelles colonnes
'''import numpy as np
db["Hausse"] = np.where(db["Close"] > db["Open"], 1, 0)  # Variable binaire
db["Med"] = (db["High"] + db["Low"]) / 2                 # Prix « médian »''',
# 10 — sous-base
'''db_hausse = db[db["Hausse"] == 1]  # Condition : la variable Hausse doit valoir 1
print(db_hausse.shape[0])          # Nombre d'heures où l'ETH a monté''',
# 11 — regroupement (équivalent de dplyr)
'''# pandas joue le rôle de dplyr : regroupement puis agrégation
db.groupby("Hausse").agg(Total_vol=("Volume", "sum"))  # sum ignore les valeurs manquantes''',
# 12 — jointure
'''rep_BTC = "~/Documents/donnees"
os.chdir(os.path.expanduser(rep_BTC))  # On change le répertoire de travail
db2 = pd.read_csv("BTCUSDT_1h.csv", sep=",", decimal=".")
db2 = db2.iloc[:, 1:7]                 # On supprime la 1re colonne
db2["Date"] = pd.to_datetime(db2["Date"], format="%Y-%m-%d %H:%M")
eth = db.iloc[:, [0, 4]].copy()        # Date et cours de clôture de l'ETH
btc = db2.iloc[:, [0, 4]].copy()       # Date et cours de clôture du BTC
eth.columns = ["Date", "Close.ETH"]    # On renomme les colonnes...
btc.columns = ["Date", "Close.BTC"]    # ... pour plus de lisibilité
final_db = pd.merge(eth, btc, on="Date")  # Jointure sur la date''',
# 13 — base revenu / consommation
'''import numpy as np
import pandas as pd
annee  = np.arange(1992, 2002)
revenu = [8000, 9000, 9500, 9500, 9800, 11000, 12000, 13000, 15000, 16000]
conso  = [7390, 8170, 8832, 8653, 8788, 9616, 10593, 11186, 12758, 13870]
db = pd.DataFrame({"annee": annee, "revenu": revenu, "conso": conso})  # Création de la BDD''',
# 14 — régression
'''import statsmodels.formula.api as smf
reg_conso = smf.ols("conso ~ revenu", data=db).fit()  # Régression linéaire
print(reg_conso.summary())                  # Affichage des résultats de la régression
coeff = reg_conso.params                    # Estimateurs des MCO
db["conso_pred"] = reg_conso.fittedvalues   # Valeurs prédites''',
# 15 — graphique
'''import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.scatter(db["revenu"], db["conso"], color="black")  # Nuage de points
x = np.array([db["revenu"].min(), db["revenu"].max()])
ax.plot(x, coeff["Intercept"] + coeff["revenu"] * x, color="red", linewidth=2)  # Droite de régression
ax.set_title("Du lien entre consommation et revenu")
ax.set_xlabel("Revenu (u.a.)")
ax.set_ylabel("Consommation (u.a.)")
fig.savefig("regA12.pdf")  # Exportation au format PDF
plt.close(fig)''',
# 16 — modèle logistique
'''annee = np.arange(1979, 1998)
taux  = [0.0447, 0.0610, 0.0813, 0.1058, 0.1340, 0.1656, 0.2001, 0.2369, 0.2754, 0.3150,
         0.3552, 0.3953, 0.4348, 0.4733, 0.5101, 0.5449, 0.5773, 0.6070, 0.6339]
db = pd.DataFrame({"annee": annee, "taux": taux})  # Création de la BDD
t_min, t_max = 0, 0.8                               # Taux exogènes
db["Y"] = np.log((t_max - db["taux"]) / (db["taux"] - t_min))  # Variable Y

reg_magneto = smf.ols("Y ~ annee", data=db).fit()   # Régression linéaire
print(reg_magneto.summary())
coeff = reg_magneto.params                          # Estimateurs des MCO
db["magneto_pred"] = reg_magneto.fittedvalues       # Valeurs prédites de Y''',
# 17 — taux prédit
'''db["taux_pred"] = (t_max + t_min * np.exp(db["magneto_pred"])) / (np.exp(db["magneto_pred"]) + 1)''',
# 18 — analyse de la variance
'''Y_bar = db["Y"].mean()  # Moyenne empirique de Y
ecart_exp = db["magneto_pred"] - Y_bar
ecart_tot = db["Y"] - Y_bar
ecart_res = db["Y"] - db["magneto_pred"]
SCE = (ecart_exp ** 2).sum()  # Somme des carrés expliquée
SCT = (ecart_tot ** 2).sum()  # Somme des carrés totale
SCR = (ecart_res ** 2).sum()  # Somme des carrés résiduelle
print(SCT - SCE - SCR)        # Vérification : nul aux erreurs d'arrondi près''',
# 19 — import ozone
'''import os
import pandas as pd
# (en Python, on relance le noyau pour repartir d'une mémoire vide)
repertoire = "~/Documents/donnees"  # Chemin du fichier
os.chdir(os.path.expanduser(repertoire))              # Fixe le répertoire de travail
ozone = pd.read_csv("ozone.txt", sep=";", decimal=".") # Import
ozone.columns = ozone.columns.str.strip()             # Noms de colonnes sans espaces
ozone.info()                                          # Audit de la base de données''',
# 20 — dates
'''ozone["Date"] = pd.to_datetime(ozone["Date"].astype(str), format="%Y%m%d")  # Conversion des dates
ozone.info()  # Nouvel audit de la base de données''',
# 21 — corrélations et Farrar-Glauber
'''import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

def farrar_glauber(X):
    """Test de Farrar-Glauber : statistique du khi-deux et p-value."""
    n, k = X.shape
    D = np.linalg.det(np.corrcoef(X, rowvar=False))
    chi2 = -(n - 1 - (2 * k + 5) / 6) * np.log(D)
    return chi2, stats.chi2.sf(chi2, k * (k - 1) / 2)

db = ozone.iloc[:, [1, 2, 3, 10]]  # Colonnes O3, T12, T15 et Vx
Xa = ozone.iloc[:, [2, 3, 10]]     # Variables explicatives
cor_o3 = db.corr()                 # Matrice des corrélations
fig, ax = plt.subplots()
im = ax.imshow(cor_o3, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(4), cor_o3.columns)
ax.set_yticks(range(4), cor_o3.columns)
for i in range(4):
    for j in range(4):
        ax.text(j, i, f"{cor_o3.iloc[i, j]:.2f}", ha="center", va="center")
fig.colorbar(im)
fig.savefig("corplot.pdf")         # Export de la matrice des corrélations
plt.close(fig)
print(farrar_glauber(Xa))          # Test de multicolinéarité des régresseurs''',
# 22 — nouveau test
'''Xb = ozone.iloc[:, [3, 10]]   # Nouvelles variables explicatives : T15 et Vx
print(farrar_glauber(Xb))     # Statistique 1.1552 : plus de multicolinéarité détectée''',
# 23 — régression et export
'''import statsmodels.formula.api as smf
from statsmodels.iolib.summary2 import summary_col
reg = smf.ols("O3 ~ T15 + Vx", data=ozone).fit()  # Régression linéaire multiple
print(reg.summary())                              # Résumé de la régression

tableau = summary_col(reg, stars=True, float_format="%.4f",
                      model_names=["Concentration en ozone (ppm)"],
                      info_dict={"Observations": lambda r: f"{int(r.nobs)}"})
with open("regO3.html", "w", encoding="utf-8") as f:  # Export de la table de régression
    f.write(tableau.as_html())''',
# 24 — tests de Student
'''b0, b1, b2 = reg.params        # Estimateurs des MCO de b0, b1 et b2
Omega = reg.cov_params()       # Matrice des variances-covariances des MCO
s0, s1, s2 = np.sqrt(np.diag(Omega))  # Erreurs-types
t0 = abs((b0 - 35) / s0)       # Statistique de Student pour b0 = 35
t1 = (b1 - 2) / s1             # Statistique de Student pour b1 = 2
t2 = (b2 - 1) / s2             # Statistique de Student pour b2 = 1
ddl = reg.df_resid             # Nombre d'obs. moins nombre de paramètres
p0 = 2 * (1 - stats.t.cdf(t0, ddl))  # p-value pour un test bilatéral
p1 = 1 - stats.t.cdf(t1, ddl)        # p-value pour un test unilatéral à droite
p2 = stats.t.cdf(t2, ddl)            # p-value pour un test unilatéral à gauche''',
# 25 — combinaison linéaire
'''c12 = Omega.iloc[1, 2]                  # Cov(b1, b2) dans la matrice 3 x 3
v12 = s1**2 + 9 * s2**2 - 6 * c12       # Variance estimée de b1 - 3 b2
s12 = np.sqrt(v12)                      # Erreur-type
t12 = abs((b1 - 3 * b2) / s12)          # Statistique de Student
p12 = 2 * (1 - stats.t.cdf(t12, ddl))   # p-value pour le test bilatéral
print(reg.t_test("T15 - 3*Vx = 0"))     # Même test, directement''',
# 26 — Shapiro-Wilk
'''res = reg.resid          # Résidus du modèle
print(stats.shapiro(res))  # Test de Shapiro-Wilk''',
# 27 — graphiques des résidus
'''fig, axes = plt.subplots(1, 2, figsize=(10, 4))  # Deux graphes sur une ligne
axes[0].scatter(ozone["T15"], res)
axes[0].axhline(0, color="black")  # Axe des abscisses pour plus de lisibilité
axes[0].set_xlabel("Température à 15 h")
axes[0].set_ylabel("Résidu")
axes[1].scatter(ozone["Vx"], res)
axes[1].axhline(0, color="black")
axes[1].set_xlabel("Vitesse du vent")
fig.savefig("resreg.pdf")          # Exportation des graphiques
plt.close(fig)''',
# 28 — test de White
'''import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan
Z = pd.DataFrame({"T15": ozone["T15"], "Vx": ozone["Vx"],
                  "T15xVx": ozone["T15"] * ozone["Vx"],
                  "T15_2": ozone["T15"] ** 2, "Vx_2": ozone["Vx"] ** 2})
stat_W, p_W, _, _ = het_breuschpagan(res, sm.add_constant(Z))  # Test de White
print(stat_W, p_W)  # 5.5484 et 0.3527''',
# 29 — Breusch-Godfrey
'''from statsmodels.stats.diagnostic import acorr_breusch_godfrey
stat_BG, p_BG, _, _ = acorr_breusch_godfrey(reg, nlags=12)  # Test de Breusch-Godfrey
print(stat_BG, p_BG)  # 14.142 et 0.2917''',
# 30 — import BTC
'''import os
import pandas as pd
repertoire = "~/Documents/donnees"  # Chemin du fichier
os.chdir(os.path.expanduser(repertoire))              # Fixe le répertoire de travail
btc = pd.read_csv("BTCUSDT_1h.csv", sep=",", decimal=".")  # Import
btc.info()                                            # Audit de la base de données''',
# 31 — cours du Bitcoin
'''import matplotlib.pyplot as plt
btc["Date"] = pd.to_datetime(btc["Date"], format="%Y-%m-%d %H:%M")  # Conversion
btc.info()  # Vérification du changement
fig, ax = plt.subplots()
ax.plot(btc["Date"], btc["Close"])                    # Courbe
ax.set_title("Evolution du cours horaire du Bitcoin")
ax.set_ylabel("Prix d'un bitcoin en tethers (USDT)")
fig.savefig("Evolution BTC.pdf")                      # Sauvegarde au format PDF
plt.close(fig)''',
# 32 — rendements
'''from matplotlib.ticker import PercentFormatter
btc["Last"] = btc["Close"].shift(1)                          # Variable retardée d'une période
btc["Return"] = (btc["Close"] - btc["Last"]) / btc["Last"]   # Rendements horaires
fig, ax = plt.subplots()
ax.plot(btc["Date"], btc["Return"])
ax.set_title("Evolution des rendements du Bitcoin")
ax.set_ylabel("Rendement d'un bitcoin en tethers (USDT)")
ax.yaxis.set_major_formatter(PercentFormatter(1.0))
fig.savefig("Rendements BTC.pdf")
plt.close(fig)''',
# 33 — test ADF
'''from statsmodels.tsa.stattools import adfuller
r = btc["Return"].dropna()
stat_ADF, p_ADF, *_ = adfuller(r)  # Test de Dickey-Fuller augmenté
print(stat_ADF, p_ADF)''',
# 34 — ACF et PACF
'''from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
fig = plot_acf(r)
fig.savefig("ACF.pdf")
plt.close(fig)
fig = plot_pacf(r)
fig.savefig("PACF.pdf")
plt.close(fig)''',
# 35 — choix automatique du modèle ARMA
'''import pmdarima as pm  # pip install pmdarima
X = r.iloc[:-24]       # Retrait des 24 dernières observations
modele = pm.auto_arima(X, d=0, max_p=44, max_q=27, information_criterion="aic")
print(modele.summary())  # Meilleur modèle ARMA selon l'AIC''',
# 36 — prévisions ARMA(1,1)
'''from statsmodels.tsa.arima.model import ARIMA
model = ARIMA(X.values, order=(1, 0, 1)).fit()  # Estimation du modèle ARMA(1,1)
pred = model.get_forecast(steps=24)             # Prévisions des 24 prochaines valeurs
print(pred.predicted_mean, pred.conf_int())
print(r.iloc[-24:])                             # Comparaison avec la réalité''',
]

assert len(PY) == 37

# Data mining et trading : voir python_dm.py
from python_dm import BLOCS as _BLOCS  # noqa: E402
for _page, _blocs in _BLOCS:
    PAGES[_page] = (len(PY), len(PY) + len(_blocs))
    PY.extend(_blocs)

# Chapitre 6 (séries temporelles) : voir python_ts.py
from python_ts import BLOCS as _BLOCS_TS  # noqa: E402
for _page, _blocs in _BLOCS_TS:
    PAGES[_page] = (len(PY), len(PY) + len(_blocs))
    PY.extend(_blocs)

# Économétrie appliquée, chapitre 3 (données de panel et évaluation des politiques) : voir ea/ea_donnees.py
from ea.ea_donnees import PY as _PY_EA  # noqa: E402
for _page, _blocs in sorted(_PY_EA.items()):
    PAGES[_page] = (len(PY), len(PY) + len(_blocs))
    PY.extend(_blocs)

# Économétrie, chapitre 7 (compléments) : voir cp/cp_donnees.py
from cp.cp_donnees import PY as _PY_CP  # noqa: E402
for _page, _blocs in sorted(_PY_CP.items()):
    PAGES[_page] = (len(PY), len(PY) + len(_blocs))
    PY.extend(_blocs)

# Pages ajoutées dans des chapitres existants : voir plus/plus_donnees.py
from plus.plus_donnees import PY as _PY_PL  # noqa: E402
for _page, _blocs in sorted(_PY_PL.items()):
    PAGES[_page] = (len(PY), len(PY) + len(_blocs))
    PY.extend(_blocs)
