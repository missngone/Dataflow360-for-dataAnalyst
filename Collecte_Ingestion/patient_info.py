#importation des modules python
import random
import csv

#determination du nombre de patient dans le fichier confi.py
from config import nb_patients, SEED

#initialisation
random.seed(SEED) #pour que les resultats soient reproductibles

#mettre les patients dans une liste 
patients = []

#Générer les données 
for i in range(1,nb_patients +1 ):
    id_patient = i
    age = random.randint(30,79)
    sexe = random.choice(["Homme","Femme"])
    taille = random.randint(150,190)
    poids = random.randint(50,100)
    imc = round (poids / ((taille / 100)**2),1)

#ajouter à la liste des patients 
    patients.append([id_patient,age,sexe,taille,poids,imc])

#mettre ça dans un fichier csv
with open("patient_info.csv","w", newline="",encoding="utf-8") as f:


    writer = csv.writer(f)
    writer.writerow(["id_patient","age","sexe","taille","poids","imc"])
    writer.writerows(patients)

print("Fichier 'patient_info.csv'généré avec succès")