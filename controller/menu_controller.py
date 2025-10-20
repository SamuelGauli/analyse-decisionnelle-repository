import os
from utils.data_loader import load_data
from utils.validator import validate_data
from model.brute_force_solver import run_bruteforce_and_save
from model.optimized_solver import run_optimized_and_save
from controller.report_controller import generate_report

# -------- Choix du fichier CSV --------
def choose_csv(data_folder="data"):
    files = [f for f in os.listdir(data_folder) if f.endswith(".csv")]
    if not files:
        print("Aucun fichier CSV trouvé dans", data_folder)
        return None

    print("\nFichiers CSV disponibles :")
    for i, f in enumerate(files, 1):
        print(f"{i}. {f}")

    while True:
        choice = input(f"Choisissez un fichier (1-{len(files)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(files):
            selected_file = os.path.join(data_folder, files[int(choice)-1])
            print(f"Vous avez choisi : {files[int(choice)-1]}\n")
            return selected_file
        else:
            print("Choix invalide, réessayez.")


# -------- Chargement et validation factorisés --------
def load_and_validate_data():
    file_path = choose_csv()
    if not file_path:
        return None

    try:
        data = load_data(file_path)
    except Exception as e:
        print(f"Erreur lors du chargement du fichier : {e}")
        return None

    valid_data = validate_data(data)
    if not valid_data:
        print("Aucune action valide dans ce fichier.\n")
        return None

    print(f"{len(valid_data)} actions valides sur {len(data)} au total.\n")
    return valid_data


# -------- Menu principal --------
def run_menu():
    while True:
        print("="*50)
        print("     🧠  ANALYSE DÉCISIONNELLE - MENU PRINCIPAL")
        print("="*50)
        print("1. Exécuter la solution de force brute")
        print("2. Exécuter la solution optimisée")
        print("3. Générer le rapport d’essai")
        print("0. Quitter")
        print("-"*50)

        choice = input("Choisissez une option : ").strip()

        if choice == "0":
            print("Au revoir !")
            break

        elif choice == "1":
            valid_data = load_and_validate_data()
            if not valid_data:
                continue
            print("🟢 Lancement de la solution de force brute...")
            run_bruteforce_and_save(valid_data, results_path="data/results/result_bruteforce.txt",
                       budget=500_000, max_items=20, dataset_name="data_test.csv")

        elif choice == "2":
            valid_data = load_and_validate_data()
            if not valid_data:
                continue
            print("🟢 Lancement de la solution optimisée...")
            run_optimized_and_save(valid_data, results_path="data/results/result_optimized.txt",
                       budget=500_000, dataset_name="data_test.csv")

        elif choice == "3":
            results_dir = os.path.join("data", "results")
            brute_file = os.path.join(results_dir, "result_bruteforce.txt")
            opt_file = os.path.join(results_dir, "result_optimized.txt")

            print("Vérification des résultats pour data_test.csv...")
            exists_brute = os.path.exists(brute_file)
            exists_opt = os.path.exists(opt_file)

            print(f" - result_bruteforce.txt {'trouvé' if exists_brute else 'manquant'}")
            print(f" - result_optimized.txt {'trouvé' if exists_opt else 'manquant'}")

            if not (exists_brute and exists_opt):
                print("\n❗ Les deux résultats nécessaires ne sont pas présents. Exécutez d'abord les algorithmes.")
                continue

            print("\n🟢 Génération du rapport d’essai...")
            generate_report(show_graph=True)

        else:
            print("Choix invalide, réessayez.\n")
