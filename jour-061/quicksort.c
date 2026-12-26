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

