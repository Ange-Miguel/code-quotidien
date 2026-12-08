/*
 * Jour 043 — Conversion d'unités de longueur, masse et volume
 *
 * Problème : un fournisseur chinois donne des pouces et des livres, une recette
 * étrangère des onces et des tasses, un chantier des pieds. Il faut convertir
 * sans se tromper de catégorie (on ne convertit pas des kg en litres !).
 * Solution : chaque unité est décrite par sa catégorie et son facteur vers
 * l'unité de base (mètre, kilogramme, litre). Convertir = multiplier par le
 * facteur de départ puis diviser par celui d'arrivée. Une table unique
 * remplace des dizaines de formules.
 * On apprend : les tables de données plutôt que du code répété, la recherche
 * dans un tableau de structures, strcmp et la vérification de cohérence.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef enum { LONGUEUR, MASSE, VOLUME } Categorie;
static const char *CATEGORIES[] = {"longueur", "masse", "volume"};

typedef struct {
    const char *symbole;
    const char *nom;
    Categorie categorie;
    double vers_base;   /* combien d'unités de base dans 1 unité */
} Unite;

