# ==========================================================
# 2️⃣ NETTOYAGE : DOUBLONS + VALEURS MANQUANTES
# ==========================================================

from pyspark.sql import SparkSession
from pyspark.sql.functions import mean, when, col, lit
from pyspark.sql import functions as F


def nettoyer_donnees_spark(df):
    """
    Nettoie un DataFrame Spark :
    - Supprime les doublons
    - Remplace les valeurs manquantes :
        • Textes => "Non précisé"
        • Nombres => moyenne de la colonne
    """

    print("\n--- Étape 1 : Suppression des doublons ---")
    lignes_avant = df.count()
    df = df.dropDuplicates()
    print(f"✅ {lignes_avant - df.count()} doublon(s) supprimé(s).")

    # ------------------------------------------------------------
    print("\n--- Étape 2 : Gestion des valeurs manquantes ---")

    # Colonnes textuelles
    colonnes_textuelles = [
        "fumeur", "activite_physique",
        "antecedents_familiaux", "traitements"
    ]
    for col_nom in colonnes_textuelles:
        if col_nom in df.columns:
            df = df.fillna({col_nom: "Non précisé"})

    # Colonnes numériques
    colonnes_numeriques = [
        "age", "taille", "poids", "imc",
        "tension_systolique", "tension_diastolique",
        "cholesterol", "glycemie"
    ]
    for col_nom in colonnes_numeriques:
        if col_nom in df.columns:
            moyenne_val = df.select(F.mean(col(col_nom))).collect()[0][0]
            df = df.withColumn(
                col_nom,
                when(col(col_nom).isNull(), F.round(F.lit(moyenne_val), 1)).otherwise(col(col_nom))
            )

    print("✅ Valeurs manquantes remplacées correctement.")

    # ------------------------------------------------------------
    print("\n✅ Nettoyage terminé avec succès !")
    print(f"👉 Données finales : {df.count()} lignes, {len(df.columns)} colonnes.")

    return df


# ==========================================================
# Exemple d'utilisation
# ==========================================================
if __name__ == "__main__":
    spark = SparkSession.builder.appName("Nettoyage Données des patients").getOrCreate()

    # 1️⃣ Charger le fichier brut
    df = spark.read.csv("patients_complet.csv", header=True, inferSchema=True)
    print("\n✅ Données chargées avec succès !")

    # 2️⃣ Nettoyer les données
    df_clean = nettoyer_donnees_spark(df)

    # 3️⃣ Sauvegarder les données nettoyées dans un dossier CSV
    df_clean.write.mode("overwrite").csv("patients_nettoyes.csv", header=True)
    print("\n💾 Fichier nettoyé sauvegardé sous : patients_nettoyes.csv/")
