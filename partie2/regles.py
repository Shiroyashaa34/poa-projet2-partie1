# Une règle = une classe avec choisir(memoire, ma_couleur, rng) qui renvoie la couleur du tour suivant.
# memoire : liste des derniers tours, chacun = (ma_couleur, couleur_vue, gain).
# En cas d'égalité, l'agent garde sa couleur.
# Le moteur appelle choisir_tous : par défaut chaque agent décide seul avec sa mémoire.

from moteur import ROUGE, BLEU


def majorite(rouges, bleus, ma_couleur):
    if rouges > bleus:
        return ROUGE
    if bleus > rouges:
        return BLEU
    return ma_couleur


class Regle:
    nom = "?"

    def choisir(self, memoire, ma_couleur, rng):
        raise NotImplementedError

    def choisir_tous(self, memoires, couleurs, rng):
        return [self.choisir(m, c, rng) for m, c in zip(memoires, couleurs)]


class MajoriteSimple(Regle):
    """Prend la couleur vue le plus souvent chez ses partenaires (cours 5)."""
    nom = "MAJORITE SIMPLE"

    def choisir(self, memoire, ma_couleur, rng):
        rouges = sum(1 for _, vue, _ in memoire if vue == ROUGE)
        return majorite(rouges, len(memoire) - rouges, ma_couleur)


class RecompenseCumulee(Regle):
    """Prend la couleur qui a le plus rapporté quand l'agent la portait (cours 5)."""
    nom = "RECOMPENSE CUMULEE"

    def choisir(self, memoire, ma_couleur, rng):
        total = {ROUGE: 0, BLEU: 0}
        for portee, _, g in memoire:
            total[portee] += g
        return majorite(total[ROUGE], total[BLEU], ma_couleur)


class MajoriteParTypes(Regle):
    """Majorité sur la mémoire de tout son type (cours 5). Type d'un agent = son numéro modulo nb_types."""

    def __init__(self, nb_types=4):
        self.nb_types = nb_types
        self.nom = f"MAJORITE PAR TYPES ({nb_types})"

    def choisir_tous(self, memoires, couleurs, rng):
        # on compte une fois les couleurs vues par chaque type
        rouges = [0] * self.nb_types
        total = [0] * self.nb_types
        for a, memoire in enumerate(memoires):
            t = a % self.nb_types
            rouges[t] += sum(1 for _, vue, _ in memoire if vue == ROUGE)
            total[t] += len(memoire)
        return [majorite(rouges[a % self.nb_types], total[a % self.nb_types] - rouges[a % self.nb_types], c)
                for a, c in enumerate(couleurs)]


class ImitationHasard(Regle):
    """Prend la couleur de son dernier partenaire avec une proba p, sinon garde la sienne (hors cours)."""

    def __init__(self, p=0.5):
        self.p = p
        self.nom = f"IMITATION HASARD ({p})"

    def choisir(self, memoire, ma_couleur, rng):
        if memoire and rng.random() < self.p:
            return memoire[-1][1]  # couleur vue au dernier tour
        return ma_couleur


class MajoriteSeuil(Regle):
    """Change seulement si au moins seuil % de la mémoire montre l'autre couleur (hors cours)."""

    def __init__(self, seuil=70):
        self.seuil = seuil
        self.nom = f"MAJORITE SEUIL ({seuil} %)"

    def choisir(self, memoire, ma_couleur, rng):
        autre = BLEU if ma_couleur == ROUGE else ROUGE
        vues_autre = sum(1 for _, vue, _ in memoire if vue == autre)
        # en entiers pour éviter les arrondis : vues_autre / len >= seuil / 100
        if memoire and vues_autre * 100 >= self.seuil * len(memoire):
            return autre
        return ma_couleur
