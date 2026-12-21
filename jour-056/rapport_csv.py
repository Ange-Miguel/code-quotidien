"""Jour 056 — Export d'un rapport de ventes en CSV

Problème : le comptable, l'associé ou l'investisseur veut un fichier qu'il
peut ouvrir dans Excel ou Google Sheets : ventes par produit et par semaine,
avec totaux et évolution.
Solution : à partir d'une liste de ventes, on construit un tableau croisé
(produits en lignes, semaines en colonnes), on ajoute les totaux et la
variation entre la première et la dernière semaine, puis on écrit le CSV avec
le séparateur « ; » et l'encodage UTF-8 avec BOM, pour qu'Excel en français
l'ouvre correctement avec les accents.
On apprend : le module csv (DictWriter), isocalendar pour les semaines, le
tableau croisé et les détails pratiques d'encodage des fichiers.
"""
import csv
import os
import sys
import tempfile
from collections import defaultdict
from datetime import date, timedelta
import random

