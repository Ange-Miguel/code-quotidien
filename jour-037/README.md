# Jour 037 — PGCD et PPCM (partage équitable de lots)

**Langue :** C

## Le problème
Un grossiste a 84 savons et 120 bouteilles d'huile ; il veut faire le plus grand nombre de lots identiques sans rien laisser. Deux bus partent toutes les 12 et 18 minutes : quand repartent-ils ensemble ?

## La solution
Le premier problème est un PGCD (algorithme d'Euclide : pgcd(a, b) = pgcd(b, a mod b)), le second un PPCM (a × b / pgcd). On généralise à plusieurs nombres et on affiche les étapes d'Euclide.

## Ce qu'on apprend
L'algorithme d'Euclide (récursif et itératif), le lien entre PGCD et PPCM, et le risque de dépassement de capacité des entiers.

## Lancer
```bash
gcc -Wall -Wextra -o pgcd_ppcm pgcd_ppcm.c -lm
./pgcd_ppcm
```

