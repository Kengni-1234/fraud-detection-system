import joblib
import pandas as pd

# Charger le modèle et les colonnes attendues
model = joblib.load("model.pkl")
model_columns = joblib.load("model_columns.pkl")

def predict_transaction(data_dict):
    # Créer une ligne vide avec toutes les colonnes attendues
    input_data = {col: 0 for col in model_columns}

    # Remplir avec les valeurs reçues depuis l'application
    for key, value in data_dict.items():
        if key in input_data:
            input_data[key] = value

    # Convertir en DataFrame
    df = pd.DataFrame([input_data])

    # Prédiction
    prediction = model.predict(df)[0]
    proba = model.predict_proba(df)[0][1]

    return prediction, proba