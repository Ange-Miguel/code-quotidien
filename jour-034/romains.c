/*
 * Jour 034 — Conversion de chiffres romains ↔ arabes
 *
 * Problème : les chiffres romains apparaissent encore sur les horloges, les
 * chapitres, les noms de rois (Béhanzin régnait au XIXe siècle) et les
 * événements (« IIIe édition »). Il faut savoir les lire et les écrire.
 * Solution : arabe → romain : algorithme glouton avec la table des valeurs
 * incluant les formes soustractives (CM, XC, IV…). Romain → arabe : on lit de
 * gauche à droite ; si un symbole est plus petit que le suivant, on le
 * soustrait. On valide en reconvertissant le résultat (aller-retour).
 * On apprend : les tableaux parallèles, l'algorithme glouton, la validation
 * par aller-retour et la gestion des entrées malformées (« IIII », « VX »).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

static const int VALEURS[] = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
static const char *SYMBOLES[] = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};

static void vers_romain(int n, char *sortie) {
    sortie[0] = '\0';
    for (int i = 0; i < 13; i++)
        while (n >= VALEURS[i]) {
            strcat(sortie, SYMBOLES[i]);
            n -= VALEURS[i];
        }
}

static int valeur(char c) {
    switch (toupper((unsigned char)c)) {
        case 'I': return 1;   case 'V': return 5;   case 'X': return 10;
        case 'L': return 50;  case 'C': return 100; case 'D': return 500;
        case 'M': return 1000; default: return 0;
    }
}

