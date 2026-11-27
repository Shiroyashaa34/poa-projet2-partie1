# Une règle = une classe avec choisir(memoire, ma_couleur, rng) qui renvoie la couleur du tour suivant.
# memoire : liste des derniers tours, chacun = (ma_couleur, couleur_vue, gain).
# En cas d'égalité, l'agent garde sa couleur.

from moteur import ROUGE, BLEU


class Regle:
    nom = "?"

    def choisir(self, memoire, ma_couleur, rng):
        raise NotImplementedError


class MajoriteSimple(Regle):
    """Prend la couleur vue le plus souvent chez ses partenaires (cours 5)."""
    nom = "MAJORITE SIMPLE"

    def choisir(self, memoire, ma_couleur, rng):
        rouges = sum(1 for _, vue, _ in memoire if vue == ROUGE)
        bleus = len(memoire) - rouges
        if rouges > bleus:
            return ROUGE
        if bleus > rouges:
            return BLEU
        return ma_couleur


class RecompenseCumulee(Regle):
    """Prend la couleur qui a le plus rapporté quand l'agent la portait (cours 5)."""
    nom = "RECOMPENSE CUMULEE"

    def choisir(self, memoire, ma_couleur, rng):
        total = {ROUGE: 0, BLEU: 0}
        for portee, _, g in memoire:
            total[portee] += g
        if total[ROUGE] > total[BLEU]:
            return ROUGE
        if total[BLEU] > total[ROUGE]:
            return BLEU
        return ma_couleur
