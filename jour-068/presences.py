"""Jour 068 — Suivi des présences d'une classe

Problème : un délégué ou un enseignant note les présences sur papier ; à la
fin du semestre, impossible de savoir rapidement qui a dépassé le nombre
d'absences autorisé ou quels jours la classe est la plus vide.
Solution : les présences sont stockées dans une matrice étudiants × séances
(P = présent, A = absent, R = retard, J = absence justifiée). On calcule le
taux de présence par étudiant et par séance, on alerte au-delà de 20 %
d'absences non justifiées, et on trouve le jour de la semaine le plus touché.
On apprend : les dictionnaires de listes, les compréhensions, Counter, le
regroupement par jour de la semaine et la production d'alertes.
"""
import random
import sys
from collections import Counter
from datetime import date, timedelta

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
SEUIL_ALERTE = 0.20


def generer(etudiants: list[str], seances: list[date], rng: random.Random) -> dict[str, list[str]]:
    profils = {nom: rng.uniform(0.02, 0.3) for nom in etudiants}
    registre = {}
    for nom in etudiants:
        ligne = []
        for s in seances:
            p = profils[nom] * (1.8 if s.weekday() == 4 else 1)   # le vendredi est plus touché
            r = rng.random()
            ligne.append("A" if r < p else "J" if r < p + 0.03 else "R" if r < p + 0.1 else "P")
        registre[nom] = ligne
    return registre

