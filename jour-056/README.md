# Jour 056 — Export d'un rapport de ventes en CSV

**Langue :** Python

## Le problème
Le comptable, l'associé ou l'investisseur veut un fichier qu'il peut ouvrir dans Excel ou Google Sheets : ventes par produit et par semaine, avec totaux et évolution.

## La solution
À partir d'une liste de ventes, on construit un tableau croisé (produits en lignes, semaines en colonnes), on ajoute les totaux et la variation entre la première et la dernière semaine, puis on écrit le CSV avec le séparateur « ; » et l'encodage UTF-8 avec BOM, pour qu'Excel en français l'ouvre correctement avec les accents.

## Ce qu'on apprend
Le module csv (DictWriter), isocalendar pour les semaines, le tableau croisé et les détails pratiques d'encodage des fichiers.

## Lancer
```bash
python3 rapport_csv.py
```

