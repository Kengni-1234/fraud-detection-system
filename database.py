import sqlite3
from datetime import datetime

def get_connection():
    return sqlite3.connect("fraud.db")

def insert_transaction(
    id_compte_source,
    id_beneficiaire,
    type_transaction,
    montant,
    devise,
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
):
    conn = get_connection()
    cursor = conn.cursor()

    date_heure = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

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

    transaction_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return transaction_id

def insert_alert(id_transaction, score_risque, niveau_risque, motif_alerte, statut_alerte="nouvelle"):
    conn = get_connection()
    cursor = conn.cursor()

    date_alerte = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO alertes (
            id_transaction,
            score_risque,
            niveau_risque,
            motif_alerte,
            date_alerte,
            statut_alerte
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        id_transaction,
        score_risque,
        niveau_risque,
        motif_alerte,
        date_alerte,
        statut_alerte
    ))

    conn.commit()
    conn.close()