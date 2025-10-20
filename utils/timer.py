# utils/timer.py

import time

def measure_time(func, *args, **kwargs):
    """
    Mesure le temps d'exécution d'une fonction.
    Retourne (résultat_de_la_fonction, temps_en_secondes)
    """
    start = time.time()
    result = func(*args, **kwargs)
    end = time.time()
    elapsed = end - start
    return result, elapsed