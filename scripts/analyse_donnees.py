
# ==========================================
# PROJET : IMMATRICULATIONS ELECTRIQUES
# Objectif : analyser les immatriculations
# de voitures électriques en France
# ==========================================

# 1. Importation des bibliothèques

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Présentation du projet

print("======================================")
print("ANALYSE DES IMMATRICULATIONS ELECTRIQUES")
print("======================================")

print("Environnement Python opérationnel !")
print("Pandas :", pd.__version__)
print("NumPy :", np.__version__)

print("======================================")
print("Début de notre analyse de données")

# ==========================================
# 1. IMPORTATION DES DONNÉES
# ==========================================

fichier = "../data/raw/part-de-marche-des-vehicules-electriques-dans-les-immatriculations-annuelles-region.csv"

donnees = pd.read_csv(fichier)

# Afficher les 5 premières lignes
print(donnees.head())

# ==========================================
# 2. EXPLORATION DES DONNÉES
# ==========================================

# Afficher le nombre de lignes et de colonnes
print("Dimensions du tableau :")
print(donnees.shape)

# Afficher les noms des colonnes
print("Noms des colonnes :")
print(donnees.columns)

# Afficher les informations générales
print("Informations générales :")
donnees.info()

# Afficher les statistiques descriptives
print("Statistiques descriptives :")
print(donnees.describe())

# ==========================================
# 3. VÉRIFICATION DE LA QUALITÉ DES DONNÉES
# ==========================================

# Rechercher les valeurs manquantes
print("Valeurs manquantes par colonne :")
print(donnees.isnull().sum())

# Rechercher les lignes en double
print("Nombre de lignes en double :")
print(donnees.duplicated().sum())

# Vérifier les types de données
print("Types de données :")
print(donnees.dtypes)

# 3. VÉRIFICATION DE LA QUALITÉ DES DONNÉES

print("Valeurs manquantes par colonne :")
print(donnees.isnull().sum())

print("Nombre de lignes en double :")
print(donnees.duplicated().sum())

print("Types de données :")
print(donnees.dtypes)

# Convertir la date en vrai format date
donnees["date_mesure"] = pd.to_datetime(donnees["date_mesure"])

print("Carburants :", donnees["carburant"].unique())
print("Types de véhicules :", donnees["type_vehicule"].unique())
print("Nombre de régions :", donnees["libelle_region"].nunique())
print("Période :", donnees["date_mesure"].min(), "->", donnees["date_mesure"].max())
print(donnees.head())


import matplotlib.pyplot as plt

# Garder uniquement les voitures particulières
vp = donnees[donnees["type_vehicule"] == "VP"].copy()
vp["annee"] = vp["date_mesure"].dt.year
print(vp.shape)

# Part nationale par année (somme des numérateurs / somme des dénominateurs)
nat = vp.groupby("annee")[["numerateur", "denominateur"]].sum()
nat["part_pct"] = nat["numerateur"] / nat["denominateur"] * 100
print(nat)

# Graphique
plt.figure(figsize=(8, 5))
plt.plot(nat.index, nat["part_pct"], marker="o")
plt.title("Part des véhicules électriques et hydrogène parmi les VP en France")
plt.xlabel("Année")
plt.ylabel("Part (%)")
plt.grid(True)
plt.show()

# Part par région en 2024
vp_2024 = vp[vp["annee"] == 2024]
reg = vp_2024.groupby("libelle_region")[["numerateur", "denominateur"]].sum()
reg["part_pct"] = reg["numerateur"] / reg["denominateur"] * 100
reg = reg.sort_values("part_pct")
print(reg)

plt.figure(figsize=(9, 7))
plt.barh(reg.index, reg["part_pct"])
plt.title("Part des VP électriques et hydrogène par région en 2024")
plt.xlabel("Part (%)")
plt.tight_layout()
plt.show()
outre_mer = ["Mayotte", "Guyane", "Martinique", "Guadeloupe", "La Réunion"]
reg_metro = reg[~reg.index.isin(outre_mer)]

couleurs = ["tab:red" if r == "Normandie" else "tab:blue" for r in reg_metro.index]

plt.figure(figsize=(9, 6))
plt.barh(reg_metro.index, reg_metro["part_pct"], color=couleurs)
plt.axvline(16.84, color="gray", linestyle="--", label="Moyenne nationale (16,8 %)")
plt.title("Part des VP électriques et hydrogène par région en 2024 (métropole)")
plt.xlabel("Part (%)")
plt.legend()
plt.tight_layout()
plt.savefig("part_vp_par_region_2024.png", dpi=150)
plt.show()

plt.title("Part des VP électriques et hydrogène parmi les VP en France")
plt.savefig("evolution_part_nationale.png", dpi=150)   # d'abord on enregistre
plt.show()

import os
print(os.getcwd())

plt.savefig("evolution_part_nationale.png", dpi=150)
plt.show()

plt.savefig("part_vp_par_region_2024.png", dpi=150)
plt.show()

norm = vp[vp["libelle_region"] == "Normandie"].groupby("annee")[["numerateur", "denominateur"]].sum()
norm["part_pct"] = norm["numerateur"] / norm["denominateur"] * 100
print(norm)

plt.figure(figsize=(8, 5))
plt.plot(nat.index, nat["part_pct"], marker="o", label="France")
plt.plot(norm.index, norm["part_pct"], marker="o", label="Normandie")
plt.title("Part des VP électriques et hydrogène : Normandie et France")
plt.xlabel("Année")
plt.ylabel("Part (%)")
plt.legend()
plt.grid(True)
plt.savefig("normandie_vs_france.png", dpi=150)
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(nat.index, nat["part_pct"], marker="o")
plt.title("Part des VP électriques et hydrogène en France")
plt.xlabel("Année")
plt.ylabel("Part (%)")
plt.grid(True)
plt.savefig("evolution_part_nationale.png", dpi=150)   # 1. on enregistre
plt.show()

outre_mer = ["Mayotte", "Guyane", "Martinique", "Guadeloupe", "La Réunion"]
reg_metro = reg[~reg.index.isin(outre_mer)]

couleurs = ["tab:red" if r == "Normandie" else "tab:blue" for r in reg_metro.index]

plt.figure(figsize=(9, 6))
plt.barh(reg_metro.index, reg_metro["part_pct"], color=couleurs)
plt.axvline(16.84, color="gray", linestyle="--", label="Moyenne nationale (16,8 %)")
plt.title("Part des VP électriques et hydrogène par région en 2024 (métropole)")
plt.xlabel("Part (%)")
plt.legend()
plt.tight_layout()
plt.savefig("part_vp_par_region_2024.png", dpi=150)   # avant show()
plt.show()
