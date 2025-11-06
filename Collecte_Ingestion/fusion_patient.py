import csv
from collections import defaultdict

# --- Lire les fichiers sources ---
with open("patient_info.csv", newline="", encoding="utf-8") as f:
    patients = list(csv.DictReader(f))

with open("medical_data.csv", newline="", encoding="utf-8") as f:
    medical = list(csv.DictReader(f))

with open("traitements.csv", newline="", encoding="utf-8") as f:
    traitements = list(csv.DictReader(f))

# --- Fusion des données personnelles et médicales ---
patients_dict = {}
for p, m in zip(patients, medical):
    id_patient = int(p["id_patient"])
    patients_dict[id_patient] = {
        "age": int(p["age"]),
        "sexe": p["sexe"],
        "taille": float(p["taille"]),  # ➕ ajout taille
        "poids": float(p["poids"]),    # ➕ ajout poids
        "imc": float(p["imc"]),
        "tension_systolique": int(m["tension_systolique"]),
        "tension_diastolique": int(m["tension_diastolique"]),
        "cholesterol": int(m["cholesterol"]),
        "glycemie": int(m["glycemie"]),
        "fumeur": m["fumeur"],
        "activite_physique": m["activite_physique"],
        "antecedents_familiaux": m["antecedents_familiaux"],
        "traitements": []  # On remplira cette liste ensuite
    }

# --- Regroupement des traitements par patient ---
for t in traitements:
    id_patient = int(t["id_patient"])
    traitement_info = f"{t['medicament']} {t['dose_mg']}mg {t['frequence_par_jour']}/jour depuis {t['debut_traitement']}"
    if id_patient in patients_dict:
        patients_dict[id_patient]["traitements"].append(traitement_info)

# --- Calcul du risque cardiovasculaire ---
for patient in patients_dict.values():
    score = 0
    if patient["age"] > 60:
        score += 2
    if patient["imc"] > 28:
        score += 2
    if patient["tension_systolique"] > 140:
        score += 2
    if patient["cholesterol"] > 240:
        score += 2
    if patient["glycemie"] > 126:
        score += 2
    if patient["fumeur"] == "Oui":
        score += 1
    if patient["activite_physique"] == "Faible":
        score += 1
    if patient["antecedents_familiaux"] == "Oui":
        score += 2

    if score <= 3:
        patient["risque_cardiovasculaire"] = "Faible"
    elif score <= 7:
        patient["risque_cardiovasculaire"] = "Modéré"
    else:
        patient["risque_cardiovasculaire"] = "Élevé"

# --- Préparer les données pour l'écriture CSV ---
patients_complet = []
for id_patient, data in patients_dict.items():
    data["traitements"] = ", ".join(data["traitements"]) if data["traitements"] else "Aucun"
    data["id_patient"] = id_patient
    patients_complet.append(data)

# --- Écriture du fichier final CSV ---
fieldnames = [
    "id_patient", "age", "sexe", "taille", "poids", "imc",
    "tension_systolique", "tension_diastolique",
    "cholesterol", "glycemie",
    "fumeur", "activite_physique", "antecedents_familiaux",
    "traitements", "risque_cardiovasculaire"
]

with open("patients_complet.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(patients_complet)

print("✅ Fichier 'patients_complet.csv' généré avec succès !")
