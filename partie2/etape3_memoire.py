# Étape 3, modif mémoire : majorité simple avec une mémoire de 1, 3, 5, 10 et 30 tours.
# 100 agents, 1000 tours max, graines 0 à 199.
from moteur import experience, afficher
from regles import MajoriteSimple

NB_GRAINES = 200
NB_AGENTS = 100
MAX_TOURS = 1000

for memoire in [1, 3, 5, 10, 30]:
    resultats = experience(MajoriteSimple(), NB_GRAINES, NB_AGENTS, memoire, MAX_TOURS)
    afficher(f"MAJORITE SIMPLE, MEMOIRE {memoire}", resultats, NB_AGENTS)
