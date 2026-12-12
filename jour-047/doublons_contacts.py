"""Jour 047 — Détecteur de doublons dans une liste de contacts

Problème : après plusieurs changements de téléphone, le répertoire contient
« Maman », « maman », « Maman Calavi » avec le même numéro écrit de trois
façons. Il faut repérer et fusionner les doublons.
Solution : on normalise chaque numéro (chiffres seulement, indicatif +229 et
préfixe 01 harmonisés) et chaque nom (minuscules, sans accents ni espaces
superflus). Deux contacts sont des doublons s'ils ont le même numéro
normalisé, ou des noms très proches (ratio difflib ≥ 0,85). On propose une
fiche fusionnée qui garde le nom le plus complet et tous les numéros.
On apprend : la normalisation de données, unicodedata, difflib et le
regroupement avec une structure union-find.
"""
import difflib
import re
import sys
import unicodedata


def normaliser_numero(numero: str) -> str:
    chiffres = re.sub(r"\D", "", numero)
    if chiffres.startswith("00229"):
        chiffres = chiffres[5:]
    elif chiffres.startswith("229") and len(chiffres) > 10:
        chiffres = chiffres[3:]
    if len(chiffres) == 8:           # ancien format à 8 chiffres
        chiffres = "01" + chiffres
    return chiffres


def normaliser_nom(nom: str) -> str:
    sans_accents = unicodedata.normalize("NFD", nom).encode("ascii", "ignore").decode()
    return " ".join(sans_accents.lower().split())


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))

    def trouver(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def unir(self, a: int, b: int) -> None:
        self.parent[self.trouver(a)] = self.trouver(b)


def regrouper(contacts: list[tuple[str, str]]) -> list[list[int]]:
    uf = UnionFind(len(contacts))
    noms = [normaliser_nom(n) for n, _ in contacts]
    nums = [normaliser_numero(t) for _, t in contacts]
    for i in range(len(contacts)):
        for j in range(i + 1, len(contacts)):
            if nums[i] == nums[j] or difflib.SequenceMatcher(None, noms[i], noms[j]).ratio() >= 0.85:
                uf.unir(i, j)
    groupes = {}
    for i in range(len(contacts)):
        groupes.setdefault(uf.trouver(i), []).append(i)
    return list(groupes.values())

