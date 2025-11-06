import pandas as pd

def transformer_donnees(df):
    """
    Transforme et standardise les données patients :
    - Corrige les unités (ex: taille en mètres)
    - Recalcule l'IMC si nécessaire
    - Crée des indicateurs médicaux
    - Uniformise les textes
    """

    print("\n=== 🚀 Étape 2 : Standardisation et Transformation ===")

    # ---------------------------------------------------------------------
    # 1️⃣ Vérifier et corriger la taille (en m)
    print("\n--- Vérification de la taille ---")
    if df["taille"].mean() > 10:  # Si la taille semble être en cm
        print("📏 Conversion des tailles de cm vers mètres...")
        df["taille"] = df["taille"] / 100

    # ---------------------------------------------------------------------
    # 2️⃣ Recalcul de l'IMC (au cas où des erreurs existent)
    print("\n--- Recalcul de l'IMC ---")
    df["imc_calcule"] = (df["poids"] / (df["taille"] ** 2)).round(1)
    # Comparons avec l'ancien IMC pour détection d'écarts
    ecart_moyen = (df["imc_calcule"] - df["imc"]).abs().mean()
    print(f"ℹ️ Écart moyen entre IMC recalculé et original : {ecart_moyen:.2f}")
    df["imc"] = df["imc_calcule"]
    df.drop(columns=["imc_calcule"], inplace=True)

    # ---------------------------------------------------------------------
    # 3️⃣ Création de colonnes dérivées
    print("\n--- Création d'indicateurs de santé ---")

    df["tension_elevee"] = df.apply(
        lambda x: "Oui" if x["tension_systolique"] > 140 or x["tension_diastolique"] > 90 else "Non",
        axis=1
    )

    df["cholesterol_eleve"] = df["cholesterol"].apply(
        lambda x: "Oui" if x > 240 else "Non"
    )

    df["glycemie_elevee"] = df["glycemie"].apply(
        lambda x: "Oui" if x > 126 else "Non"
    )

    # Profil santé (résumé global)
    def determiner_profil(row):
        if row["tension_elevee"] == "Oui" or row["cholesterol_eleve"] == "Oui" or row["glycemie_elevee"] == "Oui":
            return "À surveiller"
        elif row["risque_cardiovasculaire"] in ["Élevé", "Modéré"]:
            return "À surveiller"
        else:
            return "Bon"

    df["profil_sante"] = df.apply(determiner_profil, axis=1)

    # ---------------------------------------------------------------------
    # 4️⃣ Uniformisation des textes
    print("\n--- Uniformisation des textes ---")
    colonnes_texte = ["sexe", "fumeur", "activite_physique", "antecedents_familiaux",
                      "tension_elevee", "cholesterol_eleve", "glycemie_elevee", "profil_sante"]

    for col in colonnes_texte:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.capitalize()

    print("✅ Textes uniformisés avec succès.")

    # ---------------------------------------------------------------------
    # 5️⃣ Sauvegarde du fichier transformé
    fichier_sortie = "patients_clean.csv"
    df.to_csv(fichier_sortie, index=False, encoding="utf-8")

    print(f"\n✅ Fichier '{fichier_sortie}' créé avec succès !")
    print(f"👉 Données finales : {df.shape[0]} lignes, {df.shape[1]} colonnes.")

    return df


# --- Exemple d'utilisation ---
if __name__ == "__main__":
    # On importe la fonction du fichier précédent pour charger les données
    from nettoyagepd import nettoyer_donnees
    from chargerdonneepd import charger_donnees

    # 1️⃣ Charger les données nettoyées
    df = charger_donnees("patients_complet.csv")

    # 2️⃣ Nettoyer avant la transformation
    df_clean = nettoyer_donnees(df)

    # 3️⃣ Transformer et standardiser
    df_final = transformer_donnees(df_clean)
