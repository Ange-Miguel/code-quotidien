# Jour 043 — Conversion d'unités de longueur, masse et volume

**Langue :** C

## Le problème
Un fournisseur chinois donne des pouces et des livres, une recette étrangère des onces et des tasses, un chantier des pieds. Il faut convertir sans se tromper de catégorie (on ne convertit pas des kg en litres !).

## La solution
Chaque unité est décrite par sa catégorie et son facteur vers l'unité de base (mètre, kilogramme, litre). Convertir = multiplier par le facteur de départ puis diviser par celui d'arrivée. Une table unique remplace des dizaines de formules.

## Ce qu'on apprend
Les tables de données plutôt que du code répété, la recherche dans un tableau de structures, strcmp et la vérification de cohérence.

## Lancer
```bash
gcc -Wall -Wextra -o unites unites.c -lm
./unites
```

