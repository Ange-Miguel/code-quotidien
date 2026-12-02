#!/usr/bin/env python3
"""Décide si ce lancement doit publier, et attend l'heure exacte de publication.

GitHub déclenche les crons avec un retard imprévisible (souvent plusieurs heures).
Le workflow se réveille donc toutes les heures ; ce script :

- ne fait rien si le jour d'aujourd'hui (heure du Bénin) est déjà publié ;
- si l'heure de publication n'est pas encore passée et qu'elle est à moins de
  ATTENTE_MAX minutes, il dort jusqu'à l'heure exacte (à la seconde près),
  remet le dépôt à jour, puis autorise la publication ;
- si l'heure est trop lointaine, il s'arrête (un réveil plus proche prendra le relais) ;
- si l'heure est déjà passée (tous les réveils en retard), il publie tout de suite.

Sortie : écrit `publier=true|false` dans $GITHUB_OUTPUT.
"""
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(__file__))
from publier_jour import FUSEAU_BENIN, deja_publie_aujourdhui, sortie  # noqa: E402

HEURE = os.environ.get("HEURE_PUBLICATION", "08:50")          # heure du Bénin
ATTENTE_MAX = int(os.environ.get("ATTENTE_MAX_MINUTES", "330"))  # < 6 h (limite d'un job)
AVANCE_MAJ = 60  # secondes avant l'heure : on récupère le dépôt à jour


def maintenant() -> datetime:
    return datetime.now(FUSEAU_BENIN)


def mettre_a_jour() -> None:
    subprocess.run(["git", "fetch", "-q", "origin", "main"], check=True)
    subprocess.run(["git", "reset", "-q", "--hard", "origin/main"], check=True)
    subprocess.run(["git", "fetch", "-q", "--depth=1", "origin", "reserve"], check=True)


def dormir_jusqua(instant: datetime) -> None:
    while True:
        reste = (instant - maintenant()).total_seconds()
        if reste <= 0:
            return
        time.sleep(min(reste, 60))


def main() -> int:
    if os.environ.get("FORCER", "false") == "true":
        print("Publication forcée : pas d'attente.")
        sortie("publier", "true")
        return 0

    if deja_publie_aujourdhui():
        print("Le jour d'aujourd'hui est déjà publié : rien à faire.")
        sortie("publier", "false")
        return 0

    h, m = (int(x) for x in HEURE.split(":"))
    now = maintenant()
    cible = now.replace(hour=h, minute=m, second=0, microsecond=0)

    if now < cible:
        attente = cible - now
        if attente > timedelta(minutes=ATTENTE_MAX):
            print(f"Publication prévue à {cible:%H:%M} (dans {attente}) : trop tôt, un réveil suivant s'en chargera.")
            sortie("publier", "false")
            return 0
        print(f"Attente jusqu'à {cible:%Y-%m-%d %H:%M:%S %z} ({attente}).", flush=True)
        dormir_jusqua(cible - timedelta(seconds=AVANCE_MAJ))
        mettre_a_jour()
        if deja_publie_aujourdhui():
            print("Publié entre-temps par un autre lancement : rien à faire.")
            sortie("publier", "false")
            return 0
        dormir_jusqua(cible)
    else:
        print(f"Heure de publication ({HEURE}) dépassée et rien publié aujourd'hui : rattrapage immédiat.")
        mettre_a_jour()
        if deja_publie_aujourdhui():
            sortie("publier", "false")
            return 0

    print(f"Il est {maintenant():%H:%M:%S} au Bénin : publication.")
    sortie("publier", "true")
    return 0


if __name__ == "__main__":
    sys.exit(main())
