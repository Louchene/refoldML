import pandas as pd

# CHARGEMENT DU FICHIER NETTOYÉ
# Assurez-vous que le chemin d'accès au fichier est correct pour votre environnement
# Nous utilisons ';' comme séparateur car nous l'avons spécifié lors de la sauvegarde.
file_path_clean = '/home/louchene/refoldML/REFOLDdb_CLEAN.csv' 
df = pd.read_csv(file_path_clean, sep=';')

# --- 1. Analyse Longueur de la Protéine vs. Activité ---
print("--- 1. Analyse Longueur de la Protéine vs. Activité ---")

# Calculer la longueur moyenne pour les succès (Activity=1) et les échecs (Activity=0)
longueur_succes = df[df['activity'] == 1]['protein_length'].mean()
longueur_echec = df[df['activity'] == 0]['protein_length'].mean()

print(f"Longueur Moyenne pour Succès (Activity=1) : {longueur_succes:.2f} a.a.")
print(f"Longueur Moyenne pour Échec (Activity=0) : {longueur_echec:.2f} a.a.")
print(f"Différence (Échec - Succès) : {(longueur_echec - longueur_succes):.2f} a.a.")
print("Interprétation: Une différence positive confirme que les protéines plus courtes sont plus susceptibles de réussir.")

# --- 2. Interaction : Conditions Optimales pour la DILUTION (Succès) ---
print("\n--- 2. Interaction : Conditions Optimales pour la DILUTION (Succès) ---")

# Filtrer les données pour les enregistrements où la Dilution a été utilisée ET l'Activité a été réussie
df_dilution_succes = df[(df['dilution'] == 1) & (df['activity'] == 1)].copy()

if not df_dilution_succes.empty:
    ph_optimal_median = df_dilution_succes['ph'].median()
    temp_optimal_median = df_dilution_succes['temperature'].median()
    
    print(f"pH Médian Optimal (Dilution + Succès) : {ph_optimal_median:.1f}")
    print(f"Température Médiane Optimale (Dilution + Succès) : {temp_optimal_median:.1f}°C")
    print(f"Mode (pH le plus fréquent) : {df_dilution_succes['ph'].mode().iloc[0]:.1f}")
    print("Conclusion: Ces valeurs définissent la région d'intérêt 'optimale' pour votre DoE en Dilution.")
else:
    print("Avertissement : Aucune donnée de succès pour la Dilution trouvée après le filtrage.")

# --- 3. Interaction : Conditions Optimales pour la DIALYSE (Succès) ---
print("\n--- 3. Interaction : Conditions Optimales pour la DIALYSE (Succès) ---")

# Filtrer les données pour la Dialyse réussie
df_dialyse_succes = df[(df['dialysis'] == 1) & (df['activity'] == 1)].copy()

if not df_dialyse_succes.empty:
    ph_optimal_median_dialyse = df_dialyse_succes['ph'].median()
    temp_optimal_median_dialyse = df_dialyse_succes['temperature'].median()
    
    print(f"pH Médian Optimal (Dialyse + Succès) : {ph_optimal_median_dialyse:.1f}")
    print(f"Température Médiane Optimale (Dialyse + Succès) : {temp_optimal_median_dialyse:.1f}°C")
    print(f"Mode (pH le plus fréquent) : {df_dialyse_succes['ph'].mode().iloc[0]:.1f}")
    print("Conclusion: Ces valeurs définissent la région d'intérêt 'optimale' pour votre DoE en Dialyse.")
else:
    print("Avertissement : Aucune donnée de succès pour la Dialyse trouvée après le filtrage.")