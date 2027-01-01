# Jour 067 — Gestion des notes d'étudiants avec bulletin

**Langue :** C

## Le problème
Produire pour chaque étudiant un bulletin clair : notes de devoirs et d'examen par matière, moyenne pondérée, rang dans la classe, appréciation, et validation des crédits (UE) selon les règles du système LMD (moyenne ≥ 10 dans l'UE).

## La solution
Un tableau à deux dimensions [étudiants][matières] de structures de notes. Moyenne de matière = 40 % devoir + 60 % examen ; moyenne générale pondérée par les crédits ; crédits acquis si moyenne de matière ≥ 10. Le rang est calculé en comparant les moyennes.

