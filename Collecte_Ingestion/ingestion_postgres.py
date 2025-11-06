import psycopg2
import csv

# Connexion à PostgreSQL
conn = psycopg2.connect(
    host="localhost", 
    dbname="cardio_data",
    user="postgres",
    password="2211"
)
cur = conn.cursor()

def to_bool(val):
    """Convertit Oui/Non en booléen."""
    if isinstance(val, str):
        return val.strip().lower() == "oui"
    return False

with open("patients_complet.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        # Conversion des champs Oui/Non en booléens
        row["fumeur"] = to_bool(row.get("fumeur"))
        row["antecedents_familiaux"] = to_bool(row.get("antecedents_familiaux"))
        
        # ⚠️ Si "traitements" contient Oui/Non, on le convertit aussi :
        if "traitements" in row:
            row["traitements"] = to_bool(row.get("traitements"))

        # Insertion
        cur.execute("""
            INSERT INTO patients_complet (
                age, sexe, taille, poids, imc,
                tension_systolique, tension_diastolique,
                cholesterol, glycemie, fumeur,
                activite_physique, antecedents_familiaux,
                traitements, risque_cardiovasculaire
            ) VALUES (
                %(age)s, %(sexe)s, %(taille)s, %(poids)s, %(imc)s,
                %(tension_systolique)s, %(tension_diastolique)s,
                %(cholesterol)s, %(glycemie)s, %(fumeur)s,
                %(activite_physique)s, %(antecedents_familiaux)s,
                %(traitements)s, %(risque_cardiovasculaire)s
            )
        """, row)

conn.commit()
print("✅ Données insérées avec succès dans patients_complet !")

cur.close()
conn.close()
