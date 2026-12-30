"""Jour 065 — Gestion de bibliothèque : emprunts et retours de livres

Problème : une bibliothèque de quartier, d'association ou de département
prête des livres sur papier ; on perd la trace de qui a quoi et des retards.
Solution : trois classes (Livre, Membre, Bibliotheque). Les règles métier sont
dans les méthodes : 3 emprunts maximum par membre, 14 jours de prêt, pas
d'emprunt si le membre a un retard, file de réservation quand le livre est
déjà sorti, pénalité de 50 FCFA par jour de retard. Des exceptions dédiées
expliquent chaque refus.
On apprend : la programmation orientée objet, les exceptions personnalisées,
les files de réservation (deque) et l'encapsulation des règles de gestion.
"""
import sys
from collections import deque
from dataclasses import dataclass, field
from datetime import date, timedelta

DUREE_PRET = timedelta(days=14)
MAX_EMPRUNTS = 3
PENALITE_JOUR = 50


class RefusEmprunt(Exception):
    pass


@dataclass
class Livre:
    code: str
    titre: str
    emprunteur: "Membre | None" = None
    retour_prevu: date | None = None
    reservations: deque = field(default_factory=deque)


@dataclass
class Membre:
    nom: str
    livres: list = field(default_factory=list)
    penalites: int = 0


class Bibliotheque:
    def __init__(self):
        self.livres: dict[str, Livre] = {}

    def ajouter(self, code: str, titre: str) -> None:
        self.livres[code] = Livre(code, titre)

