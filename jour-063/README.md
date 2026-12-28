# Jour 063 — Table de hachage : dictionnaire français → anglais

**Langue :** Java

## Le problème
Comment un dictionnaire, un cache ou un annuaire retrouve-t-il un mot parmi des millions en temps quasi constant ? Grâce aux tables de hachage, qu'on utilise tous les jours avec HashMap sans les connaître.

## La solution
On écrit notre propre table de hachage : une fonction de hachage (polynomiale, comme String.hashCode) transforme le mot en indice de case ; les collisions sont gérées par chaînage (liste dans chaque case) ; quand le taux de remplissage dépasse 0,75, on double la taille et on redistribue.

## Ce qu'on apprend
Le hachage, les collisions, le facteur de charge, le redimensionnement et les classes génériques en Java.

## Lancer
```bash
javac Main.java
java Main
```

