import psycopg2
import csv
import pandas as pd
#charger le fichier csv
df = pd.read_csv("/home/missaida/Dataflowfordataanalyst/patients_transformes.csv/patients_transformes.csv")

#connection à notre base de donnée postgres 
conn = psycopg2.connect(
    host = "localhost",
    dbname = "cardio_dw",
    user = "postgres",
    password = "2211"
)
cur = conn.cursor()

#Insertion des données ligne par ligne
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO patients (
            id_patient, age, sexe, taille, poids, imc,
            tension_systolique, tension_diastolique,
            cholesterol, glycemie, fumeur, activite_physique,
            antecedents_familiaux, traitements, risque_cardiovasculaire
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (id_patient) 
        DO UPDATE SET
            age = EXCLUDED.age,
            sexe = EXCLUDED.sexe,
            taille = EXCLUDED.taille,
            poids = EXCLUDED.poids,
            imc = EXCLUDED.imc,
            tension_systolique = EXCLUDED.tension_systolique,
            tension_diastolique = EXCLUDED.tension_diastolique,
            cholesterol = EXCLUDED.cholesterol,
            glycemie = EXCLUDED.glycemie,
            fumeur = EXCLUDED.fumeur,
            activite_physique = EXCLUDED.activite_physique,
            antecedents_familiaux = EXCLUDED.antecedents_familiaux,
            traitements = EXCLUDED.traitements,
            risque_cardiovasculaire = EXCLUDED.risque_cardiovasculaire;
    """, (
        int(row["id_patient"]),
        int(row["age"]),
        row["sexe"],
        int(row["taille"]),
        int(row["poids"]),
        float(row["imc"]),
        int(row["tension_systolique"]),
        int(row["tension_diastolique"]),
        int(row["cholesterol"]),
        int(row["glycemie"]),
        row["fumeur"],
        row["activite_physique"],
        row["antecedents_familiaux"],
        row["traitements"],
        row["risque_cardiovasculaire"]
    ))

#Validation et fermeture de la connexion
conn.commit()
cur.close()
conn.close()

print("YES Importation réussie avec succès")
