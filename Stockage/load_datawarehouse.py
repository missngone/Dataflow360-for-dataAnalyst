import pandas as pd
import psycopg2
from psycopg2 import sql


#  Connexion à PostgreSQL

conn = psycopg2.connect(
    dbname="cardio_dw",
    user="postgres",
    password="2211",
    host="localhost",
    port="5432"
)
cur = conn.cursor()


#  Lecture du fichier CSV

fichier_csv = "/home/missaida/Dataflowfordataanalyst/patients_transformes.csv/patients_transformes.csv"
df = pd.read_csv(fichier_csv)

# ------------------------------
#  Chargement des données
# ------------------------------
for _, row in df.iterrows():
    # --- Données patient ---
    id_patient = int(row['id_patient'])
    age = int(row['age'])
    sexe = row['sexe']
    antecedents = row.get('antecedents_familiaux', None)
    traitements = row.get('traitements', None)

    # --- Données médicales ---
    imc = float(row['imc'])
    tension_sys = float(row['tension_systolique'])
    tension_dia = float(row['tension_diastolique'])
    cholesterol = float(row['cholesterol'])
    glycemie = float(row['glycemie'])

    # --- Données activité ---
    fumeur = row['fumeur']
    activite = row['activite_physique']

    # --- Risque ---
    risque = row['risque_cardiovasculaire']

    # Insertion dans les dimensions
   
    # dim_patient
    cur.execute("""
        INSERT INTO dim_patient (id_patient, age, sexe, antecedents_familiaux, traitements)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (id_patient) DO NOTHING
        """,
        (id_patient, age, sexe, antecedents, traitements)
    )

    # dim_medicale
    cur.execute("""
        INSERT INTO dim_medicale (imc, tension_systolique, tension_diastolique, cholesterol, glycemie)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT DO NOTHING
        RETURNING id_medicale
        """,
        (imc, tension_sys, tension_dia, cholesterol, glycemie)
    )
    result = cur.fetchone()
    id_medicale = result[0] if result else None

    # Si le même enregistrement existait déjà, on récupère son id
    if not id_medicale:
        cur.execute("""
            SELECT id_medicale FROM dim_medicale
            WHERE imc=%s AND tension_systolique=%s AND tension_diastolique=%s
            AND cholesterol=%s AND glycemie=%s
            """,
            (imc, tension_sys, tension_dia, cholesterol, glycemie)
        )
        id_medicale = cur.fetchone()[0]

    # dim_activite
    cur.execute("""
        INSERT INTO dim_activite (fumeur, activite_physique)
        VALUES (%s, %s)
        ON CONFLICT DO NOTHING
        RETURNING id_activite
        """,
        (fumeur, activite)
    )
    result = cur.fetchone()
    id_activite = result[0] if result else None

    if not id_activite:
        cur.execute("""
            SELECT id_activite FROM dim_activite
            WHERE fumeur=%s AND activite_physique=%s
            """,
            (fumeur, activite)
        )
        id_activite = cur.fetchone()[0]
  
    # Insertion dans la table de faits
    
    cur.execute("""
        INSERT INTO fact_risque (id_patient, id_medicale, id_activite, risque_cardiovasculaire)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT DO NOTHING
        """,
        (id_patient, id_medicale, id_activite, risque)
    )

#  Validation et fermeture

conn.commit()
cur.close()
conn.close()

print("✅ Chargement terminé avec succès dans le Data Warehouse cardio_dw.")
