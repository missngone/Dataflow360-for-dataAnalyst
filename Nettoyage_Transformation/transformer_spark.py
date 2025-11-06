from pyspark.sql import SparkSession
from pyspark.sql.functions import when, col, round

def transformer_donnees(df):
    """
    Étape 4 : Transformation et enrichissement des données
    - Recalcule l’IMC
    - Catégorise l’IMC
    - Calcule un score de risque cardiovasculaire
    """

    print("\n--- Étape 4 : Transformation et enrichissement ---")

    # 1️⃣ Recalcul de l’IMC
    df = df.withColumn("imc", round(col("poids") / (col("taille") / 100) ** 2, 1))

    # 2️⃣ Catégorisation de l’IMC
    df = df.withColumn(
        "categorie_imc",
        when(col("imc") < 18.5, "Maigreur")
        .when((col("imc") >= 18.5) & (col("imc") < 25), "Normal")
        .when((col("imc") >= 25) & (col("imc") < 30), "Surpoids")
        .otherwise("Obésité")
    )

    # 3️⃣ Calcul du risque cardiovasculaire
    df = df.withColumn(
        "risque_cardiovasculaire",
        when(
            (col("age") > 60)
            | (col("tension_systolique") > 140)
            | (col("cholesterol") > 240)
            | (col("glycemie") > 126)
            | (col("fumeur") == "Oui")
            | (col("activite_physique") == "Faible")
            | (col("antecedents_familiaux") == "Oui"),
            "Élevé"
        )
        .when(
            (col("imc") > 28)
            | (col("tension_systolique").between(130, 140))
            | (col("cholesterol").between(200, 240))
            | (col("glycemie").between(110, 126)),
            "Modéré"
        )
        .otherwise("Faible")
    )

    print("✅ Données enrichies avec succès !")
    return df


# ==========================================================
# Exemple d’utilisation
# ==========================================================
if __name__ == "__main__":
    spark = SparkSession.builder.appName("Transformation des données patients").getOrCreate()

    # Charger les données uniformisées
    df = spark.read.csv("patients_uniformises.csv", header=True, inferSchema=True)

    # Appliquer la transformation
    df_transforme = transformer_donnees(df)

    # Sauvegarder le résultat
    df_transforme.write.mode("overwrite").csv("patients_transformes.csv", header=True)

    print("\n💾 Données transformées sauvegardées dans : patients_transformes.csv/")
    df_transforme.select("id_patient", "age", "imc", "categorie_imc", "risque_cardiovasculaire").show(10)
