/*
 * Jour 046 — Planning de révision réparti sur N jours
 *
 * Problème : à l'approche des examens, on a plusieurs matières de difficultés
 * différentes et un nombre limité de jours. Comment répartir les heures sans
 * oublier de matière ni surcharger une journée ?
 * Solution : chaque matière reçoit un nombre d'heures proportionnel à son
 * coefficient × sa difficulté. On distribue ensuite les heures jour par jour
 * en donnant toujours la prochaine heure à la matière qui a le plus grand
 * « reste à faire » (méthode du plus fort reste), avec un maximum d'heures
 * par jour et sans mettre deux fois de suite la même matière si possible.
 * On apprend : la répartition proportionnelle, les algorithmes gloutons, les
 * tableaux à deux dimensions et l'affichage d'un emploi du temps.
 */
#include <stdio.h>
#include <stdlib.h>

#define MAX_MATIERES 8
#define MAX_JOURS 30

typedef struct {
    const char *nom;
    int coef, difficulte;    /* difficulté de 1 (facile) à 3 (dur) */
    double quota, fait;
} Matiere;

