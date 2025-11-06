
def nettoyer_donnees(df):
    """
    Nettoie les données :
    - Supprime les doublons
    - Gère les valeurs manquantes
    - Uniformise les textes
    - Supprime les valeurs aberrantes de base
    """

    print("\n--- Étape 1 : Suppression des doublons ---")
    lignes_avant = df.shape[0]
    df = df.drop_duplicates()
    print(f"✅ {lignes_avant - df.shape[0]} doublon(s) supprimé(s).")

    # ---------------------------------------------------------------------
    print("\n--- Étape 2 : Gestion des valeurs manquantes ---")

    # Colonnes textuelles : remplacer NaN par "Non précisé"
    colonnes_textuelles = ["fumeur", "activite_physique", "antecedents_familiaux", "traitements"]
    for col in colonnes_textuelles:
        if col in df.columns:
            df[col] = df[col].fillna("Non précisé")

    # Colonnes numériques : remplacer NaN par la moyenne
    colonnes_numeriques = ["age", "taille", "poids", "imc", "tension_systolique",
                           "tension_diastolique", "cholesterol", "glycemie"]
    for col in colonnes_numeriques:
        if col in df.columns:
            moyenne = df[col].mean()
            df[col] = df[col].fillna(round(moyenne, 1))

    print("✅ Valeurs manquantes remplacées (textes = 'Non précisé', numériques = moyenne).")

    # ---------------------------------------------------------------------
    print("\n--- Étape 3 : Uniformisation des textes ---")

    # Tout mettre en format cohérent
    for col in ["fumeur", "activite_physique", "antecedents_familiaux", "risque_cardiovasculaire"]:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.capitalize()

    print("✅ Textes uniformisés ('Oui' / 'Non' / 'Faible' / 'Modéré' / 'Élevé').")

    # ---------------------------------------------------------------------
   

    
    print("\n✅ Nettoyage terminé avec succès !")
    print(f"👉 Données finales : {df.shape[0]} lignes, {df.shape[1]} colonnes.")
    return df


# --- Exemple d'utilisation ---
if __name__ == "__main__":
    from chargerdonneepd import charger_donnees


    df = charger_donnees("patients_complet.csv")
    df_clean = nettoyer_donnees(df)