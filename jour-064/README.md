# Jour 064 — Arbre binaire de recherche : annuaire de numéros

**Langue :** C

## Le problème
Un annuaire doit permettre d'ajouter, chercher et supprimer des contacts rapidement, et de les lister dans l'ordre alphabétique, sans trier toute la liste à chaque ajout.

## La solution
Un arbre binaire de recherche (ABR) : pour chaque nœud, les noms plus petits sont à gauche, les plus grands à droite. Recherche et insertion descendent l'arbre ; le parcours infixe (gauche, nœud, droite) donne l'ordre alphabétique. La suppression gère les trois cas (0, 1 ou 2 enfants).

## Ce qu'on apprend
L'allocation dynamique (malloc/free), les pointeurs de pointeurs, la récursivité sur les arbres et la libération de la mémoire.

## Lancer
```bash
gcc -Wall -Wextra -o annuaire_abr annuaire_abr.c -lm
./annuaire_abr
```

