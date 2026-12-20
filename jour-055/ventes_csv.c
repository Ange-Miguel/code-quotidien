/*
 * Jour 055 — Lecture d'un fichier CSV de ventes et total par produit
 *
 * Problème : une caisse ou une feuille de calcul exporte les ventes en CSV
 * (date;produit;quantité;prix). On veut le chiffre d'affaires par produit sans
 * ouvrir un tableur, par exemple sur une petite carte embarquée.
 * Solution : on lit le fichier ligne par ligne avec fgets, on découpe chaque
 * ligne avec strtok_r, on valide les champs numériques et on cumule dans une
 * table de produits. Les lignes invalides sont signalées avec leur numéro au
 * lieu de faire planter le programme. En démo, un fichier temporaire est créé.
 * On apprend : fgets, strtok_r, strtol avec contrôle d'erreur, tmpfile et
 * l'agrégation de données.
 */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_PRODUITS 64

typedef struct { char nom[48]; long quantite; long montant; } Total;

static Total totaux[MAX_PRODUITS];
static int nb;

static Total *total_pour(const char *nom) {
    for (int i = 0; i < nb; i++) if (strcmp(totaux[i].nom, nom) == 0) return &totaux[i];
    if (nb == MAX_PRODUITS) return NULL;
    snprintf(totaux[nb].nom, sizeof totaux[nb].nom, "%s", nom);
    return &totaux[nb++];
}

static int lire_entier(const char *s, long *v) {
    char *fin;
    if (!s) return 0;
    *v = strtol(s, &fin, 10);
    return *fin == '\0' || *fin == '\n' || *fin == '\r';
}

