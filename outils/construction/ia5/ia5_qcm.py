"""Chapitre 5 d'intelligence artificielle (déployer un site via GitHub et Render) : questions de
compréhension, en français (FR) et en anglais (EN), structures parallèles. Comme dans le reste du cours
d'IA, une question peut avoir plusieurs bonnes réponses (liste de leurs rangs). Les synthèses figurent
dans le texte des pages : la liste « retenir » reste vide."""

FR, EN = {}, {}

FR['IA5.1.1'] = dict(retenir=[], qcm=[
    ('Git et GitHub :', ['Git enregistre l’historique d’un projet sous forme de commits, sur la machine de l’utilisateur.', 'GitHub est un site qui héberge des dépôts Git et leur ajoute des outils.', 'Git ne fonctionne qu’avec une connexion à internet.', 'Un dépôt GitHub peut être public ou privé.'], [0, 1, 3],
     'Git fonctionne entièrement en local ; GitHub héberge les dépôts en ligne, en public ou en privé.'),
    ('Pour reprendre le projet d’un autre et le déployer sous son propre nom, on :', ['bifurque (fork) son dépôt dans son propre compte', 'modifie directement son dépôt', 'copie son mot de passe', 'clone son dépôt sans créer de copie sur GitHub, puis déploie le clone local'], [0],
     'La bifurcation crée une copie modifiable dans son compte, que l’hébergeur peut ensuite surveiller.'),
    ('Une clef a été enregistrée par erreur dans un commit d’un dépôt public. Que faut-il faire ?', ['Supprimer le fichier dans un nouveau commit suffit.', 'Révoquer la clef auprès du service qui l’a émise, puis en créer une nouvelle.', 'Rendre le dépôt privé quelques minutes.', 'Inscrire désormais le fichier .env dans le .gitignore.'], [1, 3],
     'La clef reste dans l’historique : seule sa révocation la neutralise. Le .gitignore évite que l’erreur se reproduise.'),
])
EN['IA5.1.1'] = dict(retenir=[], qcm=[
    ('Git and GitHub:', ['Git records the history of a project as commits, on the user’s machine.', 'GitHub is a site that hosts Git repositories and adds tools to them.', 'Git only works with an internet connection.', 'A GitHub repository can be public or private.'], [0, 1, 3],
     'Git works entirely locally; GitHub hosts repositories online, publicly or privately.'),
    ('To take over someone else’s project and deploy it under one’s own name, one:', ['forks their repository into one’s own account', 'edits their repository directly', 'copies their password', 'clones their repository without creating a copy on GitHub, then deploys the local clone'], [0],
     'Forking creates an editable copy in one’s account, which the host can then watch.'),
    ('A key was committed by mistake to a public repository. What should be done?', ['Deleting the file in a new commit is enough.', 'Revoke the key with the service that issued it, then create a new one.', 'Make the repository private for a few minutes.', 'From now on, list the .env file in the .gitignore.'], [1, 3],
     'The key remains in the history: only revoking it neutralises it. The .gitignore prevents the mistake from recurring.'),
])

FR['IA5.1.2'] = dict(retenir=[], qcm=[
    ('Un workflow GitHub Actions :', ['se décrit dans un fichier YAML du dossier .github/workflows/', 'peut se déclencher selon un horaire, à la demande ou à chaque envoi de code', 's’exécute sur la machine du développeur', 'se compose de tâches, elles-mêmes formées d’étapes'], [0, 1, 3],
     'Le workflow s’exécute sur un runner prêté par GitHub, pas sur la machine du développeur.'),
    ('Le runner :', ['est un ordinateur temporaire, vierge au démarrage', 'conserve ses fichiers d’une exécution à l’autre', 'dispose d’un jeton automatique pour agir sur son dépôt', 'est détruit à la fin de l’exécution'], [0, 2, 3],
     'Tout ce que le runner contient disparaît, sauf ce que le workflow publie explicitement.'),
    ('Dans un dépôt public, les workflows programmés :', ['sont gratuits avec les runners standards', 'peuvent démarrer avec quelques minutes de retard', 'peuvent s’exécuter chaque minute', 'sont désactivés après soixante jours sans activité dans le dépôt'], [0, 1, 3],
     'L’intervalle le plus court est de cinq minutes.'),
])
EN['IA5.1.2'] = dict(retenir=[], qcm=[
    ('A GitHub Actions workflow:', ['is described in a YAML file in the .github/workflows/ folder', 'can be triggered on a schedule, on demand or on each code push', 'runs on the developer’s machine', 'consists of jobs, themselves made of steps'], [0, 1, 3],
     'The workflow runs on a runner lent by GitHub, not on the developer’s machine.'),
    ('The runner:', ['is a temporary computer, blank at start-up', 'keeps its files from one run to the next', 'has an automatic token to act on its repository', 'is destroyed at the end of the run'], [0, 2, 3],
     'Everything the runner contains disappears, except what the workflow explicitly publishes.'),
    ('In a public repository, scheduled workflows:', ['are free with standard runners', 'may start a few minutes late', 'can run every minute', 'are disabled after sixty days without activity in the repository'], [0, 1, 3],
     'The shortest interval is five minutes.'),
])

FR['IA5.1.3'] = dict(retenir=[], qcm=[
    ('Un service web gratuit sur Render :', ['est mis en veille après quinze minutes sans requête', 'conserve durablement les fichiers qu’il écrit sur son disque', 'est redéployé à chaque commit sur la branche surveillée', 'met environ une minute à se réveiller'], [0, 2, 3],
     'Le système de fichiers est éphémère : ce qui est écrit sur le disque est perdu au redémarrage ou à la mise en veille.'),
    ('Dans l’architecture du chapitre, la base de données :', ['est produite par GitHub Actions', 'est stockée sur le disque de Render', 'est publiée dans une release du dépôt', 'est téléchargée par le site au démarrage, puis régulièrement'], [0, 2, 3],
     'Render se contente de télécharger et de lire la base : il ne calcule rien de lourd et n’écrit rien de durable.'),
    ('Pourquoi le dépôt du fil rouge est-il public ?', ['Parce que Render n’accepte que les dépôts publics', 'Parce que GitHub Actions n’est gratuit sans limite de minutes que pour les dépôts publics', 'Parce que le site doit afficher son code', 'Pour que les visiteurs puissent modifier le site'], [1],
     'C’est la gratuité d’Actions qui l’impose ; le dépôt ne doit donc contenir ni secret ni donnée personnelle.'),
])
EN['IA5.1.3'] = dict(retenir=[], qcm=[
    ('A free web service on Render:', ['is spun down after fifteen minutes without requests', 'durably keeps the files it writes to its disk', 'is redeployed on each commit to the watched branch', 'takes about a minute to wake up'], [0, 2, 3],
     'The filesystem is ephemeral: what is written to disk is lost on restart or spin-down.'),
    ('In the chapter’s architecture, the database:', ['is produced by GitHub Actions', 'is stored on Render’s disk', 'is published in a release of the repository', 'is downloaded by the site at start-up, then regularly'], [0, 2, 3],
     'Render only downloads and reads the database: it does no heavy computation and writes nothing durable.'),
    ('Why is the running example’s repository public?', ['Because Render only accepts public repositories', 'Because GitHub Actions is only free without a minute limit for public repositories', 'Because the site must display its code', 'So that visitors can modify the site'], [1],
     'It is the free use of Actions that requires it; the repository must therefore contain neither secrets nor personal data.'),
])

FR['IA5.2.1'] = dict(retenir=[], qcm=[
    ('À la racine d’un dépôt prêt à être déployé, on trouve :', ['le requirements.txt, qui liste les dépendances', 'le render.yaml, qui décrit le déploiement', 'le fichier .env, qui contient les secrets', 'le .gitignore, qui protège ce qui ne doit pas être publié'], [0, 1, 3],
     'Le fichier .env reste sur la machine du développeur : il est justement exclu par le .gitignore.'),
    ('Un workflow placé hors du dossier .github/workflows/ :', ['est exécuté normalement', 'provoque une erreur signalée par GitHub', 'est simplement ignoré', 'est exécuté une seule fois'], [2],
     'Les emplacements sont des conventions : un fichier mal placé n’est pas lu, sans message d’erreur.'),
    ('Les bornes de version du requirements.txt :', ['évitent une bibliothèque trop ancienne', 'évitent une version future au comportement différent', 'fixent la version de Python', 'sont lues par la commande pip install -r requirements.txt'], [0, 1, 3],
     'La version de Python se fixe à part, par exemple dans la variable PYTHON_VERSION chez Render.'),
])
EN['IA5.2.1'] = dict(retenir=[], qcm=[
    ('At the root of a repository ready to be deployed, one finds:', ['the requirements.txt, which lists the dependencies', 'the render.yaml, which describes the deployment', 'the .env file, which contains the secrets', 'the .gitignore, which protects what must not be published'], [0, 1, 3],
     'The .env file stays on the developer’s machine: it is precisely excluded by the .gitignore.'),
    ('A workflow placed outside the .github/workflows/ folder:', ['runs normally', 'causes an error reported by GitHub', 'is simply ignored', 'runs only once'], [2],
     'Locations are conventions: a misplaced file is not read, with no error message.'),
    ('The version bounds in requirements.txt:', ['avoid a library that is too old', 'avoid a future version with different behaviour', 'set the Python version', 'are read by the command pip install -r requirements.txt'], [0, 1, 3],
     'The Python version is set separately, for example in the PYTHON_VERSION variable on Render.'),
])

FR['IA5.2.2'] = dict(retenir=[], qcm=[
    ('Chez l’hébergeur, le serveur Uvicorn doit :', ['écouter à l’adresse 0.0.0.0', 'écouter sur le port fourni par la variable PORT', 'écouter sur le port 8000 du développement', 'écouter à l’adresse 127.0.0.1'], [0, 1],
     '127.0.0.1 n’accepte que les connexions locales, et le port est choisi par l’hébergeur.'),
    ('Une page de santé comme /healthz :', ['permet à l’hébergeur de vérifier que le site répond', 'doit effectuer des calculs complets pour être fiable', 'doit rester légère', 'conditionne la mise en service d’un nouveau déploiement'], [0, 2, 3],
     'Une page de santé lourde ou dépendante d’un service extérieur ferait échouer la vérification sans raison.'),
    ('Un site en lecture seule sur l’offre gratuite :', ['ne perd rien lors d’une mise en veille', 'retrouve au démarrage ce dont il a besoin', 'écrit sa base de données sur son disque', 'peut être redémarré à tout moment sans dommage'], [0, 1, 3],
     'Il télécharge la base publiée par le robot et n’écrit rien de durable sur un disque éphémère.'),
])
EN['IA5.2.2'] = dict(retenir=[], qcm=[
    ('On the host, the Uvicorn server must:', ['listen on the address 0.0.0.0', 'listen on the port provided by the PORT variable', 'listen on port 8000 used in development', 'listen on the address 127.0.0.1'], [0, 1],
     '127.0.0.1 only accepts local connections, and the port is chosen by the host.'),
    ('A health page such as /healthz:', ['lets the host check that the site responds', 'must perform complete computations to be reliable', 'must remain lightweight', 'determines whether a new deployment is put into service'], [0, 2, 3],
     'A heavy health page, or one that depends on an external service, would make the check fail for no reason.'),
    ('A read-only site on the free plan:', ['loses nothing when it is spun down', 'finds what it needs at start-up', 'writes its database to its disk', 'can be restarted at any time without harm'], [0, 1, 3],
     'It downloads the database published by the robot and writes nothing durable on an ephemeral disk.'),
])

FR['IA5.2.3'] = dict(retenir=[], qcm=[
    ('Les variables d’environnement servent à :', ['fournir de l’extérieur ce qui change d’un environnement à l’autre', 'transmettre les secrets sans les écrire dans le code', 'remplacer le requirements.txt', 'adapter l’application à la machine locale, au robot et à l’hébergeur'], [0, 1, 3],
     'Elles séparent la configuration du code ; elles ne décrivent pas les dépendances.'),
    ('Un jeton à granularité fine bien configuré pour le site :', ['est limité au seul dépôt du site', 'porte toutes les permissions du compte, par précaution', 'a une date d’expiration', 'se saisit dans les variables d’environnement de Render'], [0, 2, 3],
     'Principe du moindre privilège : un dépôt, les seules permissions nécessaires, une durée limitée.'),
    ('Les tests automatiques d’un site déployé :', ['utilisent de préférence des données fictives', 'peuvent être lancés par le robot à chaque envoi de code', 'sont inutiles puisque l’hébergeur vérifie la page de santé', 'évitent de déployer une erreur en quelques minutes'], [0, 1, 3],
     'La page de santé vérifie que le site répond, pas que ses pages et ses calculs sont justes.'),
])
EN['IA5.2.3'] = dict(retenir=[], qcm=[
    ('Environment variables are used to:', ['provide from outside what changes from one environment to another', 'pass secrets without writing them in the code', 'replace the requirements.txt', 'adapt the application to the local machine, the robot and the host'], [0, 1, 3],
     'They separate configuration from code; they do not describe dependencies.'),
    ('A properly configured fine-grained token for the site:', ['is limited to the site’s repository only', 'carries all the account’s permissions, as a precaution', 'has an expiry date', 'is entered in Render’s environment variables'], [0, 2, 3],
     'Principle of least privilege: one repository, only the necessary permissions, a limited lifetime.'),
    ('Automated tests of a deployed site:', ['preferably use fictitious data', 'can be run by the robot on each code push', 'are useless since the host checks the health page', 'avoid deploying an error within minutes'], [0, 1, 3],
     'The health page checks that the site responds, not that its pages and computations are correct.'),
])

FR['IA5.3.1'] = dict(retenir=[], qcm=[
    ('Pour bénéficier gratuitement de GitHub Actions sans limite de minutes, le dépôt doit être :', ['public', 'privé', 'bifurqué', 'archivé'], [0],
     'Un dépôt privé ne dispose que du quota de minutes du compte.'),
    ('Lors du premier envoi, la commande git push -u origin main :', ['envoie la branche main au dépôt distant origin', 'mémorise le lien entre la branche locale et la branche distante', 'crée le dépôt sur GitHub', 'permet ensuite de se contenter de git push'], [0, 1, 3],
     'Le dépôt distant doit avoir été créé au préalable sur GitHub.'),
    ('Pour s’authentifier lors d’un git push vers GitHub :', ['on saisit le mot de passe du compte', 'on utilise un jeton d’accès à la place du mot de passe', 'on peut utiliser une clef SSH', 'modifier un workflow exige la permission Workflows'], [1, 2, 3],
     'GitHub n’accepte plus le mot de passe du compte pour les opérations Git en ligne de commande.'),
])
EN['IA5.3.1'] = dict(retenir=[], qcm=[
    ('To use GitHub Actions for free without a minute limit, the repository must be:', ['public', 'private', 'forked', 'archived'], [0],
     'A private repository only has the account’s minute quota.'),
    ('On the first push, the command git push -u origin main:', ['sends the main branch to the remote repository origin', 'remembers the link between the local branch and the remote branch', 'creates the repository on GitHub', 'then allows one to simply use git push'], [0, 1, 3],
     'The remote repository must have been created beforehand on GitHub.'),
    ('To authenticate during a git push to GitHub:', ['one enters the account password', 'one uses an access token instead of the password', 'one can use an SSH key', 'modifying a workflow requires the Workflows permission'], [1, 2, 3],
     'GitHub no longer accepts the account password for command-line Git operations.'),
])

FR['IA5.3.2'] = dict(retenir=[], qcm=[
    ('Dans le workflow de collecte :', ['la rubrique on donne les déclencheurs', 'la rubrique permissions accorde au jeton automatique le droit d’écrire', 'la règle de concurrence interrompt l’exécution en cours', 'chaque étape peut lancer des commandes du terminal'], [0, 1, 3],
     'Avec cancel-in-progress: false, l’exécution suivante attend la fin de la précédente au lieu de l’interrompre.'),
    ('Pourquoi publier la base dans une release plutôt que par un commit du robot ?', ['Un commit sur main redéploierait le site à chaque passage.', 'L’historique grossirait d’une copie de la base à chaque passage.', 'Une release ne peut pas être téléchargée par Render.', 'Un fichier de release se remplace sans laisser de trace dans l’historique.'], [0, 1, 3],
     'Render télécharge justement la base depuis la release.'),
    ('Sur une copie obtenue par bifurcation, avant la première collecte :', ['il faut activer les workflows dans l’onglet Actions', 'il peut falloir accorder les droits d’écriture aux workflows', 'les workflows programmés s’exécutent immédiatement', 'le bouton Run workflow lance une exécution sans attendre l’horaire'], [0, 1, 3],
     'Les workflows programmés sont désactivés par défaut sur une bifurcation.'),
])
EN['IA5.3.2'] = dict(retenir=[], qcm=[
    ('In the collection workflow:', ['the on section gives the triggers', 'the permissions section grants the automatic token the right to write', 'the concurrency rule interrupts the run in progress', 'each step can run terminal commands'], [0, 1, 3],
     'With cancel-in-progress: false, the next run waits for the previous one to finish instead of interrupting it.'),
    ('Why publish the database in a release rather than through a commit by the robot?', ['A commit on main would redeploy the site at each run.', 'The history would grow by a copy of the database at each run.', 'A release cannot be downloaded by Render.', 'A release file is replaced without leaving a trace in the history.'], [0, 1, 3],
     'Render precisely downloads the database from the release.'),
    ('On a copy obtained by forking, before the first collection:', ['the workflows must be enabled in the Actions tab', 'write permissions may have to be granted to the workflows', 'scheduled workflows run immediately', 'the Run workflow button starts a run without waiting for the schedule'], [0, 1, 3],
     'Scheduled workflows are disabled by default on a fork.'),
])

FR['IA5.3.3'] = dict(retenir=[], qcm=[
    ('Dans le Blueprint render.yaml, la mention sync: false :', ['demande la valeur de la variable à la création du service', 'permet au fichier d’être public sans contenir de secret', 'désactive la variable', 'empêche le redéploiement automatique'], [0, 1],
     'Le secret est saisi dans Render, jamais écrit dans le fichier.'),
    ('Lors de la connexion de Render à GitHub, on autorise l’accès :', ['à tous les dépôts du compte', 'au seul dépôt du site', 'à aucun dépôt', 'aux dépôts des autres utilisateurs'], [1],
     'Principe du moindre privilège : Only select repositories.'),
    ('Le déploiement est réussi quand :', ['les journaux annoncent que le serveur est en marche', 'l’état du service passe à Live', 'la page de santé répond à l’adresse en onrender.com', 'le site affiche un message d’absence de données'], [0, 1, 2],
     'Un message d’absence de données indique que le site n’a pas pu télécharger la base.'),
])
EN['IA5.3.3'] = dict(retenir=[], qcm=[
    ('In the render.yaml Blueprint, the setting sync: false:', ['asks for the variable’s value when the service is created', 'allows the file to be public without containing a secret', 'disables the variable', 'prevents automatic redeployment'], [0, 1],
     'The secret is entered in Render, never written in the file.'),
    ('When connecting Render to GitHub, one grants access:', ['to all the account’s repositories', 'to the site’s repository only', 'to no repository', 'to other users’ repositories'], [1],
     'Principle of least privilege: Only select repositories.'),
    ('The deployment has succeeded when:', ['the logs announce that the server is running', 'the service status changes to Live', 'the health page responds at the onrender.com address', 'the site displays a no-data message'], [0, 1, 2],
     'A no-data message indicates that the site could not download the database.'),
])

FR['IA5.4.1'] = dict(retenir=[], qcm=[
    ('Après un git push sur main :', ['Render redéploie le site', 'la collecte suivante utilise le nouveau code', 'la base de données est effacée', 'il n’y a rien d’autre à faire'], [0, 1, 3],
     'Les données vivent dans la release, pas dans le code : elles ne sont pas touchées.'),
    ('Pour annuler un commit publié qui casse le site :', ['git revert crée un commit qui en annule les effets', 'on peut remettre en service un déploiement antérieur sur Render', 'le retour en arrière sur Render suffit, sans corriger le dépôt', 'il faut supprimer le dépôt'], [0, 1],
     'Sans correction du dépôt, le commit fautif reviendrait en ligne au déploiement suivant.'),
    ('À plusieurs, on préfère :', ['travailler directement sur main', 'créer une branche par modification', 'proposer la fusion par une demande de fusion (pull request)', 'faire lancer les tests sur la demande de fusion'], [1, 2, 3],
     'Chaque envoi sur main étant déployé, on relit et on teste avant la fusion.'),
])
EN['IA5.4.1'] = dict(retenir=[], qcm=[
    ('After a git push to main:', ['Render redeploys the site', 'the next collection uses the new code', 'the database is erased', 'there is nothing else to do'], [0, 1, 3],
     'The data lives in the release, not in the code: it is not affected.'),
    ('To undo a published commit that breaks the site:', ['git revert creates a commit that cancels its effects', 'a previous deployment can be put back into service on Render', 'rolling back on Render is enough, without fixing the repository', 'the repository must be deleted'], [0, 1],
     'Without fixing the repository, the faulty commit would come back online at the next deployment.'),
    ('When several people work together, one prefers to:', ['work directly on main', 'create one branch per change', 'propose the merge through a pull request', 'have the tests run on the pull request'], [1, 2, 3],
     'Since each push to main is deployed, changes are reviewed and tested before merging.'),
])

FR['IA5.4.2'] = dict(retenir=[], qcm=[
    ('Les gestes d’entretien du site comprennent :', ['surveiller les exécutions du robot', 'renouveler le jeton de Render avant son expiration', 'redéployer le site chaque jour', 'éviter la suspension des workflows programmés'], [0, 1, 3],
     'Le site se redéploie de lui-même à chaque commit sur main ; aucun redéploiement quotidien n’est nécessaire.'),
    ('La méthode en quatre réflexes demande de :', ['lire le message d’erreur en entier', 'localiser le maillon défaillant', 'changer plusieurs réglages à la fois pour gagner du temps', 'se demander ce qui a changé'], [0, 1, 3],
     'On ne change qu’une chose à la fois, pour savoir laquelle a résolu le problème.'),
    ('Les journaux de Render indiquent « No open ports detected ». Cause probable :', ['jeton expiré', 'commande de démarrage sans 0.0.0.0 ni la variable PORT', 'dépôt privé', 'mise en veille'], [1],
     'Le serveur n’écoute pas là où l’hébergeur l’attend.'),
])
EN['IA5.4.2'] = dict(retenir=[], qcm=[
    ('Maintaining the site includes:', ['monitoring the robot’s runs', 'renewing Render’s token before it expires', 'redeploying the site every day', 'preventing scheduled workflows from being suspended'], [0, 1, 3],
     'The site redeploys itself on each commit to main; no daily redeployment is needed.'),
    ('The four-reflex method asks one to:', ['read the error message in full', 'locate the failing link', 'change several settings at once to save time', 'ask what has changed'], [0, 1, 3],
     'Change only one thing at a time, to know which one solved the problem.'),
    ('Render’s logs say “No open ports detected”. Likely cause:', ['expired token', 'start command without 0.0.0.0 or the PORT variable', 'private repository', 'spin-down'], [1],
     'The server is not listening where the host expects it.'),
])

FR['IA5.4.3'] = dict(retenir=[], qcm=[
    ('Dans un dépôt public, sont visibles de tous :', ['le code et l’historique complet des commits', 'les fichiers publiés dans les releases', 'les secrets saisis dans les réglages de Render', 'l’adresse électronique inscrite dans les commits'], [0, 1, 3],
     'Les secrets saisis dans les réglages de Render et de GitHub restent privés.'),
    ('Le principe du moindre privilège appliqué à un jeton consiste à :', ['le limiter à un seul dépôt', 'ne lui accorder que les permissions nécessaires', 'lui donner une date d’expiration', 'l’écrire dans le README pour s’en souvenir'], [0, 1, 2],
     'Un jeton ne s’écrit dans aucun fichier du dépôt.'),
    ('Une offre payante avec un disque permanent permet :', ['de supprimer la mise en veille', 'de conserver la base sur le serveur', 'de se passer de GitHub Actions et de la release', 'de garder le dépôt privé'], [0, 1, 2, 3],
     'Un serveur unique peut alors tout faire, et le dépôt n’a plus besoin d’être public.'),
])
EN['IA5.4.3'] = dict(retenir=[], qcm=[
    ('In a public repository, the following are visible to everyone:', ['the code and the complete commit history', 'the files published in the releases', 'the secrets entered in Render’s settings', 'the email address recorded in the commits'], [0, 1, 3],
     'Secrets entered in Render’s and GitHub’s settings remain private.'),
    ('Applying the principle of least privilege to a token means:', ['limiting it to a single repository', 'granting it only the necessary permissions', 'giving it an expiry date', 'writing it in the README to remember it'], [0, 1, 2],
     'A token is never written in any file of the repository.'),
    ('A paid plan with a persistent disk makes it possible to:', ['remove spin-down', 'keep the database on the server', 'do without GitHub Actions and the release', 'keep the repository private'], [0, 1, 2, 3],
     'A single server can then do everything, and the repository no longer needs to be public.'),
])
