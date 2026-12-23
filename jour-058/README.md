# Jour 058 — File d'attente (queue) : simulation d'un guichet de banque

**Langue :** C

## Le problème
Une agence de banque ou de mobile money se demande combien de guichets ouvrir pour que les clients n'attendent pas trop, sans payer des agents inutiles.

## La solution
On simule minute par minute l'arrivée aléatoire des clients (probabilité par minute) dans une file FIFO implémentée par un tableau circulaire. Chaque guichet libre prend le client en tête de file. On mesure l'attente moyenne et maximale et la longueur de file, pour 1, 2 et 3 guichets.

## Ce qu'on apprend
La file circulaire (enfiler/défiler en O(1)), la simulation à événements discrets et l'interprétation de résultats de simulation.

## Lancer
```bash
gcc -Wall -Wextra -o guichet guichet.c -lm
./guichet
```

