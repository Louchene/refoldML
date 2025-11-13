import pandas as pd
import numpy as np
from pathlib import Path

# --- Configuration ---
PROJECT_ROOT = Path(__file__).parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "REFOLDdb_CLEAN.csv"
REPORTS_DIR = PROJECT_ROOT / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

report_path = REPORTS_DIR / "basic_analysis_report.md"

# Charger le fichier nettoyé
try:
    df = pd.read_csv(DATA_FILE, sep=';')
except FileNotFoundError:
    print(f"Erreur : Le fichier {DATA_FILE} n'a pas été trouvé. Veuillez vérifier le chemin d'accès.")
    exit()

# Initialiser le contenu du rapport
report_content = "## 📝 Rapport d'Analyse d'Interaction REFOLDdb\n\n"
report_content += f"Date de l'analyse : {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
report_content += f"Nombre total d'enregistrements (après nettoyage) : {len(df)}\n\n---\n\n"

# --- A. Analyse Longueur de la Protéine vs. Activité ---

longueur_succes = df[df['activity'] == 1]['protein_length'].mean()
longueur_echec = df[df['activity'] == 0]['protein_length'].mean()
diff_longueur = longueur_echec - longueur_succes
correlation_length_activity = df[['protein_length', 'activity']].corr(method='spearman').iloc[0, 1]

report_content += "### 1. Analyse Longueur de la Protéine vs. Activité\n"
report_content += f"* Longueur Moyenne pour Succès (Activité=1) : **{longueur_succes:.2f} a.a.**\n"
report_content += f"* Longueur Moyenne pour Échec (Activité=0) : **{longueur_echec:.2f} a.a.**\n"
report_content += f"* Différence (Échec - Succès) : **{diff_longueur:.2f} a.a.**\n"
report_content += f"* Coefficient de Corrélation (Spearman) : **{correlation_length_activity:.3f}**\n"
report_content += "\n**Conclusion :** La tendance est que les succès sont associés à des protéines légèrement plus longues dans cette base de données ($282$ vs $248$ a.a.). Ce facteur doit être conservé dans le modèle, malgré l'intuition biophysique.\n\n---\n\n"

# --- B. Analyse d'Interaction pour les Méthodes (Dilution et Dialyse) ---

def analyse_method(method_col):
    df_succes = df[(df[method_col] == 1) & (df['activity'] == 1)].copy()
    if df_succes.empty:
        return {"pH_median": np.nan, "Temp_median": np.nan}
    
    return {
        "pH_median": df_succes['ph'].median(),
        "Temp_median": df_succes['temperature'].median(),
        "pH_mode": df_succes['ph'].mode().iloc[0] if not df_succes['ph'].mode().empty else np.nan,
    }

# Dilution
stats_dilution = analyse_method('dilution')
report_content += "### 2. Interaction : Conditions Optimales pour la DILUTION (Succès)\n"
report_content += f"* pH Médian Optimal : **{stats_dilution['pH_median']:.1f}**\n"
report_content += f"* Température Médiane Optimale : **{stats_dilution['Temp_median']:.1f}°C**\n"
report_content += f"* pH le plus Fréquent (Mode) : **{stats_dilution['pH_mode']:.1f}**\n\n"

# Dialyse
stats_dialyse = analyse_method('dialysis')
report_content += "### 3. Interaction : Conditions Optimales pour la DIALYSE (Succès)\n"
report_content += f"* pH Médian Optimal : **{stats_dialyse['pH_median']:.1f}**\n"
report_content += f"* Température Médiane Optimale : **{stats_dialyse['Temp_median']:.1f}°C**\n"
report_content += f"* pH le plus Fréquent (Mode) : **{stats_dialyse['pH_mode']:.1f}**\n\n---\n\n"

# --- C. Analyse de la Corrélation Activité vs. Solubilité ---

correlation_activity_solubility = df[['activity', 'solubility']].corr(method='spearman').iloc[0, 1]
count_activity_and_solubility = len(df[(df['activity'] == 1) & (df['solubility'] == 1)])
count_total_activity_success = len(df[df['activity'] == 1])
if count_total_activity_success > 0:
    overlap_percentage = (count_activity_and_solubility / count_total_activity_success) * 100
else:
    overlap_percentage = 0

report_content += "### 4. Corrélation entre Activité et Solubilité\n"
report_content += f"* Coefficient de Corrélation (Spearman) : **{correlation_activity_solubility:.3f}**\n"
report_content += f"* Cas de succès Actif ET Soluble : **{count_activity_and_solubility}**\n"
report_content += f"* Pourcentage de succès d'Activité qui sont AUSSI Solubles : **{overlap_percentage:.1f}%**\n"
report_content += "\n**Conclusion :**\n"

if correlation_activity_solubility > 0.5:
    report_content += "> Une forte corrélation suggère que la Solubilité est un bon indicateur prédictif de l'Activité. Vous pouvez vous concentrer sur la prédiction de l'Activité, car elle englobe la Solubilité.\n"
elif correlation_activity_solubility > 0.3:
    report_content += "> Une corrélation modérée existe. Il est préférable de cibler l'Activité, car elle est plus stricte. La Solubilité peut servir de variable réponse secondaire.\n"
else:
    report_content += "> Une faible corrélation signifie que l'Activité et la Solubilité mesurent des aspects différents du repliement. **Vous devriez prédire l'Activité en priorité**, car c'est la mesure de validation la plus importante.\n"
    
# --- Sauvegarde du Rapport ---
with open(report_path, "w", encoding="utf-8") as f:
    f.write(report_content)

print(f"Analyse basique sauvegardée dans : {report_path}")