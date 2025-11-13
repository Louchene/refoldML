## 📈 Rapport du Modèle de Régression Logistique pour la Prédiction de l'Activité

Date du Modèle : 2025-11-13 11:56:19
Variable Cible : **activity**
Taille du Jeu de Données : 1875
Jeu de Test (20%) : 375

---

### 1. Métriques de Performance Globale
* Précision (Accuracy) sur le Jeu de Test : **0.6827**

### 2. Matrice de Confusion
```
[[ 39 103]
 [ 16 217]]
```
> [[TN, FP], [FN, TP]] : TN = Vrais Négatifs, FP = Faux Positifs, FN = Faux Négatifs, TP = Vrais Positifs.

### 3. Rapport de Classification
| Métrique | Score (0=Échec) | Score (1=Succès) |
| :--- | :---: | :---: |
| Précision (Precision) | 0.7091 | 0.6781 |
| Rappel (Recall) | 0.2746 | 0.9313 |
| Score F1 | 0.3959 | 0.7848 |

### 4. Importance des Facteurs (Coefficients du Modèle)
(Interprétation : Un coefficient positif augmente la probabilité de succès (Activité=1).)

|                            |   Coefficient |
|:---------------------------|--------------:|
| high_pressure              |        0.6408 |
| dialysis                   |        0.5049 |
| column_filtration          |        0.4876 |
| dilution                   |        0.2219 |
| column_binding             |        0.1312 |
| circular_dichroism         |        0.1049 |
| protein_length             |        0.0915 |
| ph                         |        0.0852 |
| other_method               |        0.0248 |
| structure_determination    |       -0.1174 |
| temperature                |       -0.1876 |
| fluorescence_tryptophan    |       -0.2947 |
| solubility                 |       -0.3751 |
| non_aggregability          |       -0.4363 |
| crystallization            |       -1.3138 |
| nuclear_magnetic_resonance |       -1.8815 |

