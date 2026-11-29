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
- **Étape 3 : têtus et mémoire.** Je garde la majorité simple comme référence et je change un seul paramètre à la fois : 0, 2, 5, 10 et 20 têtus rouges, puis une mémoire de 1, 3, 5, 10 et 30 tours. Les raisons du choix sont dans le suivi (dimanche 29/11).

Je compte la convergence au premier tour où les 100 agents portent la même couleur.

## Règles

**Majorité simple** vient du cours (diapo 49) : l'agent prend la couleur qu'il a vue le plus souvent chez ses partenaires, sur ses 10 derniers tours. Je pense qu'elle marche bien quand une couleur est déjà majoritaire au départ, parce que tout le monde la voit plus souvent et la suit. Par contre si la population est presque à 50/50, chacun voit un peu de tout et ça peut hésiter longtemps.

**Plus forte récompense cumulée** vient du cours aussi, c'est celle de Shoham et Tennenholtz (diapo 49) : l'agent additionne ce que chaque couleur lui a rapporté quand il la portait, sur ses 10 derniers tours, et prend celle qui a le plus rapporté. Le cours dit qu'elle converge presque sûrement et reste stable. Je pense qu'elle va être plus lente au début que la majorité, parce qu'un agent ne change qu'après avoir perdu plusieurs fois, mais qu'elle ne bloquera pas.

**Majorité par types** vient du cours (diapo 49) : les agents sont répartis en groupes (les types), et chaque agent met sa mémoire en commun avec ceux de son groupe. Il prend la couleur vue le plus souvent dans la mémoire de tout son groupe. J'ai pris 4 types de 25 agents. Je pense qu'elle va converger plus vite que la majorité simple : un agent ne décide plus sur 10 observations mais sur 250, donc il se trompe moins sur ce que porte la majorité. Par contre, tous les agents d'un même type voient la même mémoire, donc ils changent tous en même temps. Si deux types changent dans des sens opposés au même tour, ça peut osciller.

**Imitation au hasard** ne vient pas du cours, c'est l'idée du modèle du votant (voter model, Clifford et Sudbury 1973, Holley et Liggett 1975) : chacun copie l'avis d'un voisin pris au hasard. Ici, après chaque tour, l'agent prend la couleur de son partenaire avec une chance sur deux, sinon il garde la sienne. Il n'a pas besoin de mémoire. Je pense qu'elle va être lente et pas toujours converger en 1000 tours, parce que personne ne regarde quelle couleur est majoritaire : le nombre de rouges monte et descend au hasard jusqu'à toucher 0 ou 100. Par contre je pense que la couleur majoritaire au départ gagnera moins souvent qu'avec la majorité simple, vu qu'aucun agent ne la favorise.

**Majorité à seuil** ne vient pas du cours non plus, c'est l'idée des modèles à seuil de Granovetter (1978) : on ne suit le groupe que si assez de monde le fait. Ici l'agent ne change de couleur que si au moins 70 % de sa mémoire montre l'autre couleur, sinon il garde la sienne. Je pense qu'elle va bien marcher quand une couleur est nettement majoritaire au départ, parce que les agents de l'autre couleur verront vite 70 % en face. Par contre si on part près de 50/50, presque personne n'atteint 70 % et tout le monde garde sa couleur, donc ça peut bloquer et ne jamais converger.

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

### Samedi 28/11

#### Étape 1 : premiers résultats

J'ai lancé `python etape1.py` : les 2 règles, 100 agents, mémoire 10, graines 0 à 199.

![Résultats étape 1](captures/etape1.png)

Les 200 parties convergent avec les deux règles, en 23 tours en moyenne (entre 9 et 54). Mais les deux règles donnent exactement les mêmes chiffres. J'ai vérifié graine par graine : les 200 parties sont identiques.

#### Impasse : la majorité simple et la récompense cumulée font la même chose

Au début je pensais à un bug, mais non : avec mes choix, les deux règles sont la même règle.

Exemple, un agent a ces 4 tours en mémoire :

| Je porte | Je vois | Gain |
|---|---|---|
| rouge | rouge | +1 |
| rouge | bleu | −1 |
| bleu | rouge | −1 |
| bleu | rouge | −1 |

- Majorité simple : j'ai vu 3 rouges et 1 bleu, je prends rouge.
- Récompense cumulée : rouge = +1 − 1 = 0, bleu = −1 − 1 = −2, je prends rouge aussi.

Ce n'est pas un hasard de l'exemple. Chaque fois que je vois rouge, soit je portais rouge et j'ai gagné (+1 pour le rouge), soit je portais bleu et j'ai perdu (−1 pour le bleu). Dans les deux cas l'écart entre rouge et bleu bouge de 1 en faveur du rouge. Pareil pour le bleu. Donc comparer les récompenses, c'est compter les couleurs vues, comme la majorité. Et en cas d'égalité, les deux gardent leur couleur.

Ça vient de mes choix, pas du cours : il faut 2 couleurs, des gains +1 / −1, et la même mémoire. Le cours présente les deux règles comme différentes, mais dans mon jeu elles sont équivalentes. Je pense que si une de ces conditions change (gains 1 / 0, gains différents selon la couleur, 3 couleurs), elles ne font plus la même chose, mais je ne l'ai pas encore mesuré. Les gains asymétriques de l'étape 3 pourraient le montrer.

C'est mon choix des gains +1 / −1 qui a fait ça. En relisant le cours 4, j'ai vu que le jeu de coordination "de quel côté rouler" (diapo 38) utilise des gains 1 / 0 : 1 si les deux choisissent pareil, 0 sinon. C'est la même structure que le tee-shirt. Moi j'ai pris +1 / −1 pour que la récompense cumulée ne bloque pas (voir Protocole), sans vérifier ce que ça faisait à la comparaison avec la majorité. Avec 1 / 0 elle aurait bloqué, avec +1 / −1 elle devient la majorité : aucun des deux choix ne me donne deux règles du cours vraiment différentes.

Je garde les deux règles dans le code, ça montre l'équivalence. Mais du coup je n'ai en vrai qu'une seule règle du cours, alors j'en ajoute une autre qui se comporte vraiment différemment.

#### Étape 1 : une autre règle du cours, la majorité par types

Je prends la majorité par types plutôt que la communication sur succès : elle demande juste de faire des groupes, pas d'inventer un système de messages.

Ce que le cours ne dit pas, et que j'ai choisi :
- **4 types de 25 agents.** Assez de groupes pour qu'ils puissent ne pas être d'accord entre eux, et assez d'agents par groupe pour que la mémoire commune soit grande (25 × 10 = 250 tours).
- **Le type d'un agent, c'est son numéro modulo 4.** Les paires sont tirées au hasard, donc la façon de faire les groupes ne change rien, il faut juste qu'ils soient fixes.
- **En cas d'égalité, l'agent garde sa couleur**, comme pour les autres règles.

Pour coder cette règle j'ai dû modifier un peu le moteur : avant, chaque agent décidait seul avec sa mémoire. Maintenant le moteur donne toutes les mémoires à la règle, et c'est la règle qui décide pour tout le monde. Pour les deux premières règles ça ne change rien, elles décident toujours agent par agent.

#### Étape 1 : résultats avec les 3 règles

J'ai ajouté dans `etape1.py` une ligne qui compare chaque règle à la majorité simple, partie par partie (même graine = mêmes couleurs de départ). Elle affiche "parties identiques à la majorité simple : x / 200". Comme ça, si une nouvelle règle retombe sur une ancienne, je le vois tout de suite.

J'ai relancé `python etape1.py` avec les 3 règles.

![Résultats étape 1 avec 3 règles](captures/etape1_3regles.png)

Les 3 règles convergent sur les 200 graines. La ligne de comparaison confirme l'impasse : 200 / 200 pour la récompense cumulée. Pour la majorité par types, 1 seule partie sur 200 est identique : c'est bien une autre règle.

Ce que j'avais prévu, et ce qui s'est passé :
- Récompense cumulée : j'avais écrit qu'elle serait plus lente que la majorité au début. C'est faux, elle a exactement la même vitesse, puisque c'est la même règle (voir l'impasse).
- Majorité par types : j'avais prévu qu'elle irait plus vite. C'est vrai, et de beaucoup : 3,6 tours en moyenne contre 23. Je pense que c'est parce qu'un agent décide sur la mémoire de 25 agents : dès le premier tour il a 25 observations au lieu d'une, donc il voit tout de suite quelle couleur est majoritaire dans la population. Et comme tout son type voit la même mémoire, les 25 changent ensemble.
- J'avais peur que ça oscille, parce que tout un type change d'un coup. Je ne le vois pas : le pire cas est 22 tours, moins que la moyenne de la majorité simple.

Quelle couleur l'emporte ?

Aucune. Rouge gagne 108 fois et bleu 92 fois sur 200 avec la majorité simple, 105 et 95 avec la majorité par types. Si c'était un pile ou face, un écart de quelques parties autour de 100 serait normal. Le jeu est symétrique : rien dans les règles ni dans les gains ne favorise une couleur.

Ce qui décide, c'est la couleur de départ. Avec la majorité simple, la couleur gagnante était déjà majoritaire au départ dans 169 parties sur 200. Il y a 17 parties qui partent à 50 / 50, où aucune couleur n'est majoritaire, donc ça fait 169 sur 183 parties qui ont une majorité au départ. Je pense que c'est un effet boule de neige : la couleur la plus portée est la plus vue, donc plus d'agents la prennent, donc elle est encore plus vue au tour suivant. La couleur gagnante dépend donc du tirage du premier tour, c'est-à-dire de la graine. Et comme ce tirage est une chance sur deux pour chaque agent, sur beaucoup de graines chaque couleur gagne à peu près une fois sur deux.

Les 14 parties où la couleur minoritaire a gagné quand même, je pense que ce sont des départs très proches de 50 / 50 : avec les paires au hasard, la couleur minoritaire peut être vue plus souvent pendant les premiers tours, et la boule de neige part dans l'autre sens. Je ne l'ai pas encore vérifié.

### Dimanche 29/11

#### Étape 2 : choix des deux règles

Pour l'étape 2 il faut au moins 2 règles qui ne sont pas dans le cours. Je voulais une règle sans mémoire et une avec, pour pouvoir les comparer aux règles de l'étape 1.

Pour la première j'ai pensé à imiter son partenaire. En faisant un exemple sur papier, je me suis rendu compte d'un problème : si un rouge et un bleu sont en paire et qu'ils se copient en même temps, ils échangent juste leurs couleurs. Il reste un rouge et un bleu. J'ai peur que le nombre de rouges ne bouge jamais comme ça. Du coup je fais imiter seulement une fois sur deux, comme ça dans une paire rouge-bleu parfois un seul des deux change. J'ai hésité sur la proba, j'ai pris 1/2 parce que c'est le plus simple.

Pour la deuxième je prends la majorité à seuil. C'est comme la majorité simple mais plus têtue : avec 10 tours en mémoire, la majorité simple change dès 6 contre 4, la majorité à seuil attend 7 contre 3. J'ai pris 70 % parce que c'est au-dessus de 50 % sans être trop haut, sinon les agents ne changeraient presque jamais. Au début de la partie, quand la mémoire a moins de 10 tours, je prends 70 % de ce qu'il y a.

#### Étape 2 : résultats

J'ai écrit `etape2.py` sur le modèle de `etape1.py`, avec les 5 règles : les 3 du cours et les 2 nouvelles. Mêmes paramètres et mêmes graines (0 à 199), et la ligne qui compare chaque règle à la majorité simple.

J'ai lancé `python etape2.py`.

![Résultats étape 2](captures/etape2.png)

Les deux nouvelles règles ne retombent pas sur la majorité simple : 0 partie identique sur 200 pour l'imitation, 7 sur 200 pour la majorité à seuil.

Ce que j'avais prévu, et ce qui s'est passé :
- Imitation au hasard : j'avais prévu qu'elle serait lente et qu'elle ne convergerait pas toujours. C'est le cas : 281 tours en moyenne, contre 23 pour la majorité simple, et une partie n'a pas convergé en 1000 tours (199 / 200).
- Imitation au hasard : j'avais aussi prévu que la couleur majoritaire au départ gagnerait moins souvent. C'est encore plus net que ce que je pensais : elle gagne 91 fois sur 199, à peu près une fois sur deux. Avec la majorité simple c'était 169 sur 200.
- Majorité à seuil : j'avais prévu qu'elle marcherait bien quand une couleur domine au départ, c'est le cas (166 sur 200). Elle est un peu plus lente que la majorité simple (28,4 tours contre 23), ce qui colle avec le fait qu'elle est plus têtue.
- Majorité à seuil : par contre j'avais peur qu'elle bloque près de 50 / 50, et ça n'arrive pas. Elle converge 200 fois sur 200, et le pire cas est 54 tours, comme la majorité simple.

Pourquoi l'imitation est si lente : personne ne regarde quelle couleur est majoritaire. À chaque tour, dans les paires rouge-bleu, le nombre de rouges monte ou descend un peu au hasard. Il n'y a rien qui pousse vers la couleur majoritaire, donc ça avance comme une marche au hasard jusqu'à toucher 0 ou 100, et ça prend longtemps. C'est aussi pour ça que la couleur de départ ne compte presque plus : partir à 55 rouges ne donne pas beaucoup d'avance si le nombre de rouges se promène au hasard pendant 200 tours.

Pourquoi le seuil ne bloque pas, je pense que ça vient du début de la partie. Au premier tour, un agent n'a qu'un tour en mémoire : s'il a vu l'autre couleur, ça fait 1 sur 1, donc 100 %, et il change. Pendant les premiers tours la mémoire est courte, donc 70 % est facile à atteindre, et la boule de neige a le temps de partir avant que la mémoire soit pleine. Je ne l'ai pas vérifié, il faudrait regarder la partie tour par tour.

Pour répondre à la question du sujet :
- Laquelle converge le plus vite : la majorité par types, 3,6 tours en moyenne. Elle décide sur la mémoire de 25 agents, donc elle voit tout de suite la couleur majoritaire.
- Laquelle converge le plus sûrement : la majorité simple, la récompense cumulée, la majorité par types et la majorité à seuil convergent toutes 200 fois sur 200. Parmi elles, la majorité par types a aussi le pire cas le plus court (22 tours), donc c'est la plus sûre.
- La moins sûre et la plus lente : l'imitation au hasard, parce qu'elle n'a pas de mémoire et ne suit pas la majorité.

Ce que j'en retiens : les règles qui regardent ce que porte la majorité (avec de la mémoire) convergent vite et sûrement. Sans mémoire, on dépend du hasard. J'ai l'impression que plus la mémoire est grande plus c'est rapide (la majorité par types avec ses 250 tours est la plus rapide), mais je ne l'ai pas vraiment mesuré. La modif mémoire de l'étape 3 pourrait le montrer.

#### Étape 3 : choix des deux modifs

Il faut au moins 2 modifs parmi têtus, mémoire, voisinage et gains asymétriques. Je prends les têtus et la mémoire.

La mémoire parce qu'à la fin de l'étape 2 j'ai eu l'impression que plus la mémoire est grande plus ça converge vite, sans l'avoir mesuré. Là je peux le tester. Les têtus parce que je veux voir si une petite minorité qui ne change jamais peut imposer sa couleur à tout le monde.

Pour les deux modifs je garde la majorité simple, puisque c'est ma référence de l'étape 1 (23 tours en moyenne, 200 / 200). Mêmes graines (0 à 199), 100 agents, 1000 tours max, et je change un seul paramètre à la fois.

**Têtus** : les k premiers agents portent rouge et ne changent jamais, quoi qu'ils voient. Les autres sont tirés au hasard comme avant et jouent la majorité simple. Je teste k = 0, 2, 5, 10, 20. Avec des têtus rouges, tout le monde en bleu devient impossible, donc une partie converge seulement si tout le monde finit en rouge.

**Mémoire** : la majorité simple avec une mémoire de 1, 3, 5, 10 et 30 tours. 10 c'est ce que j'avais jusqu'ici.

#### Étape 3 : prédictions (avant de lancer)

Têtus :
- Avec 2 têtus, je pense que ça ne change presque rien au début : la couleur majoritaire au départ prend le dessus comme d'habitude. Mais quand c'est le bleu qui gagne, les 2 têtus restent rouges et la partie ne peut pas converger. J'ai peur qu'à peu près la moitié des parties ne convergent pas en 1000 tours.
- Plus il y a de têtus, plus le rouge devrait gagner souvent, parce que les autres croisent plus souvent du rouge. Je pense qu'avec 20 têtus le rouge gagne presque toujours. Pour le nombre à partir duquel le rouge gagne à tous les coups, je dirais entre 10 et 20, mais je ne suis pas sûr du tout.
- Quand le rouge gagne, je pense que ça va plus vite qu'avec 0 têtu, puisque les têtus poussent dans le même sens.

Mémoire :
- Avec 1 tour de mémoire, la majorité simple revient à copier son dernier partenaire. C'est le problème que j'avais vu à l'étape 2 : dans une paire rouge-bleu les deux échangent leurs couleurs. Je pense que ça ne converge jamais, ou presque.
- Avec 3 et 5, je pense que ça converge mais plus lentement qu'avec 10, parce que les agents voient trop peu de partenaires et se trompent plus souvent sur la couleur majoritaire.
- Avec 30, d'après mon impression de l'étape 2 ça devrait être le plus rapide. Mais je me demande si les agents ne vont pas réagir trop lentement : ils se souviennent de vieux tours où il y avait encore beaucoup de l'autre couleur. Je mise quand même sur plus rapide que 10.

#### Étape 3 : résultats têtus

J'ai ajouté un paramètre `tetus` au moteur : on tire toute la population au hasard comme avant, puis on met les k premiers agents en rouge, et après chaque tour on les remet en rouge quoi que dise la règle. Comme ça les autres agents ont les mêmes couleurs de départ qu'avec 0 têtu. Le lanceur c'est `etape3_tetus.py`.

J'ai lancé `python etape3_tetus.py`.

![Résultats étape 3 têtus](captures/etape3_tetus.png)

Avec 0 têtu je retombe exactement sur la majorité simple de l'étape 1 (23 tours, 169 / 200), donc l'ajout dans le moteur ne casse rien. Et dès qu'il y a des têtus le bleu ne gagne plus jamais, c'est normal puisque le tout bleu est impossible.

Pour la ligne "majoritaire au départ", les têtus comptent comme des rouges. Avec 20 têtus le rouge part donc presque toujours en tête, c'est pour ça qu'on a 199 / 200.

Ce que j'avais prévu, et ce qui s'est passé :
- 2 têtus : j'avais prévu qu'à peu près la moitié des parties ne convergeraient pas. Le sens est bon mais j'ai exagéré : 50 parties sur 200 ne convergent pas, donc un quart. Et le rouge gagne 150 fois alors qu'avec 0 têtu il gagnait 108 fois. Donc 2 têtus suffisent déjà à faire basculer une quarantaine de parties vers le rouge, je ne pensais pas que ça compterait autant.
- Plus de têtus, plus le rouge gagne : c'est le cas, 150 puis 191 puis 200 et 200 parties gagnées par le rouge.
- Le nombre de têtus à partir duquel le rouge gagne à tous les coups : j'avais dit entre 10 et 20, c'est plus bas. Avec 10 têtus c'est déjà 200 / 200, et avec 5 c'est 191 / 200. Donc sur mes 200 graines c'est entre 5 et 10.
- Quand le rouge gagne ça va plus vite : c'est le cas, 21,3 tours avec 2 têtus, 18,3 avec 5, 14,3 avec 10, 10,2 avec 20, contre 23 sans têtu.

Le résultat qui m'étonne le plus c'est avec 10 têtus. Le rouge gagne les 200 parties, mais il n'était majoritaire au départ que dans 173. Il y a 6 départs à égalité, donc dans 21 parties le bleu était majoritaire au départ et c'est quand même le rouge qui gagne. 10 agents sur 100 qui ne bougent pas suffisent à renverser une majorité.

Pourquoi ça marche, je pense : au début la plupart des parties sont proches de 50 / 50, donc la majorité de chaque agent tient à peu de choses. Un têtu montre toujours du rouge, et il ne passe jamais au bleu même quand le bleu gagne du terrain. Ça penche les mémoires vers le rouge juste au moment où ça se joue, et la boule de neige part du côté rouge.

Pourquoi les parties à 2 têtus bloquent : je pense que dans ces 50 parties tous les autres sont passés au bleu et que seuls les 2 têtus restent rouges. Un agent ne croise un têtu qu'environ 2 fois sur 99, donc il n'a presque jamais plus d'un rouge dans ses 10 derniers tours, et la majorité de sa mémoire reste bleue. Personne ne rebascule, et on attend jusqu'à 1000 tours. Je ne l'ai pas vérifié, il faudrait afficher les couleurs à la fin de ces parties.

#### Étape 3 : résultats mémoire

Pour la mémoire je n'ai rien eu à changer dans le moteur, c'était déjà un paramètre. Le lanceur c'est `etape3_memoire.py`, il fait la majorité simple avec une mémoire de 1, 3, 5, 10 et 30.

J'ai lancé `python etape3_memoire.py`.

![Résultats étape 3 mémoire](captures/etape3_memoire.png)

Avec une mémoire de 10 je retombe sur la référence (23 tours, 169 / 200).

Ce que j'avais prévu, et ce qui s'est passé :
- Mémoire 1 : j'avais prévu que ça ne convergerait jamais, ou presque. C'est jamais : 0 / 200.
- Mémoire 3 et 5 : j'avais prévu que ce serait plus lent qu'avec 10. C'est le contraire : 19,2 et 18,8 tours en moyenne, contre 23.
- Mémoire 30 : j'avais misé sur plus rapide que 10, c'est le plus lent, 26,3 tours en moyenne et 66 au pire. Mon doute était le bon.
- Par contre de 3 à 30 tout converge 200 / 200, et la couleur majoritaire au départ gagne à peu près autant (entre 161 et 169 sur 200). La mémoire change surtout la vitesse, pas qui gagne.

Pour la mémoire 1, ce n'est pas un hasard. Avec 1 tour en mémoire, l'agent prend la couleur de son dernier partenaire. Dans une paire rouge-bleu les deux échangent leurs couleurs, dans une paire de même couleur rien ne change. Donc le nombre de rouges reste exactement le même à chaque tour, et la partie ne peut jamais finir. C'est le problème que j'avais vu à l'étape 2 avec l'imitation, et c'est pour ça que j'avais mis une proba de 1/2.

Pourquoi une grande mémoire est plus lente, je pense que c'est ce que je craignais : un agent avec 30 tours en mémoire se souvient d'un moment où on était encore proche de 50 / 50. Quand une couleur commence à gagner, il met plus de temps à s'en rendre compte, parce que ses vieux tours pèsent autant que les nouveaux. Avec 3 ou 5 tours, sa mémoire ne contient que ce qui vient de se passer, il suit le mouvement tout de suite. Mais il en faut quand même plus d'un, sinon on retombe sur l'échange.

Du coup mon impression de la fin de l'étape 2 était fausse : plus de mémoire ne veut pas dire plus rapide. La majorité par types n'est pas rapide parce qu'elle a une grande mémoire, mais parce qu'elle regroupe ce que 25 agents ont vu en même temps. Ce sont beaucoup d'observations, mais toutes récentes. Une grande mémoire pour un seul agent, c'est aussi beaucoup d'observations, mais vieilles.

#### Bilan

Aucune couleur ne l'emporte, c'est la couleur majoritaire au départ qui gagne presque toujours. La plus rapide et la plus sûre c'est la majorité par types, la pire c'est l'imitation au hasard. La majorité simple et la majorité à seuil marchent bien toutes les deux. La récompense cumulée, avec mes gains, c'est la majorité simple. À l'étape 3 : 10 têtus sur 100 suffisent à imposer leur couleur, et une mémoire de 3 ou 5 tours va plus vite qu'une grande.

## Impasses

- Avec mes gains +1 / −1, la plus forte récompense cumulée fait exactement la même chose que la majorité simple (200 parties identiques sur 200). J'ai ajouté la majorité par types pour avoir une vraie deuxième règle du cours (voir samedi 28/11).
- L'imitation pure ne peut pas converger : dans une paire rouge-bleu, les deux échangent leurs couleurs. J'ai mis une proba de 1/2 (voir dimanche 29/11, étape 2). La mémoire de 1 tour à l'étape 3 le confirme : 0 partie sur 200.
- Je n'ai pas vérifié trois explications (les parties où la minorité gagne, pourquoi le seuil ne bloque pas, les parties bloquées à 2 têtus). Il faudrait afficher les parties tour par tour.
