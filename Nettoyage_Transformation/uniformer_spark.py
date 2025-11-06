from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, lower, initcap

def uniformiser_textes(df):
    """
    Étape 3 : Uniformisation des textes
    - Supprime les espaces inutiles
    - Met tout en minuscules
    - Met la première lettre en majuscule
    """

    print("\n--- Étape 3 : Uniformisation des textes ---")

    colonnes_textuelles = [
        "fumeur",
        "activite_physique",
        "antecedents_familiaux",
        "risque_cardiovasculaire"
    ]

    # Parcours de chaque colonne et uniformisation
    for col_nom in colonnes_textuelles:
        if col_nom in df.columns:
            df = df.withColumn(
                col_nom,
                initcap(trim(lower(col(col_nom))))
            )

    print("✅ Textes uniformisés avec succès (ex : 'Oui', 'Non', 'Faible', 'Modéré', 'Élevé').")
    return df


# ==========================================================
# Exemple d’utilisation
# ==========================================================
if __name__ == "__main__":
    spark = SparkSession.builder.appName("Uniformisation des textes").getOrCreate()

    # 🔹 Charger les données nettoyées, pas les brutes !
    df_clean = spark.read.csv("patients_nettoyes.csv", header=True, inferSchema=True)

    # 🔹 Appliquer l’uniformisation
    df_uniforme = uniformiser_textes(df_clean)

    # 🔹 Sauvegarder le résultat dans un nouveau dossier
    df_uniforme.write.mode("overwrite").csv("patients_uniformises.csv", header=True)

    print("\n💾 Fichier sauvegardé sous : patients_uniformises.csv/")
    df_uniforme.select(
        "fumeur",
        "activite_physique",
        "antecedents_familiaux",
        "risque_cardiovasculaire"
    ).show(10, truncate=False)
