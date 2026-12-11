# vehicules-electriques-france
Analyse de la part des voitures électriques et hydrogène en France, 2019-2024

# Part des voitures électriques et hydrogène en France (2019-2024)

## Objectif
Analyser l'évolution de la part des voitures particulières (VP) électriques et hydrogène dans les immatriculations en France, au niveau national puis régional, avec un focus sur la Normandie.

## Données
- Source : data.gouv.fr, jeu de données sur les véhicules électriques et hydrogène dans les immatriculations. Lien : https://www.data.gouv.fr/datasets/part-de-marche-des-vehicules-electriques-dans-les-immatriculations-annuelles-1?resource_id=a669fe08-37f9-45d2-8761-95f134c8645a
- 742 lignes, 8 colonnes, de 2019 à 2024, 18 régions, 7 types de véhicules, une mesure par an.
- Aucune valeur manquante ni doublon.
- Colonnes principales : `numerateur` (véhicules électriques et hydrogène), `denominateur` (total des immatriculations), `valeur` (part en %, soit numérateur / dénominateur × 100).
- Les ordres de grandeur (environ 1,7 à 2,3 millions par an au niveau national) correspondent à des immatriculations annuelles de voitures particulières.

## Méthode
1. Exploration et vérification de la qualité des données avec pandas.
2. Filtre sur les voitures particulières (VP).
3. Part calculée avec la somme des numérateurs divisée par la somme des dénominateurs, et non la moyenne des pourcentages, pour éviter les biais liés aux petites régions.
4. Visualisation avec matplotlib.

## Résultats

### 1. Évolution nationale
La part des VP électriques et hydrogène passe de 1,9 % en 2019 à 16,8 % en 2024, soit environ neuf fois plus. Entre 2019 et 2020, le marché total baisse (2,26 M à 1,69 M) alors que les immatriculations électriques plus que doublent. Entre 2023 et 2024, la croissance ralentit : la part gagne seulement 0,1 point et le nombre de VP électriques immatriculées baisse légèrement (303 801 à 295 468).

![Évolution nationale](evolution_part_nationale.png)

### 2. Comparaison par région en 2024
La part varie de 8,9 % en Corse à 20,9 % en Provence-Alpes-Côte d'Azur. Hors Corse, les Hauts-de-France (13,1 %) et la Normandie (13,4 %) sont les plus bas, et la moyenne nationale est de 16,8 %.

![Part par région en 2024](part_vp_par_region_2024.png)

### 3. Focus Normandie
La Normandie suit la tendance nationale mais reste en dessous chaque année. L'écart passe de 0,7 point en 2019 à 3,5 points en 2024. En 2024, ses immatriculations électriques baissent d'environ 20 % (17 297 à 13 858), contre environ 3 % au niveau national.

![Normandie et France](normandie_vs_france.png)

## Limites
- Les données montrent où la part est plus faible, pas pourquoi : aucune cause n'est testée ici.
- Une seule mesure par an, donc pas d'analyse mensuelle ou saisonnière.
- L'outre-mer a de petits volumes, donc des pourcentages peu fiables, et il est exclu du graphique régional.
- La Corse a aussi un volume faible (environ 28 700 immatriculations) : son pourcentage est à lire avec prudence.

## Structure du dépôt
- `analyse_donnees.py` : le code de l'analyse
- `part-de-marche-des-vehicules-electriques-dans-les-immatriculations-annuelles-region.csv` : les données
- `evolution_part_nationale.png`, `part_vp_par_region_2024.png`, `normandie_vs_france.png` : les graphiques

## Reproduire l'analyse
1. Installer les bibliothèques : `pip install pandas matplotlib`
2. Placer le fichier CSV dans le même dossier que le script.
3. Lancer le script : il génère les trois graphiques.

## Pistes d'amélioration
- Ajouter une analyse des autres types de véhicules (utilitaires, bus).
- Croiser avec d'autres sources (par exemple le nombre de bornes de recharge par région) pour tester des explications.
- Tester un petit modèle de prévision de la part pour les prochaines années.

## Outils
Python, pandas, matplotlib.

## Auteur
Jores MBEUNKE NGONJI, étudiant ingénieur à l'ESIGELEC, en recherche d'alternance en data et IA pour septembre 2027.
