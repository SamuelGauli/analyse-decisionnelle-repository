from itertools import combinations
from typing import List, Dict, Tuple
import os
import psutil

from utils.timer import measure_time
from utils.solver_utils import profit_of, format_result_text  # <-- import des fonctions partagées

DEFAULT_BUDGET = 500000

def _brute_core(actions: List[Dict], budget: int) -> Tuple[List[str], int, float]:
    n = len(actions)
    prices = [int(a.get("price", 0)) for a in actions]
    profits = [profit_of(a) for a in actions]  # utilisation de profit_of provenant de solver_utils

    best_profit = 0.0
    best_combo = []

    # parcourir toutes tailles de combinaisons
    for r in range(1, n + 1):
        for combo in combinations(range(n), r):
            total_cost = 0
            total_profit = 0.0
            # addition "digit by digit"
            for i in combo:
                total_cost += prices[i]
                total_profit += profits[i]
            if total_cost <= budget and total_profit > best_profit:
                best_profit = total_profit
                best_combo = list(combo)

    names = [actions[i]["name"] for i in best_combo]
    total_cost = sum(prices[i] for i in best_combo)
    return names, int(total_cost), float(best_profit)

def run_bruteforce(actions: List[Dict], budget: int = DEFAULT_BUDGET, max_items: int = 20) -> Tuple[List[str], int, float, float]:
    n = len(actions)
    if n == 0:
        return [], 0, 0.0, 0.0

    if n > max_items:
        print(f"⚠️ Trop d'actions pour la force brute (n={n} > max_items={max_items}).")
        print("→ Utilisez la solution optimisée pour ce dataset ou réduisez max_items pour forcer (risqué).")
        return [], 0, 0.0, 0.0

    (names, total_cost, total_profit), elapsed = measure_time(_brute_core, actions, budget)
    return names, total_cost, total_profit, float(elapsed)

def run_bruteforce_and_save(actions: List[Dict], results_path: str = "data/results/result_bruteforce.txt",
                           budget: int = DEFAULT_BUDGET, max_items: int = 20, dataset_name: str = "data_test.csv") -> Tuple[List[str], int, float, float]:

    names, total_cost, total_profit, elapsed = run_bruteforce(actions, budget=budget, max_items=max_items)

    # Mesure mémoire RSS du process (faible overhead)
    try:
        proc = psutil.Process()
        rss_mb = proc.memory_info().rss / (1024 * 1024)
    except Exception:
        rss_mb = 0.0

    # affichage console
    print("Actions retenues :", ", ".join(names) if names else "Aucune")
    print(f"Coût total : {int(total_cost)} FCFA")
    print(f"Profit total : {total_profit:.2f} FCFA")
    print(f"Temps d'exécution : {elapsed:.4f} s")
    print(f"Memoire (RSS) : {rss_mb:.2f} MB")

    # sauvegarde (ne rien écrire si résultat vide)
    if names or total_cost or total_profit:
        os.makedirs(os.path.dirname(results_path), exist_ok=True)
        content = format_result_text(dataset_name, names, total_cost, total_profit, elapsed)  # utilisation de format_result_text
        content += f"\nMemoire (RSS) : {rss_mb:.2f} MB\n"
        with open(results_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✅ Résultat sauvegardé dans : {results_path}")
    else:
        print("Aucun résultat à sauvegarder (force brute non exécutée).")

    return names, total_cost, total_profit, elapsed
