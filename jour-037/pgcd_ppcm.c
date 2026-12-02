/*
 * Jour 037 — PGCD et PPCM (partage équitable de lots)
 *
 * Problème : un grossiste a 84 savons et 120 bouteilles d'huile ; il veut faire
 * le plus grand nombre de lots identiques sans rien laisser. Deux bus partent
 * toutes les 12 et 18 minutes : quand repartent-ils ensemble ?
 * Solution : le premier problème est un PGCD (algorithme d'Euclide :
 * pgcd(a, b) = pgcd(b, a mod b)), le second un PPCM (a × b / pgcd). On
 * généralise à plusieurs nombres et on affiche les étapes d'Euclide.
 * On apprend : l'algorithme d'Euclide (récursif et itératif), le lien entre
 * PGCD et PPCM, et le risque de dépassement de capacité des entiers.
 */
#include <stdio.h>
#include <stdlib.h>

static long long pgcd(long long a, long long b) {
    while (b) {
        long long r = a % b;
        a = b;
        b = r;
    }
    return a;
}

static long long pgcd_etapes(long long a, long long b) {
    printf("  Euclide : ");
    while (b) {
        printf("pgcd(%lld, %lld) → ", a, b);
        long long r = a % b;
        a = b;
        b = r;
    }
    printf("%lld\n", a);
    return a;
}

static long long ppcm(long long a, long long b) {
    return a / pgcd(a, b) * b;   /* diviser d'abord limite le dépassement */
}

static void lots(long long a, const char *objet_a, long long b, const char *objet_b) {
    long long g = pgcd_etapes(a, b);
    printf("  %lld %s et %lld %s → %lld lots de %lld %s + %lld %s\n\n",
           a, objet_a, b, objet_b, g, a / g, objet_a, b / g, objet_b);
}

