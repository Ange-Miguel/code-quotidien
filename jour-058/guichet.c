/*
 * Jour 058 — File d'attente (queue) : simulation d'un guichet de banque
 *
 * Problème : une agence de banque ou de mobile money se demande combien de
 * guichets ouvrir pour que les clients n'attendent pas trop, sans payer des
 * agents inutiles.
 * Solution : on simule minute par minute l'arrivée aléatoire des clients
 * (probabilité par minute) dans une file FIFO implémentée par un tableau
 * circulaire. Chaque guichet libre prend le client en tête de file. On mesure
 * l'attente moyenne et maximale et la longueur de file, pour 1, 2 et 3
 * guichets.
 * On apprend : la file circulaire (enfiler/défiler en O(1)), la simulation à
 * événements discrets et l'interprétation de résultats de simulation.
 */
#include <stdio.h>
#include <stdlib.h>

#define CAPACITE 512

typedef struct {
    int arrivees[CAPACITE];
    int tete, queue, taille;
} File;

static int enfiler(File *f, int minute) {
    if (f->taille == CAPACITE) return 0;
    f->arrivees[f->queue] = minute;
    f->queue = (f->queue + 1) % CAPACITE;
    f->taille++;
    return 1;
}

static int defiler(File *f) {
    int v = f->arrivees[f->tete];
    f->tete = (f->tete + 1) % CAPACITE;
    f->taille--;
    return v;
}

static unsigned long graine;
static double hasard(void) {   /* uniforme dans [0, 1[ */
    graine = graine * 6364136223846793005UL + 1442695040888963407UL;
    return (double)(graine >> 11) / 9007199254740992.0;
}

