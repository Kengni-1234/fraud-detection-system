import sqlite3
import random
from faker import Faker

fake = Faker()

conn = sqlite3.connect("fraud.db")
cursor = conn.cursor()

# Récupérer tous les clients
cursor.execute("SELECT id_client FROM clients")
clients = cursor.fetchall()

for client in clients:
    id_client = client[0]

    # chaque client aura 1 à 2 comptes
    nombre_comptes = random.randint(1, 2)

    for _ in range(nombre_comptes):
        numero_compte = fake.unique.bban()
        type_compte = random.choice(["courant", "epargne", "entreprise"])
        devise = random.choice(["XAF", "EUR", "USD"])
        solde = round(random.uniform(50000, 10000000), 2)
        statut_compte = random.choice(["actif", "actif", "actif", "dormant", "bloque"])
        date_ouverture = fake.date_time_this_decade()
        plafond_transaction = round(random.uniform(100000, 5000000), 2)
        score_risque_compte = round(random.uniform(0, 1), 2)

        cursor.execute("""
            INSERT INTO comptes (
                id_client, numero_compte, type_compte, devise, solde,
                statut_compte, date_ouverture, plafond_transaction, score_risque_compte
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            id_client, numero_compte, type_compte, devise, solde,
            statut_compte, date_ouverture, plafond_transaction, score_risque_compte
        ))

conn.commit()
conn.close()

print("Comptes générés avec succès !")