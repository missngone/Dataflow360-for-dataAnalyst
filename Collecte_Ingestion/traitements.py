import random
import csv
from datetime import datetime, timedelta
from config import nb_patients, SEED

random.seed(SEED)

# Liste de médicaments courants pour les maladies cardiovasculaires
medicaments = [
    "Statine", "Anti-hypertenseur", "Aspirine", "Bêta-bloquant",
    "Inhibiteur de l'ACE", "Diurétique"
]

traitements = []

for patient_id in range(1, nb_patients + 1):
    # Chaque patient peut avoir 0, 1 ou 2 traitements
    nb_traitements = random.choices([0, 1, 2], weights=[20, 60, 20])[0]
    
    for _ in range(nb_traitements):
        medicament = random.choice(medicaments)
        # Dose réaliste selon le type de médicament (en mg)
        dose_mg = random.randint(5, 80)
        frequence_par_jour = random.randint(1, 3)
        # Date de début aléatoire entre 2015 et 2025
        start_year = random.randint(2015, 2025)
        start_month = random.randint(1, 12)
        start_day = random.randint(1, 28)  # simplification pour éviter invalidité
        debut_traitement = datetime(start_year, start_month, start_day).strftime("%Y-%m-%d")
        
        traitements.append([
            patient_id, medicament, dose_mg, frequence_par_jour, debut_traitement
        ])

# Écriture du fichier CSV
with open("traitements.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "id_patient", "medicament", "dose_mg", "frequence_par_jour", "debut_traitement"
    ])
    writer.writerows(traitements)

print("✅ Fichier 'traitements.csv' généré avec succès !")
