# Jour 040 — Simulateur de lancer de dés et statistiques

**Langue :** C

## Le problème
Au jeu de société, on se demande si « 7 sort vraiment plus souvent » avec deux dés. Simuler des milliers de lancers permet de vérifier la théorie des probabilités par l'expérience.

## La solution
Un générateur pseudo-aléatoire xorshift32 (rapide, reproductible avec une graine) lance deux dés N fois. On compare la fréquence observée de chaque somme (2 à 12) à la probabilité théorique (6 − |s − 7|)/36, avec un histogramme et le test du khi-deux.

## Ce qu'on apprend
Les générateurs pseudo-aléatoires, la loi des grands nombres, les tableaux de compteurs et le test du khi-deux.

## Lancer
```bash
gcc -Wall -Wextra -o des des.c -lm
./des
```

