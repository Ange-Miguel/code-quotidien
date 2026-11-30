"""Jour 035 — Nombre en lettres en français (pour chèques et factures)

Problème : sur un chèque, une facture ou un contrat, le montant doit être
écrit en toutes lettres (« deux cent cinquante mille francs CFA »). Les règles
du français sont piégeuses : soixante-dix, quatre-vingts, cent/cents, et-un…
Solution : on découpe le nombre en tranches de trois chiffres (unités,
milliers, millions, milliards). Chaque tranche est écrite par une fonction
dédiée qui applique les règles d'accord : « quatre-vingts » et « deux cents »
prennent un s seulement en fin de nombre, « mille » est invariable, « million »
et « milliard » prennent un s au pluriel. Orthographe traditionnelle.
On apprend : la décomposition récursive d'un problème, les cas particuliers
d'une langue et les tests par exemples connus.
"""
import sys

UNITES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix",
          "onze", "douze", "treize", "quatorze", "quinze", "seize", "dix-sept", "dix-huit", "dix-neuf"]
DIZAINES = ["", "", "vingt", "trente", "quarante", "cinquante", "soixante", "soixante", "quatre-vingt",
            "quatre-vingt"]


def moins_de_cent(n: int, final: bool) -> str:
    if n < 20:
        return UNITES[n]
    d, u = divmod(n, 10)
    if d in (7, 9):                       # soixante-dix…, quatre-vingt-dix…
        u += 10
    base = DIZAINES[d]
    if u == 0:
        return base + ("s" if d == 8 and final else "")
    if u in (1, 11) and d != 8 and d != 9:
        return f"{base} et {UNITES[u]}"
    return f"{base}-{UNITES[u]}"

