/*
 * Jour 064 — Arbre binaire de recherche : annuaire de numéros
 *
 * Problème : un annuaire doit permettre d'ajouter, chercher et supprimer des
 * contacts rapidement, et de les lister dans l'ordre alphabétique, sans trier
 * toute la liste à chaque ajout.
 * Solution : un arbre binaire de recherche (ABR) : pour chaque nœud, les noms
 * plus petits sont à gauche, les plus grands à droite. Recherche et insertion
 * descendent l'arbre ; le parcours infixe (gauche, nœud, droite) donne l'ordre
 * alphabétique. La suppression gère les trois cas (0, 1 ou 2 enfants).
 * On apprend : l'allocation dynamique (malloc/free), les pointeurs de
 * pointeurs, la récursivité sur les arbres et la libération de la mémoire.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

