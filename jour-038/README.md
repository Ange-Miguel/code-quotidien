# Jour 038 — Suite de Fibonacci et croissance d'une population

**Langue :** Python

## Le problème
Comment évolue une population qui se reproduit (le célèbre problème des lapins de Fibonacci), et pourquoi certaines méthodes de calcul deviennent inutilisables quand n grandit ?

## La solution
On compare trois façons de calculer F(n) : récursive naïve (exponentielle), récursive avec mémoïsation, et itérative. On mesure le nombre d'appels et le temps. On montre que F(n+1)/F(n) tend vers le nombre d'or, puis on simule un élevage de poulets avec un taux de mortalité.

## Ce qu'on apprend
La récursivité, la mémoïsation (functools.lru_cache), la complexité exponentielle contre linéaire et la convergence d'une suite.

## Lancer
```bash
python3 fibonacci.py
```

