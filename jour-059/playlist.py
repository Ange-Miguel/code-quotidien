"""Jour 059 — Liste chaînée : gestion d'une playlist musicale

Problème : une playlist doit permettre d'ajouter un titre à la fin ou juste
après le morceau en cours, de supprimer, de passer au suivant ou au précédent,
et de boucler. Insérer au milieu d'un tableau oblige à tout décaler.
Solution : une liste doublement chaînée circulaire : chaque nœud connaît son
précédent et son suivant. Insérer ou supprimer devient une opération en temps
constant une fois le nœud trouvé. On implémente aussi l'itération (pour …
in) et le mélange.
On apprend : les listes chaînées, les pointeurs (références) prev/next, les
méthodes spéciales __iter__ et __len__, et le coût des opérations.
"""
import random
import sys


class Noeud:
    def __init__(self, titre: str, artiste: str, duree: int):
        self.titre, self.artiste, self.duree = titre, artiste, duree
        self.prec = self.suiv = self

    def __str__(self) -> str:
        return f"{self.titre} — {self.artiste} ({self.duree // 60}:{self.duree % 60:02d})"


class Playlist:
    def __init__(self):
        self.courant = None
        self.taille = 0

