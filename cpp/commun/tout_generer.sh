#!/bin/bash
# Régénère les CPP restaurant et parking (Google Play et App Store), dans l'ordre.
set -e
cd "$(dirname "$0")/.."
for c in restaurant parking; do (cd $c && python3 scripts/generer.py && node scripts/capturer.mjs); python3 commun/android.py $c >/dev/null; python3 commun/accueil_phrase.py nettoyer $c; done
python3 commun/accueil_android.py restaurant assets/photos/accueil-propre-restaurant.png carte-restaurants.png 767 1521 640 11.0
python3 commun/accueil_android.py parking assets/photos/accueil-propre-parking.png carte-parkings.png 545 1414 790 6.4
python3 commun/accueil_apple.py restaurant assets/photos/accueil-propre-restaurant.png 220
python3 commun/accueil_apple.py parking assets/photos/accueil-propre-parking.png 140
for c in restaurant parking; do python3 commun/accueil_phrase.py phrase $c; done
