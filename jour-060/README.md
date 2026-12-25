# Jour 060 — Tri à bulles, sélection et insertion comparés

**Langue :** Java

## Le problème
Trier est l'une des opérations les plus fréquentes en informatique. Les trois tris « simples » sont faciles à écrire, mais leurs performances diffèrent selon les données (aléatoires, presque triées, inversées).

## La solution
On implémente les trois tris en comptant les comparaisons et les échanges, on les lance sur les mêmes jeux de données et on compare avec Arrays.sort. Le tri par insertion est très rapide sur des données presque triées, le tri par sélection fait toujours le même nombre de comparaisons.

## Ce qu'on apprend
Les algorithmes de tri en O(n²), la mesure expérimentale de la complexité, les cas favorables et défavorables, et la vérification d'un tri.

## Lancer
```bash
javac Main.java
java Main
```

