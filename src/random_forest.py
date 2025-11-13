import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import numpy as np
from pathlib import Path
import joblib

# --- Configuration et Chargement ---
PROJECT_ROOT = Path(__file__).parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "REFOLDdb_CLEAN.csv"  # Read from data/

# new: ensure output dirs and paths
REPORTS_DIR = PROJECT_ROOT / "reports"
MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)

model_report_path = REPORTS_DIR / 'model_random_forest_report.md'
model_path = MODELS_DIR / 'random_forest.joblib'
target_variable = 'activity'

# Charger le fichier nettoyé
try:
    df = pd.read_csv(DATA_FILE, sep=';')
except FileNotFoundError:
    print(f"Erreur : Le fichier {DATA_FILE} n'a pas été trouvé. Veuillez vérifier le chemin d'accès.")
    exit()

# --- 1. Définition des Variables X (Explicatives) et Y (Cible) ---
# Les variables restent les mêmes
continuous_cols = ['ph', 'temperature', 'protein_length']
method_cols = [
    'dilution', 'dialysis', 'column_filtration', 'column_binding', 
    'high_pressure', 'other_method'
]
other_validation_cols = [
    'solubility', 'non_aggregability', 'circular_dichroism', 
    'fluorescence_tryptophan', 'nuclear_magnetic_resonance', 
    'crystallization', 'structure_determination'
]

X_cols = continuous_cols + method_cols + other_validation_cols
X = df[X_cols].copy() 
Y = df[target_variable]

# --- 2. Standardisation des Variables Numériques ---
# La standardisation est moins critique pour Random Forest, mais laissons-la pour la cohérence
scaler = StandardScaler()
X.loc[:, continuous_cols] = scaler.fit_transform(X[continuous_cols])

# --- 3. Séparation des Données (Train/Test Split) ---
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42, stratify=Y
)

# --- 4. Entraînement du Modèle Random Forest ---
# Nous utilisons 100 arbres (n_estimators) pour un bon équilibre performance/vitesse
model_rf = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')

# Utiliser 'class_weight='balanced' pour tenter d'améliorer le rappel de la classe minoritaire (Échec = 0)
model_rf.fit(X_train, Y_train)

# --- 5. Prédiction et Évaluation ---
Y_pred_rf = model_rf.predict(X_test)

# Calcul des métriques
accuracy_rf = accuracy_score(Y_test, Y_pred_rf)
conf_matrix_rf = confusion_matrix(Y_test, Y_pred_rf)
class_report_rf = classification_report(Y_test, Y_pred_rf, output_dict=True)

# Extraction de l'importance des variables (Feature Importance)
feature_importances = pd.Series(
    model_rf.feature_importances_, index=X_cols
).sort_values(ascending=False)

# --- 6. Génération et Sauvegarde du Rapport du Modèle ---

report_content = f"## 🌳 Rapport du Modèle Random Forest (Forêt Aléatoire) pour la Prédiction de l'Activité\n\n"
report_content += f"Date du Modèle : {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
report_content += f"Variable Cible : **{target_variable}**\n\n---\n\n"

# Métriques
report_content += "### 1. Métriques de Performance Globale\n"
report_content += f"* Précision (Accuracy) sur le Jeu de Test : **{accuracy_rf:.4f}**\n\n"
report_content += "### 2. Matrice de Confusion\n"
report_content += "```\n"
report_content += str(conf_matrix_rf)
report_content += "\n```\n"
report_content += "> [[TN, FP], [FN, TP]] : TN = Vrais Négatifs, FP = Faux Positifs, FN = Faux Négatifs, TP = Vrais Positifs.\n\n"
report_content += "### 3. Rapport de Classification\n"
report_content += f"| Métrique | Score (0=Échec) | Score (1=Succès) |\n"
report_content += f"| :--- | :---: | :---: |\n"
report_content += f"| Précision (Precision) | {class_report_rf['0']['precision']:.4f} | {class_report_rf['1']['precision']:.4f} |\n"
report_content += f"| Rappel (Recall) | {class_report_rf['0']['recall']:.4f} | {class_report_rf['1']['recall']:.4f} |\n"
report_content += f"| Score F1 | {class_report_rf['0']['f1-score']:.4f} | {class_report_rf['1']['f1-score']:.4f} |\n\n"

# Importances
report_content += "### 4. Importance des Facteurs (Feature Importance)\n"
report_content += "(Interprétation : Une importance élevée signifie que le facteur est déterminant pour la prédiction.)\n\n"
report_content += feature_importances.to_frame(name='Importance').to_markdown(floatfmt=".4f")
report_content += "\n\n"

# Sauvegarde du Rapport
with open(model_report_path, 'w', encoding='utf-8') as f:
    f.write(report_content)

# save trained model
joblib.dump(model_rf, model_path)

print(f"\n--- Le modèle Random Forest a été entraîné et évalué. ---")
print(f"Le rapport détaillé a été enregistré dans : {model_report_path}")
print(f"Le modèle entraîné a été enregistré dans : {model_path}")