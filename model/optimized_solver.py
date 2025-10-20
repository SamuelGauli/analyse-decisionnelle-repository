import os, psutil
from typing import List, Dict, Tuple
from array import array
from math import gcd

from utils.timer import measure_time
from utils.solver_utils import profit_of, format_result_text  # compute_scale peut exister ici

DEFAULT_BUDGET = 500_000
MAX_REASONABLE_BUDGET = 5_000_000
EPS = 1e-9

# --- compute_scale fallback (compact) ---
def _compute_scale_local(prices: List[int], budget: int) -> int:
    if not prices: return 1
    for s in (1000, 100, 10):
        if budget % s == 0 and all(p % s == 0 for p in prices): return s
    g = 0
    for p in prices: g = gcd(g, p)
    for cand in (100,50,25,10,5,2):
        if g >= cand and budget % cand == 0 and all(p % cand == 0 for p in prices): return cand
    return 1

try:
    from utils.solver_utils import compute_scale  # type: ignore
except Exception:
    compute_scale = None

# --- core DP (fast & compact) ---
def _dp_core(actions: List[Dict], budget: int, scale: int) -> Tuple[List[int], int, float]:
    n = len(actions)
    if n == 0: return [], 0, 0.0

    orig_w = [int(a.get("price", 0)) for a in actions]
    vals = [float(profit_of(a)) for a in actions]
    if scale < 1: scale = 1
    if any(w % scale != 0 for w in orig_w) or (budget % scale != 0): scale = 1

    weights = [w // scale for w in orig_w]
    s_budget = budget // scale
    max_cap = min(s_budget, sum(weights))
    if max_cap > MAX_REASONABLE_BUDGET:
        raise MemoryError(f"scaled budget too big (~{(8*(max_cap+1))/(1024*1024):.1f} MB)")

    dp = array('d', [0.0]) * (max_cap + 1)
    # fill dp
    for i in range(n):
        w = weights[i]
        if w <= 0 or w > max_cap: continue
        v = vals[i]
        for c in range(max_cap, w - 1, -1):
            cand = dp[c - w] + v
            if cand > dp[c]: dp[c] = cand

    # zero-weight positive profits
    zero_idxs = [i for i,w in enumerate(weights) if w == 0 and vals[i] > 0]
    extra = sum(vals[i] for i in zero_idxs)

    # find best capacity
    best_cap = 0
    best_val = dp[0] + extra
    for c in range(1, max_cap + 1):
        v = dp[c] + extra
        if v > best_val: best_val, best_cap = v, c

    # reconstruction robust
    chosen, taken, cap = list(zero_idxs), set(zero_idxs), best_cap
    while cap > 0:
        found = False
        for i in range(len(weights)-1, -1, -1):
            if i in taken: continue
            wi = weights[i]
            if wi <= 0 or wi > cap: continue
            if abs(dp[cap] - (dp[cap - wi] + vals[i])) <= EPS:
                chosen.append(i); taken.add(i); cap -= wi; found = True; break
        if not found: break

    total_cost = sum(int(orig_w[i]) for i in chosen)
    total_profit = sum(float(vals[i]) for i in chosen)
    return chosen, int(total_cost), float(total_profit)

# --- public API ---
def run_optimized(actions: List[Dict], budget: int = DEFAULT_BUDGET, scale: int = 1) -> Tuple[List[str], int, float, float]:
    (inds, cost, profit), elapsed = measure_time(_dp_core, actions, budget, scale)
    names = [actions[i]["name"] for i in inds]
    return names, cost, profit, float(elapsed)

def run_optimized_and_save(actions: List[Dict],
                           results_path: str = "data/results/result_optimized.txt",
                           budget: int = DEFAULT_BUDGET,
                           dataset_name: str = "data_test.csv",
                           debug: bool = False) -> Tuple[List[str], int, float, float]:
    prices = [int(a.get("price",0)) for a in actions]
    if compute_scale:
        try: scale = compute_scale(prices, budget)  # type: ignore
        except: scale = _compute_scale_local(prices, budget)
    else:
        scale = _compute_scale_local(prices, budget)
    if debug and scale > 1: print(f"[OPT] scale={scale}")

    (inds, cost, profit), elapsed = measure_time(_dp_core, actions, budget, scale)
    names = [actions[i]["name"] for i in inds]
    try: rss = psutil.Process().memory_info().rss / (1024*1024)
    except: rss = 0.0

    print("Actions retenues :", ", ".join(names) if names else "Aucune")
    print(f"Coût total : {int(cost)} FCFA")
    print(f"Profit total : {profit:.2f} FCFA")
    print(f"Temps d'exécution : {elapsed:.4f} s")
    print(f"Memoire (RSS) : {rss:.2f} MB")

    if debug and names:
        chk_cost = sum(int(actions[i].get("price",0)) for i in inds)
        chk_profit = sum(float(profit_of(actions[i])) for i in inds)
        print(f"[DEBUG] vérif : coût={chk_cost}, profit={chk_profit:.2f}")

    if (names or cost or profit) and os.path.basename(dataset_name) == "data_test.csv":
        os.makedirs(os.path.dirname(results_path), exist_ok=True)
        content = format_result_text(dataset_name, names, cost, profit, elapsed)
        content += f"\nMemoire (RSS) : {rss:.2f} MB\n"
        with open(results_path, "w", encoding="utf-8") as f: f.write(content)
        print(f"✅ Résultat sauvegardé dans : {results_path}")
    elif names or cost or profit:
        print(f"ℹ️ Résultat non sauvegardé (dataset '{dataset_name}' != 'data_test.csv').")

    return names, cost, profit, elapsed
