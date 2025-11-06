# ==========================================================
# 1️⃣ CHARGER LES DONNÉES AVEC PYSPARK
# ==========================================================

from pyspark.sql import SparkSession

def charger_donnees_spark(chemin_fichier):
    """
    Charge un fichier CSV avec PySpark et retourne un DataFrame Spark.
    """

    # Création ou récupération d'une session Spark
    spark = SparkSession.builder \
        .appName("Nettoyage Données des patients") \
        .getOrCreate()

    # Chargement du CSV
    df = spark.read.csv(
        chemin_fichier,
        header=True,     # La première ligne contient les noms des colonnes
        inferSchema=True # Détection automatique du type de chaque colonne
    )

    print("\n✅ Données chargées avec succès !")
    print(f"👉 Nombre de lignes : {df.count()}")
    print(f"👉 Nombre de colonnes : {len(df.columns)}")
    print("\n--- Aperçu des données ---")
    df.show(5)  # Affiche les 5 premières lignes

    return df


# Exemple d’utilisation
if __name__ == "__main__":
    df_spark = charger_donnees_spark("patients_complet.csv")
