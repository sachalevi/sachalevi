# Feux de végétation et satellites dans l’Aude

[Lire l’étude (PDF, 18 pages)](Aude.pdf) · [Télécharger l’application](https://raw.githubusercontent.com/sachalevi/sachalevi/main/feux-aude/index.html) · [Consulter les données et le code](sources/)

Le 5 août 2025, jour du départ de l’incendie des Corbières, MODIS enregistre 76 points chauds dans l’Aude. VIIRS n’en relève aucun, puis en détecte 170 le lendemain à 2 h UTC. Dans quelle mesure le choix du satellite et le découpage des journées modifient-ils le calendrier des détections ?

![Pixels relevés dans l’Aude par MODIS et VIIRS du 1er au 10 août 2025](sources/fig/dates.png)

## Résultats

De juin à septembre, entre 2012 et 2025, les deux instruments s’accordent sur 89,6 % des 1 679 journées étudiées. La plupart de ces accords correspondent à des journées sans signal. Parmi les 217 dates où au moins un instrument a détecté un point chaud, **43 sont communes aux deux séries**, soit 19,8 %.

Une seconde analyse rapproche les détections de VIIRS des températures, des précipitations et du vent mesurés les jours précédents. Seules six journées dans l’Aude répondent au critère retenu sur les trois étés de 2022 à 2024. Cet effectif ne permet pas de valider le score météorologique comme outil de prévision.

## Explorer et reproduire l’étude

Enregistrer [index.html](index.html) avec le bouton de téléchargement de GitHub, puis ouvrir le fichier dans un navigateur. L’application fonctionne hors ligne. Pour retrouver les observations des Corbières, comparer les 5 et 6 août 2025 dans la carte, puis décaler le début de la journée dans l’onglet *Trois vérifications*.

Les [instructions de reproduction](sources/README.md) accompagnent les [données quotidiennes](sources/jours.csv), les [calculs sous R](sources/analyse.R), les [analyses complémentaires](sources/complements.R) et le [document LaTeX](sources/Aude.tex).

## Sources et contributions

Étude indépendante inspirée du [sujet MODIS et VIIRS du NASA Space Apps Challenge 2026](https://www.spaceappschallenge.org/2026/challenges/modis-and-viirs-hot-spots/). Les observations proviennent de NASA FIRMS et de Météo-France. Les contours départementaux sont issus de France GeoJSON.

Le choix du sujet et des objectifs revient au porteur du projet. ChatGPT a élaboré la méthode, réalisé les traitements, développé le code et rédigé le rapport. Les références détaillées figurent à la page 17.
