"""Second exercice corrigé des pages du chapitre 5 d'économétrie appliquée, « Les données publiques »
(9 décembre 2026) : comme les pages des chapitres 3 et 4, chaque page du chapitre en compte deux."""
from exos_denses import ex

# ---------------------------------------------------------------------------------------------- 5.1.1
ex('EA.5.1p1', 'suivre pas à pas la fonction de téléchargement',
   r"""On utilise la fonction `telecharger` du cours, avec ses cinq essais par défaut, pour obtenir le fichier des ventes immobilières de 2025 : `telecharger(url, fichier="dvf2025.csv.gz")`.

(a) Le fichier `dvf2025.csv.gz` a été enregistré sur le disque six mois plus tôt. Combien de requêtes la fonction envoie-t-elle, et que renvoie-t-elle ? Quel risque cela présente-t-il pour une source mise à jour deux fois par an, et comment nommer le fichier pour l'éviter ?

(b) Le fichier n'existe pas encore. Le serveur répond d'abord par le code 429, avec l'en-tête `Retry-After: 30`, puis par le code 200. Décrire le déroulement de la fonction et la durée totale des pauses.

(c) Le serveur répond par le code 404. Combien d'essais la fonction fait-elle ? Pourquoi est-il raisonnable de ne pas réessayer ?

(d) Un autre serveur indique le délai sous la forme d'une date, par exemple `Retry-After: Wed, 09 Dec 2026 12:00:30 GMT`, et répond par le code 429 tant que cette heure n'est pas atteinte. Que fait la fonction si l'attente demandée est de deux minutes ? Proposer une correction.""",
   r"""(a) Le test `Path(fichier).exists()` est vrai : la fonction relit le fichier et le renvoie sans envoyer aucune requête. C'est voulu, pour ne pas solliciter le serveur à chaque exécution, mais les ventes ajoutées par la mise à jour intervenue entre-temps manquent, sans aucun message. On inclut donc dans le nom du fichier la version des données, par exemple la date de dernière modification de la ressource lue dans le catalogue de `data.gouv.fr` : une nouvelle version porte un nouveau nom et déclenche un téléchargement, tandis que l'ancienne reste disponible pour reproduire les résultats déjà obtenus.

(b) Au premier passage dans la boucle, le code 429 fait partie des erreurs passagères. L'en-tête vaut `30`, une suite de chiffres : la fonction attend 30 secondes, puis recommence. Au deuxième passage, le code 200 ne déclenche aucune erreur dans `raise_for_status` : la fonction enregistre le contenu dans `dvf2025.csv.gz` et le renvoie. Elle a envoyé deux requêtes et fait une seule pause, de 30 secondes. Sans l'en-tête, elle n'aurait attendu qu'une seconde, au risque de recevoir de nouveau le code 429.

(c) Le code 404 ne figure pas parmi les erreurs passagères : `raise_for_status` lève aussitôt une exception, après un seul essai. Une ressource absente ne réapparaît pas si l'on répète la même requête ; l'erreur vient de l'adresse (fichier déplacé ou renommé), qu'il faut corriger, par exemple en interrogeant le catalogue. Réessayer ne ferait qu'envoyer des requêtes inutiles au serveur.

(d) Une date n'est pas une suite de chiffres : `delai.isdigit()` est faux, et la fonction attend \(2^k\) secondes après l'échec d'indice \(k\), pour \(k\) allant de 0 à 4. L'heure indiquée n'étant atteinte qu'au bout de deux minutes, les cinq essais échouent, et les pauses totalisent :
\[1+2+4+8+16=31\text{ secondes}\]
La fonction lève donc l'erreur « Échec après 5 essais » au bout d'une trentaine de secondes, alors qu'il suffisait d'attendre. On corrige en convertissant la date : `email.utils.parsedate_to_datetime(delai)` donne l'instant indiqué par le serveur, et l'on attend la différence entre cet instant et l'heure courante, en temps universel, avant de réessayer.""",
   'following the download function step by step',
   r"""The course's `telecharger` function is used, with its default of five attempts, to obtain the file of 2025 property sales: `telecharger(url, fichier="dvf2025.csv.gz")`.

(a) The file `dvf2025.csv.gz` was saved on disk six months earlier. How many requests does the function send, and what does it return? What risk does this entail for a source updated twice a year, and how should the file be named to avoid it?

(b) The file does not exist yet. The server first answers with code 429, with the header `Retry-After: 30`, then with code 200. Describe how the function proceeds and the total duration of the pauses.

(c) The server answers with code 404. How many attempts does the function make? Why is it reasonable not to retry?

(d) Another server gives the delay as a date, for example `Retry-After: Wed, 09 Dec 2026 12:00:30 GMT`, and answers with code 429 as long as that time has not been reached. What does the function do if the requested wait is two minutes? Propose a correction.""",
   r"""(a) The test `Path(fichier).exists()` is true: the function reads the file again and returns it without sending any request. This is intended, so as not to burden the server at each run, but the sales added by the update made in the meantime are missing, without any message. The version of the data is therefore included in the file name, for example the date of last modification of the resource read from the `data.gouv.fr` catalogue: a new version gets a new name and triggers a download, while the old one remains available to reproduce the results already obtained.

(b) At the first pass through the loop, code 429 is one of the transient errors. The header is `30`, a string of digits: the function waits 30 seconds, then starts again. At the second pass, code 200 triggers no error in `raise_for_status`: the function saves the content to `dvf2025.csv.gz` and returns it. It has sent two requests and made a single pause, of 30 seconds. Without the header, it would have waited only one second, at the risk of receiving code 429 again.

(c) Code 404 is not one of the transient errors: `raise_for_status` raises an exception at once, after a single attempt. A missing resource does not reappear if the same request is repeated; the error comes from the address (file moved or renamed), which must be corrected, for example by querying the catalogue. Retrying would only send useless requests to the server.

(d) A date is not a string of digits: `delai.isdigit()` is false, and the function waits \(2^k\) seconds after the failure of index \(k\), for \(k\) from 0 to 4. Since the indicated time is only reached after two minutes, the five attempts fail, and the pauses add up to:
\[1+2+4+8+16=31\text{ seconds}\]
The function therefore raises the error “Échec après 5 essais” (failure after 5 attempts) after about thirty seconds, whereas waiting would have sufficed. The correction converts the date: `email.utils.parsedate_to_datetime(delai)` gives the instant indicated by the server, and the function waits for the difference between that instant and the current time, in universal time, before retrying.""", 2)

# ---------------------------------------------------------------------------------------------- 5.1.2
ex('EA.5.1p2', 'écrire des requêtes pour trois familles d’API',
   r"""(a) Écrire l'adresse et le paramètre d'une requête à l'API tabulaire de `data.gouv.fr` qui renvoie, dans la ressource des statistiques DVF d'Etalab d'identifiant `851d342f-9c96-41c1-924a-11a7a7aae8a6`, la ligne du 15e arrondissement de Paris, dont le code est 75115. Dans quelle partie de la réponse se trouve cette ligne ?

(b) Un portail Opendatasoft publie un jeu dont chaque ligne décrit une station-service, avec un champ texte `dep` (le département) et un champ numérique `prix`. Écrire les paramètres d'une requête au point d'accès `records` qui renvoie les cinq départements où le prix moyen est le plus élevé.

(c) Le jeu des loyers de référence parisiens compte 17 920 lignes. Combien de requêtes faudrait-il au point d'accès `records` pour le lire en entier, et quelle solution est préférable ?

(d) Écrire l'adresse qui renvoie les huit dernières observations de la série de l'INSEE d'idbank 010567059. Que se passerait-il si un programme stockait cet idbank sous la forme d'un nombre entier ?""",
   r"""(a) L'adresse est `https://tabular-api.data.gouv.fr/api/resources/851d342f-9c96-41c1-924a-11a7a7aae8a6/data/`, avec le paramètre `code_geo__exact=75115`, sur le modèle du code du cours. La réponse est un dictionnaire : la ligne voulue est le premier élément de la liste `data`, tandis que `meta` donne les informations de pagination et `links` les adresses des pages suivantes.

(b) L'agrégation est confiée au serveur, avec la grammaire Opendatasoft :
- Le paramètre `select` vaut `dep, avg(prix) as prix_moyen` et calcule le prix moyen de chaque groupe ;
- Le paramètre `group_by` vaut `dep` et forme un groupe par département ;
- Le paramètre `order_by` vaut `prix_moyen desc` et range les groupes du plus cher au moins cher ;
- Le paramètre `limit` vaut `5` et ne garde que les cinq premiers.

Le serveur renvoie cinq lignes au lieu de plusieurs milliers de stations, ce qui économise le réseau et le quota de requêtes.

(c) Une page compte au plus 100 lignes : il faudrait \(17\,920/100=179{,}2\), soit 180 requêtes. Le point d'accès `exports/csv`, utilisé dans le cours, renvoie toutes les lignes en un seul fichier et en une seule requête.

(d) L'adresse est `https://bdm.insee.fr/series/sdmx/data/SERIES_BDM/010567059?lastNObservations=8`. Stocké sous la forme d'un entier, l'identifiant perdrait son zéro initial et deviendrait 10567059 : la requête porterait sur une série inexistante. Un idbank, comme tout code, se conserve sous la forme d'un texte.""",
   'writing requests for three families of APIs',
   r"""(a) Write the address and the parameter of a request to the `data.gouv.fr` tabular API that returns, in the resource of Etalab's DVF statistics with identifier `851d342f-9c96-41c1-924a-11a7a7aae8a6`, the row of the 15th arrondissement of Paris, whose code is 75115. In which part of the response is this row found?

(b) An Opendatasoft portal publishes a dataset in which each row describes a petrol station, with a text field `dep` (the département) and a numeric field `prix` (the price). Write the parameters of a request to the `records` endpoint that returns the five départements where the average price is highest.

(c) The dataset of Parisian reference rents has 17,920 rows. How many requests to the `records` endpoint would be needed to read it entirely, and which solution is preferable?

(d) Write the address that returns the last eight observations of the INSEE series with idbank 010567059. What would happen if a program stored this idbank as an integer?""",
   r"""(a) The address is `https://tabular-api.data.gouv.fr/api/resources/851d342f-9c96-41c1-924a-11a7a7aae8a6/data/`, with the parameter `code_geo__exact=75115`, following the course's code. The response is a dictionary: the desired row is the first element of the `data` list, while `meta` gives the pagination information and `links` the addresses of the following pages.

(b) The aggregation is left to the server, with the Opendatasoft grammar:
- The `select` parameter is `dep, avg(prix) as prix_moyen` and computes the average price of each group;
- The `group_by` parameter is `dep` and forms one group per département;
- The `order_by` parameter is `prix_moyen desc` and sorts the groups from the most to the least expensive;
- The `limit` parameter is `5` and keeps only the first five.

The server returns five rows instead of several thousand stations, which saves network traffic and the request quota.

(c) A page has at most 100 rows: since \(17\,920/100=179.2\), 180 requests would be needed. The `exports/csv` endpoint, used in the course, returns all the rows in a single file and in a single request.

(d) The address is `https://bdm.insee.fr/series/sdmx/data/SERIES_BDM/010567059?lastNObservations=8`. Stored as an integer, the identifier would lose its leading zero and become 10567059: the request would concern a non-existent series. An idbank, like any code, is kept as text.""", 1)

# ---------------------------------------------------------------------------------------------- 5.1.3
ex('EA.5.1p3', 'rendre une extraction robuste aux changements d’un site',
   r"""(a) Une page affiche un tableau de prix dans le navigateur, mais le texte HTML obtenu avec `requests` ne contient aucun de ces prix. Expliquer pourquoi et décrire la démarche à suivre pour obtenir les données.

(b) Le site des douanes renomme ses fichiers en minuscules, par exemple `national-2025-export.zip`. Qu'affiche alors le programme du cours, et quelle erreur provoque sa dernière ligne ? Comment modifier la recherche du motif ?

(c) On veut reconstituer les exportations annuelles de la France de 2004 à 2025 à partir des fichiers annuels. Combien de fichiers faut-il télécharger, et combien de lignes environ faut-il lire, à raison de près de deux millions par fichier ? Proposer une manière de traiter ce volume avec `pandas`.

(d) Pourquoi faut-il espacer ces téléchargements et enregistrer chaque fichier sous un nom qui contient son année ?""",
   r"""(a) La page est construite dans le navigateur par un programme JavaScript, qui va chercher les données à une autre adresse après le chargement : le code HTML initial, le seul que télécharge `requests`, ne les contient pas. L'onglet « Réseau » des outils de développement du navigateur montre les requêtes envoyées par la page ; on y repère celle qui renvoie les prix, le plus souvent au format JSON, et c'est cette adresse que l'on interroge directement, après avoir vérifié les conditions d'utilisation du site.

(b) La première expression régulière, qui cherche les adresses terminées par `.zip`, trouve toujours les liens, mais le motif `National-(\d{4})-(import|export)\.zip` distingue les majuscules des minuscules : il ne reconnaît plus aucun fichier. Le dictionnaire `annuels` reste vide, la première instruction d'affichage montre une liste vide, et `annuels[(2025, "export")]` lève une erreur `KeyError`. On ignore la casse en ajoutant l'option `flags=re.IGNORECASE` à `re.search`. Un programme de moissonnage doit aussi vérifier qu'il a trouvé ce qu'il cherche et s'arrêter avec un message clair dans le cas contraire.

(c) De 2004 à 2025, on compte 22 années, donc 22 fichiers d'exportations, soit environ :
\[22\times 2\,000\,000=44\,000\,000\text{ lignes}\]
Charger toutes ces lignes ensemble dépasse la mémoire d'un ordinateur ordinaire. On traite les fichiers un par un : chacun est lu, agrégé aussitôt (par exemple la somme des valeurs par pays avec `groupby`), et seul l'agrégat, de quelques centaines de lignes, est conservé ; les agrégats annuels sont ensuite réunis avec `pd.concat`. On peut aussi lire chaque fichier par morceaux avec l'option `chunksize`, ou confier le calcul à DuckDB.

(d) Espacer les requêtes ménage le serveur, qui peut sinon bloquer l'adresse du client. Nommer chaque fichier d'après son année, par exemple avec `fichier=f"export{annee}.zip"`, permet à la fonction `telecharger` de le relire au lieu de le télécharger de nouveau si le programme doit être relancé après une erreur, et garde la trace des données utilisées.""",
   'making an extraction robust to changes in a website',
   r"""(a) A page displays a table of prices in the browser, but the HTML text obtained with `requests` contains none of these prices. Explain why and describe how to obtain the data.

(b) The customs website renames its files in lower case, for example `national-2025-export.zip`. What does the course's program then display, and what error does its last line cause? How should the pattern search be modified?

(c) The aim is to rebuild France's annual exports from 2004 to 2025 from the annual files. How many files must be downloaded, and about how many rows must be read, at nearly two million per file? Propose a way of handling this volume with `pandas`.

(d) Why should these downloads be spaced out and each file saved under a name containing its year?""",
   r"""(a) The page is built in the browser by a JavaScript program, which fetches the data from another address after loading: the initial HTML code, the only one downloaded by `requests`, does not contain them. The “Network” tab of the browser's developer tools shows the requests sent by the page; the one that returns the prices, most often in JSON format, is identified there, and it is this address that is queried directly, after checking the website's terms of use.

(b) The first regular expression, which looks for addresses ending in `.zip`, still finds the links, but the pattern `National-(\d{4})-(import|export)\.zip` is case-sensitive: it no longer recognises any file. The dictionary `annuels` stays empty, the first print statement shows an empty list, and `annuels[(2025, "export")]` raises a `KeyError`. Case is ignored by adding the option `flags=re.IGNORECASE` to `re.search`. A scraping program should also check that it has found what it is looking for and stop with a clear message otherwise.

(c) From 2004 to 2025 there are 22 years, hence 22 export files, that is about:
\[22\times 2\,000\,000=44\,000\,000\text{ rows}\]
Loading all these rows together exceeds the memory of an ordinary computer. The files are processed one by one: each is read, aggregated at once (for example the sum of values by country with `groupby`), and only the aggregate, of a few hundred rows, is kept; the annual aggregates are then combined with `pd.concat`. Each file can also be read in chunks with the `chunksize` option, or the computation can be handed over to DuckDB.

(d) Spacing out requests spares the server, which may otherwise block the client's address. Naming each file after its year, for example with `fichier=f"export{annee}.zip"`, allows the `telecharger` function to read it again instead of downloading it anew if the program must be restarted after an error, and keeps a record of the data used.""", 2)

# ---------------------------------------------------------------------------------------------- 5.2.1
ex('EA.5.2p1', 'effet de composition et prix à qualité constante',
   r"""Dans un quartier, on distingue deux types d'appartements, dont les prix au mètre carré ne changent pas d'un mois à l'autre : les studios se vendent 12 000 euros par mètre carré, les grands appartements 9 000 euros. En janvier, on enregistre 40 ventes de studios et 60 de grands appartements ; en février, 60 ventes de studios et 40 de grands appartements.

(a) Calculer la moyenne et la médiane du prix au mètre carré des ventes de chaque mois. Que conclurait-on à tort ?

(b) On estime la régression hédonique du cours, avec des indicatrices du nombre de pièces et du mois. Quelle valeur attend-on pour l'écart entre les coefficients de février et de janvier, et pourquoi ?

(c) Dans une régression hédonique du logarithme du prix sur le logarithme de la surface, le coefficient de la surface vaut 0,9. De combien le prix total augmente-t-il quand la surface augmente de 10 % ? Comment varie le prix au mètre carré quand la surface double ?

(d) Dans la même régression, le coefficient de l'indicatrice d'un mois vaut 0,02, le mois de référence étant janvier. Interpréter ce coefficient.""",
   r"""(a) La moyenne de janvier vaut :
\[0{,}4\times 12\,000+0{,}6\times 9\,000=10\,200\text{ euros}\]
et celle de février \(0{,}6\times 12\,000+0{,}4\times 9\,000=10\,800\) euros, soit une hausse de 5,9 %. La médiane vaut 9 000 euros en janvier, où les grands appartements sont majoritaires, et 12 000 euros en février, où les studios le sont, soit une hausse de 33,3 %. On conclurait à tort à une hausse des prix, alors qu'aucun prix n'a changé : seule la composition des ventes a varié. La médiane, robuste aux valeurs extrêmes, n'est pas protégée contre cet effet de composition.

(b) À nombre de pièces donné, les prix sont identiques en janvier et en février. Les indicatrices du nombre de pièces captent l'écart entre studios et grands appartements, et l'écart entre les coefficients des deux mois est nul. C'est le principe d'un indice hédonique, et celui des indices Notaires-INSEE : comparer les prix à caractéristiques égales.

(c) Le coefficient est une élasticité : une surface supérieure de 10 % s'accompagne d'un prix supérieur d'environ 9 %, exactement \(1{,}1^{0{,}9}-1\approx 8{,}96~\%\). Le prix au mètre carré, rapport du prix à la surface, est proportionnel à \(S^{0{,}9-1}=S^{-0{,}1}\). Quand la surface double, il est multiplié par :
\[2^{-0{,}1}\approx 0{,}933\]
soit une baisse de 6,7 % : les petites surfaces sont plus chères au mètre carré, ce qui est à l'origine de l'effet de composition de la question (a).

(d) À caractéristiques égales, les prix de ce mois dépassent ceux de janvier de \(e^{0{,}02}-1\approx 2{,}02~\%\), soit environ 2 %. Pour un coefficient aussi faible, le coefficient lui-même est une bonne approximation de la variation relative ; pour un coefficient de 0,2, elle serait grossière, puisque \(e^{0{,}2}-1\approx 22{,}1~\%\).""",
   'composition effect and constant-quality prices',
   r"""In a neighbourhood, two types of flats are distinguished, whose prices per square metre do not change from one month to the next: studios sell for 12,000 euros per square metre, large flats for 9,000 euros. In January, 40 sales of studios and 60 of large flats are recorded; in February, 60 sales of studios and 40 of large flats.

(a) Compute the mean and the median of the price per square metre of each month's sales. What would be wrongly concluded?

(b) The course's hedonic regression is estimated, with indicators of the number of rooms and of the month. What value is expected for the difference between the February and January coefficients, and why?

(c) In a hedonic regression of the logarithm of the price on the logarithm of the floor area, the area coefficient is 0.9. By how much does the total price increase when the area increases by 10%? How does the price per square metre change when the area doubles?

(d) In the same regression, the coefficient of the indicator of a month is 0.02, the reference month being January. Interpret this coefficient.""",
   r"""(a) The January mean is:
\[0.4\times 12\,000+0.6\times 9\,000=10\,200\text{ euros}\]
and the February mean \(0.6\times 12\,000+0.4\times 9\,000=10\,800\) euros, a rise of 5.9%. The median is 9,000 euros in January, when large flats are in the majority, and 12,000 euros in February, when studios are, a rise of 33.3%. A price increase would be wrongly concluded, whereas no price has changed: only the composition of sales has varied. The median, robust to extreme values, is not protected against this composition effect.

(b) For a given number of rooms, prices are identical in January and February. The indicators of the number of rooms capture the gap between studios and large flats, and the difference between the coefficients of the two months is zero. This is the principle of a hedonic index, and that of the Notaires-INSEE indices: comparing prices for equal characteristics.

(c) The coefficient is an elasticity: an area 10% larger goes with a price about 9% higher, exactly \(1.1^{0.9}-1\approx 8.96~\%\). The price per square metre, the ratio of the price to the area, is proportional to \(S^{0.9-1}=S^{-0.1}\). When the area doubles, it is multiplied by:
\[2^{-0.1}\approx 0.933\]
a fall of 6.7%: small flats are more expensive per square metre, which is the source of the composition effect of question (a).

(d) For equal characteristics, prices in this month exceed January prices by \(e^{0.02}-1\approx 2.02~\%\), that is about 2%. For such a small coefficient, the coefficient itself is a good approximation of the relative change; for a coefficient of 0.2, it would be rough, since \(e^{0.2}-1\approx 22.1~\%\).""", 2)

# ---------------------------------------------------------------------------------------------- 5.2.2
ex('EA.5.2p2', 'compter des étiquettes et apparier des diagnostics',
   r"""Le point d'accès `values_agg` de l'API de l'ADEME renvoie, pour une commune fictive, les effectifs suivants de diagnostics par étiquette : 120 pour A, 380 pour B, 2 100 pour C, 5 400 pour D, 4 300 pour E, 2 200 pour F et 1 500 pour G.

(a) Calculer la part des étiquettes F et G, puis celle des étiquettes E, F et G. Que représentent ces parts au regard du calendrier d'interdiction de la mise en location ?

(b) On veut récupérer tous les diagnostics de la commune avec le point d'accès `lines`, par pages de 1 000. Combien de requêtes faut-il ? Combien le programme du cours en envoie-t-il, et pourquoi ?

(c) Un immeuble de 40 logements compte 12 diagnostics dans la base : 5 classés D, 4 classés E et 3 classés F. DVF y enregistre la vente d'un appartement. Peut-on attribuer une étiquette à cette vente ? Proposer deux façons de traiter ce cas dans une étude de la valeur verte.

(d) On envisage d'interroger l'API de la BDNB une fois par bâtiment, pour 25 000 bâtiments. Est-ce compatible avec la limite de l'accès sans compte ? Quelle solution adopter ?""",
   r"""(a) Le total vaut 16 000 diagnostics. Les étiquettes F et G en regroupent 3 700, soit :
\[\dfrac{2\,200+1\,500}{16\,000}\approx 23{,}1~\%\]
et les étiquettes E, F et G en regroupent 8 000, soit 50 %. La mise en location des logements classés G est interdite depuis 2025, celle des logements classés F le sera en 2028 et celle des logements classés E en 2034 : parmi les logements diagnostiqués, près d'un quart serait concerné en 2028 et la moitié en 2034, faute de travaux. Ces parts décrivent les logements diagnostiqués, pas le parc locatif : la base n'est pas représentative, et il faut la repondérer avant d'en tirer une estimation pour l'ensemble des logements.

(b) Il faut \(16\,000/1\,000=16\) requêtes. Le programme du cours s'arrête dès qu'il a obtenu au moins 5 000 diagnostics : il envoie 5 requêtes, après quoi la condition `len(lignes) < 5000` devient fausse. Pour tout récupérer, on retire cette condition, et la boucle s'arrête quand la réponse ne contient plus de lien `next`.

(c) Non : les 12 diagnostics portent sur 12 des 40 logements, et rien n'indique lequel a été vendu ; l'appartement vendu peut même n'avoir aucun diagnostic dans la base. Une première solution écarte les immeubles collectifs et limite l'étude aux maisons, dont l'appariement est certain. Une seconde attribue à la vente une caractéristique de l'immeuble (l'étiquette la plus fréquente, ici D, ou la part des diagnostics classés F ou G, ici 25 %), en l'interprétant comme une mesure de la qualité énergétique de l'immeuble et non du logement.

(d) Non : 25 000 appels dépassent la limite de 10 000 appels par mois de l'API ouverte. On télécharge plutôt, une fois, les fichiers de la BDNB du département, et l'on fait les sélections sur ces fichiers. L'API convient aux interrogations ponctuelles, les fichiers aux traitements de masse.""",
   'counting labels and matching diagnoses',
   r"""The `values_agg` endpoint of the ADEME API returns, for a fictitious municipality, the following counts of diagnoses by label: 120 for A, 380 for B, 2,100 for C, 5,400 for D, 4,300 for E, 2,200 for F and 1,500 for G.

(a) Compute the share of labels F and G, then that of labels E, F and G. What do these shares represent with regard to the timetable for banning rentals?

(b) All the diagnoses of the municipality are to be retrieved with the `lines` endpoint, in pages of 1,000. How many requests are needed? How many does the course's program send, and why?

(c) A building of 40 dwellings has 12 diagnoses in the database: 5 rated D, 4 rated E and 3 rated F. DVF records the sale of a flat in it. Can a label be assigned to this sale? Propose two ways of handling this case in a study of the green value.

(d) The plan is to query the BDNB API once per building, for 25,000 buildings. Is this compatible with the limit of access without an account? Which solution should be adopted?""",
   r"""(a) The total is 16,000 diagnoses. Labels F and G account for 3,700 of them, that is:
\[\dfrac{2\,200+1\,500}{16\,000}\approx 23.1~\%\]
and labels E, F and G for 8,000, that is 50%. Renting out dwellings rated G has been banned since 2025, those rated F will be in 2028 and those rated E in 2034: among the diagnosed dwellings, nearly a quarter would be affected in 2028 and half in 2034, unless renovation work is carried out. These shares describe the diagnosed dwellings, not the rental stock: the database is not representative, and it must be reweighted before drawing an estimate for all dwellings.

(b) The number of requests is \(16\,000/1\,000=16\). The course's program stops as soon as it has obtained at least 5,000 diagnoses: it sends 5 requests, after which the condition `len(lignes) < 5000` becomes false. To retrieve everything, this condition is removed, and the loop stops when the response no longer contains a `next` link.

(c) No: the 12 diagnoses concern 12 of the 40 dwellings, and nothing indicates which one was sold; the flat sold may even have no diagnosis in the database. A first solution discards blocks of flats and restricts the study to houses, whose matching is certain. A second assigns to the sale a characteristic of the building (the most frequent label, here D, or the share of diagnoses rated F or G, here 25%), interpreting it as a measure of the energy quality of the building and not of the dwelling.

(d) No: 25,000 calls exceed the limit of 10,000 calls per month of the open API. The BDNB files of the département are rather downloaded once, and the selections are made on these files. The API suits occasional queries, the files suit bulk processing.""", 2)

# ---------------------------------------------------------------------------------------------- 5.2.3
ex('EA.5.2p3', 'appliquer l’encadrement des loyers à un logement',
   r"""Dans un quartier parisien, l'arrêté de l'année fixe, pour un deux-pièces loué vide et construit entre 1946 et 1970, un loyer de référence de 27,0 euros par mètre carré (valeur fictive).

(a) Calculer le loyer de référence majoré et le loyer de référence minoré.

(b) Un tel logement de 45 mètres carrés est proposé à la location pour un loyer de base de 1 550 euros par mois, hors charges. Ce loyer respecte-t-il l'encadrement ? Calculer le loyer de base maximal et le dépassement mensuel.

(c) Vérifier que la table de la Ville de Paris compte bien 2 560 lignes par année. Combien de lignes compterait-elle si l'on distinguait une cinquième époque de construction ?

(d) La carte des loyers indique, pour une commune de la petite couronne, un loyer d'annonce de 22 euros par mètre carré pour les appartements. Pourquoi ne peut-on pas le comparer directement au loyer de référence d'un quartier parisien ?""",
   r"""(a) Le loyer de référence majoré est supérieur de 20 % au loyer de référence, et le loyer de référence minoré inférieur de 30 % ; en euros par mètre carré, ils valent :
\[1{,}2\times 27{,}0=32{,}4\qquad 0{,}7\times 27{,}0=18{,}9\]

(b) Le loyer demandé vaut \(1\,550/45\approx 34{,}44\) euros par mètre carré, au-dessus du loyer de référence majoré : il ne respecte pas l'encadrement, sauf complément de loyer justifié par des caractéristiques exceptionnelles du logement. Le loyer de base maximal vaut :
\[32{,}4\times 45=1\,458\text{ euros}\]
soit un dépassement de 92 euros par mois.

(c) La table croise 80 quartiers, 4 nombres de pièces, 4 époques de construction et 2 types de location, d'où \(80\times 4\times 4\times 2=2\,560\) lignes. Avec cinq époques, elle en compterait \(80\times 4\times 5\times 2=3\,200\). Ce calcul sert de contrôle : un nombre de lignes différent signale une ligne manquante ou en double.

(d) Les deux grandeurs ne mesurent pas la même chose. Le loyer de la carte est un loyer d'annonce, charges comprises, estimé par un modèle pour un bien type ; le loyer de référence est un loyer hors charges, fixé par arrêté pour une catégorie précise de logement (taille, époque de construction, type de location) à partir des loyers relevés par l'observatoire local des loyers. Les annonces portent en outre sur des logements remis en location, plus chers en moyenne que ceux des locataires en place.""",
   'applying rent control to a dwelling',
   r"""In a Parisian neighbourhood, the year's prefectoral order sets, for an unfurnished two-room flat built between 1946 and 1970, a reference rent of 27.0 euros per square metre (fictitious value).

(a) Compute the increased reference rent and the reduced reference rent.

(b) Such a 45-square-metre flat is offered for rent at a base rent of 1,550 euros per month, excluding charges. Does this rent comply with rent control? Compute the maximum base rent and the monthly excess.

(c) Check that the City of Paris table does have 2,560 rows per year. How many rows would it have if a fifth construction period were distinguished?

(d) The rent map gives, for a municipality of the inner suburbs, an advertised rent of 22 euros per square metre for flats. Why can it not be compared directly with the reference rent of a Parisian neighbourhood?""",
   r"""(a) The increased reference rent is 20% above the reference rent, and the reduced reference rent 30% below; in euros per square metre, they are:
\[1.2\times 27.0=32.4\qquad 0.7\times 27.0=18.9\]

(b) The rent asked is \(1\,550/45\approx 34.44\) euros per square metre, above the increased reference rent: it does not comply with rent control, unless a rent supplement is justified by exceptional characteristics of the dwelling. The maximum base rent is:
\[32.4\times 45=1\,458\text{ euros}\]
an excess of 92 euros per month.

(c) The table crosses 80 neighbourhoods, 4 numbers of rooms, 4 construction periods and 2 types of letting, hence \(80\times 4\times 4\times 2=2\,560\) rows. With five periods, it would have \(80\times 4\times 5\times 2=3\,200\). This computation serves as a check: a different number of rows signals a missing or duplicated row.

(d) The two quantities do not measure the same thing. The map's rent is an advertised rent, charges included, estimated by a model for a typical property; the reference rent is a rent excluding charges, set by prefectoral order for a precise category of dwelling (size, construction period, type of letting) from the rents surveyed by the local rent observatory. Advertisements also concern dwellings put back on the rental market, more expensive on average than those of sitting tenants.""", 1)

# ---------------------------------------------------------------------------------------------- 5.3.1
ex('EA.5.3p1', 'contrôler une série de cours téléchargée',
   r"""Une série de cours de clôture d'une action cotée à Paris, téléchargée sur Yahoo Finance, contient les lignes suivantes (valeurs fictives, en euros) :
- Lundi 2 mars 2026 : 80,00 ;
- Mardi 3 mars : 81,20 ;
- Mardi 3 mars : 81,20 ;
- Jeudi 5 mars : 40,90 ;
- Vendredi 6 mars : 41,30.

(a) Repérer les trois anomalies de cet extrait et dire comment traiter chacune.

(b) On apprend que l'action a fait l'objet d'une division par deux, une action ancienne devenant deux actions nouvelles, avant l'ouverture du 5 mars. Calculer la rentabilité logarithmique entre le 3 et le 5 mars sur les cours bruts, puis sur les cours ajustés de la division.

(c) Pourquoi le contrôle des variations de plus de 5 % en un jour, proposé dans le cours, aurait-il signalé ce problème ?""",
   r"""(a) La ligne du 3 mars est dupliquée : on supprime le doublon, par exemple avec `drop_duplicates` sur la date, faute de quoi une rentabilité nulle fictive s'ajouterait à la série. Le mercredi 4 mars manque, alors que ce n'est pas un jour férié de la place de Paris : c'est une donnée manquante, qu'il faut compléter à partir d'une autre source ou signaler, plutôt que de calculer une rentabilité sur deux jours en la présentant comme quotidienne. Enfin, le cours est divisé par deux entre le 3 et le 5 mars, ce qui évoque une division d'actions non prise en compte : on le vérifie dans l'historique des opérations sur titres avant de corriger les cours.

(b) Sur les cours bruts, la rentabilité logarithmique vaut :
\[\ln\dfrac{40{,}90}{81{,}20}\approx -68{,}6~\%\]
Ajustés de la division, les cours antérieurs au 5 mars sont divisés par deux : celui du 3 mars devient 40,60 euros, et la rentabilité vaut :
\[\ln\dfrac{40{,}90}{40{,}60}\approx 0{,}74~\%\]
sur deux jours de bourse. L'actionnaire n'a rien perdu : il détient deux fois plus d'actions, chacune valant moitié moins.

(c) La variation brute de \(-68{,}6~\%\) dépasse largement le seuil de 5 % en valeur absolue : le contrôle l'aurait fait apparaître. Une variation aussi extrême sur une action liquide signale presque toujours une division d'actions, un regroupement, une erreur de saisie ou un changement de devise, plutôt qu'un vrai mouvement de marché. On l'examine avant tout calcul de volatilité, qu'elle fausserait complètement.""",
   'checking a downloaded price series',
   r"""A series of closing prices of a share listed in Paris, downloaded from Yahoo Finance, contains the following rows (fictitious values, in euros):
- Monday 2 March 2026: 80.00;
- Tuesday 3 March: 81.20;
- Tuesday 3 March: 81.20;
- Thursday 5 March: 40.90;
- Friday 6 March: 41.30.

(a) Identify the three anomalies of this extract and say how to handle each.

(b) It turns out that the share was split in two, one old share becoming two new shares, before the opening of 5 March. Compute the log return between 3 and 5 March on the raw prices, then on the prices adjusted for the split.

(c) Why would the check of daily changes of more than 5%, proposed in the course, have flagged this problem?""",
   r"""(a) The row of 3 March is duplicated: the duplicate is removed, for example with `drop_duplicates` on the date, otherwise a fictitious zero return would be added to the series. Wednesday 4 March is missing, although it is not a holiday of the Paris market: it is a missing value, which must be filled from another source or flagged, rather than computing a two-day return and presenting it as a daily one. Finally, the price is halved between 3 and 5 March, which suggests a stock split that has not been taken into account: this is checked in the history of corporate actions before correcting the prices.

(b) On the raw prices, the log return is:
\[\ln\dfrac{40.90}{81.20}\approx -68.6~\%\]
Adjusted for the split, the prices before 5 March are divided by two: that of 3 March becomes 40.60 euros, and the return is:
\[\ln\dfrac{40.90}{40.60}\approx 0.74~\%\]
over two trading days. The shareholder has lost nothing: they hold twice as many shares, each worth half as much.

(c) The raw change of \(-68.6~\%\) far exceeds the 5% threshold in absolute value: the check would have revealed it. Such an extreme change on a liquid share almost always signals a stock split, a reverse split, a data-entry error or a change of currency, rather than a real market movement. It is examined before any volatility computation, which it would completely distort.""", 2)

# ---------------------------------------------------------------------------------------------- 5.3.2
ex('EA.5.3p2', 'horodatages, fenêtres de requêtes et poids',
   r"""(a) Le champ d'ouverture de la première bougie quotidienne renvoyée par Binance vaut 1796083200000. Combien de secondes, puis de jours, cela représente-t-il depuis le 1er janvier 1970 à 0 heure, en temps universel ? Sachant que 20 788 jours séparent le 1er janvier 1970 du 1er décembre 2026, en déduire la date et l'heure d'ouverture de la bougie, en temps universel puis à l'heure de Paris.

(b) Une requête au point d'accès des bougies renvoie au plus 1 000 bougies et pèse 2 unités. Combien de requêtes faut-il pour les bougies horaires d'une année de 365 jours, puis pour ses bougies d'une minute ? Quel poids total cela représente-t-il ? Quelle autre solution le cours propose-t-il pour un long historique ?

(c) Un carnet d'ordres de 5 000 niveaux pèse 250 unités. Combien peut-on en demander par minute sans dépasser la limite ? Que se passerait-il si l'on en demandait un par seconde ?""",
   r"""(a) L'horodatage est exprimé en millisecondes : il représente 1 796 083 200 secondes, soit :
\[\dfrac{1\,796\,083\,200}{86\,400}=20\,788\text{ jours}\]
exactement. La bougie s'ouvre donc le 1er décembre 2026 à 0 heure, en temps universel, ce que donne directement `pd.to_datetime(1796083200000, unit="ms")`. En décembre, l'heure de Paris est en avance d'une heure sur le temps universel : la bougie quotidienne court du 1er décembre à 1 heure au 2 décembre à 1 heure, heure de Paris. Une étude qui rapproche ces données de cours relevés à Paris doit tenir compte de ce décalage.

(b) Une année compte \(365\times 24=8\,760\) heures : il faut \(\lceil 8\,760/1\,000\rceil=9\) requêtes, d'un poids total de 18 unités. Elle compte \(8\,760\times 60=525\,600\) minutes : il faut 526 requêtes, d'un poids total de 1 052 unités, ce qui reste sous la limite de 6 000 unités par minute, mais multiplie les appels. Pour un long historique, le cours recommande les fichiers mensuels complets du site `data.binance.vision` : douze fichiers suffisent pour une année de bougies d'une minute.

(c) La limite de 6 000 unités par minute permet \(6\,000/250=24\) carnets de 5 000 niveaux par minute. En demander un par seconde représenterait \(60\times 250=15\,000\) unités par minute, deux fois et demie la limite : le serveur répondrait par le code 429 dès la limite atteinte et pourrait bloquer l'adresse pendant un temps. On demande un carnet moins profond, par exemple de 100 niveaux pour 5 unités, ou l'on suit le carnet en continu par un flux WebSocket.""",
   'timestamps, request windows and weights',
   r"""(a) The opening field of the first daily candle returned by Binance is 1796083200000. How many seconds, then days, does this represent since 1 January 1970 at 0:00, in universal time? Given that 20,788 days separate 1 January 1970 from 1 December 2026, deduce the date and time at which the candle opens, in universal time and then in Paris time.

(b) A request to the candles endpoint returns at most 1,000 candles and weighs 2 units. How many requests are needed for the hourly candles of a 365-day year, then for its one-minute candles? What total weight does this represent? What other solution does the course propose for a long history?

(c) An order book of 5,000 levels weighs 250 units. How many can be requested per minute without exceeding the limit? What would happen if one were requested every second?""",
   r"""(a) The timestamp is expressed in milliseconds: it represents 1,796,083,200 seconds, that is:
\[\dfrac{1\,796\,083\,200}{86\,400}=20\,788\text{ days}\]
exactly. The candle therefore opens on 1 December 2026 at 0:00, in universal time, which `pd.to_datetime(1796083200000, unit="ms")` gives directly. In December, Paris time is one hour ahead of universal time: the daily candle runs from 1 December at 1:00 to 2 December at 1:00, Paris time. A study that combines these data with prices recorded in Paris must take this offset into account.

(b) A year has \(365\times 24=8\,760\) hours: the number of requests is \(\lceil 8\,760/1\,000\rceil=9\), for a total weight of 18 units. It has \(8\,760\times 60=525\,600\) minutes: 526 requests are needed, for a total weight of 1,052 units, which remains below the limit of 6,000 units per minute but multiplies the calls. For a long history, the course recommends the complete monthly files of the `data.binance.vision` website: twelve files are enough for one year of one-minute candles.

(c) The limit of 6,000 units per minute allows \(6\,000/250=24\) books of 5,000 levels per minute. Requesting one every second would represent \(60\times 250=15\,000\) units per minute, two and a half times the limit: the server would answer with code 429 as soon as the limit is reached and could block the address for a while. A shallower book is requested, for example of 100 levels for 5 units, or the book is followed continuously through a WebSocket stream.""", 2)

# ---------------------------------------------------------------------------------------------- 5.3.3
ex('EA.5.3p3', 'jours ouvrés, taux de référence et €STR',
   r"""On compare, du mardi 1er au mardi 8 décembre 2026, le taux de change implicite de l'euro tiré des cours du bitcoin sur Binance au taux de référence de la Banque centrale européenne, comme dans le cours.

(a) Pour quelles dates de cette période la Banque centrale européenne publie-t-elle un taux de référence ? Combien de lignes la comparaison du cours conserve-t-elle, et quelle journée importante perd-elle ?

(b) Le 1er décembre, le taux implicite vaut 1,0870 dollar pour un euro. On suppose que le taux de référence du même jour vaut 1,0852. Calculer l'écart relatif en points de base et citer trois raisons qui l'expliquent.

(c) On suppose qu'une banque prête 10 millions d'euros au jour le jour au taux de 1,90 %, les intérêts se calculant sur la base d'une année de 360 jours, comme pour l'€STR. Calculer les intérêts d'une nuit en semaine, puis ceux d'un prêt consenti un vendredi et remboursé le lundi suivant.""",
   r"""(a) La Banque centrale européenne publie ses taux de référence les jours ouvrés, du lundi au vendredi hors jours fériés du système de paiement de la zone euro : le 1er, le 2, le 3, le 4, le 7 et le 8 décembre, soit six dates. Le samedi 5 et le dimanche 6 décembre n'ont pas de taux de référence, et `dropna()` élimine ces deux jours : la comparaison conserve six lignes sur huit et perd le 5 décembre, jour où le bitcoin a touché son point bas et où le taux implicite est tombé à 1,0799, son minimum de la période. Les cryptoactifs s'échangent en continu, pas le taux de référence.

(b) L'écart relatif vaut :
\[10\,000\times\left(\dfrac{1{,}0870}{1{,}0852}-1\right)\approx 16{,}6\text{ points de base}\]
Trois raisons l'expliquent : l'USDT n'est pas exactement un dollar ; les deux marchés du bitcoin ne s'ajustent pas instantanément l'un à l'autre, la paire en euros, bien moins liquide, suivant la paire en USDT avec retard ; enfin, le taux de référence est relevé vers 14 h 15, heure d'Europe centrale, alors que les bougies se clôturent à minuit en temps universel.

(c) Une nuit rapporte :
\[10\,000\,000\times\dfrac{0{,}019}{360}\approx 527{,}78\text{ euros}\]
Un prêt consenti le vendredi et remboursé le lundi court sur trois nuits, du vendredi au samedi, du samedi au dimanche et du dimanche au lundi : les intérêts valent trois fois plus, soit 1 583,33 euros. Le taux d'un vendredi s'applique donc à trois jours calendaires, ce dont un calcul de rendement doit tenir compte.""",
   'business days, reference rates and €STR',
   r"""From Tuesday 1 to Tuesday 8 December 2026, the implicit exchange rate of the euro derived from bitcoin prices on Binance is compared with the reference rate of the European Central Bank, as in the course.

(a) For which dates of this period does the European Central Bank publish a reference rate? How many rows does the course's comparison keep, and which important day does it lose?

(b) On 1 December, the implicit rate is 1.0870 dollars per euro. Assume that the reference rate on the same day is 1.0852. Compute the relative gap in basis points and give three reasons that explain it.

(c) Assume that a bank lends 10 million euros overnight at a rate of 1.90%, interest being computed on the basis of a 360-day year, as for the €STR. Compute the interest for one weekday night, then for a loan granted on a Friday and repaid the following Monday.""",
   r"""(a) The European Central Bank publishes its reference rates on business days, from Monday to Friday excluding the holidays of the euro area payment system: 1, 2, 3, 4, 7 and 8 December, that is six dates. Saturday 5 and Sunday 6 December have no reference rate, and `dropna()` removes these two days: the comparison keeps six rows out of eight and loses 5 December, the day on which bitcoin hit its low and the implicit rate fell to 1.0799, its minimum over the period. Crypto-assets trade continuously, the reference rate does not.

(b) The relative gap is:
\[10\,000\times\left(\dfrac{1.0870}{1.0852}-1\right)\approx 16.6\text{ basis points}\]
Three reasons explain it: USDT is not exactly a dollar; the two bitcoin markets do not adjust to each other instantly, the euro pair, much less liquid, following the USDT pair with a lag; finally, the reference rate is recorded at around 14:15 Central European Time, whereas the candles close at midnight in universal time.

(c) One night yields:
\[10\,000\,000\times\dfrac{0.019}{360}\approx 527.78\text{ euros}\]
A loan granted on Friday and repaid on Monday runs over three nights, Friday to Saturday, Saturday to Sunday and Sunday to Monday: the interest is three times as large, that is 1,583.33 euros. The rate of a Friday thus applies to three calendar days, which a yield computation must take into account.""", 2)

# ---------------------------------------------------------------------------------------------- 5.4.1
ex('EA.5.4p1', 'lire des codes géographiques et des identifiants d’entreprise',
   r"""(a) Dans l'API Melodi, le filtre `GEO=2025-COM-31555` sélectionne Toulouse. Décomposer ce code. Pourquoi le millésime y figure-t-il ?

(b) Un fichier contient les codes communes 01053 (Bourg-en-Bresse), 2A004 (Ajaccio) et 31555 (Toulouse). Que deviennent ces codes si `pandas` cherche à les lire comme des nombres ? Quelles conséquences cela a-t-il pour un appariement avec une autre source ?

(c) L'API de recherche d'entreprises renvoie pour La Poste le numéro Siren 356000000, l'activité 53.10Z, la tranche d'effectif 53 et 13 144 établissements. Combien de chiffres compte un numéro Siret, et comment se construit-il à partir du Siren ? Que signifie la valeur 10 000 du champ `total_results` pour la recherche « la poste » ?""",
   r"""(a) Le code réunit le millésime de la géographie (2025), le niveau géographique (`COM`, la commune) et le code officiel de la commune (31555, dont les deux premiers chiffres désignent la Haute-Garonne). Les communes fusionnent ou se séparent, et leurs codes changent d'une année à l'autre : le millésime indique la géographie dans laquelle le code est valable. Deux sources ne s'apparient correctement que si elles sont exprimées dans la même géographie.

(b) Lu comme un nombre, 01053 perd son zéro initial et devient 1053, qui ne correspond plus au code de l'autre source ; 31555 devient l'entier 31555 ; 2A004, qui contient une lettre, ne peut pas être converti, si bien que la colonne mêle nombres et textes ou reste du texte selon la manière dont le fichier est lu. Dans tous les cas, l'appariement avec une source où les codes sont des textes échoue pour une partie des communes, souvent sans message d'erreur : les communes des départements 01 à 09 et de la Corse disparaissent des résultats. On impose donc le type texte dès la lecture, avec `dtype={"code": str}`.

(c) Un numéro Siret compte 14 chiffres : les 9 chiffres du Siren de l'entreprise, suivis des 5 chiffres d'un numéro interne de classement propre à chaque établissement. Les 13 144 établissements de La Poste ont donc des numéros Siret qui commencent tous par 356000000. La valeur 10 000 du champ `total_results` est un plafond : la recherche, approximative, renvoie au moins 10 000 entreprises dont le nom contient l'un des mots demandés. Pour identifier une entreprise sans ambiguïté, on l'interroge par son numéro Siren.""",
   'reading geographical codes and company identifiers',
   r"""(a) In the Melodi API, the filter `GEO=2025-COM-31555` selects Toulouse. Break down this code. Why does it include the vintage?

(b) A file contains the municipality codes 01053 (Bourg-en-Bresse), 2A004 (Ajaccio) and 31555 (Toulouse). What happens to these codes if `pandas` tries to read them as numbers? What are the consequences for matching with another source?

(c) The company search API returns for La Poste the Siren number 356000000, the activity 53.10Z, the workforce band 53 and 13,144 establishments. How many digits does a Siret number have, and how is it built from the Siren? What does the value 10,000 of the `total_results` field mean for the search “la poste”?""",
   r"""(a) The code combines the vintage of the geography (2025), the geographical level (`COM`, the municipality) and the official code of the municipality (31555, whose first two digits designate Haute-Garonne). Municipalities merge or split, and their codes change from one year to the next: the vintage indicates the geography in which the code is valid. Two sources can only be matched correctly if they are expressed in the same geography.

(b) Read as a number, 01053 loses its leading zero and becomes 1053, which no longer matches the code of the other source; 31555 becomes the integer 31555; 2A004, which contains a letter, cannot be converted, so that the column mixes numbers and text or stays text depending on how the file is read. In every case, matching with a source where the codes are text fails for part of the municipalities, often without any error message: the municipalities of départements 01 to 09 and of Corsica disappear from the results. The text type is therefore imposed when reading, with `dtype={"code": str}`.

(c) A Siret number has 14 digits: the 9 digits of the company's Siren, followed by the 5 digits of an internal classification number specific to each establishment. The 13,144 establishments of La Poste therefore have Siret numbers that all begin with 356000000. The value 10,000 of the `total_results` field is a cap: the search, which is approximate, returns at least 10,000 companies whose name contains one of the words requested. To identify a company unambiguously, it is queried by its Siren number.""", 1)

# ---------------------------------------------------------------------------------------------- 5.4.2
ex('EA.5.4p2', 'construire une clef SDMX et vérifier la fraîcheur d’une série',
   r"""(a) La clef de l'indicateur avancé de l'OCDE utilisée dans le cours est `FRA.M.LI...AA...H`. Que signifient les codes vides ? Écrire la clef qui renvoie le même indicateur pour la France, l'Allemagne et l'Italie (codes DEU et ITA) en une seule requête, et dire pourquoi c'est préférable à trois requêtes.

(b) Un programme interroge chaque mois le jeu `prc_hicp_manr` d'Eurostat avec le paramètre `sinceTimePeriod=2025-01`. En décembre 2026, il ne renvoie aucune erreur. Pourquoi ses résultats sont-ils pourtant faux, et quel contrôle aurait signalé le problème ?

(c) D'après la Banque mondiale, le PIB par habitant en dollars constants de 2015 vaut, en 2024, 39 683 dollars en France et 44 028 dollars en Allemagne, contre 39 319 et 44 369 dollars en 2023. Calculer l'écart entre les deux pays en pourcentage du niveau allemand, puis en pourcentage du niveau français, et la croissance de chaque pays en 2024.""",
   r"""(a) Chaque code correspond à une dimension, dans l'ordre fixé par la structure du flux ; un code vide sélectionne toutes les valeurs de sa dimension. Pour les trois pays, on réunit les codes par le signe + dans la première dimension : `FRA+DEU+ITA.M.LI...AA...H`. Une seule requête ne consomme qu'un des 60 téléchargements autorisés par heure, au lieu de trois, et renvoie les trois séries dans un même tableau, avec les mêmes conventions.

(b) Le jeu `prc_hicp_manr` s'arrête en décembre 2025 : il a été remplacé par `prc_hicp_minr` lors du passage à une nouvelle nomenclature. La requête renvoie les observations de janvier à décembre 2025, puis rien, sans aucune erreur, et le programme croit disposer des dernières données. Il aurait fallu comparer la date de la dernière observation à celle qu'on attend d'après le calendrier de publication : en décembre 2026, une série mensuelle de prix doit aller au moins jusqu'en octobre 2026, et une condition comme `assert df["time"].max() >= "2026-10"` aurait arrêté le programme avec un message.

(c) L'écart vaut 4 345 dollars, soit :
\[\dfrac{4\,345}{44\,028}\approx 9{,}87~\%\qquad\dfrac{4\,345}{39\,683}\approx 10{,}95~\%\]
Le PIB par habitant de la France est inférieur de 9,9 % à celui de l'Allemagne, et celui de l'Allemagne supérieur de 10,9 % à celui de la France : un écart relatif dépend du niveau de référence, qu'il faut préciser. En 2024, la croissance vaut \(39\,683/39\,319-1\approx 0{,}93~\%\) en France et \(44\,028/44\,369-1\approx -0{,}77~\%\) en Allemagne, ce que donne la sortie du cours, arrondie à 0,9 % et à \(-0{,}8~\%\).""",
   'building an SDMX key and checking that a series is up to date',
   r"""(a) The key of the OECD leading indicator used in the course is `FRA.M.LI...AA...H`. What do the empty codes mean? Write the key that returns the same indicator for France, Germany and Italy (codes DEU and ITA) in a single request, and say why this is preferable to three requests.

(b) A program queries Eurostat's `prc_hicp_manr` dataset every month with the parameter `sinceTimePeriod=2025-01`. In December 2026, it returns no error. Why are its results nevertheless wrong, and which check would have flagged the problem?

(c) According to the World Bank, GDP per capita in constant 2015 dollars is, in 2024, 39,683 dollars in France and 44,028 dollars in Germany, against 39,319 and 44,369 dollars in 2023. Compute the gap between the two countries as a percentage of the German level, then as a percentage of the French level, and the growth of each country in 2024.""",
   r"""(a) Each code corresponds to a dimension, in the order set by the structure of the dataflow; an empty code selects all the values of its dimension. For the three countries, the codes are combined with the + sign in the first dimension: `FRA+DEU+ITA.M.LI...AA...H`. A single request uses only one of the 60 downloads allowed per hour, instead of three, and returns the three series in the same table, with the same conventions.

(b) The `prc_hicp_manr` dataset stops in December 2025: it was replaced by `prc_hicp_minr` with the move to a new classification. The request returns the observations from January to December 2025, then nothing, without any error, and the program believes it has the latest data. The date of the last observation should have been compared with the one expected from the release calendar: in December 2026, a monthly price series should run at least until October 2026, and a condition such as `assert df["time"].max() >= "2026-10"` would have stopped the program with a message.

(c) The gap is 4,345 dollars, that is:
\[\dfrac{4\,345}{44\,028}\approx 9.87~\%\qquad\dfrac{4\,345}{39\,683}\approx 10.95~\%\]
France's GDP per capita is 9.9% lower than Germany's, and Germany's 10.9% higher than France's: a relative gap depends on the reference level, which must be specified. In 2024, growth is \(39\,683/39\,319-1\approx 0.93~\%\) in France and \(44\,028/44\,369-1\approx -0.77~\%\) in Germany, which is what the course's output gives, rounded to 0.9% and \(-0.8~\%\).""", 2)

# ---------------------------------------------------------------------------------------------- 5.4.3
ex('EA.5.4p3', 'agréger sur le serveur et préparer des prix de carburant',
   r"""(a) On suppose que la Ville de Paris compte une centaine de compteurs de vélos, dont le jeu donne les passages horaires sur les treize derniers mois, soit environ 395 jours. Combien de lignes le jeu contient-il ? Combien de requêtes faudrait-il pour le lire par le point d'accès `records`, et combien en faut-il pour obtenir le total par compteur avec `group_by` ?

(b) Le programme du cours tire le département des deux premiers caractères du code postal. Pour quelles stations ce procédé est-il faux ? Que se passerait-il si le code postal était lu comme un nombre ?

(c) Pourquoi le cours retient-il la médiane du prix du gazole par département plutôt que la moyenne ? Quel contrôle faut-il faire sur la date de mise à jour des prix, `gazole_maj`, avant de comparer les départements ?""",
   r"""(a) Le jeu contient environ :
\[100\times 24\times 395=948\,000\text{ lignes}\]
Par pages de 100 lignes, il faudrait 9 480 requêtes. Avec `group_by`, le serveur fait l'agrégation, et une seule requête renvoie une ligne par compteur. Pour disposer de toutes les lignes, le point d'accès `exports` les renvoie en un seul fichier.

(b) Le procédé est faux pour la Corse, dont les codes postaux commencent par 20 alors que ses départements ont pour codes 2A et 2B, et pour l'outre-mer, dont les codes postaux commencent par 971 à 976 : les deux premiers caractères, 97, réunissent alors des départements différents. Il l'est aussi pour les quelques communes dont le code postal relève d'un département voisin. Lu comme un nombre, le code postal 01000 de Bourg-en-Bresse deviendrait 1000, et ses deux premiers caractères, 10, désigneraient l'Aube : l'erreur serait silencieuse. D'où l'option `dtype={"cp": str}` du cours ; le code officiel de la commune, lorsqu'il est disponible, est préférable au code postal.

(c) La médiane est peu sensible aux prix aberrants : un prix mal saisi, une station d'autoroute beaucoup plus chère ou une station fermée qui affiche un prix ancien déplacent la moyenne d'un département qui compte peu de stations, pas sa médiane. Avant de comparer, on écarte les prix dont la date de mise à jour est trop ancienne, par exemple de plus de sept jours, qui ne reflètent plus le prix pratiqué, et l'on indique le nombre de stations retenues dans chaque département.""",
   'aggregating on the server and preparing fuel prices',
   r"""(a) Assume that the City of Paris has about a hundred bicycle counters, whose dataset gives the hourly passages over the last thirteen months, that is about 395 days. How many rows does the dataset contain? How many requests would be needed to read it through the `records` endpoint, and how many are needed to obtain the total per counter with `group_by`?

(b) The course's program takes the département from the first two characters of the postcode. For which stations is this procedure wrong? What would happen if the postcode were read as a number?

(c) Why does the course use the median diesel price per département rather than the mean? Which check should be made on the date on which prices were updated, `gazole_maj`, before comparing départements?""",
   r"""(a) The dataset contains about:
\[100\times 24\times 395=948\,000\text{ rows}\]
In pages of 100 rows, 9,480 requests would be needed. With `group_by`, the server performs the aggregation, and a single request returns one row per counter. To obtain all the rows, the `exports` endpoint returns them in a single file.

(b) The procedure is wrong for Corsica, whose postcodes begin with 20 whereas its départements have the codes 2A and 2B, and for the overseas départements, whose postcodes begin with 971 to 976: the first two characters, 97, then group different départements together. It is also wrong for the few municipalities whose postcode belongs to a neighbouring département. Read as a number, the postcode 01000 of Bourg-en-Bresse would become 1000, and its first two characters, 10, would designate Aube: the error would be silent. Hence the course's `dtype={"cp": str}` option; the official municipality code, when available, is preferable to the postcode.

(c) The median is not very sensitive to outlying prices: a mistyped price, a much more expensive motorway station or a closed station displaying an old price shift the mean of a département with few stations, not its median. Before comparing, prices whose update date is too old, for example more than seven days, which no longer reflect the price charged, are discarded, and the number of stations kept in each département is reported.""", 2)

# ------------------------------------------------------------------------- 5.2.4, 5.3.4, 5.4.4 (9 décembre, soir)
ex('EA.5.2p4', 'dater des catastrophes et lire une série de permis',
   r"""La réponse de l'API Géorisques pour Nemours (code 77333) compte neuf lignes, dont voici les dates de début d'événement, avec le péril : 8 décembre 1982, 1er avril 1983, 17 juillet 1983 et 17 juin 1986 (inondations) ; 25 décembre 1999 (inondations, et mouvement de terrain dans le même arrêté) ; 4 juin 2002 (inondations) ; 28 mai 2016 (inondations, arrêté publié au Journal officiel le 9 juin 2016, et mouvement de terrain, arrêté publié le 28 septembre 2021). Les deux événements de 2016 ont pris fin le 5 juin 2016.

(a) Combien d'arrêtés distincts et combien d'épisodes distincts la commune compte-t-elle ?

(b) Calculer, pour les deux arrêtés de 2016, le délai entre la fin de l'événement et la publication au Journal officiel. Quelle date retenir pour étudier l'effet de la crue de 2016 sur les prix immobiliers ?

(c) Décrire une estimation par doubles différences de cet effet à partir de DVF, et la condition que doivent remplir les données.

(d) Le nombre de logements autorisés à Paris vaut 4 032 en 2024, dont 3 796 en collectif, et 2 732 en 2025, dont 2 636 en collectif. Calculer la variation du total et la part du collectif en 2025. Pourquoi faut-il présenter ces chiffres avec prudence ?""",
   r"""(a) Les neuf lignes correspondent à huit arrêtés, puisque l'arrêté de décembre 1999 couvre deux périls. Elles décrivent sept épisodes distincts, repérés par leur date de début : 1982, deux en 1983, 1986, 1999, 2002 et 2016, l'épisode de 2016 ayant donné lieu à deux arrêtés.

(b) L'arrêté sur les inondations a été publié quatre jours après la fin de l'événement, du 5 au 9 juin 2016. Celui sur les mouvements de terrain l'a été 1 941 jours plus tard, soit plus de cinq ans. La date de publication dépend de la procédure administrative, pas de l'événement : pour étudier l'effet de la crue sur les prix, on retient la date de début de l'événement, le 28 mai 2016, et l'on compare les ventes antérieures et postérieures.

(c) Le groupe traité est formé des communes, ou des biens situés en zone inondée, touchés par la crue ; le groupe de contrôle, de communes voisines comparables épargnées. On régresse le logarithme du prix au mètre carré sur une indicatrice de groupe, une indicatrice de période postérieure à la crue et leur produit, dont le coefficient mesure l'effet, avec des caractéristiques des biens et des effets fixes de commune et de trimestre. Les données doivent couvrir plusieurs années avant et après l'événement ; or les fichiers de DVF diffusés ne couvrent que les dernières années, si bien qu'une telle étude porte sur des événements récents ou exige des données d'archive.

(d) Le total recule de :
\[\dfrac{2\,732}{4\,032}-1\approx -32{,}2~\%\]
et la part du collectif en 2025 vaut \(2\,636/2\,732\approx 96{,}5~\%\). Ces chiffres sont des estimations : les permis remontent avec retard, les dernières valeurs sont complétées par un modèle et révisées, et le passage au dispositif Sitadel3 en mars 2026 a modifié les séries. On les cite avec la date de la version utilisée, et l'on distingue les logements autorisés des logements commencés.""",
   'dating disasters and reading a building permit series',
   r"""The Géorisques API response for Nemours (code 77333) has nine rows, whose event start dates are given here with the peril: 8 December 1982, 1 April 1983, 17 July 1983 and 17 June 1986 (flooding); 25 December 1999 (flooding, and ground movement in the same declaration); 4 June 2002 (flooding); 28 May 2016 (flooding, declaration published in the Journal officiel on 9 June 2016, and ground movement, declaration published on 28 September 2021). The two 2016 events ended on 5 June 2016.

(a) How many distinct declarations and how many distinct episodes does the municipality have?

(b) Compute, for the two 2016 declarations, the delay between the end of the event and publication in the Journal officiel. Which date should be used to study the effect of the 2016 flood on property prices?

(c) Describe a difference-in-differences estimation of this effect using DVF, and the condition the data must meet.

(d) The number of dwellings authorised in Paris is 4,032 in 2024, of which 3,796 in blocks of flats, and 2,732 in 2025, of which 2,636 in blocks of flats. Compute the change in the total and the share of blocks of flats in 2025. Why should these figures be presented with caution?""",
   r"""(a) The nine rows correspond to eight declarations, since the December 1999 declaration covers two perils. They describe seven distinct episodes, identified by their start date: 1982, two in 1983, 1986, 1999, 2002 and 2016, the 2016 episode having given rise to two declarations.

(b) The flooding declaration was published four days after the end of the event, from 5 to 9 June 2016. The one on ground movements was published 1,941 days later, more than five years. The publication date depends on the administrative procedure, not on the event: to study the effect of the flood on prices, the start date of the event, 28 May 2016, is used, and sales before and after are compared.

(c) The treated group consists of the municipalities, or the properties located in the flooded area, affected by the flood; the control group of comparable neighbouring municipalities that were spared. The logarithm of the price per square metre is regressed on a group indicator, an indicator of the post-flood period and their product, whose coefficient measures the effect, with property characteristics and municipality and quarter fixed effects. The data must cover several years before and after the event; yet the DVF files distributed only cover the last few years, so that such a study concerns recent events or requires archive data.

(d) The total falls by:
\[\dfrac{2\,732}{4\,032}-1\approx -32.2~\%\]
and the share of blocks of flats in 2025 is \(2\,636/2\,732\approx 96.5~\%\). These figures are estimates: permits are reported with a delay, the last values are completed by a model and revised, and the move to the Sitadel3 system in March 2026 modified the series. They are quoted with the date of the version used, and dwellings authorised are distinguished from dwellings started.""", 2)

ex('EA.5.3p4', 'construire une coupe d’entreprises et un taux de défaillance',
   r"""(a) Le tableau transversal de la SEC pour le concept Revenues et la période CY2024 compte 2 513 sociétés, mais Apple n'y figure pas, et l'exercice d'Air Products y va d'octobre 2023 à septembre 2024. Expliquer ces deux constats et décrire la construction d'une coupe du chiffre d'affaires de 2024 couvrant toutes les sociétés.

(b) Dans un département, on relève en un an 2 400 annonces de procédures collectives au BODACC, dont 900 jugements d'ouverture, qui portent sur 870 numéros Siren distincts. Le stock d'entreprises actives du département, tiré du fichier Sirene, compte 58 000 unités. Calculer le taux de défaillance, puis le taux que donnerait un calcul naïf sur toutes les annonces.

(c) Les annonces du BODACC contiennent des noms de personnes. Quelles règles suivre pour constituer et conserver une base d'étude ?""",
   r"""(a) Apple déclare son chiffre d'affaires sous le concept RevenueFromContractWithCustomerExcludingAssessedTax, et non sous Revenues : chaque tableau transversal ne contient que les sociétés qui ont utilisé ce concept précis. Le tableau approche l'année civile par l'exercice annuel le plus proche, si bien qu'une société dont l'exercice se termine en septembre y figure avec cet exercice. Pour une coupe complète, on télécharge les tableaux de plusieurs concepts équivalents (Revenues, RevenueFromContractWithCustomerExcludingAssessedTax, SalesRevenueNet), on les réunit, puis on garde pour chaque numéro CIK un seul montant, selon un ordre de priorité fixé à l'avance ; on conserve les dates de début et de fin pour contrôler la durée, voisine d'un an, et le décalage par rapport à l'année civile.

(b) Le taux de défaillance rapporte les entreprises ayant fait l'objet d'un jugement d'ouverture au stock d'entreprises actives :
\[\dfrac{870}{58\,000}=1{,}50~\%\]
Un calcul sur toutes les annonces donnerait \(2\,400/58\,000\approx 4{,}14~\%\), près de trois fois plus : il compte chaque procédure plusieurs fois (ouverture, conversion, plan, clôture), et certaines entreprises deux fois. Le dédoublonnage par Siren corrige aussi les entreprises qui connaissent deux ouvertures dans l'année, par exemple une sauvegarde puis un redressement.

(c) On ne conserve que les variables nécessaires à l'étude (numéro Siren, date, nature du jugement, département, activité) et l'on écarte les noms et adresses des personnes physiques. On note la date d'extraction, on applique les demandes de suppression publiées par la DILA en mettant à jour la base, et l'on ne diffuse pas les données individuelles, seulement des résultats agrégés. Ces règles découlent de la protection des données personnelles, qui s'applique même à des données rendues publiques.""",
   'building a cross-section of companies and a failure rate',
   r"""(a) The SEC cross-sectional table for the Revenues concept and the period CY2024 contains 2,513 companies, but Apple is not among them, and Air Products' fiscal year there runs from October 2023 to September 2024. Explain these two findings and describe how to build a cross-section of 2024 revenue covering all companies.

(b) In a département, 2,400 notices of insolvency proceedings are recorded in the BODACC in one year, including 900 opening judgments, concerning 870 distinct Siren numbers. The stock of active companies in the département, taken from the Sirene file, is 58,000 units. Compute the failure rate, then the rate a naive calculation on all notices would give.

(c) BODACC notices contain people's names. What rules should be followed to build and keep a study database?""",
   r"""(a) Apple reports its revenue under the concept RevenueFromContractWithCustomerExcludingAssessedTax, and not under Revenues: each cross-sectional table only contains the companies that used that precise concept. The table approximates the calendar year by the closest annual fiscal period, so that a company whose fiscal year ends in September appears with that fiscal year. For a complete cross-section, the tables of several equivalent concepts (Revenues, RevenueFromContractWithCustomerExcludingAssessedTax, SalesRevenueNet) are downloaded and combined, then a single amount is kept for each CIK number, according to an order of priority fixed in advance; the start and end dates are kept to check the duration, close to one year, and the offset from the calendar year.

(b) The failure rate relates the companies subject to an opening judgment to the stock of active companies:
\[\dfrac{870}{58\,000}=1.50~\%\]
A calculation on all notices would give \(2\,400/58\,000\approx 4.14~\%\), nearly three times as much: it counts each proceeding several times (opening, conversion, plan, closure), and some companies twice. Removing duplicates by Siren also corrects for companies that undergo two openings in the year, for example a safeguard then a receivership.

(c) Only the variables needed for the study are kept (Siren number, date, nature of the judgment, département, activity) and the names and addresses of natural persons are discarded. The extraction date is recorded, the deletion requests published by the DILA are applied by updating the database, and individual data are not distributed, only aggregated results. These rules follow from the protection of personal data, which applies even to data that have been made public.""", 2)

ex('EA.5.4p4', 'comparer des émissions et mesurer l’attention',
   r"""La base d'Our World in Data donne, pour 2024, les émissions territoriales de CO2 (en millions de tonnes), par habitant et liées à la consommation par habitant (en tonnes) : 261,34, 3,93 et 5,99 pour la France ; 573,92, 6,79 et 8,94 pour l'Allemagne ; 12 401,11, 8,74 et 7,68 pour la Chine ; 3 175,55, 2,19 et 1,83 pour l'Inde ; 4 911,72, 14,22 et 15,77 pour les États-Unis.

(a) En déduire la population de la France et celle de l'Allemagne.

(b) Calculer, pour la France et pour la Chine, l'écart relatif entre les émissions liées à la consommation et les émissions territoriales. Interpréter.

(c) Combien de fois les émissions territoriales par habitant des États-Unis dépassent-elles celles de l'Inde ?

(d) On régresse le logarithme des pages vues quotidiennes de l'article « Bitcoin » sur la valeur absolue de la rentabilité de la veille, exprimée en fraction, et l'on obtient un coefficient de 2,5. De combien les pages vues augmentent-elles après une variation de 4 % ? Pourquoi travailler en logarithmes ?""",
   r"""(a) La population est le rapport des émissions totales aux émissions par habitant :
\[\dfrac{261{,}34}{3{,}93}\approx 66{,}5\qquad\dfrac{573{,}92}{6{,}79}\approx 84{,}5\]
en millions d'habitants, pour la France et pour l'Allemagne. Ce calcul permet de contrôler la cohérence d'une base : un écart important avec la population connue signalerait une erreur d'unité ou de champ.

(b) Pour la France, l'écart vaut \((5{,}99-3{,}93)/3{,}93\approx 52{,}4~\%\) : les émissions contenues dans ce que consomment les habitants dépassent de moitié celles produites sur le territoire, parce que la France importe des biens dont la production a émis du CO2 ailleurs. Pour la Chine, il vaut \((7{,}68-8{,}74)/8{,}74\approx -12{,}1~\%\) : une partie des émissions chinoises sert à produire des biens exportés. Les deux mesures répondent à des questions différentes, la responsabilité du producteur et celle du consommateur.

(c) Le rapport vaut \(14{,}22/2{,}19\approx 6{,}5\) : un habitant des États-Unis émet environ six fois et demie plus qu'un habitant de l'Inde.

(d) Le coefficient est une semi-élasticité : une variation de 4 %, soit 0,04, multiplie les pages vues par \(e^{2{,}5\times 0{,}04}=e^{0{,}1}\approx 1{,}105\), soit une hausse d'environ 10,5 %. Les pages vues varient sur plusieurs ordres de grandeur et connaissent des pics isolés : le logarithme atténue le poids de ces pics, rend les effets proportionnels et stabilise la variance. La relation mesurée est une corrélation : l'attention peut aussi précéder les mouvements de prix, ce que l'on teste en inversant le sens de la régression.""",
   'comparing emissions and measuring attention',
   r"""Our World in Data's database gives, for 2024, territorial CO2 emissions (in millions of tonnes), per capita and consumption-based per capita (in tonnes): 261.34, 3.93 and 5.99 for France; 573.92, 6.79 and 8.94 for Germany; 12,401.11, 8.74 and 7.68 for China; 3,175.55, 2.19 and 1.83 for India; 4,911.72, 14.22 and 15.77 for the United States.

(a) Deduce the population of France and that of Germany.

(b) Compute, for France and for China, the relative gap between consumption-based emissions and territorial emissions. Interpret.

(c) How many times do the territorial emissions per capita of the United States exceed those of India?

(d) The logarithm of the daily page views of the article “Bitcoin” is regressed on the absolute value of the previous day's return, expressed as a fraction, and a coefficient of 2.5 is obtained. By how much do page views increase after a 4% change? Why work in logarithms?""",
   r"""(a) The population is the ratio of total emissions to emissions per capita:
\[\dfrac{261.34}{3.93}\approx 66.5\qquad\dfrac{573.92}{6.79}\approx 84.5\]
in millions of inhabitants, for France and for Germany. This computation makes it possible to check the consistency of a database: a large gap with the known population would signal an error of unit or scope.

(b) For France, the gap is \((5.99-3.93)/3.93\approx 52.4~\%\): the emissions contained in what inhabitants consume exceed those produced on the territory by half, because France imports goods whose production emitted CO2 elsewhere. For China, it is \((7.68-8.74)/8.74\approx -12.1~\%\): part of Chinese emissions serves to produce exported goods. The two measures answer different questions, the responsibility of the producer and that of the consumer.

(c) The ratio is \(14.22/2.19\approx 6.5\): an inhabitant of the United States emits about six and a half times as much as an inhabitant of India.

(d) The coefficient is a semi-elasticity: a 4% change, that is 0.04, multiplies page views by \(e^{2.5\times 0.04}=e^{0.1}\approx 1.105\), an increase of about 10.5%. Page views vary over several orders of magnitude and show isolated peaks: the logarithm dampens the weight of these peaks, makes effects proportional and stabilises the variance. The relationship measured is a correlation: attention may also precede price movements, which is tested by reversing the direction of the regression.""", 2)
