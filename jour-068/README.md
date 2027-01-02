# Jour 068 — Suivi des présences d'une classe

**Langue :** Python

## Le problème
Un délégué ou un enseignant note les présences sur papier ; à la fin du semestre, impossible de savoir rapidement qui a dépassé le nombre d'absences autorisé ou quels jours la classe est la plus vide.

## La solution
Les présences sont stockées dans une matrice étudiants × séances (P = présent, A = absent, R = retard, J = absence justifiée). On calcule le taux de présence par étudiant et par séance, on alerte au-delà de 20 % d'absences non justifiées, et on trouve le jour de la semaine le plus touché.

## Ce qu'on apprend
Les dictionnaires de listes, les compréhensions, Counter, le regroupement par jour de la semaine et la production d'alertes.

## Lancer
```bash
python3 presences.py
```

