from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
INPUT_FILE = DATA_DIR / "REFOLDDB.tsv"
OUTPUT_FILE = DATA_DIR / "REFOLDdb_CLEAN.csv"  # Save to data/ not root

file_path = INPUT_FILE

# A. Chargement du fichier avec le bon séparateur
df = pd.read_csv(file_path, sep='\t', encoding='utf-8')

# --- Étape B : Création de Fonction (Feature Engineering) ---
# Calculer la longueur de la protéine à partir de la séquence d'acides aminés (aaseq)
df['protein_length'] = df['aaseq'].astype(str).str.len()

# --- Étape C : Binarisation (t/f à 1/0) ---
# Identifier toutes les colonnes binaires (Méthodes et Validations)
binary_cols = [
    'dilution', 'dialysis', 'column_filtration', 'column_binding', 
    'high_pressure', 'other_method', 'activity', 'solubility', 
    'non_aggregability', 'circular_dichroism', 'fluorescence_tryptophan', 
    'nuclear_magnetic_resonance', 'crystallization', 'structure_determination'
]

# Remplacer 't' par 1, 'f' par 0, et les NaT par 0 (ou NaN si préférable, mais 0 est courant ici)
for col in binary_cols:
    df[col] = df[col].astype(str).str.lower().map({'t': 1, 'f': 0, 'nan': 0, '': 0})
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int) # S'assurer que c'est un entier

# --- Étape D : Gestion des Valeurs Manquantes Numériques ---
# Convertir ph et temperature en numérique (certaines valeurs peuvent être manquantes ou invalides)
df['ph'] = pd.to_numeric(df['ph'], errors='coerce')
df['temperature'] = pd.to_numeric(df['temperature'], errors='coerce')

# Stratégie d'Imputation : Remplacer les valeurs manquantes par la moyenne (ou la médiane)
# La médiane est souvent plus robuste aux valeurs extrêmes.
df['ph'].fillna(df['ph'].median(), inplace=True)
df['temperature'].fillna(df['temperature'].median(), inplace=True)
df['protein_length'].fillna(df['protein_length'].median(), inplace=True)

# --- Résultat Final ---
print("Aperçu des colonnes clés après nettoyage :")
print(df[['ph', 'temperature', 'protein_length', 'dilution', 'activity']].head())
print("\nStatistiques d'activité (Variable Réponse) :")
print(df['activity'].value_counts())

# Code pour sauvegarder la base de données nettoyée (à exécuter APRÈS le nettoyage)
df.to_csv(OUTPUT_FILE, index=False, sep=';')
print(f"Base de données nettoyée sauvegardée sous '{OUTPUT_FILE}'")