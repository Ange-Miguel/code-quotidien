/*
 * Jour 040 — Simulateur de lancer de dés et statistiques
 *
 * Problème : au jeu de société, on se demande si « 7 sort vraiment plus
 * souvent » avec deux dés. Simuler des milliers de lancers permet de vérifier
 * la théorie des probabilités par l'expérience.
 * Solution : un générateur pseudo-aléatoire xorshift32 (rapide, reproductible
 * avec une graine) lance deux dés N fois. On compare la fréquence observée de
 * chaque somme (2 à 12) à la probabilité théorique (6 − |s − 7|)/36, avec un
 * histogramme et le test du khi-deux.
 * On apprend : les générateurs pseudo-aléatoires, la loi des grands nombres,
 * les tableaux de compteurs et le test du khi-deux.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static uint32_t etat = 2463534242u;

static uint32_t xorshift32(void) {
    etat ^= etat << 13;
    etat ^= etat >> 17;
    etat ^= etat << 5;
    return etat;
}

/* Dé équilibré : rejet pour éviter le biais du modulo. */
static int de6(void) {
    uint32_t x;
    do { x = xorshift32(); } while (x >= 4294967292u);  /* 4294967292 est multiple de 6 */
    return (int)(x % 6) + 1;
}

