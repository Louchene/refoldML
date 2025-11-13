import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import numpy as np
from pathlib import Path
import joblib

# --- Configuration et Chargement ---
PROJECT_ROOT = Path(__file__).parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "REFOLDdb_CLEAN.csv"

REPORTS_DIR = PROJECT_ROOT / "reports"
MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)

model_report_path = REPORTS_DIR / 'model_logistic_regression_report.md'
model_path = MODELS_DIR / 'logistic_regression.joblib'

target_variable = 'activity'

# Charger le fichier nettoyé
try:
    df = pd.read_csv(DATA_FILE, sep=';')
except FileNotFoundError:
    print(f"Erreur : Le fichier {DATA_FILE} n'a pas été trouvé. Veuillez vérifier le chemin d'accès.")
    exit()

# --- 1. Définition des Variables X (Explicatives) et Y (Cible) ---

# Variables numériques à standardiser
continuous_cols = ['ph', 'temperature', 'protein_length']

# Variables catégorielles (méthodes et autres validations)
method_cols = [
    'dilution', 'dialysis', 'column_filtration', 'column_binding', 
    'high_pressure', 'other_method'
]
other_validation_cols = [
    'solubility', 'non_aggregability', 'circular_dichroism', 
    'fluorescence_tryptophan', 'nuclear_magnetic_resonance', 
    'crystallization', 'structure_determination'
]

# Ensemble complet des features
X_cols = continuous_cols + method_cols + other_validation_cols
# Créer une COPIE explicite de X pour éviter l'avertissement Pandas
X = df[X_cols].copy() 
Y = df[target_variable]

# --- 2. Standardisation des Variables Numériques ---

scaler = StandardScaler()
# L'utilisation de .loc ici sur la COPIE (X) est la méthode sécurisée
X.loc[:, continuous_cols] = scaler.fit_transform(X[continuous_cols])

# --- 3. Séparation des Données (Train/Test Split) ---
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42, stratify=Y
)

# --- 4. Entraînement du Modèle ---
model = LogisticRegression(solver='liblinear', random_state=42)
model.fit(X_train, Y_train)

# --- 5. Prédiction et Évaluation ---
Y_pred = model.predict(X_test)
accuracy = accuracy_score(Y_test, Y_pred)
conf_matrix = confusion_matrix(Y_test, Y_pred)
class_report = classification_report(Y_test, Y_pred, output_dict=True)
coefficients = pd.Series(model.coef_[0], index=X_cols).sort_values(ascending=False)

# --- 6. Génération et Sauvegarde du Rapport du Modèle ---
report_content = f"## 📈 Rapport du Modèle de Régression Logistique pour la Prédiction de l'Activité\n\n"
report_content += f"Date du Modèle : {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
report_content += f"Variable Cible : **{target_variable}**\n"
report_content += f"Taille du Jeu de Données : {len(df)}\n"
report_content += f"Jeu de Test (20%) : {len(X_test)}\n\n---\n\n"

# Métriques
report_content += "### 1. Métriques de Performance Globale\n"
report_content += f"* Précision (Accuracy) sur le Jeu de Test : **{accuracy:.4f}**\n\n"
report_content += "### 2. Matrice de Confusion\n"
report_content += "```\n"
report_content += str(conf_matrix)
report_content += "\n```\n"
report_content += "> [[TN, FP], [FN, TP]] : TN = Vrais Négatifs, FP = Faux Positifs, FN = Faux Négatifs, TP = Vrais Positifs.\n\n"
report_content += "### 3. Rapport de Classification\n"
report_content += f"| Métrique | Score (0=Échec) | Score (1=Succès) |\n"
report_content += f"| :--- | :---: | :---: |\n"
report_content += f"| Précision (Precision) | {class_report['0']['precision']:.4f} | {class_report['1']['precision']:.4f} |\n"
report_content += f"| Rappel (Recall) | {class_report['0']['recall']:.4f} | {class_report['1']['recall']:.4f} |\n"
report_content += f"| Score F1 | {class_report['0']['f1-score']:.4f} | {class_report['1']['f1-score']:.4f} |\n\n"

# Coefficients
report_content += "### 4. Importance des Facteurs (Coefficients du Modèle)\n"
report_content += "(Interprétation : Un coefficient positif augmente la probabilité de succès (Activité=1).)\n\n"
report_content += coefficients.to_frame(name='Coefficient').to_markdown(floatfmt=".4f")
report_content += "\n\n"

# Sauvegarde du Rapport
with open(model_report_path, 'w', encoding='utf-8') as f:
    f.write(report_content)

# Sauvegarde du Modèle
joblib.dump(model, model_path)

print(f"Rapport sauvegardé: {model_report_path}")
print(f"Modèle sauvegardé: {model_path}")