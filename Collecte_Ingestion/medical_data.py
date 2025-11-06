#importation des modules python
import random
import csv

#determination du nombre de patient dans le fichier confi.py
from config import nb_patients, SEED

#initialisation
random.seed(SEED) #pour que les resultats soient reproductibles

#mettre les patients dans une liste 
medical_data = []

#Générer les données 
for i in range(1,nb_patients +1 ):
    id_patient = i
    tension_diastolique = random.randint(100,180)
    tension_systolique = random.randint(60,120)
    cholesterol = random.randint(150,300)
    glycemie = random.randint(70,200)

    #Par rapport aux réalité du sénégal
    fumeur = random.choices(["Oui", "Non"], weights=[15, 85])[0]
    activite_physique = random.choices(["Faible", "Modérée", "Élevée"], weights=[30, 50, 20])[0]
    antecedents_familiaux = random.choices(["Oui", "Non"], weights=[25, 75])[0]


#ajouter à la liste des patients 
    medical_data.append([id_patient,tension_diastolique,tension_systolique,cholesterol,glycemie,fumeur,activite_physique,antecedents_familiaux])

#mettre ça dans un fichier csv
with open("medical_data.csv","w", newline="",encoding="utf-8") as f:


    writer = csv.writer(f)
    writer.writerow(["id_patient","tension_diastolique","tension_systolique","cholesterol","glycemie","fumeur","activite_physique","antecedents_familiaux"])
    writer.writerows(medical_data)

print("Fichier 'medical_data.csv'généré avec succès")