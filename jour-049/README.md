# Jour 049 — Compteur de fréquence des lettres d'un texte

**Langue :** C

## Le problème
Quelles lettres reviennent le plus dans un texte français ? C'est la base de l'analyse de fréquences qui permet de casser les chiffrements simples (voir le jour 014) et de comprendre la compression de données.

## La solution
On lit le texte depuis un fichier (ou un texte d'exemple), on compte les 26 lettres dans un tableau indexé par c − 'a' (les lettres accentuées UTF-8 courantes sont ramenées à leur base), puis on trie par fréquence et on affiche un histogramme.

## Ce qu'on apprend
La lecture de fichier caractère par caractère avec fgetc, les tableaux de compteurs indexés, le tri d'indices et l'histogramme texte.

## Lancer
```bash
gcc -Wall -Wextra -o frequences frequences.c -lm
./frequences
```

