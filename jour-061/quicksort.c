/*
 * Jour 061 — Tri rapide (quicksort) sur des prix de produits
 *
 * Problème : trier des milliers de prix (catalogue, comparateur) avec un tri
 * en O(n²) devient vite trop lent. Le tri rapide fait en moyenne O(n log n).
 * Solution : on choisit un pivot (médiane de trois pour éviter le pire cas sur
 * des données déjà triées), on partitionne le tableau (schéma de Hoare) en
 * plus petits / plus grands que le pivot, puis on trie récursivement chaque
 * partie, en récursant d'abord sur la plus petite pour limiter la pile. On
 * compare le temps avec le qsort de la bibliothèque standard.
 * On apprend : la stratégie « diviser pour régner », la partition de Hoare,
 * le choix du pivot, la profondeur de récursion et la mesure de temps.
 */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static void echanger(long *a, long *b) { long t = *a; *a = *b; *b = t; }

static long mediane_de_trois(long *t, long g, long d) {
    long m = g + (d - g) / 2;
    if (t[m] < t[g]) echanger(&t[m], &t[g]);
    if (t[d] < t[g]) echanger(&t[d], &t[g]);
    if (t[d] < t[m]) echanger(&t[d], &t[m]);
    return t[m];
}

