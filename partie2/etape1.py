# Étape 1 : les 3 règles du cours, 100 agents, mémoire 10, 1000 tours max, graines 0 à 199.
from moteur import experience, afficher
from regles import MajoriteSimple, RecompenseCumulee, MajoriteParTypes

NB_GRAINES = 200
NB_AGENTS = 100
MEMOIRE = 10
MAX_TOURS = 1000

reference = None
for regle in [MajoriteSimple(), RecompenseCumulee(), MajoriteParTypes(4)]:
    resultats = experience(regle, NB_GRAINES, NB_AGENTS, MEMOIRE, MAX_TOURS)
    afficher(regle.nom, resultats, NB_AGENTS)
    # même graine = mêmes couleurs de départ : on compare partie par partie à la majorité simple
    if reference is None:
        reference = resultats
    else:
        identiques = sum(1 for a, b in zip(resultats, reference) if a == b)
        print(f"parties identiques à la majorité simple : {identiques} / {NB_GRAINES}")
        print()
