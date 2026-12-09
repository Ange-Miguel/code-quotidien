"""Jour 044 — Calcul de surface et de peinture nécessaire pour une pièce

Problème : avant d'aller chez le quincaillier, il faut savoir combien de pots
de peinture acheter. Trop peu oblige à revenir, trop coûte cher.
Solution : surface des murs = périmètre × hauteur, moins les ouvertures
(portes, fenêtres), plus éventuellement le plafond. On multiplie par le nombre
de couches, on divise par le rendement (m²/litre), on ajoute 10 % de marge,
puis on choisit la combinaison de pots (15 L, 5 L, 1 L) la moins chère qui
couvre le besoin.
On apprend : la géométrie appliquée, les dataclasses, l'arrondi au supérieur
et une recherche exhaustive de la meilleure combinaison d'achats.
"""
import math
import sys
from dataclasses import dataclass, field
from itertools import product

POTS = {15: 32_000, 5: 12_500, 1: 3_000}   # litres → prix FCFA (exemple)


@dataclass
class Piece:
    longueur: float
    largeur: float
    hauteur: float
    ouvertures: list[tuple[float, float]] = field(default_factory=list)
    plafond: bool = True

    def surface(self) -> float:
        murs = 2 * (self.longueur + self.largeur) * self.hauteur
        trous = sum(l * h for l, h in self.ouvertures)
        return murs - trous + (self.longueur * self.largeur if self.plafond else 0)


def meilleur_achat(litres: float) -> tuple[int, dict[int, int]]:
    meilleur = (math.inf, {})
    for n15, n5, n1 in product(range(4), range(6), range(6)):
        volume = 15 * n15 + 5 * n5 + n1
        if volume >= litres:
            prix = n15 * POTS[15] + n5 * POTS[5] + n1 * POTS[1]
            if prix < meilleur[0]:
                meilleur = (prix, {15: n15, 5: n5, 1: n1})
    return meilleur

