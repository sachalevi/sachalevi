# Feux de forêt dans l’Aude

[Lire l’article](../Aude.pdf) · [Données quotidiennes](jours.csv) · [Programme R](analyse.R)

Étude indépendante inspirée du [défi NASA Space Apps 2026](https://www.spaceappschallenge.org/2026/challenges/modis-and-viirs-hot-spots/). Les mesures décrivent des points chauds, sans fonction d’alerte.

Sur les 1 679 dates retenues, les séries sont d’accord 1 505 fois. Cependant, seules 43 des 217 dates où un point chaud est observé figurent dans les deux séries. L’accord apparent tient surtout aux 1 462 journées sans détection. La comparaison porte sur des dates dans un département entier. Deux points le même jour peuvent correspondre à des feux différents.

## Explorer

Ouvrir le fichier index.html situé dans le dossier parent dans un navigateur. Les observations et le PDF sont intégrés. Comparer les 5 et 6 août 2025, puis modifier le seuil dans l’onglet Score météo. Dans Accord des capteurs, cliquer sur un été pour afficher son tableau.

Dans **Trois vérifications**, décaler le début des journées de 0 à 6 h UTC. Comparer les scores exacts 2 et 3 dans chaque département, puis regarder quelles dates chaque méthode écarte dans l’Aude. Voir les pages 13 à 15 de l’article.

Avec les données fournies, lancer `Rscript complements.R` pour retrouver ces trois tableaux. Le fichier fenetres.csv contient les pixels par fenêtre de 24 h. territoires.csv contient les mesures départementales et horaires.csv les relevés à 11 h UTC deux jours avant la date cible. Le script produit scores.csv et comparaison.csv. Les ex æquo sont conservés.

## Refaire les calculs

Depuis le dossier sources, exécuter `Rscript analyse.R` ou ouvrir le script dans RStudio avec le dossier du projet comme répertoire de travail. R de base suffit. Les données quotidiennes sont fournies. Les températures sont en degrés Celsius, la pluie en mm et le vent en m/s. VIIRS et MODIS comptent les pixels de type 0 toutes confiances, VIIRS_filtre seulement les confiances nominale et élevée. Les fenêtres météo se terminent deux jours avant la date UTC des pixels.

Pour repartir des fichiers publics sous Bash avec curl, Python 3, R et pdfLaTeX, utiliser les commandes ci-dessous. Les archives peuvent évoluer. Comparer les empreintes avec celles de l’extraction initiale. En cas de changement, vérifier les tableaux rédigés dans le texte avant toute rediffusion.

```sh
bash fetch.sh
bash telecharger.sh
sha256sum -c sources.sha256
python -m pip install numpy pandas matplotlib
python prepare.py
python verifier.py
Rscript analyse.R
python extra.py
Rscript complements.R
python figures.py
pdflatex Aude.tex
pdflatex Aude.tex
python construire.py
```

Le champ confidence de pixels.csv conserve les codes de la NASA. Les coordonnées sont en degrés décimaux. Le contour simplifié et les positions des stations servent à la visualisation. Les sources et limites sont détaillées dans Aude.pdf. Les fichiers sources LaTeX et le dossier fig doivent rester ensemble.

## Crédits

Météo-France, données climatologiques quotidiennes des départements 11, 34 et 66 et horaires de l’Aude. Grégoire David, France GeoJSON. We acknowledge the use of data and imagery from NASA’s Fire Information for Resource Management System (FIRMS), part of NASA’s Earth Observing System Data and Information System (EOSDIS).

Le sujet et les objectifs ont été proposés par le porteur du projet. ChatGPT a conçu la méthode, écrit et exécuté les scripts, construit l’application et rédigé le rapport. Une vérification indépendante reste à faire.

## Contrôle des lacunes

Les 29 dates de lacunes.csv figurent dans la colonne Standard Data du [registre FIRMS](https://firms.modaps.eosdis.nasa.gov/api/missing_data/) pour Suomi NPP. La copie du registre utilisée est conservée dans missing.json. Ne pas traiter les zéros à ces dates comme de véritables observations. L’application marque ces dates et ajoute le champ exclu à son export.

verifier.py recalcule les fenêtres météo et le filtrage géographique par une seconde méthode. Ses comparaisons de découpages horaires et ses tableaux bruts portent sur le calendrier avant retrait. Pour les résultats définitifs utiliser analyse.R.
