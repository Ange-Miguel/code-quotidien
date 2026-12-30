# Jour 065 — Gestion de bibliothèque : emprunts et retours de livres

**Langue :** Python

## Le problème
Une bibliothèque de quartier, d'association ou de département prête des livres sur papier ; on perd la trace de qui a quoi et des retards.

## La solution
Trois classes (Livre, Membre, Bibliotheque). Les règles métier sont dans les méthodes : 3 emprunts maximum par membre, 14 jours de prêt, pas d'emprunt si le membre a un retard, file de réservation quand le livre est déjà sorti, pénalité de 50 FCFA par jour de retard. Des exceptions dédiées expliquent chaque refus.

## Ce qu'on apprend
La programmation orientée objet, les exceptions personnalisées, les files de réservation (deque) et l'encapsulation des règles de gestion.

## Lancer
```bash
python3 bibliotheque.py
```

