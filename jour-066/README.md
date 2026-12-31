# Jour 066 — Système de réservation de places de bus

**Langue :** Java

## Le problème
Une compagnie de transport Cotonou–Parakou vend des places sur papier ; des places sont vendues deux fois et on ne sait pas combien il en reste par trajet.

## La solution
Chaque voyage a un plan de sièges (4 par rangée, couloir au milieu). On peut réserver un siège précis ou le premier libre (fenêtre de préférence), annuler, et afficher le plan. Chaque réservation reçoit un code unique. Les méthodes sont synchronisées pour éviter les doubles ventes si plusieurs guichets réservent en même temps.

## Ce qu'on apprend
Les tableaux à deux dimensions, les Optional, la génération de codes, la synchronisation des accès concurrents et l'affichage d'un plan.

## Lancer
```bash
javac Main.java
java Main
```

