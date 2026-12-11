# Jour 046 — Planning de révision réparti sur N jours

**Langue :** C

## Le problème
À l'approche des examens, on a plusieurs matières de difficultés différentes et un nombre limité de jours. Comment répartir les heures sans oublier de matière ni surcharger une journée ?

## La solution
Chaque matière reçoit un nombre d'heures proportionnel à son coefficient × sa difficulté. On distribue ensuite les heures jour par jour en donnant toujours la prochaine heure à la matière qui a le plus grand « reste à faire » (méthode du plus fort reste), avec un maximum d'heures par jour et sans mettre deux fois de suite la même matière si possible.

## Ce qu'on apprend
La répartition proportionnelle, les algorithmes gloutons, les tableaux à deux dimensions et l'affichage d'un emploi du temps.

## Lancer
```bash
gcc -Wall -Wextra -o planning_revision planning_revision.c -lm
./planning_revision
```

