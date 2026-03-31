import sqlite3
from faker import Faker
import random

# Initialisation Faker
fake = Faker()

# Connexion à la base
conn = sqlite3.connect("fraud.db")
cursor = conn.cursor()

# Nombre de clients à générer
NOMBRE_CLIENTS = 50

for _ in range(NOMBRE_CLIENTS):
    nom = fake.last_name()
    prenom = fake.first_name()
    age = random.randint(18, 70)
    sexe = random.choice(["M", "F"])
    profession = fake.job()
    revenu_estime = random.randint(100000, 5000000)
    ville = fake.city()
    pays = fake.country()
    segment_client = random.choice(["standard", "premium", "entreprise"])
    date_creation = fake.date_time_this_decade()

    cursor.execute("""
        INSERT INTO clients (
            nom, prenom, age, sexe, profession,
            revenu_estime, ville, pays,
            segment_client, date_creation
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        nom, prenom, age, sexe, profession,
        revenu_estime, ville, pays,
        segment_client, date_creation
    ))

# Sauvegarde
conn.commit()
conn.close()

print(f"{NOMBRE_CLIENTS} clients générés avec succès !")