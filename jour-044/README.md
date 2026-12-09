# Jour 044 — Calcul de surface et de peinture nécessaire pour une pièce

**Langue :** Python

## Le problème
Avant d'aller chez le quincaillier, il faut savoir combien de pots de peinture acheter. Trop peu oblige à revenir, trop coûte cher.

## La solution
Surface des murs = périmètre × hauteur, moins les ouvertures (portes, fenêtres), plus éventuellement le plafond. On multiplie par le nombre de couches, on divise par le rendement (m²/litre), on ajoute 10 % de marge, puis on choisit la combinaison de pots (15 L, 5 L, 1 L) la moins chère qui couvre le besoin.

## Ce qu'on apprend
La géométrie appliquée, les dataclasses, l'arrondi au supérieur et une recherche exhaustive de la meilleure combinaison d'achats.

## Lancer
```bash
python3 peinture.py
```

