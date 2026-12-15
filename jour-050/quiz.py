"""Jour 050 — Quiz de culture générale à choix multiples avec score

Problème : réviser en s'amusant, ou animer une soirée, avec un quiz qui
mélange questions et réponses, compte les points et affiche un bilan.
Solution : les questions sont des données (liste de dictionnaires) séparées
du moteur du quiz. Les choix sont mélangés à chaque partie, la bonne réponse
est suivie par son texte et non sa position. Un mode démo fait jouer un
joueur simulé ; le mode --jouer interroge vraiment l'utilisateur.
On apprend : la séparation données / logique, random.shuffle avec une
graine, le calcul de score par catégorie et la validation d'une saisie.
"""
import random
import sys
from collections import defaultdict

