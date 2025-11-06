import csv

# === Lecture des deux fichiers sources ===
with open("patient_info.csv", newline="", encoding="utf-8") as f1, \
     open("medical_data.csv", newline="", encoding="utf-8") as f2:

    patients = list(csv.DictReader(f1))
    medical = list(csv.DictReader(f2))

patients_risque = []

# === Analyse du risque pour chaque patient ===
for p, m in zip(patients, medical):
    id_patient = int(p["id_patient"])
    age = int(p["age"])
    sexe = p["sexe"]

    # Taille et poids ajoutés ici 👇🏽
    taille = float(p["taille"])  # en cm
    poids = float(p["poids"])    # en kg

    # Calcul IMC si pas déjà présent dans le fichier
    if "imc" in p and p["imc"]:
        imc = float(p["imc"])
    else:
        imc = round(poids / ((taille / 100) ** 2), 2)

    tension_systolique = int(m["tension_systolique"])
    tension_diastolique = int(m["tension_diastolique"])
    cholesterol = int(m["cholesterol"])
    glycemie = int(m["glycemie"])
    fumeur = m["fumeur"]
    activite_physique = m["activite_physique"]
    antecedents = m["antecedents_familiaux"]
    
    # === Calcul du score de risque ===
    score = 0
    if age > 60:
        score += 2
    if imc > 28:
        score += 2
    if tension_systolique > 140:
        score += 2
    if cholesterol > 240:
        score += 2
    if glycemie > 126:
        score += 2
    if fumeur == "Oui":
        score += 1
    if activite_physique == "Faible":
        score += 1
    if antecedents == "Oui":
        score += 2

    # === Classification du risque ===
    if score <= 3:
        risque = "Faible"
    elif score <= 7:
        risque = "Modéré"
    else:
        risque = "Élevé"

    # === Ajout dans la liste finale ===
    patients_risque.append({
        "id_patient": id_patient,
        "age": age,
        "sexe": sexe,
        "taille": taille,
        "poids": poids,
        "imc": imc,
        "tension_systolique": tension_systolique,
        "tension_diastolique": tension_diastolique,
        "cholesterol": cholesterol,
        "glycemie": glycemie,
        "fumeur": fumeur,
        "activite_physique": activite_physique,
        "antecedents_familiaux": antecedents,
       
        "risque_cardiovasculaire": risque
    })

# === Écriture du nouveau fichier CSV ===
with open("patients_risque.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=patients_risque[0].keys())
    writer.writeheader()
    writer.writerows(patients_risque)

print("✅ Fichier 'patients_risque.csv' généré avec succès !")
