# Étape 1 : les 2 règles du cours, 100 agents, mémoire 10, 1000 tours max, graines 0 à 199.
from moteur import experience, afficher
from regles import MajoriteSimple, RecompenseCumulee

NB_GRAINES = 200
NB_AGENTS = 100
MEMOIRE = 10
MAX_TOURS = 1000

for regle in [MajoriteSimple(), RecompenseCumulee()]:
    resultats = experience(regle, NB_GRAINES, NB_AGENTS, MEMOIRE, MAX_TOURS)
    afficher(regle.nom, resultats, NB_AGENTS)
