## 🌳 Rapport du Modèle Random Forest (Forêt Aléatoire) pour la Prédiction de l'Activité

Date du Modèle : 2025-11-13 12:01:05
Variable Cible : **activity**

---

### 1. Métriques de Performance Globale
* Précision (Accuracy) sur le Jeu de Test : **0.7680**

### 2. Matrice de Confusion
```
[[ 91  51]
 [ 36 197]]
```
> [[TN, FP], [FN, TP]] : TN = Vrais Négatifs, FP = Faux Positifs, FN = Faux Négatifs, TP = Vrais Positifs.

### 3. Rapport de Classification
| Métrique | Score (0=Échec) | Score (1=Succès) |
| :--- | :---: | :---: |
| Précision (Precision) | 0.7165 | 0.7944 |
| Rappel (Recall) | 0.6408 | 0.8455 |
| Score F1 | 0.6766 | 0.8191 |

### 4. Importance des Facteurs (Feature Importance)
(Interprétation : Une importance élevée signifie que le facteur est déterminant pour la prédiction.)

|                            |   Importance |
|:---------------------------|-------------:|
| protein_length             |       0.3975 |
| ph                         |       0.1861 |
| temperature                |       0.0937 |
| solubility                 |       0.0492 |
| circular_dichroism         |       0.0479 |
| non_aggregability          |       0.0418 |
| nuclear_magnetic_resonance |       0.0344 |
| dilution                   |       0.0312 |
| dialysis                   |       0.0288 |
| fluorescence_tryptophan    |       0.0222 |
| crystallization            |       0.0212 |
| column_binding             |       0.0148 |
| structure_determination    |       0.0106 |
| column_filtration          |       0.0101 |
| other_method               |       0.0060 |
| high_pressure              |       0.0045 |

