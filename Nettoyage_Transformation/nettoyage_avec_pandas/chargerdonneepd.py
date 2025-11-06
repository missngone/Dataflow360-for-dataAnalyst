import pandas as pd
import os

def charger_donnees(fichier_csv):
    """
    Charge un fichier CSV et vérifie que toutes les colonnes attendues sont présentes.
    Retourne un DataFrame pandas prêt à être nettoyé.
    """

    # 1️⃣ Vérifier si le fichier existe avant lecture
    if not os.path.exists(fichier_csv):
        print(f"❌ Fichier {fichier_csv} introuvable.")
        return None

    # 2️⃣ Liste officielle des colonnes attendues
    colonnes_attendues = [
        'id_patient', 'age', 'sexe', 'taille', 'poids', 'imc',
        'tension_systolique', 'tension_diastolique',
        'cholesterol', 'glycemie', 'fumeur', 'activite_physique',
        'antecedents_familiaux', 'traitements', 'risque_cardiovasculaire'
    ]

    # 3️⃣ Lecture du fichier CSV avec pandas
    try:
        df = pd.read_csv(fichier_csv, encoding='utf-8')
    except Exception as e:
        print(f"❌ Erreur lors de la lecture du fichier : {e}")
        return None

    # 4️⃣ Vérifier si toutes les colonnes attendues sont présentes
    colonnes_manquantes = [col for col in colonnes_attendues if col not in df.columns]
    if colonnes_manquantes:
        print(f"⚠️ Colonnes manquantes dans le fichier : {colonnes_manquantes}")
    else:
        print("✅ Toutes les colonnes attendues sont présentes.")

    # 5️⃣ Afficher un petit aperçu du jeu de données
    print("\n--- Aperçu des 3 premières lignes ---")
    print(df.head(3))

    # 6️⃣ Vérifier les types de colonnes
    print("\n--- Types de colonnes ---")
    print(df.dtypes)

    # 7️⃣ Afficher la taille du jeu de données
    print(f"\n✅ Données chargées avec succès : {df.shape[0]} lignes et {df.shape[1]} colonnes.")

    return df


# --- Exemple d’utilisation ---
if __name__ == "__main__":
    df_patients = charger_donnees("patients_complet.csv")
