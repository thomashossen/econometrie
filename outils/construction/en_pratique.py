"""Encarts « En pratique » : à quoi sert chaque notion, en entreprise comme ailleurs.

EP[page] = (paragraphes, métiers concernés). Formules entre \\( \\).
Ces textes ne viennent pas du LaTeX : ils sont rédigés pour le site.
"""

EP = {}

# --- Chapitre 1 -------------------------------------------------------------
EP['1.1.2'] = (['Chaque fois qu’une décision repose sur un chiffre du type « si l’on augmente X de tant, Y bougera de tant », il y a une régression derrière : effet d’une baisse de prix sur les ventes, d’une prime sur le turnover, d’un budget publicitaire sur la notoriété, d’une hausse des taux sur l’immobilier. L’économétrie est la discipline qui dit si ce chiffre est fiable.'],
               'Marketing, RH, finance, conseil, politiques publiques')
EP['1.1.3'] = (['Le type de données conditionne la méthode. Un fichier clients extrait un jour donné est une coupe transversale ; les ventes mensuelles d’un magasin sont une série temporelle ; le suivi des mêmes salariés année après année dans un SIRH forme un panel. Savoir les reconnaître évite les erreurs les plus courantes, comme ignorer l’autocorrélation d’une série de ventes.'],
               'Contrôle de gestion, RH, marketing')
EP['1.2.2'] = (['La diagonalisation est au cœur de l’analyse en composantes principales : les axes qui résument un questionnaire de satisfaction ou un ensemble d’indicateurs financiers sont les vecteurs propres d’une matrice de corrélation. Les valeurs propres disent combien d’information chaque axe conserve.'],
               'Études marketing, gestion de portefeuille, data science')
EP['1.3.3'] = (['Optimiser une fonction de plusieurs variables, c’est répondre à des questions comme : quel prix maximise la marge compte tenu de la demande estimée ? Comment répartir un budget entre télévision, réseaux sociaux et affichage ? Les moindres carrés eux-mêmes sont un problème d’optimisation : on choisit les coefficients qui minimisent les erreurs.'],
               'Pricing, marketing, finance d’entreprise')
EP['1.4.2'] = (['Espérance et variance sont le langage du risque. Le rendement attendu d’un placement est une espérance, son risque une variance ; la covariance entre deux actifs décide de l’intérêt de les combiner. En RH, la variance des salaires d’un même poste mesure l’équité d’une grille de rémunération.'],
               'Finance, gestion des risques, RH')
EP['1.4.3'] = (['La loi des grands nombres explique pourquoi un assureur peut prévoir le coût total de ses sinistres sans savoir qui aura un accident, et pourquoi un sondage sur mille personnes renseigne sur des millions. Le théorème central limite justifie les marges d’erreur des enquêtes et la plupart des tests du chapitre 5.'],
               'Assurance, études de marché, sondages')

# --- Chapitre 2 -------------------------------------------------------------
EP['2.1.1'] = (['Avant d’estimer quoi que ce soit, on regarde les données et on se demande si une droite a un sens. Une directrice commerciale qui veut relier le chiffre d’affaires des agences à leur effectif doit d’abord tracer le nuage : une relation qui sature, ou une agence atypique, se voient immédiatement.'],
               'Tous métiers qui manipulent des tableaux de chiffres')
EP['2.2.2'] = (['Les moindres carrés sont la méthode utilisée, explicitement ou non, par la courbe de tendance d’Excel, par les outils de prévision des ventes et par la plupart des modèles de pricing. Relier le salaire à l’ancienneté pour bâtir une grille, ou les ventes aux dépenses publicitaires pour fixer un budget, c’est exactement ce calcul.'],
               'RH (grilles de rémunération), marketing, contrôle de gestion')
EP['2.2.3'] = (['Un seul point atypique peut faire pivoter une droite : un très gros client, une agence ouverte en cours d’année, une erreur de saisie dans un fichier de paie. Repérer ces points avant de conclure est un réflexe professionnel élémentaire.'],
               'Contrôle de gestion, audit, data analysis')
EP['2.3.3'] = (['Le \\(R^2\\) dit quelle part des écarts observés le modèle explique : un \\(R^2\\) de 0,6 entre dépenses publicitaires et ventes signifie que 60 % des différences de ventes entre magasins vont de pair avec les différences de budget. Il ne dit rien de la causalité, et un \\(R^2\\) faible n’empêche pas un effet réel et rentable.'],
               'Marketing, études, reporting')
EP['2.4.3'] = (['Le théorème de Gauss-Markov explique pourquoi les moindres carrés sont la méthode par défaut de tous les logiciels : tant que ses hypothèses tiennent, aucune autre méthode linéaire sans biais ne donne d’estimations plus précises. Quand elles ne tiennent plus, le chapitre 4 dit quoi faire.'],
               'Data science, études quantitatives')
EP['2.5.2'] = (['L’erreur-type est la marge d’incertitude d’un coefficient. Annoncer qu’un euro de publicité rapporte 3 euros n’a pas le même sens si l’erreur-type vaut 0,2 ou 2,5 : dans le second cas, l’effet pourrait être nul. C’est elle qui distingue un résultat solide d’un résultat de hasard.'],
               'Tous ceux qui présentent des chiffres à une direction')
EP['2.6.2'] = (['Changer d’unité ne change pas la conclusion, seulement l’écriture des coefficients : exprimer un chiffre d’affaires en milliers d’euros plutôt qu’en euros divise la pente par mille, mais ne modifie ni le \\(R^2\\) ni la significativité. Le savoir évite de mauvaises surprises en relisant un rapport.'],
               'Reporting, contrôle de gestion')
EP['2.6.3'] = (['Les modèles en logarithmes donnent des pourcentages, le langage naturel des décideurs. Dans un modèle log-log ventes-prix, la pente est l’élasticité-prix : si elle vaut \\(-1{,}8\\), une hausse de prix de 1 % fait baisser les volumes d’environ 1,8 %, et la hausse de prix fait baisser le chiffre d’affaires. Dans un modèle log-niveau du salaire, la pente donne le gain en pourcentage d’une année d’expérience supplémentaire.'],
               'Pricing, marketing, RH (politique salariale)')

# --- Chapitre 3 -------------------------------------------------------------
EP['3.1.1'] = (['Le biais d’omission est l’erreur la plus fréquente dans les analyses d’entreprise. Les salariés formés sont mieux payés, mais ce sont aussi les plus diplômés : sans tenir compte du diplôme, on surestime l’effet de la formation. Les ventes montent quand la publicité augmente, mais la publicité augmente surtout en période de fêtes : sans variable de saison, on attribue à la publicité ce qui revient au calendrier.'],
               'RH, marketing, évaluation de politiques')
EP['3.1.3'] = (['En marketing, les dépenses en télévision, en affichage et en réseaux sociaux augmentent souvent en même temps, lors des grandes campagnes. Un modèle de mix marketing a alors du mal à attribuer à chaque canal sa part de l’effet : c’est la multicolinéarité, et la section 3.6 donne des moyens d’y remédier.'],
               'Marketing (mix modeling), finance')
EP['3.2.1'] = (['L’écriture matricielle est celle qu’utilisent tous les logiciels, de R à Python en passant par Excel. La comprendre, c’est comprendre ce que fait réellement le bouton « régression », et pourquoi il refuse de fonctionner quand deux colonnes du tableau sont proportionnelles.'],
               'Data analysis, data science')
EP['3.5.2'] = (['Les dépenses des ménages aisés varient beaucoup plus que celles des ménages modestes ; les ventes des grands magasins fluctuent davantage que celles des petits. Cette hétéroscédasticité fausse les erreurs-types et donc les tests. En pratique, on la corrige par les moindres carrés pondérés ou en demandant au logiciel des erreurs-types robustes.'],
               'Études de marché, économie appliquée, finance')
EP['3.5.3'] = (['Les ventes d’un mois ressemblent à celles du mois précédent, le cours d’une action à celui de la veille : c’est l’autocorrélation. L’ignorer donne des prévisions trop confiantes. Tout service de prévision (approvisionnement, trésorerie, effectifs) travaille avec des séries temporelles.'],
               'Supply chain, contrôle de gestion, finance de marché')
EP['3.6.3'] = (['La régression ridge est l’une des premières méthodes de régularisation du machine learning. Elle accepte un petit biais pour gagner beaucoup en stabilité, ce qui est précieux quand les variables sont nombreuses et corrélées : scores de crédit, prédiction de l’attrition des clients, modèles de mix marketing.'],
               'Data science, risque de crédit, marketing')
EP['3.7.2'] = (['Un effet marginal décroissant est la règle plutôt que l’exception : le dixième euro de publicité rapporte moins que le premier, la dixième heure de formation apporte moins que la première. Un terme quadratique permet d’estimer à partir de quel niveau l’effort devient inutile, voire contre-productif.'],
               'Marketing, RH (formation), production')
EP['3.7.3'] = (['Ajouter des variables augmente toujours le \\(R^2\\), même quand elles n’ont rien à voir avec le sujet. Le \\(R^2\\) ajusté pénalise cette accumulation : c’est le garde-fou contre les tableaux de bord qui expliquent tout en apparence et ne prévoient rien.'],
               'Data analysis, reporting')
EP['3.8.1'] = (['Les variables dichotomiques servent à mesurer des écarts toutes choses égales par ailleurs : écart de salaire entre femmes et hommes à poste, ancienneté et diplôme identiques, comme l’exige l’index de l’égalité professionnelle ; prime de prix d’un produit bio ; effet d’une promotion. Les variables d’interaction disent si cet écart dépend d’un autre facteur, par exemple s’il se creuse avec l’ancienneté.'],
               'RH (égalité salariale), marketing, pricing')
EP['3.8.2'] = (['Les doubles différences sont la méthode de référence pour évaluer l’effet d’une action quand on ne peut pas faire d’expérience : une campagne lancée dans certaines régions seulement, un nouveau management testé dans quelques agences, une réforme appliquée à une partie de la population. On compare l’évolution du groupe concerné à celle d’un groupe témoin.'],
               'Marketing, RH, conseil, politiques publiques')
EP['3.8.3'] = (['Quand la variable à expliquer est un oui ou un non (le client achète-t-il ? le salarié démissionne-t-il ? l’emprunteur fait-il défaut ?), on modélise une probabilité. Le modèle de probabilité linéaire est la porte d’entrée ; le modèle logit de l’exercice A.2.5 est celui qu’utilisent les banques pour leurs scores de crédit et les entreprises pour prédire l’attrition.'],
               'Banque, assurance, marketing client, RH')

# --- Chapitre 4 -------------------------------------------------------------
EP['4.1.3'] = (['Les tests de la suite du chapitre supposent des erreurs gaussiennes, au moins approximativement. Vérifier la normalité des résidus, c’est vérifier que les marges d’erreur annoncées sont crédibles ; en finance, les rendements ont des queues plus épaisses que la loi normale, et l’oublier conduit à sous-estimer les pertes extrêmes.'],
               'Finance, gestion des risques, études')
EP['4.2.2'] = (['Le test de Student répond à la question qu’on pose après chaque campagne : l’effet observé est-il réel ou dû au hasard ? C’est le même raisonnement que celui des tests A/B des sites web, qui comparent deux versions d’une page ; et la p-value est le chiffre que les outils d’analyse affichent pour y répondre.'],
               'Marketing digital (A/B testing), études, RH')
EP['4.2.3'] = (['Le test de Fisher teste plusieurs coefficients à la fois : l’ensemble des canaux digitaux a-t-il un effet sur les ventes ? Les variables de satisfaction au travail expliquent-elles ensemble les départs ? Il sert aussi à tester une rupture, par exemple un changement de comportement des clients après une crise (test de Chow, exercice A.3.4).'],
               'Marketing, RH, économie appliquée')
EP['4.3.1'] = (['Sur des données mensuelles ou trimestrielles, la statistique de Durbin-Watson est le premier chiffre à regarder dans une sortie de régression : proche de 2, tout va bien ; nettement inférieure, les erreurs sont autocorrélées et les tests de Student deviennent trop optimistes.'],
               'Prévision, contrôle de gestion, finance')
EP['4.4.3'] = (['Le test de White détecte l’hétéroscédasticité sans qu’on ait à deviner sa forme. En pratique, lorsqu’il rejette l’homoscédasticité, on conserve les coefficients mais on remplace les erreurs-types par des erreurs-types robustes, ce que font en une option tous les logiciels.'],
               'Études quantitatives, économie appliquée')
EP['4.5.3'] = (['Un indice de conditionnement élevé avertit que les coefficients sont instables : une petite modification des données peut changer leur signe. C’est un signal à prendre au sérieux avant de présenter à une direction l’effet propre de chacun de plusieurs leviers qui évoluent ensemble.'],
               'Marketing (mix modeling), finance')

# --- Chapitre 5 -------------------------------------------------------------
EP['5.1.1'] = (['Les données d’entreprise sont rarement mesurées sans erreur : revenus déclarés, satisfaction auto-évaluée, heures de travail approximatives. Une erreur de mesure sur une variable explicative tire son coefficient vers zéro et fait sous-estimer les effets.'],
               'Études, RH, économie appliquée')
EP['5.2.2'] = (['Quand une entreprise fixe ses prix en fonction de la demande qu’elle anticipe, la relation observée entre prix et ventes ne donne pas l’élasticité-prix. Les variables instrumentales permettent de retrouver l’effet causal en exploitant une source de variation extérieure, comme un coût de matière première qui modifie le prix sans toucher directement la demande.'],
               'Pricing, économie industrielle, évaluation de politiques')
EP['5.3.1'] = (['Le maximum de vraisemblance est la méthode d’estimation des modèles logit et probit, donc des scores de crédit, d’appétence ou de risque de départ. C’est aussi la méthode qu’utilisent, sous un autre nom, la plupart des algorithmes d’apprentissage.'],
               'Banque, assurance, data science')

# --- Data mining ------------------------------------------------------------
EP['B.1.2'] = (['Distinguer IA faible et IA forte permet de garder des attentes réalistes : un assistant conversationnel de recrutement ou un outil de tri de candidatures sont des IA faibles, très performantes sur leur tâche et dépourvues de compréhension. Savoir ce qu’elles ne font pas est indispensable pour les utiliser sans risque juridique ni éthique.'],
               'RH, management, conformité')
EP['B.2.1'] = (['L’apprentissage supervisé, c’est prédire à partir d’exemples passés dont on connaît l’issue : le client résiliera-t-il ? Le salarié quittera-t-il l’entreprise dans l’année ? La transaction est-elle frauduleuse ? Les mêmes outils peuvent reproduire les biais du passé, par exemple dans le tri des CV : comprendre leur fonctionnement est la première protection.'],
               'Marketing client, RH, banque, assurance')
EP['B.2.2'] = (['Un arbre de décision produit des règles qu’un manager peut lire : « client de moins de deux ans, sans contact avec le service client depuis six mois : risque élevé de départ ». Les forêts aléatoires, plus précises mais moins lisibles, sont parmi les modèles les plus utilisés en entreprise pour le scoring et la détection de fraude.'],
               'Marketing client, risque, RH (attrition)')
EP['B.2.3'] = (['Les machines à vecteurs de support ont longtemps été la référence pour classer des textes : filtrage du courrier indésirable, tri automatique des réclamations clients, analyse du sentiment des avis en ligne.'],
               'Relation client, marketing digital')
EP['B.2.4'] = (['Les réseaux de neurones sont derrière la reconnaissance d’images, la traduction automatique et les grands modèles de langage. Comprendre qu’ils ne font qu’ajuster un très grand nombre de coefficients pour minimiser une erreur, comme une régression, aide à démystifier ces outils.'],
               'Tous métiers')
EP['B.3.1'] = (['L’ANOVA compare des moyennes entre groupes : la satisfaction des clients diffère-t-elle d’un magasin à l’autre ? L’engagement des salariés varie-t-il selon le service ? Trois emballages donnent-ils des ventes différentes ? Elle dit si les écarts observés dépassent ce que le hasard produirait seul.'],
               'Marketing, RH, qualité, études')
EP['B.3.2'] = (['L’ANOVA à deux facteurs détecte les interactions : une promotion peut fonctionner en magasin et pas en ligne, une formation profiter aux jeunes salariés et pas aux plus anciens. Ces interactions sont souvent le résultat le plus utile d’une étude, car elles disent où agir.'],
               'Marketing, RH, études')
EP['B.4.2'] = (['Un questionnaire de satisfaction compte souvent vingt ou trente questions, trop pour être lues une à une. L’ACP les résume en deux ou trois axes interprétables (prix, qualité perçue, image de marque) et montre quels facteurs président réellement à la décision d’achat. Elle produit aussi les cartes perceptuelles, où l’on situe sa marque face aux concurrents.'],
               'Études marketing, stratégie de marque, RH (baromètres sociaux)')
EP['B.4.4'] = (['Les sorties d’une ACP se lisent comme une carte : les variables proches sur le cercle des corrélations vont de pair, les individus proches sur le plan factoriel se ressemblent. Une équipe RH peut ainsi résumer un baromètre social en quelques dimensions (charge de travail, reconnaissance, relations avec le management) et situer chaque service.'],
               'Études, RH, conseil')
EP['B.5.1'] = (['L’AFC part d’un simple tableau croisé, comme ceux que produit n’importe quel logiciel d’enquête : marque préférée selon la catégorie socioprofessionnelle, motif de départ selon le service. Elle montre d’un coup d’œil quelles modalités s’attirent, là où un tableau de trente cases reste illisible.'],
               'Études marketing, RH, sociologie')
EP['B.5.4'] = (['Le biplot d’une AFC est un outil de positionnement : il place les marques et les profils de clients sur une même carte. Une marque proche des « cadres » et des « diplômés du supérieur » n’a pas le même positionnement qu’une marque proche des « employés », et la communication doit en tenir compte.'],
               'Marketing stratégique, communication')
EP['B.6.4'] = (['L’ACM est la méthode des questionnaires à réponses qualitatives : profil de consommation, habitudes, équipement. Elle fait apparaître les grandes oppositions qui structurent une population de clients ou de salariés, et prépare une segmentation.'],
               'Études marketing, RH, sondages')
EP['B.7.1'] = (['La classification ascendante hiérarchique regroupe automatiquement des individus qui se ressemblent. C’est la façon de construire des personas sur des données plutôt qu’au doigt mouillé : on classe les clients selon leurs achats, leur fréquence de visite et leur panier moyen, et chaque classe devient un profil type, avec ses effectifs et ses caractéristiques.'],
               'Marketing (segmentation, personas), RH, CRM')
EP['B.7.3'] = (['Le dendrogramme aide à choisir le nombre de segments, une décision qui est autant métier que statistique : trois segments sont faciles à activer par une équipe commerciale, douze ne le sont pas. En RH, la même méthode construit des profils de salariés pour adapter les parcours de formation ou de mobilité.'],
               'Marketing, CRM, RH')
EP['B.7.4'] = (['Les \\(k\\)-means sont la méthode de segmentation la plus répandue dans les outils de marketing et de gestion de la relation client : elles répartissent des centaines de milliers de clients en quelques profils types en quelques secondes. On les emploie aussi pour résumer un grand fichier par un petit nombre de représentants, ou pour découper un territoire en zones à partir des coordonnées des clients.'],
               'Marketing (segmentation), CRM, logistique')

# --- Économétrie appliquée --------------------------------------------------
EP['B.9.1'] = (['Les indicateurs techniques sont utilisés quotidiennement par les salles de marché, les plateformes de courtage et les investisseurs particuliers. Les calculer soi-même permet de comprendre ce qu’ils mesurent vraiment, et donc de ne pas leur prêter plus qu’ils ne peuvent dire.'],
               'Finance de marché, gestion d’actifs')
EP['B.9.3'] = (['La value at risk et l’expected shortfall sont les mesures de risque imposées aux banques par la réglementation prudentielle. Le drawdown maximal est le chiffre que regarde en premier tout investisseur avant de confier son argent à une stratégie.'],
               'Gestion des risques, banque, gestion d’actifs')

# --- Annexe D : compléments de cours -----------------------------------------
EP['3.9.1'] = (['Le logit est le modèle des scores : score de crédit d’une banque, score d’appétence d’un client pour une offre, score de risque de départ d’un salarié ou d’un abonné. Ses rapports de cotes se communiquent facilement : « toutes choses égales par ailleurs, un client sans contact depuis six mois a une cote de résiliation deux fois plus élevée ».'],
               'Banque, assurance, marketing client, RH')
EP['3.9.3'] = (['Les effets marginaux traduisent un modèle logit ou probit en points de probabilité, la seule unité qui parle à un décideur : « une remise de 10 % augmente la probabilité d’achat de 4 points en moyenne ». Ils montrent aussi qu’une action a peu d’effet sur les clients déjà décidés ou totalement réfractaires : c’est l’idée du ciblage.'],
               'Marketing, pricing, politiques publiques')
EP['2.6.4'] = (['La courbe logistique est l’outil classique de prévision de la diffusion d’une innovation : adoption d’un nouveau produit, équipement des ménages, part de marché d’une technologie, nombre d’utilisateurs d’une application. Elle dit à quel moment la croissance va ralentir, une information clé pour dimensionner la production ou les recrutements.'],
               'Marketing stratégique, prévision, conseil')
EP['4.2.4'] = (['Le test de Chow répond à la question « est-ce que quelque chose a changé ? » : le comportement d’achat après une crise ou un changement de prix, la relation entre ancienneté et salaire avant et après un accord d’entreprise, l’efficacité des dépenses publicitaires avant et après le passage au numérique.'],
               'Marketing, RH, finance, économie appliquée')
EP['4.4.4'] = (['Les erreurs-types robustes sont devenues la norme dans les études appliquées : dès que les individus sont hétérogènes (petits et grands clients, petites et grandes entreprises), on les utilise pour éviter de présenter comme significatif un effet qui ne l’est pas.'],
               'Études quantitatives, conseil, recherche')
EP['4.2.5'] = (['Une prévision sans intervalle n’est qu’un chiffre. L’intervalle de prévision sert à dimensionner un stock, un budget ou un effectif : prévoir 1 000 ventes avec un intervalle de 950 à 1 050 n’appelle pas les mêmes décisions qu’un intervalle de 600 à 1 400.'],
               'Supply chain, contrôle de gestion, finance')
EP['3.7.4'] = (['Les critères d’information servent à choisir entre plusieurs modèles candidats sans se laisser séduire par celui qui contient le plus de variables. Ils sont utilisés aussi bien pour les modèles de prévision des ventes que pour les modèles de séries temporelles en finance.'],
               'Data science, prévision, finance')

# Chapitre 6 (séries temporelles) : ts/ts_misc.py
from ts.ts_misc import EP_FR as _TS_EP  # noqa: E402
EP.update(_TS_EP)

# Data mining : pages rédigées pour le site (dm/dm_donnees.py)
from dm.dm_donnees import EP as _DM_EP  # noqa: E402
EP.update(_DM_EP)

# Pages fusionnées (pages_site.FUSIONS) : les données de la page absorbée rejoignent la page conservée
from pages_site import fusionner as _fusionner  # noqa: E402
_fusionner(EP)
