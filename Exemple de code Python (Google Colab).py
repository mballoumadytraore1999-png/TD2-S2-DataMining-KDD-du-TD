Exemple de code Python (Google Colab)
import pandas as pd

# Charger le dataset CSV
df = pd.read_csv("ventes_fictives_500_lignes.csv")

# Afficher les premières lignes
print(df.head())

# Vérifier les informations du dataset
print(df.info())

# Supprimer les doublons
df = df.drop_duplicates()

# Remplacer les valeurs manquantes
df = df.fillna(0)

# Créer une nouvelle colonne Chiffre_Affaires
df["Chiffre_Affaires"] = df["Quantite"] * df["Prix_Unitaire"]

# Afficher les statistiques
print(df.describe())
