import sqlite3

conn = sqlite3.connect("fraud.db")
cursor = conn.cursor()

print("=== Nombre total de transactions ===")
cursor.execute("SELECT COUNT(*) FROM transactions")
print(cursor.fetchone()[0])

print("\n=== Nombre de transactions frauduleuses ===")
cursor.execute("SELECT COUNT(*) FROM transactions WHERE fraude_label = 1")
print(cursor.fetchone()[0])

print("\n=== Exemple de 10 transactions ===")
cursor.execute("""
    SELECT id_transaction, id_compte_source, id_beneficiaire,
           type_transaction, montant, devise, date_heure,
           localisation, fraude_label, scenario_fraude, score_ml
    FROM transactions
    LIMIT 10
""")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()