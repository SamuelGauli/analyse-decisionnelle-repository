from typing import Dict, List

def profit_of(action: Dict) -> float:
    """Calcule le profit d'une action."""
    if "profit" in action:
        return float(action["profit"])
    pct = float(action.get("profit_pct", 0))
    price = float(action.get("price", 0))
    return price * pct / 100.0

def format_result_text(dataset_name: str, names: List[str], total_cost: int, total_profit: float, elapsed: float) -> str:
    """Formate le texte des résultats pour affichage ou sauvegarde."""
    lines = []
    lines.append(f"Dataset: {dataset_name}")
    lines.append("")
    lines.append(f"Actions retenues : {', '.join(names) if names else 'Aucune'}")
    lines.append(f"Coût total : {int(total_cost)}")
    lines.append(f"Profit total : {total_profit:.2f}")
    lines.append(f"Temps d'exécution : {elapsed:.4f} s")
    return "\n".join(lines)
