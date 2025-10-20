import os
from datetime import datetime
from controller.chart_controller import generate_comparison_chart, show_chart

RESULTS_DIR = "data/results"
REPORT_PATH = os.path.join(RESULTS_DIR, "rapport.txt")
GRAPH_PATH = os.path.join(RESULTS_DIR, "graph_profit.png")


def _read_result_file(filename: str) -> str:
    """Lit le contenu d’un fichier de résultats s’il existe."""
    path = os.path.join(RESULTS_DIR, filename)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    return f"⚠️ Fichier {filename} introuvable."


def _build_report() -> str:
    """Construit le texte complet du rapport."""
    header = (
        "==================================================\n"
        "          📊 RAPPORT D’ANALYSE DÉCISIONNELLE\n"
        "==================================================\n"
    )
    date_info = f"Date de génération : {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n"
    sep = "\n--------------------------------------------------\n"

    brute_section = "🧠 Résultats de la solution de force brute\n" + sep + _read_result_file("result_bruteforce.txt")
    opti_section = "\n\n🚀 Résultats de la solution optimisée\n" + sep + _read_result_file("result_optimized.txt")

    footer = (
        "\n==================================================\n"
        "Rapport généré automatiquement.\n"
        "Fichier graphique : graph_profit.png\n"
        "==================================================\n"
    )

    return f"{header}{date_info}{sep}{brute_section}{opti_section}{footer}"


def generate_report(show_graph: bool = True):
    """Génère, affiche et sauvegarde le rapport."""
    # Création du dossier au besoin
    os.makedirs(RESULTS_DIR, exist_ok=True)

    report_text = _build_report()

    # Affichage console
    print(report_text)

    # Sauvegarde du rapport
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report_text)
    print(f"✅ Rapport sauvegardé dans : {REPORT_PATH}")

    # Proposer d'ouvrir le graphique
    ok, msg = generate_comparison_chart()
    print(msg)
    if ok:
        print("Voulez-vous ouvrir le graphique maintenant ? (o/n) ", end="")
        c = input().strip().lower()
        if c == "o":
            ok2, msg2 = show_chart()
            print(msg2)
        else:
            print("ℹ️ Ouverture du graphique annulée.")
    elif show_graph:
        print("⚠️ Aucun graphique trouvé à cet emplacement :", GRAPH_PATH)
