# Journal de bord - Projet 2 (partie 2)

BENENES Nassim — HAI716I, sujet B : le jeu du tee-shirt.

## Objectif

Simuler une population d'agents qui doivent tous finir avec la même couleur de tee-shirt, sans chef et sans vue d'ensemble, comparer des règles de mise à jour et expliquer ce que j'observe.

## Suivi

### Vendredi 27/11

#### Choix du sujet

J'ai lu les 3 sujets. Je prends le B : le moteur est simple (une liste de couleurs et des paires), et ça ressemble à la partie 1 (une règle = une fonction de l'historique, beaucoup de graines).

#### Organisation du dépôt

J'ai rangé la partie 1 dans `partie1/` et créé `partie2/`. Le README à la racine renvoie vers les deux. J'ai hésité à faire deux branches, mais le correcteur regarde `main`, donc j'ai gardé deux dossiers.

#### Lecture du cours

Le jeu du tee-shirt est dans le cours 5 (diapos 48 et 49). Il y a 4 règles : majorité simple, majorité par types, communication sur succès, plus forte récompense cumulée.