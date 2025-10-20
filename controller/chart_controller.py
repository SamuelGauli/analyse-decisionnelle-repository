import os
import re
import webbrowser
from typing import Dict, Tuple

import matplotlib.pyplot as plt


RESULTS_DIR_DEFAULT = os.path.join("data", "results")
GRAPH_FILENAME_DEFAULT = os.path.join(RESULTS_DIR_DEFAULT, "graph_profit.png")


def _read_result_file(path: str) -> str:
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def _parse_result_text(text: str) -> Dict[str, float]:
    def _extract(pattern, cast=float, default=0.0):
        m = re.search(pattern, text)
        if not m:
            return default
        try:
            return cast(m.group(1))
        except Exception:
            return default

    cost = _extract(r"Coût total\s*:\s*(\d+)", int, 0)
    profit = _extract(r"Profit total\s*:\s*([\d.]+)", float, 0.0)
    time = _extract(r"Temps d'exécution\s*:\s*([\d.]+)", float, 0.0)
    # chercher "Memoire (RSS) : X" ou "Memoire : X"
    memory = _extract(r"Memoire\s*\(RSS\)\s*:\s*([\d.]+)", float, 0.0)
    if memory == 0.0:
        memory = _extract(r"Memoire\s*:\s*([\d.]+)", float, 0.0)
    return {"cost": cost, "profit": profit, "time": time, "memory": memory}


def generate_comparison_chart(results_dir: str = RESULTS_DIR_DEFAULT,
                              out_path: str = GRAPH_FILENAME_DEFAULT) -> Tuple[bool, str]:
    brute_path = os.path.join(results_dir, "result_bruteforce.txt")
    opt_path = os.path.join(results_dir, "result_optimized.txt")

    brute_text = _read_result_file(brute_path)
    opt_text = _read_result_file(opt_path)

    if not brute_text and not opt_text:
        return False, f"Aucun fichier de résultat trouvé dans {results_dir}."

    brute = _parse_result_text(brute_text) if brute_text else {"cost": 0, "profit": 0.0, "time": 0.0, "memory": 0.0}
    opti = _parse_result_text(opt_text) if opt_text else {"cost": 0, "profit": 0.0, "time": 0.0, "memory": 0.0}

    # Données
    labels = ["Force brute", "Optimisée"]
    profits = [brute["profit"], opti["profit"]]
    costs = [brute["cost"], opti["cost"]]
    times = [brute["time"], opti["time"]]
    memories = [brute["memory"], opti["memory"]]

    # Calcul des ratios (sûrs)
    accel = None
    if opti["time"] > 0:
        accel = brute["time"] / opti["time"]
    else:
        accel = float("inf") if brute["time"] > 0 else 0.0

    mem_gain_pct = None
    if brute["memory"] > 0:
        mem_gain_pct = (brute["memory"] - opti["memory"]) / brute["memory"] * 100.0
    else:
        mem_gain_pct = 0.0

    # Préparer dossier
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    # Plot : barres groupées pour profit & coût
    x = range(len(labels))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar([i - width/2 for i in x], profits, width=width, label="Profit (FCFA)")
    ax.bar([i + width/2 for i in x], costs, width=width, label="Coût (FCFA)")

    # Optionnel : afficher temps et mémoire sous chaque barre groupée
    for i, (t, m) in enumerate(zip(times, memories)):
        label = f"t={t:.2f}s\nm={m:.2f}MB"
        ax.text(
            i, 
            min(profits[i], costs[i]) * 0.02,  # Position du texte
            label,
            ha="center", 
            va="bottom", 
            fontsize=9
        )


    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylabel("Montant (FCFA)")
    ax.set_title("Comparaison : Profit et Coût — Force brute vs Optimisée")
    ax.legend()

    # Boîte de texte à droite avec ratios
    bbox_props = dict(boxstyle="round,pad=0.6", edgecolor="black", linewidth=0.5)
    accel_text = f"Accélération :\n  {accel:.2f}× plus rapide" if accel != float("inf") else "Accélération : inf (opt. time = 0)"
    mem_text = f"Gain mémoire :\n  {mem_gain_pct:.1f}%"
    same_profit_text = "Résultats :\n  Identiques " if abs(brute["profit"] - opti["profit"]) < 1e-6 else "Résultats :\n  Différents "
    info_text = f"{accel_text}\n\n{mem_text}\n\n{same_profit_text}"

    # positionner la textbox dans la figure (à droite)
    ax.text(1.05, 0.5, info_text, transform=ax.transAxes, fontsize=10,
            verticalalignment='center', bbox=bbox_props)

    fig.tight_layout(rect=[0, 0, 0.85, 1.0])  # laisse de l'espace à droite pour la textbox
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)

    return True, f"Graphique généré : {out_path}"


def show_chart(path: str = GRAPH_FILENAME_DEFAULT) -> Tuple[bool, str]:
    if not os.path.exists(path):
        return False, f"Fichier introuvable : {path}"
    webbrowser.open(path)
    return True, f"Ouverture du graphique : {path}"
