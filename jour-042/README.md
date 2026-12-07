# Jour 042 — Calculatrice en ligne de commande (4 opérations + priorités simples)

**Langue :** Java

## Le problème
Évaluer une expression comme « 2 + 3 * (4 - 1) / 2 » en respectant la priorité des opérateurs et les parenthèses, comme le fait une vraie calculatrice.

## La solution
Un analyseur à descente récursive. La grammaire a trois niveaux : expression = terme (+|- terme)* ; terme = facteur (*|/|% facteur)* ; facteur = nombre | -facteur | ( expression ). Chaque niveau est une méthode, ce qui encode naturellement la priorité.

## Ce qu'on apprend
L'analyse syntaxique, la récursivité mutuelle, la gestion d'erreurs précises (position de l'erreur) et la division par zéro.

## Lancer
```bash
javac Main.java
java Main
```

