# Jour 054 — Gestionnaire de tâches (to-do) avec priorités, sauvegardé en fichier

**Langue :** Java

## Le problème
Entre les cours, les projets freelance et les commandes, on oublie des tâches importantes et on traite d'abord les plus faciles.

## La solution
Chaque tâche a une priorité (HAUTE, MOYENNE, BASSE) et une échéance. Une PriorityQueue les ordonne : d'abord la priorité, puis la date la plus proche. Les tâches sont enregistrées dans un fichier texte et les tâches en retard sont signalées.

## Ce qu'on apprend
PriorityQueue et Comparator composés, les enums, LocalDate et la sérialisation simple d'objets dans un fichier.

## Lancer
```bash
javac Main.java
java Main
```

