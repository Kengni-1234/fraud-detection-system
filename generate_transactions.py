import sqlite3
import random
from faker import Faker
from datetime import datetime

fake = Faker()

conn = sqlite3.connect("fraud.db")
cursor = conn.cursor()

# Récupérer les comptes et les bénéficiaires
cursor.execute("SELECT id_compte, solde, devise FROM comptes")
comptes = cursor.fetchall()

cursor.execute("SELECT id_beneficiaire FROM beneficiaires")
beneficiaires = cursor.fetchall()

if not comptes:
    print("Aucun compte trouvé. Générez d'abord les comptes.")
    conn.close()
    exit()

if not beneficiaires:
    print("Aucun bénéficiaire trouvé. Générez d'abord les bénéficiaires.")
    conn.close()
    exit()

NOMBRE_TRANSACTIONS = 500

for _ in range(NOMBRE_TRANSACTIONS):
    compte = random.choice(comptes)
    id_compte_source = compte[0]
    solde_actuel = float(compte[1])
    devise = compte[2]

    id_beneficiaire = random.choice(beneficiaires)[0]

    type_transaction = random.choice(["virement", "retrait", "depot", "paiement"])
    canal = random.choice(["mobile", "web", "agence", "atm"])
    localisation = random.choice([
        "Douala",
        "Yaounde",
        "Bafoussam",
        "Garoua",
        "Paris",
        "Lagos"
    ])
    adresse_ip = fake.ipv4()
    device_id = fake.uuid4()
    statut_transaction = random.choice(["validee", "validee", "validee", "rejetee"])

    # 85% normales, 15% frauduleuses
    fraude_label = 1 if random.random() < 0.15 else 0

    if fraude_label == 0:
        montant = round(random.uniform(1000, min(solde_actuel if solde_actuel > 1000 else 10000, 500000)), 2)
        scenario_fraude = None
    else:
        scenario_fraude = random.choice([
            "montant_eleve",
            "transaction_nocturne",
            "localisation_inhabituelle",
            "beneficiaire_suspect"
        ])

        if scenario_fraude == "montant_eleve":
            montant = round(random.uniform(500000, 3000000), 2)
        elif scenario_fraude == "transaction_nocturne":
            montant = round(random.uniform(100000, 800000), 2)
        elif scenario_fraude == "localisation_inhabituelle":
            montant = round(random.uniform(150000, 1000000), 2)
            localisation = random.choice(["Moscou", "Dubai", "Istanbul", "Johannesburg"])
        else:
            montant = round(random.uniform(200000, 1200000), 2)

    solde_avant = solde_actuel

    if type_transaction in ["virement", "retrait", "paiement"]:
        solde_apres = max(solde_avant - montant, 0)
    else:
        solde_apres = solde_avant + montant

    date_heure = fake.date_time_this_year()

    # score ML simulé pour l'instant
    if fraude_label == 1:
        score_ml = round(random.uniform(0.70, 0.99), 4)
    else:
        score_ml = round(random.uniform(0.01, 0.40), 4)

    cursor.execute("""
        INSERT INTO transactions (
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
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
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
    ))

    # Mettre à jour le solde du compte dans la table comptes
    cursor.execute("""
        UPDATE comptes
        SET solde = ?
        WHERE id_compte = ?
    """, (solde_apres, id_compte_source))

conn.commit()
conn.close()

print(f"{NOMBRE_TRANSACTIONS} transactions générées avec succès !")