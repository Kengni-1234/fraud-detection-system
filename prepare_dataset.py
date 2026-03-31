import sqlite3
import pandas as pd

# 1. Connexion à la base de données
conn = sqlite3.connect("fraud.db")

# 2. Lecture des transactions dans un DataFrame
query = """
SELECT
    id_transaction,
    id_compte_source,
    id_beneficiaire,
    type_transaction,
    montant,
    devise,
    date_heure,
    canal,
    localisation,
    adresse_ip,
    device_id,
    statut_transaction,
    solde_avant,
    solde_apres,
    fraude_label,
    scenario_fraude,
    score_ml
FROM transactions
"""

df = pd.read_sql_query(query, conn)

# 3. Fermer la connexion
conn.close()

# 4. Afficher un aperçu
print("=== Aperçu des données ===")
print(df.head())

print("\n=== Dimensions du dataset ===")
print(df.shape)

print("\n=== Types de colonnes ===")
print(df.dtypes)

print("\n=== Valeurs manquantes ===")
print(df.isnull().sum())

# 5. Transformer la date
df["date_heure"] = pd.to_datetime(df["date_heure"])

# 6. Créer de nouvelles variables utiles à partir de la date
df["heure"] = df["date_heure"].dt.hour
df["jour"] = df["date_heure"].dt.day
df["mois"] = df["date_heure"].dt.month
df["jour_semaine"] = df["date_heure"].dt.dayofweek

# 7. Supprimer les colonnes peu utiles pour un premier modèle
colonnes_a_supprimer = [
    "id_transaction",
    "adresse_ip",
    "device_id",
    "date_heure"
]

df = df.drop(columns=colonnes_a_supprimer)

# 8. Gérer les valeurs manquantes
# scenario_fraude est souvent vide pour les transactions normales
df["scenario_fraude"] = df["scenario_fraude"].fillna("aucune")

# 9. Encoder les variables catégorielles
df_encoded = pd.get_dummies(df, columns=[
    "type_transaction",
    "devise",
    "canal",
    "localisation",
    "statut_transaction",
    "scenario_fraude"
], drop_first=True)

# 10. Séparer les variables explicatives et la cible
X = df_encoded.drop("fraude_label", axis=1)
y = df_encoded["fraude_label"]

# 11. Afficher les résultats
print("\n=== Aperçu après transformation ===")
print(df_encoded.head())

print("\n=== Dimensions de X ===")
print(X.shape)

print("\n=== Dimensions de y ===")
print(y.shape)

print("\n=== Répartition de la cible ===")
print(y.value_counts())

# 12. Sauvegarder le dataset préparé
df_encoded.to_csv("dataset_prepared.csv", index=False)

print("\nDataset préparé et sauvegardé dans dataset_prepared.csv")