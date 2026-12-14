/*
 * Jour 049 — Compteur de fréquence des lettres d'un texte
 *
 * Problème : quelles lettres reviennent le plus dans un texte français ? C'est
 * la base de l'analyse de fréquences qui permet de casser les chiffrements
 * simples (voir le jour 014) et de comprendre la compression de données.
 * Solution : on lit le texte depuis un fichier (ou un texte d'exemple), on
 * compte les 26 lettres dans un tableau indexé par c − 'a' (les lettres
 * accentuées UTF-8 courantes sont ramenées à leur base), puis on trie par
 * fréquence et on affiche un histogramme.
 * On apprend : la lecture de fichier caractère par caractère avec fgetc, les
 * tableaux de compteurs indexés, le tri d'indices et l'histogramme texte.
 */
#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>

static const char *EXEMPLE =
    "Le Bénin est un pays d'Afrique de l'Ouest. Sa capitale officielle est Porto-Novo, "
    "mais Cotonou est la plus grande ville et le centre économique. Abomey-Calavi accueille "
    "la principale université du pays, où des milliers d'étudiants apprennent chaque année "
    "l'informatique, l'électronique et les systèmes embarqués.";

