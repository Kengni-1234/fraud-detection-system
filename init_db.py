import sqlite3

# Connexion à la base de données SQLite
conn = sqlite3.connect("fraud.db")
cursor = conn.cursor()

# Création des tables
cursor.executescript("""
CREATE TABLE clients (
    id_client INTEGER PRIMARY KEY AUTOINCREMENT,
    nom VARCHAR(100),
    prenom VARCHAR(100),
    age INTEGER,
    sexe VARCHAR(10),
    profession VARCHAR(100),
    revenu_estime DECIMAL(15,2),
    ville VARCHAR(100),
    pays VARCHAR(100),
    segment_client VARCHAR(50),
    date_creation DATETIME
);

CREATE TABLE comptes (
    id_compte INTEGER PRIMARY KEY AUTOINCREMENT,
    id_client INTEGER NOT NULL,
    numero_compte VARCHAR(50) UNIQUE,
    type_compte VARCHAR(50),
    devise VARCHAR(10),
    solde DECIMAL(15,2),
    statut_compte VARCHAR(30),
    date_ouverture DATETIME,
    plafond_transaction DECIMAL(15,2),
    score_risque_compte DECIMAL(5,2),
    FOREIGN KEY (id_client) REFERENCES clients(id_client)
);

CREATE TABLE beneficiaires (
    id_beneficiaire INTEGER PRIMARY KEY AUTOINCREMENT,
    nom_beneficiaire VARCHAR(150),
    banque_beneficiaire VARCHAR(150),
    pays_beneficiaire VARCHAR(100),
    type_beneficiaire VARCHAR(50),
    date_ajout DATETIME,
    niveau_confiance DECIMAL(5,2)
);

CREATE TABLE transactions (
    id_transaction INTEGER PRIMARY KEY AUTOINCREMENT,
    id_compte_source INTEGER NOT NULL,
    id_beneficiaire INTEGER,
    type_transaction VARCHAR(50),
    montant DECIMAL(15,2),
    devise VARCHAR(10),
    date_heure DATETIME,
    canal VARCHAR(50),
    localisation VARCHAR(150),
    adresse_ip VARCHAR(50),
    device_id VARCHAR(100),
    statut_transaction VARCHAR(30),
    solde_avant DECIMAL(15,2),
    solde_apres DECIMAL(15,2),
    fraude_label INTEGER,
    scenario_fraude VARCHAR(100),
    score_ml DECIMAL(6,4),
    FOREIGN KEY (id_compte_source) REFERENCES comptes(id_compte),
    FOREIGN KEY (id_beneficiaire) REFERENCES beneficiaires(id_beneficiaire)
);

CREATE TABLE alertes (
    id_alerte INTEGER PRIMARY KEY AUTOINCREMENT,
    id_transaction INTEGER NOT NULL,
    score_risque DECIMAL(6,4),
    niveau_risque VARCHAR(20),
    motif_alerte VARCHAR(255),
    date_alerte DATETIME,
    statut_alerte VARCHAR(30),
    FOREIGN KEY (id_transaction) REFERENCES transactions(id_transaction)
);
""")

conn.commit()
conn.close()

print("Base de données créée avec succès !")