# Détection de Fraude Anti-Blanchiment d'Argent (AML)
**Résumé Exécutif**

Le projet "Détection de Fraude Anti-Blanchiment d'Argent" vise à détecter les transactions frauduleuses en utilisant des algorithmes de classification par apprentissage automatique, notamment Random Forest, AdaBoost et XGBoost. Ces modèles d'apprentissage automatique ont été entraînés à l'aide de données prétraitées et évalués par validation croisée pour optimiser le compromis biais-variance. Les hyperparamètres des modèles ont été ajustés avec GridSearch et RandomSearch. Des prédictions ont été réalisées à l'aide de ces modèles sur les données d'entraînement et les données non vues (test), et le meilleur modèle a été sélectionné sur la base des métriques de rappel (Taux de Vrais Positifs).

Le meilleur modèle a été déployé sur AWS avec Docker, en utilisant ECR (Elastic Container Registry) pour la conteneurisation et une instance EC2 pour le déploiement dans le cloud. Le modèle entraîné a été intégré dans un pipeline CI/CD via GitHub Actions pour des mises à jour continues et une surveillance en temps réel. MLflow a été utilisé pour le suivi des expériences et la comparaison des performances. De plus, une interface web interactive a été développée avec Streamlit, permettant une interaction conviviale avec le modèle et ses visualisations.


## Aperçu du Projet
Ce projet se concentre sur le développement d'un système d'apprentissage automatique pour identifier les transactions potentiellement frauduleuses, en répondant au défi critique du blanchiment d'argent, un problème de plusieurs milliards de dollars. Ce projet est essentiel pour les institutions financières souhaitant améliorer leurs systèmes Anti-Blanchiment d'Argent (AML). Les algorithmes automatisés traditionnels ont un taux élevé de faux positifs : des transactions légitimes incorrectement signalées comme du blanchiment. L'inverse est également un problème majeur -- les faux négatifs, c'est-à-dire les transactions de blanchiment non détectées. Le projet cherche à réduire ces deux problèmes, en améliorant la précision et l'efficacité des systèmes AML.

### Approche de la Solution
Apprentissage Automatique : Algorithmes de Classification ML

## Cycle de Vie du Projet
		1. Compréhension de l'Énoncé du Problème
		2. Collecte des Données
		3. Vérifications des Données à effectuer
		4. Analyse Exploratoire des Données (EDA)
		5. Pré-traitement des Données et Ingénierie des Caractéristiques
		6. Validation croisée, ajustement et entraînement des modèles
		7. Choisir le Meilleur Modèle selon les métriques souhaitées
		8. Déploiement du modèle avec pipeline CI/CD
		9. Interface web interactive
		10. Résultats

### 1. Compréhension de l'Énoncé du Problème
Le problème consiste à détecter les activités de blanchiment d'argent, ce qui est difficile car la plupart des algorithmes automatisés ont un taux élevé de faux positifs : des transactions légitimes incorrectement signalées comme du blanchiment. L'inverse est également un problème majeur -- les faux négatifs, c'est-à-dire les transactions de blanchiment non détectées.

### 2. Collecte des Données
Les données ont été obtenues depuis Kaggle, fournissant un ensemble complet de transactions étiquetées comme frauduleuses (1) ou légitimes (0).

Source de données : https://www.kaggle.com/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml/data

### 3. Vérifications des Données à Effectuer
La validation initiale des données comprenait la vérification des valeurs manquantes, des incohérences et des anomalies pour garantir l'intégrité des données.

### 4. Analyse Exploratoire des Données (EDA)
Une EDA approfondie a été réalisée pour comprendre la distribution des caractéristiques, détecter des modèles et identifier les corrélations entre les variables. Des techniques de visualisation ont été utilisées pour révéler des informations cachées.

### 5. Pré-traitement des Données et Ingénierie des Caractéristiques
Les données ont été nettoyées et transformées pour les préparer à l'entraînement du modèle. Cela comprenait :
- **Gestion des Valeurs Manquantes :** Traitement des lacunes dans les données pour garantir leur complétude.
- **Encodage des Variables Catégorielles :** Conversion des variables catégorielles en formats numériques, car les modèles d'apprentissage automatique nécessitent des entrées numériques.
- **Normalisation des Caractéristiques Numériques :** Mise à l'échelle des variables numériques pour assurer l'uniformité et améliorer les performances du modèle.

L'ingénierie des caractéristiques a été employée pour créer de nouvelles variables susceptibles d'améliorer les performances du modèle. Ce processus comprenait :
- **Mise à l'Échelle des Variables Numériques :** Garantie que les caractéristiques numériques sont à une échelle similaire pour éviter qu'une seule caractéristique domine le modèle.
- **Encodage des Variables Catégorielles :** Transformation des données catégorielles en représentations numériques, permettant au modèle de traiter ces caractéristiques efficacement.

#### Vérification de la Multicolinéarité
- **Caractéristiques Numériques :** Le Facteur d'Inflation de la Variance (VIF) a été calculé pour identifier la multicolinéarité parmi les caractéristiques numériques. Les caractéristiques avec des valeurs VIF élevées ont été considérées pour suppression ou transformation.
- **Caractéristiques Catégorielles :** Des tests du chi-deux ont été effectués pour évaluer la relation entre les caractéristiques catégorielles et la variable cible. L'hypothèse nulle (aucune association entre les caractéristiques) et l'hypothèse alternative (une association existe) ont été testées pour évaluer l'importance des caractéristiques et éviter la redondance.


### 6. Validation Croisée, Ajustement et Entraînement des Modèles
Plusieurs modèles d'apprentissage automatique ont été construits en utilisant des algorithmes de classification : Random Forest, AdaBoost et XGBoost. Ces modèles ont été validés de manière croisée (`StratifiedKFold`) et leurs hyperparamètres ont été ajustés avec `GridSearchCV`, puis entraînés sur le jeu de données d'entraînement pour trouver les meilleurs hyperparamètres pour chaque modèle. Chaque modèle a ensuite été configuré avec les meilleurs hyperparamètres et finalement entraîné sur le jeu de données d'entraînement. Les modèles entraînés ont ensuite été utilisés pour faire des prédictions sur les données d'entraînement et de test.

### 7. Sélection du Modèle - Choisir le Meilleur Modèle
Les modèles précédemment entraînés avec les meilleurs hyperparamètres ont été évalués selon les métriques de précision, exactitude, rappel et score F1. Pour ce projet, le `Rappel` (Taux de Vrais Positifs) a été choisi comme métrique d'évaluation finale, car la minimisation des `faux négatifs` est cruciale pour détecter les transactions frauduleuses. Le meilleur modèle a été sélectionné en fonction de ses performances en rappel.

### 8. Déploiement
Le modèle final a été conteneurisé avec Docker et déployé sur AWS. Des pipelines d'Intégration Continue/Déploiement Continu (CI/CD) ont été configurés avec GitHub Actions et les services AWS. Le processus de déploiement comprenait les étapes suivantes :

**Notes** : 
Exécutez finalement la commande suivante pour tester en local après avoir créé le pipeline de prédiction pour l'interface web avec FastAPI ou Streamlit
```bash
python app.py
ou
streamlit run app_streamlit.py
```
```bash
ouvrir votre hôte local et le port
```


	
**Notes Docker**

Construire une image à partir d'un Dockerfile
```bash
docker build -t aml-streamlit-app .
```
Lister les images locales
```bash
docker images
```
Supprimer une image
```bash
docker rmi <nom_image>
```
Supprimer toutes les images inutilisées
```bash
docker image prune
```
Exécuter un conteneur et publier les ports du conteneur vers l'hôte.
```bash
docker run -p 8501:8501 aml-streamlit-app
ou
docker run -p 5000:5000 nom_app
```
```bash
ouvrir votre hôte local et le port
```


1. **Configuration CI/CD avec GitHub Actions :**
   - Configuration des workflows GitHub Actions dans le répertoire `.github/workflows`, le fichier `main.yaml`, pour automatiser les étapes de construction, de test et de déploiement.

2. **Configuration de la Console AWS :**
   - **Connexion à la Console AWS :** Accès à la Console de gestion AWS pour configurer les ressources nécessaires.
   - **Création d'un Utilisateur IAM :** Création d'un utilisateur IAM avec les permissions de déploiement :
     - `AmazonEC2ContainerRegistryFullAccess` : Accès complet à Amazon Elastic Container Registry (ECR).
     - `AmazonEC2FullAccess` : Accès complet à Amazon EC2.

3. **Configuration d'Elastic Container Registry (ECR) :**
   - Création d'un référentiel ECR pour stocker les images Docker.
   - **URI du Référentiel ECR :** `767397970670.dkr.ecr.us-east-1.amazonaws.com/aml_fraud_detector-container`

4. **Configuration de l'Instance EC2 :**
   - Créer EC2 (Ubuntu) : Machine virtuelle dans le cloud AWS
   - Lancement d'une instance EC2 (Ubuntu) pour exécuter l'application.
   - **Connexion à l'Instance EC2 :** Construction de l'image Docker, envoi vers ECR et lancement sur EC2.
		- **Description** : À propos du déploiement
		1. Construire l'image docker du code source
		2. Envoyer l'image docker vers ECR
		3. Lancer EC2
		4. Récupérer l'image depuis ECR dans EC2
		5. Lancer l'image docker dans EC2

		- Configuration Docker dans EC2
		```bash
		# optionnel
		sudo apt-get update -y
		sudo apt-get upgrade

		# Requis
		curl -fsSL https://get.docker.com -o get-docker.sh
		sudo sh get-docker.sh
		sudo usermod -aG docker ubuntu
		newgrp docker
		```

5. Configurer EC2 comme exécuteur auto-hébergé dans GitHub
	- Maintenant, aller sur GitHub
```bash
	paramètres > actions > runner > nouveau runner auto-hébergé > choisir le système d'exploitation (Linux) > puis exécuter les commandes une par une
```
	
6. Configurer les secrets GitHub :
```bash
	paramètres > Secrets et variables > actions > Nouveau secret de référentiel (dans l'écran principal)	

		AWS_ACCESS_KEY_ID=
		AWS_SECRET_ACCESS_KEY=
		AWS_REGION = us-east-1
		AWS_ECR_LOGIN_URI = 767397970670.dkr.ecr.us-east-1.amazonaws.com
		ECR_REPOSITORY_NAME = aml_fraud_detector-container			
```



## Interfaces Web
Deux interfaces web ont été développées pour interagir avec le modèle :
- **FastAPI :** Un framework web haute performance pour la création d'API avec Python, utilisé pour créer un point de terminaison API pour la détection de fraude en temps réel.
- **Streamlit :** Un framework d'application open-source pour les projets d'apprentissage automatique et de science des données, utilisé pour créer une application web interactive permettant de visualiser les résultats et d'interagir avec le modèle.

## Outils et Technologies
- **Traitement des Données :** Python, Pandas, NumPy, Scikit-learn
- **Modélisation :** Random Forest, XGBoost, AdaBoost
- **Ajustement des Hyperparamètres :** Grid Search, Validation Croisée
- **Déploiement :** Docker, AWS (EC2, ECR), GitHub Actions
- **Interfaces Web :** FastAPI, Streamlit
- **Contrôle de Version et Suivi des Expériences :** GitHub, DVC, MLflow

## Résultats

Le projet a abouti à un modèle d'apprentissage automatique robuste qui a considérablement amélioré la détection des transactions frauduleuses, en réduisant efficacement les faux positifs et les faux négatifs. Le modèle a été déployé avec succès en utilisant Docker sur AWS, en exploitant les instances ECR et EC2, et a été intégré dans un pipeline CI/CD avec GitHub Actions pour assurer des mises à jour et une surveillance continues.

MLflow a été utilisé pour le suivi des expériences, permettant à l'équipe d'enregistrer et de comparer différentes versions de modèles et leurs métriques de performance. Il a fourni des informations précieuses sur l'évaluation des modèles en suivant les paramètres, les métriques et les artefacts, ce qui a aidé à prendre des décisions éclairées lors de l'ajustement et de la sélection des modèles.

Les interfaces web ont permis aux utilisateurs de déterminer facilement si une transaction est frauduleuse ou légitime en fonction de ses détails. Ces interfaces ont été développées en utilisant FastAPI pour un accès basé sur une API et Streamlit pour une expérience web interactive, garantissant qu'elles étaient conviviales et flexibles.



```bash
Auteur : Robins Yadav
Data Scientist

```



#### Notes de Configuration du Projet
- Configurer le référentiel GitHub (création et clonage du référentiel en local)
	en créant un nouveau référentiel sur GitHub ou en créant un nouveau répertoire, et l'initialiser
	```
	echo "# nomprojet" >> README.md ou touch README.md
	git init
	git add README.md
	git commit -m "premier commit"
	git branch -M main
	git remote add origin https://github.com/VOTRE-NOM-UTILISATEUR/NOM-DE-VOTRE-RÉFÉRENTIEL.git
	git push -u origin main
	```
- Modèle (Code déployable) utilisant `template.py`
	``` 
	- aml_fraud_detector
		- components
			- data_ingestion.py
			- data_validation.py
			- data_transformation.py
			- model_trainer.py
			- model_evaluation.py
			- model_pusher.py
		- configuration
		- constant
		- entity
			- config_entity.py
			- artifact_entity.py
		- logger
		- pipeline
			- training_pipeline.py
			- prediction_pipeline.py
		- utils
			- main_utils.py
	
	```
- Prérequis
```bash
conda create -p venv python=3.8 -y
```
```bash
conda activate venv
```
```bash
pip install -r requirements.txt
Note : -e . à la fin dans le fichier requirements.txt -> Ceci est pour le fichier `setup.py`
```
```bash
python app.py
ou
streamlit run app_streamlit.py
```
```bash
ouvrir votre hôte local et le port
```
- Configuration de la base de données - MongoDB
	- créer le projet `aml_fraud_detector_mongoDB`
		- créer un cluster `cluster-aml-fraud-detector`
		- Configurer l'accès réseau
	- Télécharger les données depuis Kaggle et insérer ou téléverser les données dans la base de données MongoDB (Atlas)

#### Configuration du Logger et des Exceptions
- Créer des répertoires pour le logger et les exceptions : Le logger et les exceptions seront importés depuis ici tout au long des projets
	- aml_fraud_detector
		- logger
			- __init__.py -> codes relatifs au logger
		- exception
			- __init__.py -> codes relatifs aux exceptions



#### Flux de Travail

En cours
1. constantes
2. entité


1. Mettre à jour config.yaml
2. Mettre à jour secrets.yaml [Optionnel]
3. Mettre à jour params.yaml
4. Mettre à jour l'entité
5. Mettre à jour le gestionnaire de configuration dans src config
6. Mettre à jour les composants
7. Mettre à jour le pipeline
8. Mettre à jour main.py
9. Mettre à jour dvc.yaml



#### MLflow
- [Documentation](https://mlflow.org/docs/latest/index.html)
```bash
- mlflow ui
```

#### DagsHub
[DagsHub](https://dagshub.com/) 

MLflow est utilisé pour le suivi des expériences, l'enregistrement des métriques, des paramètres et des artefacts. L'intégration de DagsHub avec MLflow vous permet de suivre les expériences d'apprentissage automatique et leurs données et modèles associés en un seul endroit.

Exécuter ceci pour exporter en tant que variables d'environnement :

```bash
export MLFLOW_TRACKING_URI=https://dagshub.com/robinyUArizona/DL-EndToEnd-Project.mlflow

export MLFLOW_TRACKING_USERNAME=robinyUArizona 

export MLFLOW_TRACKING_PASSWORD=
```
```bash
python script.py
```



#### DVC 
[DVC](https://dvc.org/)
Système de contrôle de version open-source pour les projets de Data Science et d'Apprentissage Automatique. Une expérience similaire à Git pour organiser vos données, modèles et expériences.
```bash
1. dvc init
2. dvc repro
3. dvc dag
```


```bash
Auteur : Robins Yadav
Data Scientist

```