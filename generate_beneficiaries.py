import sqlite3
import random
from faker import Faker

fake = Faker()

conn = sqlite3.connect("fraud.db")
cursor = conn.cursor()

NOMBRE_BENEFICIAIRES = 100

for _ in range(NOMBRE_BENEFICIAIRES):
    nom_beneficiaire = fake.name()
    banque_beneficiaire = random.choice([
        "Afriland First Bank",
        "BICEC",
        "Société Génale Cameroun",
        "UBA Cameroon",
        "Ecobank Cameroon",
        "SCB Cameroun",
        "Banque Atlantique",
        "BGFI Bank"
    ])
    pays_beneficiaire = random.choice([
        "Cameroun",
        "Gabon",
        "Congo",
        "Tchad",
        "France",
        "Nigeria"
    ])
    type_beneficiaire = random.choice(["particulier", "entreprise", "marchand"])
    date_ajout = fake.date_time_this_decade()
    niveau_confiance = round(random.uniform(0.3, 1.0), 2)

    cursor.execute("""
        INSERT INTO beneficiaires (
            nom_beneficiaire,
            banque_beneficiaire,
            pays_beneficiaire,
            type_beneficiaire,
            date_ajout,
            niveau_confiance
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        nom_beneficiaire,
        banque_beneficiaire,
        pays_beneficiaire,
        type_beneficiaire,
        date_ajout,
        niveau_confiance
    ))

conn.commit()
conn.close()

print(f"{NOMBRE_BENEFICIAIRES} bénéficiaires générés avec succès !")