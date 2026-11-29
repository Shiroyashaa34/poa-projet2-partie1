# HAI716I - Projet 2 (partie 2) : le jeu du tee-shirt

BENENES Nassim

Sujet B : une population d'agents doit se mettre d'accord sur une couleur de tee-shirt, sans chef ni vue d'ensemble (cours 5, Shoham et Tennenholtz). En Python.

Le journal de bord est dans `journal.md`, les captures dans `captures/`.

## Prérequis

Python 3. Toutes les commandes se lancent depuis le dossier `partie2/` :

```
cd partie2
```

## Relancer les simulations

Les graines sont fixées (0 à 199) : chaque commande redonne exactement les mêmes résultats.

| Simulation | Commande |
|---|---|
| Étape 1 : majorité simple, récompense cumulée, majorité par types (100 agents, mémoire 10, 1000 tours max) | `python etape1.py` |
| Étape 2 : les 3 règles du cours + imitation au hasard (0.5) et majorité à seuil (70 %), mêmes paramètres | `python etape2.py` |
| Étape 3, têtus : majorité simple avec 0, 2, 5, 10 et 20 agents qui restent rouges | `python etape3_tetus.py` |
| Étape 3, mémoire : majorité simple avec une mémoire de 1, 3, 5, 10 et 30 tours | `python etape3_memoire.py` |

## Fichiers

- `moteur.py` : population, paires au hasard, gains (+1 / -1), mémoire, têtus, `partie()`, `experience()` (une partie par graine) et `afficher()`
- `regles.py` : une classe par règle de mise à jour
- `etape1.py` : lanceur de l'étape 1
- `etape2.py` : lanceur de l'étape 2
- `etape3_tetus.py` et `etape3_memoire.py` : lanceurs des deux modifs de l'étape 3

