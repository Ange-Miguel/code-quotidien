# Jour 057 — Pile (stack) : vérifier l'équilibre des parenthèses d'une formule

**Langue :** Java

## Le problème
Une formule de tableur, une expression mathématique ou un code source avec une parenthèse, un crochet ou une accolade mal fermé ne fonctionne pas, et l'erreur est difficile à repérer à l'œil.

## La solution
On parcourt le texte ; chaque symbole ouvrant est empilé avec sa position ; chaque symbole fermant doit correspondre au sommet de la pile. À la fin, la pile doit être vide. On indique précisément la position et le type de l'erreur, en ignorant ce qui est entre guillemets.

