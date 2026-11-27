# Journal de bord - Projet 2 (partie 2)

BENENES Nassim — HAI716I, sujet B : le jeu du tee-shirt.

## Objectif

Simuler une population d'agents qui doivent tous finir avec la même couleur de tee-shirt, sans chef et sans vue d'ensemble, comparer des règles de mise à jour et expliquer ce que j'observe.

## Protocole

Le jeu : chaque agent porte rouge ou bleu au hasard au premier tour (une chance sur deux). À chaque tour je mélange la population et je fais des paires dans l'ordre. Chacun voit la couleur de son partenaire, puis tout le monde choisit sa couleur pour le tour suivant en même temps.

- **100 agents.** C'est un nombre pair, donc personne ne reste sans partenaire. Assez grand pour que ce soit une vraie population, et assez petit pour lancer beaucoup de graines vite.
- **Gains : +1 si même couleur, −1 sinon.** J'ai d'abord pensé à 1 / 0, mais avec la plus forte récompense cumulée ça bloque. Exemple : je porte rouge et je perds 3 fois. Avec 1 / 0, le rouge cumule 0 et le bleu aussi (je ne l'ai jamais porté), donc je ne change jamais. Avec −1, le rouge passe à −3, le bleu reste à 0, donc je change.
- **Mémoire : les 10 derniers tours.** Le cours ne dit pas combien de tours un agent retient. Je prends une mémoire courte pour que les agents puissent oublier une vieille situation. Je ne suis pas sûr que 10 soit le bon chiffre, je le ferai varier à l'étape 3 si je prends la modif mémoire.
- **En cas d'égalité, l'agent garde sa couleur.** Sinon il changerait de couleur au hasard sans raison.
- **1000 tours maximum.** Au-delà, je compte la partie comme non convergée.
- **200 graines (0 à 199).** Assez pour voir si une couleur gagne plus souvent que l'autre. Chaque règle est lancée avec les mêmes graines, donc avec les mêmes couleurs de départ : la comparaison entre règles est juste.

Je compte la convergence au premier tour où les 100 agents portent la même couleur.

## Règles

**Majorité simple** vient du cours (diapo 49) : l'agent prend la couleur qu'il a vue le plus souvent chez ses partenaires, sur ses 10 derniers tours. Je pense qu'elle marche bien quand une couleur est déjà majoritaire au départ, parce que tout le monde la voit plus souvent et la suit. Par contre si la population est presque à 50/50, chacun voit un peu de tout et ça peut hésiter longtemps.

**Plus forte récompense cumulée** vient du cours aussi, c'est celle de Shoham et Tennenholtz (diapo 49) : l'agent additionne ce que chaque couleur lui a rapporté quand il la portait, sur ses 10 derniers tours, et prend celle qui a le plus rapporté. Le cours dit qu'elle converge presque sûrement et reste stable. Je pense qu'elle va être plus lente au début que la majorité, parce qu'un agent ne change qu'après avoir perdu plusieurs fois, mais qu'elle ne bloquera pas.

## Suivi

### Vendredi 27/11

#### Choix du sujet

J'ai lu les 3 sujets. Je prends le B : le moteur est simple (une liste de couleurs et des paires), et ça ressemble à la partie 1 (une règle = une fonction de l'historique, beaucoup de graines).

#### Organisation du dépôt

J'ai rangé la partie 1 dans `partie1/` et créé `partie2/`. Le README à la racine renvoie vers les deux. J'ai hésité à faire deux branches, mais le correcteur regarde `main`, donc j'ai gardé deux dossiers.

#### Lecture du cours

Le jeu du tee-shirt est dans le cours 5 (diapos 48 et 49). Il y a 4 règles : majorité simple, majorité par types, communication sur succès, plus forte récompense cumulée.

#### Protocole

Avant d'écrire le moteur, j'ai fixé ce que le cours ne dit pas : la taille de la population, les gains, la mémoire et ce qu'on fait en cas d'égalité (voir Protocole). Il fallait le décider avant, parce que le code du moteur en dépend.

#### Étape 1 : le moteur

J'ai écrit le moteur dans `moteur.py`, sur le même modèle que la partie 1 : une fonction `partie` qui joue une partie, une fonction `experience` qui lance une partie par graine, et une fonction `afficher` pour les mesures.

Dans `partie`, chaque agent garde une mémoire : une liste de ses derniers tours, avec sa couleur, la couleur de son partenaire et son gain. Quand la liste dépasse 10 tours, j'enlève le plus vieux.

J'ai hésité entre faire changer les agents un par un ou tous en même temps. J'ai choisi tous en même temps : sinon, le premier qui change influence ceux qui décident après lui dans le même tour, et l'ordre de passage compterait.

La partie s'arrête au premier tour où tout le monde a la même couleur, ou à 1000 tours. Elle renvoie le nombre de tours, la couleur gagnante, et le nombre de rouges au départ. Je garde ce dernier chiffre pour la question "quelle couleur l'emporte ?" : je pourrai voir si c'est la couleur déjà majoritaire au départ qui gagne.

#### Étape 1 : les règles du cours

Le sujet demande au moins 2 règles du cours, dont la plus forte récompense cumulée. Je prends aussi la majorité simple. Les deux autres règles du cours demandent plus de choses : la majorité par types a besoin de groupes d'agents, et la communication sur succès a besoin que les agents s'envoient des messages. La majorité simple marche avec ce que le moteur a déjà, et elle est très différente de la récompense cumulée : l'une regarde ce que portent les autres, l'autre regarde ce que ça m'a rapporté.
