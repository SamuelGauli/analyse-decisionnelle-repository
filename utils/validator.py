# utils/validator.py

def validate_data(data):
    """
    Vérifie la validité des données :
    - chaque action doit avoir un nom, un prix et un profit_pct
    - prix > 0 et profit_pct > 0
    Retourne une liste filtrée de données valides.
    """

    valid_data = []
    invalid_entries = []

    for action in data:
        name = action.get("name")
        price = action.get("price", 0)
        profit = action.get("profit_pct", 0)

        if not name or price <= 0 or profit <= 0:
            invalid_entries.append(name if name else "Nom manquant")
            continue

        valid_data.append({
            "name": name,
            "price": price,
            "profit_pct": profit
        })

    if invalid_entries:
        print(f"⚠️ Actions invalides ignorées : {', '.join(invalid_entries)}")

    return valid_data
