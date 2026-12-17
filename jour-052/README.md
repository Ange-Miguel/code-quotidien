# Jour 052 — Gestion de stock d'une boutique (ajout, vente, alerte rupture)

**Langue :** C

## Le problème
Une boutique perd des ventes quand un produit populaire est en rupture, et immobilise de l'argent dans des produits qui ne partent pas.

## La solution
Chaque produit a un stock, un seuil d'alerte et un prix. Les opérations (réception, vente) sont des fonctions qui vérifient les règles (pas de vente au-delà du stock). On calcule la valeur du stock et la liste des produits à recommander, avec une quantité suggérée.

## Ce qu'on apprend
Les tableaux de structures, les fonctions qui renvoient un code d'erreur, la recherche par référence et les rapports de synthèse.

## Lancer
```bash
gcc -Wall -Wextra -o stock stock.c -lm
./stock
```

