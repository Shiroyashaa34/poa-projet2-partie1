"""Moteur du jeu du tee-shirt."""

import random

ROUGE = "rouge"
BLEU = "bleu"
COULEURS = [ROUGE, BLEU]


def gain(ma_couleur, couleur_vue):
    """+1 si même couleur, -1 sinon."""
    return 1 if ma_couleur == couleur_vue else -1


def partie(regle, nb_agents, rng, memoire=10, max_tours=1000, tetus=0):
    """Joue jusqu'à ce que tous aient la même couleur (ou max_tours).
    Les tetus premiers agents sont rouges et ne changent jamais.
    Renvoie (tours, couleur gagnante ou None, rouges au départ)."""
    couleurs = [rng.choice(COULEURS) for _ in range(nb_agents)]
    # on tire tout le monde avant : les non-têtus ont les mêmes couleurs qu'avec 0 têtu
    for a in range(tetus):
        couleurs[a] = ROUGE
    rouges_depart = couleurs.count(ROUGE)
    memoires = [[] for _ in range(nb_agents)]

    if len(set(couleurs)) == 1:
        return 0, couleurs[0], rouges_depart

    for tour in range(1, max_tours + 1):
        # paires au hasard : on mélange, puis on prend les agents deux par deux
        ordre = list(range(nb_agents))
        rng.shuffle(ordre)
        for k in range(0, nb_agents - 1, 2):
            i, j = ordre[k], ordre[k + 1]
            memoires[i].append((couleurs[i], couleurs[j], gain(couleurs[i], couleurs[j])))
            memoires[j].append((couleurs[j], couleurs[i], gain(couleurs[j], couleurs[i])))
            # on ne garde que les derniers tours
            if len(memoires[i]) > memoire:
                memoires[i].pop(0)
            if len(memoires[j]) > memoire:
                memoires[j].pop(0)

        # tout le monde change (ou garde) sa couleur en même temps
        couleurs = regle.choisir_tous(memoires, couleurs, rng)
        for a in range(tetus):
            couleurs[a] = ROUGE

        if len(set(couleurs)) == 1:
            return tour, couleurs[0], rouges_depart

    return max_tours, None, rouges_depart


def experience(regle, nb_graines=200, nb_agents=100, memoire=10, max_tours=1000, tetus=0):
    """Une partie par graine, de 0 à nb_graines-1."""
    resultats = []
    for graine in range(nb_graines):
        rng = random.Random(graine)
        resultats.append(partie(regle, nb_agents, rng, memoire, max_tours, tetus))
    return resultats


def afficher(nom, resultats, nb_agents=100):
    """Affiche les mesures d'une règle."""
    convergees = [r for r in resultats if r[1] is not None]
    tours = sorted(r[0] for r in convergees)
    rouges = sum(1 for r in convergees if r[1] == ROUGE)
    bleus = sum(1 for r in convergees if r[1] == BLEU)
    majo = sum(1 for t, c, rd in convergees
               if (c == ROUGE and rd > nb_agents / 2) or (c == BLEU and rd < nb_agents / 2))
    egalite_depart = sum(1 for r in convergees if r[2] == nb_agents / 2)

    print(f"== {nom} ==")
    print(f"convergées      : {len(convergees)} / {len(resultats)}")
    if tours:
        print(f"tours (moyenne) : {sum(tours) / len(tours):.1f}")
        print(f"tours (médiane) : {tours[len(tours) // 2]}")
        print(f"tours (min/max) : {tours[0]} / {tours[-1]}")
        print(f"rouge gagne     : {rouges}")
        print(f"bleu gagne      : {bleus}")
        print(f"gagnante = majoritaire au départ : {majo} / {len(convergees)}"
              f" (départs à égalité 50/50 : {egalite_depart})")
    print()
