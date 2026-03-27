# API du CRM (FastAPI)

Une API de gestion de relation client (CRM) robuste et performante construite avec **FastAPI**, **SQLAlchemy** et **Pydantic**. Cette API permet de gérer des clients, leurs interactions, et fournit des statistiques et une authentification sécurisée.

## 🚀 Fonctionnalités

- **Authentification & Sécurité** : Inscription, connexion et protection des routes via JWT (JSON Web Tokens).
- **Gestion des Clients** : Opérations CRUD (Création, Lecture, Mise à jour, Suppression) sur les fiches clients.
- **Suivi des Interactions** : Historisation des échanges avec chaque client (appels, emails, rendez-vous, etc.).
- **Tableau de Bord / Stats** : Récupération d'indicateurs clés sur l'activité CRM.
- **Migrations de Base de Données** : Gestion du schéma avec Alembic.
- **Tests Automatisés** : Suite de tests avec Pytest.

## 🛠️ Stack Technique

- **Framework** : [FastAPI](https://fastapi.tiangolo.com/)
- **ORM** : [SQLAlchemy 2.0](https://www.sqlalchemy.org/)
- **Base de données** : SQLite (par défaut, configurable)
- **Migrations** : [Alembic](https://alembic.sqlalchemy.org/)
- **Validation de données** : [Pydantic v2](https://docs.pydantic.dev/)
- **Sécurité** : Passlib (bcrypt), Python-jose (JWT)
- **Tests** : Pytest

## 📋 Prérequis

- Python 3.10+
- Un environnement virtuel (recommandé)

## 🔧 Installation

1. **Cloner le dépôt** :
   ```bash
   git clone <url-du-depot>
   cd crm_fastapi
   ```

2. **Créer et activer un environnement virtuel** :
   ```bash
   python -m venv venv
   # Sur Windows
   .\venv\Scripts\activate
   # Sur Linux/Mac
   source venv/bin/activate
   ```

3. **Installer les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurer l'environnement** :
   Créez un fichier `.env` à la racine (si non présent) en vous basant sur les besoins de l'application (SECRET_KEY, DATABASE_URL, etc.).

5. **Lancer les migrations** :
   ```bash
   alembic upgrade head
   ```

## 🏃 Lancement de l'application

Démarrez le serveur de développement avec Uvicorn :

```bash
python main.py
```
L'API sera accessible sur `http://127.0.0.1:8000`.

## 📖 Documentation de l'API

Une fois le serveur lancé, vous pouvez accéder à la documentation interactive :
- **Swagger UI** : `http://127.0.0.1:8000/docs`
- **ReDoc** : `http://127.0.0.1:8000/redoc`

## 🧪 Tests

Pour exécuter la suite de tests avec Pytest :

```bash
pytest
```

## 📁 Structure du projet

- `main.py` : Point d'entrée de l'application et configuration FastAPI.
- `models.py` : Définition des modèles SQLAlchemy (Base de données).
- `schemas/` : Schémas Pydantic pour la validation et la sérialisation.
- `routers/` : Endpoints de l'API organisés par modules (auth, clients, interactions, stats).
- `database.py` : Configuration de la connexion à la base de données.
- `security.py` : Logique d'authentification et de gestion des tokens.
- `alembic/` : Dossier de gestion des migrations.
- `test/` : Tests unitaires et d'intégration.
# CRM_Fastapi
