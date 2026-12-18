# AI-space
SpaceAI
1. Présentation
SpaceAI est un système de surveillance et de diagnostic prédictif d’un moteur-fusée à ergols liquides.

Le projet vise à exploiter des données de télémétrie afin d’analyser le fonctionnement du moteur et de détecter d’éventuelles anomalies à l’aide de méthodes d’intelligence artificielle.

2. Technologies et dépendances
Environnement
Python 3.14.1 : langage utilisé pour le développement du backend et le traitement des données.
venv : module Python permettant de créer un environnement virtuel isolé. Il permet d’installer les dépendances du projet sans modifier l’environnement Python global.
Bibliothèques Python
Bibliothèque

Version

Utilisation

NumPy

À relever dans requirements.txt

Calcul numérique et manipulation de tableaux multidimensionnels.

Pandas

À relever dans requirements.txt

Manipulation, organisation et analyse de données tabulaires.

Matplotlib

À relever dans requirements.txt

Création de graphiques et visualisation des données.

Scikit-learn

À relever dans requirements.txt

Algorithmes de machine learning et détection d’anomalies.

3. Gestion des dépendances
requirements.txt : fichier contenant la liste des bibliothèques Python installées et leurs versions. Il permet de reproduire l’environnement du projet avec pip install -r requirements.txt.
.gitignore : fichier indiquant à Git les fichiers et dossiers à ne pas suivre dans le dépôt.
Éléments ignorés :

.venv/
__pycache__/
*.py[cod]
.env
4. Structure du projet
SPACEAI/
├── .git/
├── .venv/
├── .gitignore
├── README.md
├── requirements.txt
├── backend/
└── frontend/
    ├── index.html
    ├── monitoring.html
    ├── diagnostics.html
    ├── history.html
    └── style.css
5. État d’avancement
Frontend
Structure HTML créée.
Pages : accueil, monitoring, diagnostics et historique.
Feuille de style CSS commune.
Interface statique, sans connexion au backend.
Backend
Répertoire backend/ créé.
Aucun module Python développé à ce stade.
Intelligence artificielle et données
Aucun jeu de données constitué.
Aucun simulateur de télémétrie développé.
Aucun modèle de détection ou de classification d’anomalies implémenté.
Un simulateur de télémétrie est un programme qui génère des mesures artificielles de capteurs (température, pression, débit, vibrations, etc.). Il n’a pas encore été développé.

 Point de reprise
Dernière étape réalisée : création et configuration de l’environnement Python, installation des bibliothèques et génération de requirements.txt.

6.Backend (Python)
Répertoire backend/ créé.
Fichier principal main.py initialisé.
Développement des premières fonctions Python pour la génération et le traitement des données de télémétrie.
Mise en place d’une fonction generate_telemetry() pour simuler les mesures des capteurs.
Organisation des mesures dans une liste de dictionnaires contenant le nom du capteur, sa valeur et son seuil de référence.
Création d’une fonction check_sensor() pour vérifier les mesures par rapport aux seuils définis.
Mise en place d’une boucle de surveillance permettant de parcourir automatiquement les cinq capteurs et de vérifier leurs valeurs.
Affichage de messages d’avertissement lorsque les valeurs dépassent les seuils de référence.
Génération artificielle des données
Les données de télémétrie sont actuellement simulées à l’aide du module Python random.

Cinq paramètres du moteur-fusée sont générés :

Température.
Pression.
Débit de carburant.
Débit d’oxydant.
Vibrations de la turbopompe.
Les valeurs générées sont arrondies à une décimale et comparées à des seuils de référence prédéfinis.

Prochaines étapes
Poursuivre le développement du backend Python.
Améliorer le système de surveillance des capteurs.
Connecter le backend à l’interface frontend.
Développer un système de détection d’anomalies basé sur le Machine Learning.
Développer les fonctionnalités de diagnostic et d’historique des données.

