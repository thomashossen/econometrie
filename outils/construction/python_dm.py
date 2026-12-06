"""Équivalents Python des codes R du data mining (chapitres 2 à 7) et du trading algorithmique.

Même convention que python_r.py : pour chaque page, les blocs sont dans l'ordre des blocs R du
LaTeX, et le n-ième bloc Python s'affiche à la place du n-ième bloc R quand le lecteur bascule
l'encadré sur Python. Bibliothèques : numpy, pandas, matplotlib, scipy, statsmodels,
scikit-learn, seaborn et mplfinance (pip install mplfinance).
Vérifications (même données qu'en R) : ANOVA à un et deux facteurs, tests de Tukey, de
Shapiro-Wilk et de Levene, valeurs propres de l'ACP, de l'AFC et de l'ACM, corrections de Benzécri
et de Greenacre, khi-deux, contributions et cos² ; SVM et indicateurs techniques (bandes de
Bollinger, MACD, RSI) et backtest comparés sur des données simulées.
"""

INSTALL = '''import os
repertoire = "~/Documents/donnees"
os.chdir(os.path.expanduser(repertoire))  # Répertoire de travail (on part d'une session Python neuve)'''

SPLIT_IRIS = '''iris = load_iris(as_frame=True)  # La base iris est fournie avec scikit-learn
X = iris.data
y = iris.target.map(dict(enumerate(iris.target_names)))  # Espèce en toutes lettres
X_train, X_test, y_train, y_test = train_test_split(X, y, train_size=0.80, random_state=1)'''

DM = [
    ('B.2.2', [
        INSTALL,
        '''import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree''',
        SPLIT_IRIS,
        '''treeModel = DecisionTreeClassifier(random_state=1).fit(X_train, y_train)
plt.figure(figsize=(12, 8))
plot_tree(treeModel, feature_names=list(X.columns), class_names=list(treeModel.classes_), filled=True)
plt.savefig("decision_tree.pdf")
plt.close()''',
        '''from sklearn.ensemble import RandomForestClassifier
iris_rf = RandomForestClassifier(n_estimators=500, oob_score=True, random_state=1).fit(X_train, y_train)
print("Taux d'erreur OOB :", 1 - iris_rf.oob_score_)''',
        '''importance = pd.Series(iris_rf.feature_importances_, index=X.columns)  # Baisse moyenne de l'indice de Gini
importance.sort_values().plot.barh(title="Importance des variables")
plt.savefig("gini.pdf")
plt.close()''',
        '''opt_rf = RandomForestClassifier(warm_start=True, oob_score=True, random_state=1)
erreurs = []
for n in range(15, 201):  # En deçà d'une quinzaine d'arbres, l'erreur OOB n'est pas calculable
    opt_rf.set_params(n_estimators=n).fit(X_train, y_train)  # On ajoute un arbre à la forêt
    erreurs.append(1 - opt_rf.oob_score_)
plt.plot(range(15, 201), erreurs)
plt.title("Evolution du taux d'erreur OOB")
plt.xlabel("Nombre d'arbres")
plt.ylabel("Taux d'erreur OOB")
plt.savefig("error.pdf")
plt.close()''',
        '''final_rf = RandomForestClassifier(n_estimators=75, random_state=1).fit(X_train, y_train)
iris_pred = final_rf.predict(X_test)
print(pd.crosstab(iris_pred, y_test))  # Matrice de confusion''',
    ]),
    ('B.2.3', [
        INSTALL,
        '''import pandas as pd
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline''',
        '''# La base WeatherPlay du package partykit de R, saisie directement
WeatherPlay = pd.DataFrame({
    "outlook": ["sunny", "sunny", "overcast", "rainy", "rainy", "rainy", "overcast",
                "sunny", "sunny", "rainy", "sunny", "overcast", "overcast", "rainy"],
    "temperature": [85, 80, 83, 70, 68, 65, 64, 72, 69, 75, 75, 72, 81, 71],
    "humidity": [85, 90, 86, 96, 80, 70, 65, 95, 70, 80, 70, 90, 75, 91],
    "windy": [False, True, False, False, False, True, True, False, False, False, True, True, False, True],
    "play": ["no", "no", "yes", "yes", "yes", "no", "yes", "no", "yes", "yes", "yes", "yes", "yes", "no"]})
WeatherPlay["wind"] = WeatherPlay["windy"].map({True: 1, False: -1})
WeatherPlay["outl"] = WeatherPlay["outlook"].map({"sunny": 1, "overcast": 0, "rainy": -1})''',
        '''WeatherPlay["rowNb"] = range(1, len(WeatherPlay) + 1)
train_temp = WeatherPlay[(WeatherPlay["rowNb"] == 1) | (WeatherPlay["rowNb"] > 4)]
test_temp = WeatherPlay[(WeatherPlay["rowNb"] > 1) & (WeatherPlay["rowNb"] < 5)]''',
        '''colonnes = ["temperature", "humidity", "wind", "outl", "play"]
train = train_temp[colonnes]
test = test_temp[colonnes]''',
        '''# Comme svm() en R : variables centrées-réduites, noyau (gamma <x, x'>)^degré avec gamma = 1/4
svm = make_pipeline(StandardScaler(), SVC(kernel="poly", degree=2, gamma=1 / 4, coef0=0))
svm.fit(train.iloc[:, :4], train["play"])
print(pd.crosstab(svm.predict(train.iloc[:, :4]), train["play"]))
svm_pred = svm.predict(test.iloc[:, :4])
print(pd.crosstab(svm_pred, test["play"]))''',
    ]),
    ('B.2.4', [
        INSTALL,
        '''import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier''',
        SPLIT_IRIS,
        '''# Deux neurones cachés, pénalisation 1e-5, 50 itérations au plus (algorithme quasi-newtonien, comme nnet)
nn = MLPClassifier(hidden_layer_sizes=(2,), activation="logistic", solver="lbfgs",
                   alpha=1e-5, max_iter=50, random_state=1).fit(X_train, y_train)
print(pd.crosstab(nn.predict(X_train), y_train))''',
        '''iris_pred = nn.predict(X_test)
print(pd.crosstab(iris_pred, y_test))''',
    ]),
    ('B.3.1', [
        '''import pandas as pd
Region = ["R1"] * 10 + ["R2"] * 10 + ["R3"] * 10 + ["R4"] * 10
Congestion = [61, 59, 53, 48, 48, 45, 46, 46, 43, 44,
              51, 42, 41, 39, 37, 39, 41, 39, 37, 37,
              68, 43, 39, 39, 35, 34, 31, 31, 30, 29,
              46, 42, 43, 41, 36, 36, 30, 26, 24, 19]
database = pd.DataFrame({"Region": Region, "Congestion": Congestion})''',
        '''import matplotlib.pyplot as plt
ax = database.boxplot(column="Congestion", by="Region", grid=False)  # Boxplots par région
means = database.groupby("Region")["Congestion"].mean()  # Moyennes régionales
ax.plot(range(1, 5), means.values, "x", color="black")  # On ajoute les moyennes (croix)
plt.savefig("boxplot.pdf")  # On exporte les boxplots
plt.close()''',
        '''import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
anova1F = smf.ols("Congestion ~ C(Region)", data=database).fit()  # ANOVA à un facteur
print(anova_lm(anova1F))  # Affichage du tableau de l'ANOVA''',
        '''from statsmodels.stats.multicomp import pairwise_tukeyhsd
print(pairwise_tukeyhsd(database["Congestion"], database["Region"]))  # Test HSD de Tukey''',
    ]),
    ('B.3.2', [
        '''import pandas as pd
Image = ["Neutre"] * 20 + ["Joie"] * 20 + ["Colère"] * 20
Son = (["Disney"] * 10 + ["Horreur"] * 10) * 3
RED = [138, 95, 87, 107, 82, 91, 147, 110, 86, 105,
       67, 97, 77, 105, 101, 106, 63, 80, 109, 93,
       142, 91, 157, 150, 184, 125, 145, 129, 146, 95,
       75, 62, 97, 95, 105, 102, 64, 97, 97, 78,
       130, 101, 134, 97, 176, 176, 156, 174, 120, 116,
       104, 77, 94, 104, 98, 110, 108, 97, 114, 101]
db = pd.DataFrame({"RED": RED, "Image": Image, "Son": Son})''',
        '''from scipy import stats
# Test de Shapiro-Wilk dans chacune des six cases (Image, Son)
print(db.groupby(["Image", "Son"])["RED"].apply(lambda x: stats.shapiro(x).pvalue))
# Test de Levene d'homogénéité des variances entre les six cases (centré sur la médiane, comme rstatix)
cases = [g["RED"].values for _, g in db.groupby(["Image", "Son"])]
print(stats.levene(*cases, center="median"))''',
        '''import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
anova2F = smf.ols("RED ~ C(Image) * C(Son)", data=db).fit()  # * : effets principaux et interaction
print(anova_lm(anova2F))  # Sommes des carrés séquentielles, comme aov''',
        '''import numpy as np
from itertools import combinations
from scipy.stats import studentized_range

def TukeyHSD(modele, groupes, y):
    """Comme TukeyHSD de R : comparaisons deux à deux des moyennes, avec la variance
    résiduelle du modèle complet."""
    moy, eff = y.groupby(groupes).mean(), y.groupby(groupes).size()
    k, mse, ddl = len(moy), modele.mse_resid, modele.df_resid
    q = studentized_range.ppf(0.95, k, ddl)
    lignes = []
    for a, b in combinations(moy.index, 2):
        diff = moy[b] - moy[a]
        se = np.sqrt(mse / 2 * (1 / eff[a] + 1 / eff[b]))
        lignes.append([b + "-" + a, diff, diff - q * se, diff + q * se, studentized_range.sf(abs(diff) / se, k, ddl)])
    return pd.DataFrame(lignes, columns=["", "diff", "lwr", "upr", "p adj"]).set_index("")

print(TukeyHSD(anova2F, db["Image"], db["RED"]))  # Effet de l'image
print(TukeyHSD(anova2F, db["Son"], db["RED"]))  # Effet du son
print(TukeyHSD(anova2F, db["Image"] + ":" + db["Son"], db["RED"]))  # Effets d'interaction''',
        '''import matplotlib.pyplot as plt
import seaborn as sns  # Pour des graphiques avancés
sns.pointplot(data=db, x="Image", y="RED", hue="Son", errorbar="se", dodge=0.2)  # Moyennes et erreurs-types
sns.stripplot(data=db, x="Image", y="RED", hue="Son", dodge=True, alpha=0.4, legend=False)  # Observations
plt.savefig("anova_graph.pdf")  # Exportation du graphique des interactions
plt.close()''',
    ]),
    ('B.4.4', [
        '''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# Les onze premiers athlètes de la base decathlon2 (package factoextra de R), dix épreuves
decathlon2 = pd.DataFrame(
    [[11.04, 7.58, 14.83, 2.07, 49.81, 14.69, 43.75, 5.02, 63.19, 291.7],
     [10.76, 7.40, 14.26, 1.86, 49.37, 14.05, 50.72, 4.92, 60.15, 301.5],
     [11.02, 7.23, 14.25, 1.92, 48.93, 14.99, 40.87, 5.32, 62.77, 280.1],
     [11.34, 7.09, 15.19, 2.10, 50.42, 15.31, 46.26, 4.72, 63.44, 276.4],
     [11.13, 7.30, 13.48, 2.01, 48.62, 14.17, 45.67, 4.42, 55.37, 268.0],
     [10.83, 7.31, 13.76, 2.13, 49.91, 14.38, 44.41, 4.42, 56.37, 285.1],
     [11.64, 6.81, 14.57, 1.95, 50.14, 14.93, 47.60, 4.92, 52.33, 262.1],
     [11.37, 7.56, 14.41, 1.86, 51.10, 15.06, 44.99, 4.82, 57.19, 285.1],
     [11.33, 6.97, 14.09, 1.95, 49.48, 14.48, 42.10, 4.72, 55.40, 282.0],
     [11.33, 7.27, 12.68, 1.98, 49.20, 15.29, 37.92, 4.62, 57.44, 266.6],
     [11.36, 6.80, 13.46, 1.86, 51.16, 15.67, 40.49, 5.02, 54.68, 291.7]],
    index=["SEBRLE", "CLAY", "BERNARD", "YURKOV", "ZSIVOCZKY", "McMULLEN",
           "MARTINEAU", "HERNU", "BARRAS", "NOOL", "BOURGUIGNON"],
    columns=["X100M", "LONG.JUMP", "SHOT.PUT", "HIGH.JUMP", "X400M",
             "X110M.HURDLE", "DISCUS", "POLE.VAULT", "JAVELINE", "X1500M"])
decathlon2.info()  # Audit de la base''',
        '''db_active = decathlon2  # Notre BDD d'intérêt
Z = (db_active - db_active.mean()) / db_active.std(ddof=0)  # Centrage et réduction (comme FactoMineR)
vp, vecp = np.linalg.eigh(np.corrcoef(Z, rowvar=False))  # Diagonalisation de la matrice des corrélations
ordre = np.argsort(vp)[::-1]
vp, vecp = vp[ordre], vecp[:, ordre]  # Valeurs propres par ordre décroissant
inertie = 100 * vp / vp.sum()
print(pd.DataFrame({"valeur propre": vp, "% inertie": inertie, "% cumulé": inertie.cumsum()}))
plt.bar(range(1, 11), inertie)  # Scree plot
for k in range(10):
    plt.text(k + 1, inertie[k], "%.1f%%" % inertie[k], ha="center", va="bottom")
plt.title("Scree plot")
plt.xlabel("Axe principal")
plt.ylabel("Part d'inertie expliquée par l'axe")
plt.savefig("scree.pdf")
plt.close()''',
        '''coord_var = vecp[:, :2] * np.sqrt(vp[:2])  # Corrélations des variables avec les deux premières composantes
fig, ax = plt.subplots(figsize=(6, 6))
ax.add_patch(plt.Circle((0, 0), 1, fill=False))
for j, nom in enumerate(db_active.columns):
    ax.arrow(0, 0, *coord_var[j], head_width=0.03, length_includes_head=True)
    ax.text(*(1.1 * coord_var[j]), nom, ha="center", va="center")
ax.axhline(0, lw=0.5)
ax.axvline(0, lw=0.5)
ax.set_xlim(-1.2, 1.2)
ax.set_ylim(-1.2, 1.2)
ax.set_title("Cercle des corrélations entre les variables")
plt.savefig("corrvar.pdf")  # Export du cercle des corrélations des variables
plt.close()''',
        '''coord_ind = Z.values @ vecp  # Coordonnées des individus sur les axes principaux
fig, ax = plt.subplots(figsize=(7, 7))
ax.scatter(coord_ind[:, 0], coord_ind[:, 1])
for i, nom in enumerate(db_active.index):
    ax.annotate(nom, coord_ind[i, :2])
for j, nom in enumerate(db_active.columns):  # Les variables, sur le même graphique
    ax.arrow(0, 0, *(3 * coord_var[j]), color="tab:blue", head_width=0.06)
    ax.text(*(3.2 * coord_var[j]), nom, color="tab:blue")
ax.axhline(0, lw=0.5)
ax.axvline(0, lw=0.5)
ax.set_title("ACP")
plt.savefig("corrind.pdf")  # Export du biplot
plt.close()''',
        '''import numpy as np
import pandas as pd
# Base decathlon2 (package factoextra de R) : 11 athlètes du Décastar, puis 12 athlètes des Jeux olympiques
epreuves = ["X100M", "LONG.JUMP", "SHOT.PUT", "HIGH.JUMP", "X400M", "X110M.HURDLE", "DISCUS", "POLE.VAULT", "JAVELINE", "X1500M"]
db = pd.DataFrame(
    [[11.04, 7.58, 14.83, 2.07, 49.81, 14.69, 43.75, 5.02, 63.19, 291.7, 1, 8217],
     [10.76, 7.40, 14.26, 1.86, 49.37, 14.05, 50.72, 4.92, 60.15, 301.5, 2, 8122],
     [11.02, 7.23, 14.25, 1.92, 48.93, 14.99, 40.87, 5.32, 62.77, 280.1, 4, 8067],
     [11.34, 7.09, 15.19, 2.10, 50.42, 15.31, 46.26, 4.72, 63.44, 276.4, 5, 8036],
     [11.13, 7.30, 13.48, 2.01, 48.62, 14.17, 45.67, 4.42, 55.37, 268.0, 7, 8004],
     [10.83, 7.31, 13.76, 2.13, 49.91, 14.38, 44.41, 4.42, 56.37, 285.1, 8, 7995],
     [11.64, 6.81, 14.57, 1.95, 50.14, 14.93, 47.60, 4.92, 52.33, 262.1, 9, 7802],
     [11.37, 7.56, 14.41, 1.86, 51.10, 15.06, 44.99, 4.82, 57.19, 285.1, 10, 7733],
     [11.33, 6.97, 14.09, 1.95, 49.48, 14.48, 42.10, 4.72, 55.40, 282.0, 11, 7708],
     [11.33, 7.27, 12.68, 1.98, 49.20, 15.29, 37.92, 4.62, 57.44, 266.6, 12, 7651],
     [11.36, 6.80, 13.46, 1.86, 51.16, 15.67, 40.49, 5.02, 54.68, 291.7, 13, 7313],
     [10.85, 7.84, 16.36, 2.12, 48.36, 14.05, 48.72, 5.00, 70.52, 280.01, 1, 8893],
     [10.44, 7.96, 15.23, 2.06, 49.19, 14.13, 50.11, 4.90, 69.71, 282.00, 2, 8820],
     [10.50, 7.81, 15.93, 2.09, 46.81, 13.97, 51.65, 4.60, 55.54, 278.11, 3, 8725],
     [10.89, 7.47, 15.73, 2.15, 48.97, 14.56, 48.34, 4.40, 58.46, 265.42, 4, 8414],
     [10.62, 7.74, 14.48, 1.97, 47.97, 14.01, 43.73, 4.90, 55.39, 278.05, 5, 8343],
     [10.91, 7.14, 15.31, 2.12, 49.40, 14.95, 45.62, 4.70, 63.45, 269.54, 6, 8287],
     [10.97, 7.19, 14.65, 2.03, 48.73, 14.25, 44.72, 4.80, 57.76, 264.35, 7, 8237],
     [10.69, 7.48, 14.80, 2.12, 49.13, 14.17, 44.75, 4.40, 55.27, 276.31, 9, 8225],
     [10.98, 7.49, 14.01, 1.94, 49.76, 14.25, 42.43, 5.10, 56.32, 273.56, 10, 8102],
     [10.95, 7.31, 15.10, 2.06, 50.79, 14.21, 44.60, 5.00, 53.45, 287.63, 11, 8084],
     [10.90, 7.30, 14.77, 1.88, 50.30, 14.34, 44.41, 5.00, 60.89, 278.82, 12, 8077],
     [11.14, 6.99, 14.91, 1.94, 49.41, 14.37, 44.83, 4.60, 64.55, 267.09, 13, 8067]],
    index=["SEBRLE", "CLAY", "BERNARD", "YURKOV", "ZSIVOCZKY", "McMULLEN", "MARTINEAU", "HERNU", "BARRAS", "NOOL",
           "BOURGUIGNON", "Sebrle", "Clay", "Karpov", "Macey", "Warners", "Zsivoczky", "Hernu", "Bernard", "Schwarzl",
           "Pogorelov", "Schoenbeck", "Barras"],
    columns=epreuves + ["RANK", "POINTS"])
act, sup = db.iloc[:11], db.iloc[11:]  # Individus actifs et supplémentaires
moy, et = act[epreuves].mean(), act[epreuves].std(ddof=0)
Z = (act[epreuves] - moy) / et  # Centrage et réduction (comme FactoMineR)
vp, F = np.linalg.eigh(Z.T @ Z / len(Z))  # Valeurs et vecteurs propres de la matrice des corrélations
ordre = np.argsort(vp)[::-1]
vp, F = vp[ordre][:2], F[:, ordre][:, :2]  # Deux premiers axes (signes éventuellement inversés par rapport à R)
psi = Z.values @ F  # Coordonnées des individus
axes = ["Axe 1", "Axe 2"]
print(pd.DataFrame(100 * F ** 2, index=epreuves, columns=axes).round(1))  # Contributions des variables (en %)
print(pd.DataFrame(100 * psi ** 2 / (len(Z) * vp), index=act.index, columns=axes).round(1))  # Contributions des individus (en %)
print(pd.DataFrame(psi ** 2 / (Z ** 2).sum(axis=1).values[:, None], index=act.index, columns=axes).round(2))  # Cosinus carrés
psi_s = ((sup[epreuves] - moy) / et).values @ F  # Individus supplémentaires, réduits avec les moyennes des actifs
print(pd.DataFrame(psi_s, index=sup.index, columns=axes).round(2))  # Coordonnées des individus supplémentaires
for v in ["RANK", "POINTS"]:  # Variables supplémentaires : corrélations avec les composantes
    print(v, [round(float(np.corrcoef(act[v], psi[:, s])[0, 1]), 2) for s in range(2)])'''
    ]),
    ('B.5.4', [
        '''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
csp = pd.DataFrame([[ 140,  190,   70,   40,   10],
                    [ 220,  380,  230,  150,   90],
                    [  60,  170,  360,  720, 1650],
                    [ 180,  620,  780, 1150,  520],
                    [1100, 1750, 1450,  900,  260],
                    [1900, 2600,  900,  330,   70],
                    [ 300,  900, 1150, 1250,  700],
                    [1500, 1900,  850,  520,  330]],
                   index=["Agriculteurs", "Artisans", "Cadres", "Prof. interm.",
                          "Employés", "Ouvriers", "Moins de 30 ans", "50 ans et +"],
                   columns=["Aucun dipl.", "CAP-BEP", "Bac", "Bac+2/3", "Bac+5 et +"])''',
        '''from scipy.stats import chi2_contingency
actif = csp.iloc[:6]  # Tableau actif (sans les deux lignes supplémentaires)
chi2, p, ddl, attendus = chi2_contingency(actif)  # Test du khi-deux d'indépendance
print(chi2, ddl, p)  # Statistique, ddl et p-value
print(attendus.min())  # Plus petit effectif théorique
phi2 = chi2 / actif.values.sum()
print({"phi2": phi2, "V": np.sqrt(phi2 / (min(6, 5) - 1))})''',
        '''F = actif.values / actif.values.sum()  # Tableau des fréquences
r, c = F.sum(axis=1), F.sum(axis=0)  # Poids des lignes et des colonnes
S = (F - np.outer(r, c)) / np.sqrt(np.outer(r, c))  # Écarts standardisés à l'indépendance
U, sv, Vt = np.linalg.svd(S, full_matrices=False)
vp = sv[:4] ** 2  # Valeurs propres : min(6, 5) - 1 = 4 axes
inertie = 100 * vp / vp.sum()
print(pd.DataFrame({"valeur propre": vp, "% inertie": inertie, "% cumulé": inertie.cumsum()}))
plt.bar(range(1, 5), inertie)  # Scree plot
plt.title("Scree plot")
plt.xlabel("Axe factoriel")
plt.ylabel("Part d'inertie expliquée par l'axe")
plt.savefig("afc_scree.pdf")
plt.close()''',
        '''lig = U[:, :4] * sv[:4] / np.sqrt(r)[:, None]  # Coordonnées principales des lignes
col = Vt.T[:, :4] * sv[:4] / np.sqrt(c)[:, None]  # Coordonnées principales des colonnes
sup = csp.iloc[6:].values
lig_sup = (sup / sup.sum(axis=1, keepdims=True)) @ col / sv[:4]  # Lignes supplémentaires (transition)
fig, ax = plt.subplots(figsize=(7, 6))
ax.scatter(lig[:, 0], lig[:, 1], color="tab:blue")
ax.scatter(col[:, 0], col[:, 1], color="tab:red", marker="^")
ax.scatter(lig_sup[:, 0], lig_sup[:, 1], color="tab:gray")
noms = list(csp.index[:6]) + list(csp.columns) + list(csp.index[6:])
for nom, (x, y) in zip(noms, np.vstack([lig[:, :2], col[:, :2], lig_sup[:, :2]])):
    ax.annotate(nom, (x, y))
ax.axhline(0, lw=0.5)
ax.axvline(0, lw=0.5)
ax.set_title("AFC : CSP x diplôme")
plt.savefig("afc_biplot.pdf")  # Export du premier plan factoriel
plt.close()
dims = ["Dim %d" % k for k in range(1, 5)]
L = lambda a, noms: pd.DataFrame(a, index=noms, columns=dims)
print(L(100 * r[:, None] * lig ** 2 / vp, actif.index).round(1))  # Contributions des lignes, en pourcentage
print(L(100 * c[:, None] * col ** 2 / vp, actif.columns).round(1))  # Contributions des colonnes, en pourcentage
print(L(lig ** 2 / (lig ** 2).sum(axis=1, keepdims=True), actif.index).round(3))  # Qualités de représentation des lignes
print(L(col ** 2 / (col ** 2).sum(axis=1, keepdims=True), actif.columns).round(3))  # Qualités de représentation des colonnes
print(L(lig_sup, csp.index[6:]))  # Coordonnées des lignes supplémentaires''',
        '''print(((actif - attendus) / np.sqrt(attendus)).round(1))  # Résidus de Pearson : racine(n) fois S(i,j)''',
    ]),
    ('B.6.4', [
        '''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
types = [
    ["Bac+5",     "Proprio",    "CDI",         "Vac. oui", "2 vehicules"],
    ["Bac+5",     "Loc. libre", "CDI",         "Vac. oui", "1 vehicule"],
    ["Bac+5",     "Proprio",    "Independant", "Vac. oui", "2 vehicules"],
    ["Bac+2/3",   "Proprio",    "CDI",         "Vac. oui", "2 vehicules"],
    ["Bac+2/3",   "Loc. libre", "CDI",         "Vac. oui", "1 vehicule"],
    ["Bac+2/3",   "Loc. libre", "CDD-interim", "Vac. non", "1 vehicule"],
    ["Bac+2/3",   "Proprio",    "Independant", "Vac. oui", "1 vehicule"],
    ["Bac",       "Proprio",    "CDI",         "Vac. oui", "2 vehicules"],
    ["Bac",       "Loc. libre", "CDI",         "Vac. non", "1 vehicule"],
    ["Bac",       "HLM",        "CDD-interim", "Vac. non", "1 vehicule"],
    ["Bac",       "Loc. libre", "Independant", "Vac. oui", "1 vehicule"],
    ["Bac",       "HLM",        "CDI",         "Vac. non", "0 vehicule"],
    ["Peu dipl.", "Proprio",    "CDI",         "Vac. oui", "2 vehicules"],
    ["Peu dipl.", "Proprio",    "Independant", "Vac. non", "2 vehicules"],
    ["Peu dipl.", "HLM",        "CDI",         "Vac. non", "1 vehicule"],
    ["Peu dipl.", "HLM",        "CDD-interim", "Vac. non", "0 vehicule"],
    ["Peu dipl.", "HLM",        "CDD-interim", "Vac. non", "1 vehicule"],
    ["Peu dipl.", "Loc. libre", "CDD-interim", "Vac. non", "0 vehicule"]]
eff = [90, 55, 35, 80, 70, 30, 20, 60, 65, 55, 25, 25, 70, 40, 95, 85, 60, 40]
menages = pd.DataFrame(np.repeat(types, eff, axis=0),
                       columns=["Diplome", "Logement", "Contrat", "Vacances", "Vehicules"])
for v in menages:  # Effectifs de chaque modalité
    print(menages[v].value_counts(), "\\n")''',
        '''K = pd.get_dummies(menages).astype(float)  # Tableau disjonctif complet
s, J = menages.shape[1], K.shape[1]  # Nombre de variables actives et de modalités
F = K.values / K.values.sum()
r, c = F.sum(axis=1), F.sum(axis=0)
S = (F - np.outer(r, c)) / np.sqrt(np.outer(r, c))
U, sv, Vt = np.linalg.svd(S, full_matrices=False)  # ACM = AFC du tableau disjonctif complet
mu = sv[:J - s] ** 2  # Valeurs propres brutes
print(pd.DataFrame({"valeur propre": mu, "% inertie": 100 * mu / mu.sum()},
                   index=["dim %d" % k for k in range(1, J - s + 1)]).round(4))''',
        '''Iadj = s / (s - 1) * ((mu ** 2).sum() - (J - s) / s ** 2)  # Inertie ajustée
ret = mu[mu > 1 / s]  # Axes dépassant la moyenne
adj = (s / (s - 1)) ** 2 * (ret - 1 / s) ** 2  # Valeurs propres corrigées
axes = ["dim %d" % k for k in range(1, len(adj) + 1)]
print(pd.Series(100 * adj / adj.sum(), index=axes).round(2))  # Parts d'inertie selon Benzécri
print(pd.Series(100 * adj / Iadj, index=axes).round(2))  # Parts d'inertie selon Greenacre''',
        '''ind = U[:, :2] * sv[:2] / np.sqrt(r)[:, None]  # Coordonnées des individus
mod = Vt.T[:, :J - s] * sv[:J - s] / np.sqrt(c)[:, None]  # Coordonnées des modalités
fig, ax = plt.subplots(figsize=(7, 6))  # Nuage des individus, coloré selon le diplôme
for d in menages["Diplome"].unique():
    sel = (menages["Diplome"] == d).values
    ax.scatter(ind[sel, 0], ind[sel, 1], s=8, alpha=0.5, label=d)
ax.legend()
plt.savefig("acm_ind.pdf")
plt.close()
fig, ax = plt.subplots(figsize=(7, 6))  # Nuage des modalités
ax.scatter(mod[:, 0], mod[:, 1], color="tab:red", marker="^")
for nom, (x, y) in zip(K.columns, mod[:, :2]):
    ax.annotate(nom, (x, y))
ax.axhline(0, lw=0.5)
ax.axvline(0, lw=0.5)
ax.set_title("Nuage des modalites")
plt.savefig("acm_mod.pdf")
plt.close()
variable = [nom.split("_")[0] for nom in K.columns]
eta2 = pd.DataFrame(s * c[:, None] * mod[:, :2] ** 2, index=variable).groupby(level=0, sort=False).sum()
fig, ax = plt.subplots(figsize=(6, 6))  # Graphe des variables (rapports de corrélation)
ax.scatter(eta2[0], eta2[1])
for nom, (x, y) in eta2.iterrows():
    ax.annotate(nom, (x, y))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
plt.savefig("acm_eta2.pdf")
plt.close()
dims = ["Dim %d" % k for k in range(1, 6)]  # Les cinq premiers axes, comme FactoMineR
print(pd.DataFrame(100 * c[:, None] * mod[:, :5] ** 2 / mu[:5], index=K.columns, columns=dims).round(1))  # Contributions (%)
print(pd.DataFrame(mod[:, :5] ** 2 / (mod ** 2).sum(axis=1, keepdims=True), index=K.columns, columns=dims).round(3))  # cos²
eta2_5 = pd.DataFrame(s * c[:, None] * mod[:, :5] ** 2, index=variable, columns=dims).groupby(level=0, sort=False).sum()
print(eta2_5.round(3))  # Rapports de corrélation des variables''',
    ]),
    ('B.7.3', [
        '''from scipy.cluster.hierarchy import linkage, dendrogram
# Comme HCPC : distance de Ward sur les coordonnées des individus dans les cinq premiers axes de l'ACP
cah = linkage(coord_ind[:, :5], method="ward")
plt.figure(figsize=(8, 5))
dendrogram(cah, labels=list(db_active.index), color_threshold=0.7 * cah[:, 2].max())
plt.ylabel("Distance de Ward")
plt.title("CAH appliquée après ACP")
plt.savefig("cah.pdf")  # Export du dendrogramme de la CAH appliquée après l'ACP
plt.close()''',
    ]),
    ('B.7.4', [
        '''from sklearn.cluster import KMeans
from scipy.cluster.hierarchy import fcluster
coord = coord_ind[:, :5]  # Coordonnées des athlètes sur les cinq premiers axes de l'ACP
km = KMeans(n_clusters=3, n_init=25, random_state=1).fit(coord)  # k-means : trois classes, 25 initialisations
print(pd.Series(km.labels_ + 1, index=db_active.index))  # Classe de chaque athlète
IT = ((coord - coord.mean(axis=0)) ** 2).sum()  # Inertie totale, multipliée par n comme dans R
print(km.inertia_ / IT)  # Part de l'inertie intra-classe dans l'inertie totale
print(pd.crosstab(km.labels_ + 1, fcluster(cah, 3, criterion="maxclust")))  # Comparaison avec la CAH de Ward, avant consolidation''',
        '''iw = [KMeans(n_clusters=3, init="random", n_init=1, random_state=s).fit(coord).inertia_ for s in range(1, 21)]
print(np.round(np.sort(np.array(iw) / IT), 3))  # Parts d'inertie intra-classe des vingt partitions obtenues''',
        '''part = [KMeans(n_clusters=k, n_init=25, random_state=1).fit(coord).inertia_ / IT for k in range(1, 7)]
print(np.round(part, 3))  # Part de l'inertie intra-classe pour k = 1, ..., 6''',
    ]),
]

TRADING = [
    ('B.9.1', [
        '''import os
repertoire = "~/Documents/donnees"
os.chdir(os.path.expanduser(repertoire))  # Répertoire de travail (on part d'une session Python neuve)''',
        '''import pandas as pd
db = pd.read_csv("ETHUSDT_1h.csv", sep=",", decimal=".")
db["Date"] = pd.to_datetime(db["Date"], format="%Y-%m-%d %H:%M")
db = db.iloc[:, 1:7]  # On supprime la première colonne''',
        '''import numpy as np
import pandas as pd  # pandas suffit : regroupements (groupby) et dates (dt.floor, to_period)''',
        '''bougie = {"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"}

db["day"] = db["Date"].dt.floor("D")
db_day = db.groupby("day").agg(bougie).reset_index()

db["week"] = db["Date"].dt.to_period("W-SAT").dt.start_time  # Semaine commençant le dimanche
db_week = db.groupby("week").agg(bougie).reset_index()

db["month"] = db["Date"].dt.to_period("M").dt.start_time
db_month = db.groupby("month").agg(bougie).reset_index()''',
        '''colonnes = ["Open", "High", "Low", "Close", "Volume"]
db_ts = db.set_index("Date")[colonnes]  # Séries indexées par la date
db_day_ts = db_day.set_index("day")
db_week_ts = db_week.set_index("week")
db_month_ts = db_month.set_index("month")''',
        '''def BBands(HLC, n=13, sd=2):
    """Comme BBands du package TTR : prix typique (H + L + C)/3, moyenne mobile simple sur n
    périodes et écart-type mobile (de la population)."""
    p = HLC.mean(axis=1)
    mavg = p.rolling(n).mean()
    sdev = p.rolling(n).std(ddof=0)
    return pd.DataFrame({"dn": mavg - sd * sdev, "mavg": mavg, "up": mavg + sd * sdev,
                         "pctB": (p - mavg + sd * sdev) / (2 * sd * sdev)})

bb = BBands(db_week_ts[["High", "Low", "Close"]], n=13, sd=2)
db_week_bb = db_week_ts.join(bb)''',
        '''import mplfinance as mpf  # pip install mplfinance
annee = db_week_bb.loc["2021-01-01":"2021-12-31"]
mpf.plot(annee, type="candle", style="charles", volume=True,
         addplot=[mpf.make_addplot(annee[["dn", "mavg", "up"]])],
         title="Cours hebdomadaire de l'Ethereum (en USDT)", figsize=(8, 8), savefig="db_weekly.pdf")''',
        '''def MACD(x, nFast=12, nSlow=26, nSig=9):
    """Comme MACD du package TTR (type = 'EMA') : écart relatif, en pourcentage, entre les
    moyennes mobiles exponentielles rapide et lente, et sa propre moyenne mobile (signal)."""
    macd = 100 * (x.ewm(span=nFast, adjust=False).mean() / x.ewm(span=nSlow, adjust=False).mean() - 1)
    return pd.DataFrame({"macd": macd, "signal": macd.ewm(span=nSig, adjust=False).mean()})

macd = MACD(db_week_ts["Close"], nFast=12, nSlow=26, nSig=9)
db_week_macd = db_week_bb.join(macd)''',
        '''annee = db_week_macd.loc["2021-01-01":"2021-12-31"]
ajouts = [mpf.make_addplot(annee[["dn", "mavg", "up"]]),
          mpf.make_addplot(annee["macd"], panel=2, ylabel="MACD"),
          mpf.make_addplot(annee["signal"], panel=2)]
mpf.plot(annee, type="candle", style="charles", volume=True, addplot=ajouts,
         title="Cours hebdomadaire de l'Ethereum (en USDT)", figsize=(8, 8), savefig="db_weekly.pdf")''',
        '''def RSI(x, n=13):
    """Comme RSI du package TTR (maType = 'EMA', wilder = TRUE) : moyennes exponentielles de
    raison 1/n des hausses et des baisses."""
    hausses = x.diff().clip(lower=0)
    baisses = -x.diff().clip(upper=0)
    rs = hausses.ewm(alpha=1 / n, adjust=False).mean() / baisses.ewm(alpha=1 / n, adjust=False).mean()
    return (100 - 100 / (1 + rs)).rename("rsi")

rsi = RSI(db_week_ts["Close"], n=13)
db_week_rsi = db_week_macd.join(rsi)''',
        '''annee = db_week_rsi.loc["2021-01-01":"2021-12-31"]
ajouts = [mpf.make_addplot(annee[["dn", "mavg", "up"]]),
          mpf.make_addplot(annee["macd"], panel=2, ylabel="MACD"),
          mpf.make_addplot(annee["signal"], panel=2),
          mpf.make_addplot(annee["rsi"], panel=3, ylabel="RSI")]
mpf.plot(annee, type="candle", style="charles", volume=True, addplot=ajouts,
         title="Cours hebdomadaire de l'Ethereum (en USDT)", figsize=(8, 8), savefig="db_weekly.pdf")''',
    ]),
    ('B.9.2', [
        '''db_week_ts["up"] = (db_week_ts["Close"] > db_week_ts["Open"]).astype(int)
# Nombre de bougies vertes consécutives, remis à 0 à chaque bougie rouge
db_week_ts["soldats"] = db_week_ts["up"].groupby((db_week_ts["up"] == 0).cumsum()).cumsum()
db_week_ts["entree"] = (db_week_ts["soldats"] >= 3).astype(int)
db_week_ts["sortie"] = np.where(db_week_ts["Open"] >= db_week_ts["Close"], -1, 0)''',
        '''signals = (db_week_ts["entree"] + db_week_ts["sortie"]).to_numpy(dtype=float)
signals[0] = max(signals[0], 0)
for i in range(1, len(signals)):
    signals[i] = max(0, min(1, signals[i - 1] + signals[i]))
db_week_ts["signals"] = signals''',
        '''fees = 0.002
db_week_ts["long"] = db_week_ts["signals"].shift(1)  # Position détenue pendant la bougie
db_week_ts["lagOpen"] = db_week_ts["Open"].shift(-1)  # Cours d'ouverture de la bougie suivante
db_week_ts["perf"] = db_week_ts["long"] * ((1 - fees) * db_week_ts["lagOpen"]
                                           - (1 + fees) * db_week_ts["Open"])
db_week_ts["cumul"] = db_week_ts["perf"].fillna(0).cumsum()
pos = db_week_ts["long"].fillna(0)
db_week_ts["posNb"] = np.where(pos == 1, (pos.diff().fillna(pos) == 1).cumsum(), np.nan)  # Numéro de position''',
        '''db_summary = db_week_ts.reset_index().rename(columns={"week": "Index"})
db_summary["Index"] = pd.to_datetime(db_summary["Index"]).dt.normalize()
db_summary = (db_summary.dropna(subset=["posNb"])
              .groupby("posNb")
              .agg(Open=("Open", "first"), High=("High", "max"), Low=("Low", "min"),
                   Close=("Close", "last"), Performance=("perf", lambda x: x.sum(skipna=False)),
                   Start=("Index", "min"), End=("Index", "max"))
              .dropna()
              .reset_index())
db_summary["End"] = db_summary["End"] + pd.Timedelta(days=7)''',
        '''nbPos = int(db_summary["posNb"].max())
print("Nombre de positions :", nbPos)
nbPosGain = int((db_summary["Performance"] > 0).sum())
print("Nombre de positions gagnantes :", nbPosGain)
nbPosPerd = int((db_summary["Performance"] <= 0).sum())
print("Nombre de positions perdantes :", nbPosPerd)

partPosGain = 100 * nbPosGain / nbPos
print("Part de positions gagnantes :", partPosGain, "%")
partPosPerd = 100 * nbPosPerd / nbPos
print("Part de positions perdantes :", partPosPerd, "%")

db_summary["gain"] = (db_summary["Performance"] > 0).astype(int)
db_summary["perd"] = (db_summary["Performance"] <= 0).astype(int)
consGain = db_summary["gain"].groupby((db_summary["gain"] == 0).cumsum()).cumsum()
print("Nombre maximal de gains successifs :", consGain.max())
consPerd = db_summary["perd"].groupby((db_summary["perd"] == 0).cumsum()).cumsum()
print("Nombre maximal de pertes successives :", consPerd.max())''',
        '''db_summary["duree"] = (db_summary["End"] - db_summary["Start"]).dt.days
dur = db_summary["duree"].mean()
print("Longueur moyenne des positions :", dur, "jours")

perf = db_summary["Performance"]
gains, pertes = perf[perf > 0], perf[perf <= 0]
print("Performance moyenne des positions :", perf.mean(), "USDT")
print("Performance moyenne des positions gagnantes :", gains.mean(), "USDT")
print("Performance moyenne des positions perdantes :", pertes.mean(), "USDT")

print("Ecart-type moyen des positions :", perf.std(), "USDT")
print("Ecart-type moyen des positions gagnantes :", gains.std(), "USDT")
print("Ecart-type moyen des positions perdantes :", pertes.std(), "USDT")

print("Pire perte :", perf.min(), "USDT")
print("Performance mediane :", perf.median(), "USDT")
print("Meilleur gain :", perf.max(), "USDT")

quantiles = perf.quantile([0.01, 0.05, 0.95, 0.99])
print("Quantiles de niveaux 1 %, 5 %, 95 % et 99 % de la performance :")
print(quantiles)''',
    ]),
    ('B.9.3', [
        '''VaR1 = db_summary["Performance"].quantile(0.01)
ES1 = db_summary.loc[db_summary["Performance"] < VaR1, "Performance"].mean()''',
        '''dd = db_week_ts["cumul"].cummax() - db_week_ts["cumul"]
print("Drawdown :", dd.max(), "USDT")
run = db_week_ts["cumul"] - db_week_ts["cumul"].cummin()
print("Run-up :", run.max(), "USDT")''',
        '''import matplotlib.pyplot as plt
import matplotlib.dates as mdates
db_week["perf"] = db_week_ts["cumul"].to_numpy()
db_week["week"] = pd.to_datetime(db_week["week"])

fig, ax1 = plt.subplots()
ax1.plot(db_week["..."], db_week["Close"], color="blue")
ax1.tick_params(axis="y", colors="blue")
ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b. %Y"))
plt.setp(ax1.get_xticklabels(), rotation=90)
ax1.set_title("...")
ax2 = ax1.twinx()
ax2.plot(db_week["..."], db_week["perf"], color="red")
ax2.tick_params(axis="y", colors="red")
fig.legend(["...", "..."], loc="upper left")
plt.savefig("plot.pdf")
plt.close()''',
        '''db_day_ts["entree"] = ((db_day_rsi["rsi"] > 70) & (db_day_macd["macd"] > 0)).astype(int)''',
        '''db_day_ts["entree"] = ((db_day_rsi["rsi"] > 70) | (db_day_macd["macd"] > 0)).astype(int)''',
    ]),
]

# Le code à trous du graphique (stratégie et cours de l'Ethereum) est passé dans l'exercice de fin de
# page « Superposer la stratégie et le cours de l'Ethereum » (page B.9.3.1, hébergée par B.9.3),
# avec sa version complétée pour le corrigé.
_b93 = dict(TRADING)['B.9.3']
_trous = next(b for b in _b93 if 'ax1.set_title("...")' in b)
_b93.remove(_trous)
_complet = (_trous.replace('ax1.plot(db_week["..."]', 'ax1.plot(db_week["week"]')
            .replace('ax1.set_title("...")', 'ax1.set_title("Étude de la stratégie des trois soldats :\\nl\'exemple d\'Ethereum (ETH)")')
            .replace('ax2.plot(db_week["..."]', 'ax2.plot(db_week["week"]')
            .replace('fig.legend(["...", "..."]', 'fig.legend(["Prix de clôture de l\'Ethereum (en USDT)", "Performance cumulée de la stratégie (en %)"]'))
assert '"..."' not in _complet
TRADING.append(('B.9.3.1', [_trous, _complet]))

# pages rédigées pour le site (dm/dm_donnees.py)
from dm.dm_donnees import PY as _PY_SITE  # noqa: E402
DM += sorted(_PY_SITE.items())

BLOCS = DM + TRADING
