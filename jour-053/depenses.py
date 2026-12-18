"""Jour 053 — Journal des dépenses quotidiennes avec total mensuel

Problème : à la fin du mois, l'argent est parti sans qu'on sache où :
transport, nourriture, crédit téléphone, sorties… Noter ses dépenses ne sert à
rien si on ne les analyse pas.
Solution : les dépenses sont enregistrées dans un fichier CSV (date,
catégorie, montant, note). Le programme calcule le total par mois et par
catégorie, compare au budget fixé pour chaque catégorie et signale les
dépassements, avec un graphique en barres.
On apprend : le module csv, datetime, les regroupements avec defaultdict,
les fichiers temporaires et la présentation d'un rapport.
"""
import csv
import os
import sys
import tempfile
from collections import defaultdict
from datetime import date

BUDGET = {"transport": 15000, "nourriture": 40000, "téléphone": 5000, "sorties": 10000, "études": 10000}

