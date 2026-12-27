"""Jour 062 — Recherche dichotomique dans un catalogue trié

Problème : dans un catalogue de 100 000 références triées, chercher un
produit en lisant tout un par un est lent. Comment trouver une référence, ou
tous les produits dans une fourchette de prix, en quelques étapes ?
Solution : la recherche dichotomique coupe l'intervalle en deux à chaque
comparaison : 17 étapes suffisent pour 100 000 éléments. On écrit la version
de base, puis les variantes « première position ≥ x » et « dernière position
≤ x », qui permettent de trouver une plage de prix. On compare avec le module
bisect et avec une recherche linéaire.
On apprend : la recherche dichotomique et ses pièges (bornes, boucle infinie),
les variantes lower/upper bound et le module bisect.
"""
import bisect
import random
import sys
import time


def chercher(t: list, x) -> int:
    """Indice de x dans t trié, ou -1. Compte les étapes."""
    bas, haut, etapes = 0, len(t) - 1, 0
    while bas <= haut:
        etapes += 1
        milieu = (bas + haut) // 2
        if t[milieu] == x:
            print(f"   trouvé en {etapes} étape(s)")
            return milieu
        if t[milieu] < x:
            bas = milieu + 1
        else:
            haut = milieu - 1
    print(f"   absent (vérifié en {etapes} étape(s))")
    return -1


def premier_superieur_ou_egal(t: list, x) -> int:
    bas, haut = 0, len(t)
    while bas < haut:
        milieu = (bas + haut) // 2
        if t[milieu] < x:
            bas = milieu + 1
        else:
            haut = milieu
    return bas


def dernier_inferieur_ou_egal(t: list, x) -> int:
    bas, haut = 0, len(t)
    while bas < haut:
        milieu = (bas + haut) // 2
        if t[milieu] <= x:
            bas = milieu + 1
        else:
            haut = milieu
    return bas - 1

