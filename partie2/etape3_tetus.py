# Étape 3, modif têtus : majorité simple, les k premiers agents restent rouges, k = 0, 2, 5, 10, 20.
# 100 agents, mémoire 10, 1000 tours max, graines 0 à 199.
from moteur import experience, afficher
from regles import MajoriteSimple

NB_GRAINES = 200
NB_AGENTS = 100
MEMOIRE = 10
MAX_TOURS = 1000

for tetus in [0, 2, 5, 10, 20]:
    resultats = experience(MajoriteSimple(), NB_GRAINES, NB_AGENTS, MEMOIRE, MAX_TOURS, tetus)
    afficher(f"MAJORITE SIMPLE, {tetus} TETUS ROUGES", resultats, NB_AGENTS)
