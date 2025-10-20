# PROJET ANALYSE DECISIONNELLE


## À propos
Une société souhaite améliorer les recommandations d’investissement court terme (horizon = 2 ans) pour ses 
clients. Chaque client dispose d’un budget maximal limité (500 000 F CFA). L’objectif est de proposer un 
ensemble d’actions à acheter (au plus une fois par action, pas de fractions) pour maximiser le bénéfice total 
après 2 ans


## Table des matières

- 🪧 [À propos](#à-propos)
- 📦 [Prérequis](#prérequis)
- 🚀 [Installation](#installation)
- 🛠️ [Utilisation](#utilisation)
- 📚 [Documentation](#documentation)


## Prérequis

1. Python
Description : Langage de programmation utilisé pour l’application. Toutes les fonctionnalités du projet sont écrites en Python.
Documentation : https://www.python.org/doc/

2. pip
Description : Gestionnaire de paquets Python pour installer les dépendances nécessaires.
Documentation : https://pip.pypa.io/en/stable/

3. git (optionnel)
Description : Gestionnaire de versions pour cloner le projet, gérer les modifications et partager le code.
Documentation : https://git-scm.com/doc


## Installation et Utilisation

1. Cloner le dépôt
Télécharge le projet depuis GitHub (ou un autre hébergement) :
git clone https://github.com/ton-utilisateur/nom-du-projet.git
cd nom-du-projet
(Si tu n’as pas Git : Télécharge-le ici https://git-scm.com/downloads )

2. Créer un environnement virtuel (recommandé)
Cela permet d’isoler les dépendances du projet :
python -m venv venv
Puis activer l’environnement virtuel :
Windows : venv\Scripts\activate
macOS / Linux : source venv/bin/activate

3. Installer les dépendances
Toutes les librairies nécessaires sont listées dans requirements.txt.
pip install -r requirements.txt
Si tu veux vérifier que tout s’est bien installé :
pip list

4. Lancer le programme
Exécute simplement :
python main.py
Le menu s’affichera dans la console :
==================================================
     🧠  ANALYSE DÉCISIONNELLE - MENU PRINCIPAL
==================================================
1.Exécuter la solution de force brute
2.Exécuter la solution optimisée
3.Générer le rapport d’essai
0.Quitter
--------------------------------------------------

5. Résultats générés
Une fois exécuté :
Les résultats textuels se trouvent dans :
data/results/result_optimized.txt
data/results/result_bruteforce.txt

Les graphiques de comparaison sont enregistrés dans :
data/results/chart_comparison.png

Le rapport final est dans :
data/results/report_summary.txt


## Documentation

1. Python
Documentation : https://www.python.org/doc/

2. pip
Documentation : https://pip.pypa.io/en/stable/

3. git (optionnel)
Documentation : https://git-scm.com/doc

### Langages & Frameworks

Python 3.10+
Langage principal utilisé pour développer le projet. Il permet de manipuler facilement les données, implémenter les algorithmes (force brute, optimisée) et générer les rapports/graphes.(https://docs.python.org 3/)

Matplotlib
Bibliothèque utilisée pour la génération de graphiques (comparaison des profits, temps d’exécution, etc.).(https://matplotlib.org/stable/index.html)

Pandas
Utilisé pour lire et traiter les fichiers CSV contenant les données d’actions. Il facilite la manipulation des DataFrames.(https://pandas.pydata.org/docs/)

time(standard)
Permet de mesurer les temps d’exécution des algorithmes pour les comparaisons de performance.(https://docs.python.org/3/library/time.html)

os / sys / pathlib(standard)
Gèrent les chemins de fichiers et les interactions avec le système.(https://docs.python.org/3/library/os.html)

psutil*(optionnel)*
Permet de mesurer la mémoire utilisée par chaque algorithme lors de son exécution.(https://psutil.readthedocs.io/en/latest/)

matplotlib.textbox / pyplot
Gèrent les annotations et la mise en forme des graphiques.(https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.html)
