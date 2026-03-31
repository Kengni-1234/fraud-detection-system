import streamlit as st
import sqlite3
import pandas as pd

# Configuration de la page
st.set_page_config(
    page_title="Fraud Detection System",
    page_icon="🚨",
    layout="wide"
)

# Connexion DB
def get_connection():
    return sqlite3.connect("fraud.db")

def load_data(query):
    conn = get_connection()
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

# Chargement des données
clients_df = load_data("SELECT * FROM clients")
comptes_df = load_data("SELECT * FROM comptes")
beneficiaires_df = load_data("SELECT * FROM beneficiaires")
transactions_df = load_data("SELECT * FROM transactions")
fraudes_df = load_data("SELECT * FROM transactions WHERE fraude_label = 1")

# Interface
st.title("Système intelligent de détection de fraude bancaire")
st.markdown("Prototype de simulation et détection de fraude par Machine Learning")

# Menu
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Choisir une section",
    ["Accueil", "Clients", "Comptes", "Bénéficiaires", "Transactions", "Fraudes", "Détection", "Alertes"]
)

# =======================
# ACCUEIL
# =======================
if page == "Accueil":
    st.subheader("Vue d’ensemble du système")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Clients", len(clients_df))
    col2.metric("Comptes", len(comptes_df))
    col3.metric("Bénéficiaires", len(beneficiaires_df))
    col4.metric("Transactions", len(transactions_df))
    col5.metric("Fraudes", len(fraudes_df))

    st.markdown("---")
    st.dataframe(transactions_df.head(10), use_container_width=True)

# =======================
# CLIENTS
# =======================
elif page == "Clients":
    st.subheader("Liste des clients")
    st.dataframe(clients_df, use_container_width=True)

# =======================
# COMPTES
# =======================
elif page == "Comptes":
    st.subheader("Liste des comptes")
    st.dataframe(comptes_df, use_container_width=True)

# =======================
# BENEFICIAIRES
# =======================
elif page == "Bénéficiaires":
    st.subheader("Liste des bénéficiaires")
    st.dataframe(beneficiaires_df, use_container_width=True)

# =======================
# TRANSACTIONS
# =======================
elif page == "Transactions":
    st.subheader("Liste des transactions")
    st.dataframe(transactions_df, use_container_width=True)

# =======================
# FRAUDES
# =======================
elif page == "Fraudes":
    st.subheader("Transactions frauduleuses")
    st.dataframe(fraudes_df, use_container_width=True)

# =======================
# DETECTION
# =======================
elif page == "Détection":
    st.subheader("Détection de fraude en temps réel")

    montant = st.number_input("Montant", min_value=0.0)
    heure = st.slider("Heure", 0, 23, 12)

    type_transaction = st.selectbox(
        "Type",
        ["virement", "retrait", "paiement", "depot"]
    )

    canal = st.selectbox(
        "Canal",
        ["mobile", "web", "atm", "agence"]
    )

    if st.button("Analyser la transaction"):
        from ml_model import predict_transaction
        from database import insert_transaction, insert_alert
        import uuid

        data = {
            "montant": montant,
            "heure": heure,
            "jour": 1,
            "mois": 1,
            "jour_semaine": 0,
            "id_compte_source": 0,
            "id_beneficiaire": 0,
            "solde_avant": montant * 2,
            "solde_apres": montant,
            "type_transaction_virement": 1 if type_transaction == "virement" else 0,
            "type_transaction_retrait": 1 if type_transaction == "retrait" else 0,
            "type_transaction_paiement": 1 if type_transaction == "paiement" else 0,
            "canal_mobile": 1 if canal == "mobile" else 0,
            "canal_web": 1 if canal == "web" else 0,
            "canal_atm": 1 if canal == "atm" else 0,
        }

        prediction, proba = predict_transaction(data)

        fraude_label = int(prediction)
        score_ml = float(proba)

        if fraude_label == 1:
            scenario_fraude = "suspicion_modele"
            statut_transaction = "rejetee"
        else:
            scenario_fraude = "aucune"
            statut_transaction = "validee"

        transaction_id = insert_transaction(
            id_compte_source=0,
            id_beneficiaire=0,
            type_transaction=type_transaction,
            montant=montant,
            devise="XAF",
            canal=canal,
            localisation="Yaounde",
            adresse_ip="127.0.0.1",
            device_id=str(uuid.uuid4()),
            statut_transaction=statut_transaction,
            solde_avant=montant * 2,
            solde_apres=montant,
            fraude_label=fraude_label,
            scenario_fraude=scenario_fraude,
            score_ml=score_ml
        )

        if fraude_label == 1:
            insert_alert(
                id_transaction=transaction_id,
                score_risque=score_ml,
                niveau_risque="élevé" if score_ml >= 0.8 else "moyen",
                motif_alerte="Transaction suspecte détectée"
            )
            st.error(f"🚨 FRAUDE détectée (probabilité : {score_ml:.2f})")
        else:
            st.success(f"✅ Transaction normale (probabilité fraude : {score_ml:.2f})")

        st.info(f"Transaction enregistrée avec ID {transaction_id}")

# =======================
# ALERTES
# =======================
elif page == "Alertes":
    st.subheader("Alertes de fraude")

    alertes_df = load_data("SELECT * FROM alertes ORDER BY date_alerte DESC")

    st.dataframe(alertes_df, use_container_width=True)