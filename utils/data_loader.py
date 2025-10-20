import pandas as pd
import os
import unicodedata

def normalize_column(col_name: str):
    """
    Supprime les accents et met en minuscules, retire les espaces.
    """
    if not isinstance(col_name, str):
        return col_name
    col = col_name.strip().lower()
    col = unicodedata.normalize('NFKD', col).encode('ascii', 'ignore').decode('ascii')
    return col

def load_data(file_path: str):
    """
    Charge les données d'un fichier CSV ou Excel.
    Normalise les colonnes et convertit le profit en float.
    Retourne une liste de dictionnaires.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Fichier introuvable : {file_path}")

    # Lecture du fichier CSV ou Excel
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path, sep=";", encoding="latin1")
    elif file_path.endswith(".xlsx") or file_path.endswith(".xls"):
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Format de fichier non supporté (utilisez .csv ou .xlsx)")

    # Nettoyage des colonnes : supprimer accents, minuscules, espaces
    df.columns = [normalize_column(col) for col in df.columns]

    # Mapping vers les noms attendus
    mapping = {
        "actions": "name",
        "cout par action (en euros)": "price",
        "benefice apres 2 ans": "profit_pct"
    }
    df.rename(columns=mapping, inplace=True)

    # Vérification que toutes les colonnes existent
    required_cols = ["name", "price", "profit_pct"]
    for col in required_cols:
        if col not in df.columns:
            raise KeyError(f"Colonne attendue manquante : {col}")

    # Garder uniquement les colonnes utiles
    df = df[required_cols]

    # Nettoyage des données
    df["profit_pct"] = df["profit_pct"].astype(str).str.replace("%", "").astype(float)
    df["price"] = df["price"].astype(float)

    # Conversion en liste de dictionnaires
    data = df.to_dict(orient="records")
    return data


def save_report(content: str, file_path: str):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
