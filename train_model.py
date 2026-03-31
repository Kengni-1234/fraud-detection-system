import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# 1. Charger le dataset préparé
df = pd.read_csv("dataset_prepared.csv")

print("=== Aperçu du dataset ===")
print(df.head())

print("\n=== Dimensions du dataset ===")
print(df.shape)

# 2. Séparer les variables explicatives et la cible
X = df.drop(["fraude_label", "score_ml"], axis=1)
y = df["fraude_label"]

# 3. Découper en données d'entraînement et de test
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\n=== Dimensions des ensembles ===")
print("X_train :", X_train.shape)
print("X_test  :", X_test.shape)
print("y_train :", y_train.shape)
print("y_test  :", y_test.shape)

# 4. Créer et entraîner le modèle
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# 5. Faire les prédictions
y_pred = model.predict(X_test)

# 6. Évaluer le modèle
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
matrix = confusion_matrix(y_test, y_pred)
report = classification_report(y_test, y_pred)

print("\n=== Résultats du modèle Logistic Regression ===")
print(f"Accuracy  : {accuracy:.4f}")
print(f"Precision : {precision:.4f}")
print(f"Recall    : {recall:.4f}")
print(f"F1-score  : {f1:.4f}")

print("\n=== Matrice de confusion ===")
print(matrix)

print("\n=== Rapport de classification ===")
print(report)
import joblib

joblib.dump(model, "model.pkl")
print("Modèle sauvegardé !")
joblib.dump(list(X.columns), "model_columns.pkl")
print("Colonnes du modèle sauvegardées !")