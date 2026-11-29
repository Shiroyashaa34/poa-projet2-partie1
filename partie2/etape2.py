# Étape 2 : les 3 règles du cours + 2 règles hors cours, 100 agents, mémoire 10, 1000 tours max, graines 0 à 199.
from moteur import experience, afficher
from regles import MajoriteSimple, RecompenseCumulee, MajoriteParTypes, ImitationHasard, MajoriteSeuil

NB_GRAINES = 200
NB_AGENTS = 100
MEMOIRE = 10
MAX_TOURS = 1000

regles = [MajoriteSimple(), RecompenseCumulee(), MajoriteParTypes(4), ImitationHasard(0.5), MajoriteSeuil(70)]

reference = None
for regle in regles:
    resultats = experience(regle, NB_GRAINES, NB_AGENTS, MEMOIRE, MAX_TOURS)
    afficher(regle.nom, resultats, NB_AGENTS)
    # même graine = mêmes couleurs de départ : on compare partie par partie à la majorité simple
    if reference is None:
        reference = resultats
    else:
        identiques = sum(1 for a, b in zip(resultats, reference) if a == b)
        print(f"parties identiques à la majorité simple : {identiques} / {NB_GRAINES}")
        print()
