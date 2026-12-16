# 🔢 Binaire API

## Description

**Binaire API** est une API REST développée avec **Python et FastAPI**. Elle permet d'effectuer des opérations arithmétiques sur des nombres binaires, de convertir des nombres entre les systèmes décimal et binaire et de conserver un historique des opérations effectuées.

Le projet met en pratique les algorithmes de conversion et de calcul binaire, la conception d'API REST, la validation des données et la gestion d'une base de données relationnelle.

## Fonctionnalités

### 1. Conversion binaire

L'API permet d'effectuer deux types de conversion :

- Décimal vers binaire.
- Binaire vers décimal.

| Méthode | Endpoint | Description |
|---|---|---|
| POST | `/conversion/binaire` | Convertir un nombre décimal en binaire |
| POST | `/conversion/nombre` | Convertir un nombre binaire en décimal |

**Exemple :**

Requête :
```json
{
  "nombre": 10
}
```

Résultat :
```json
{
  "nombre": 10,
  "resultat": 1010
}
```

### 2. Calculs binaires

L'API permet d'effectuer quatre opérations arithmétiques :

- Addition (+)
- Soustraction (-)
- Multiplication (*)
- Division (/)

| Méthode | Endpoint | Opération |
|---|---|---|
| POST | `/calcul/addition` | Addition |
| POST | `/calcul/soustraction` | Soustraction |
| POST | `/calcul/multiplication` | Multiplication |
| POST | `/calcul/division` | Division |

**Exemple :**

Requête :
```json
{
  "nombre1": 101,
  "nombre2": 10
}
```

Les paramètres permettent de transmettre les deux nombres binaires à l'API.

### 3. Gestion de l'historique

L'API utilise SQLite et SQLAlchemy pour enregistrer les opérations effectuées.

Deux historiques sont disponibles :

| Méthode | Endpoint | Description |
|---|---|---|
| GET | `/historique/conversion` | Consulter l'historique des conversions |
| GET | `/historique/calcul` | Consulter l'historique des calculs |

Les informations conservées comprennent notamment :
- Les nombres utilisés.
- L'opération effectuée.
- Le résultat obtenu.
- La date de création.

### 4. Gestion des erreurs

L'API prévoit la gestion de certaines erreurs :

- Division par zéro impossible.
- Opération ou opérateur non reconnu.
- Données invalides.
- Erreurs de validation des entrées.

## Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| FastAPI | Développement de l'API REST |
| Pydantic | Validation des données |
| SQLAlchemy | Gestion de la base de données |
| SQLite | Stockage des opérations |
| aiosqlite | Connexion asynchrone à SQLite |
| Uvicorn | Serveur ASGI |

## Structure du projet

```text
Binaire/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── bit.py
│   ├── schema.py
│   ├── database.py
│   ├── models.py
│   │
│   └── routes/
│       ├── __init__.py
│       ├── calcul.py
│       ├── conversion.py
│       └── historique.py
│
├── binaire.db
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Cloner le dépôt

```bash
git clone URL_DU_DEPOT
```

### 2. Accéder au projet

```bash
cd Binaire
```

### 3. Créer un environnement virtuel

```bash
python -m venv venv
```

### 4. Activer l'environnement virtuel

Sous Windows :

```bash
venv\Scripts\activate
```

### 5. Installer les dépendances

```bash
pip install fastapi uvicorn sqlalchemy aiosqlite
```

### 6. Lancer le serveur

```bash
uvicorn app.main:app --reload
```

## Documentation de l'API

Après le démarrage du serveur, deux interfaces de documentation sont disponibles :

- **Swagger UI :** http://127.0.0.1:8000/docs
- **ReDoc :** http://127.0.0.1:8000/redoc

Ces interfaces permettent de consulter les endpoints, de visualiser les paramètres et de tester directement les différentes fonctionnalités.

## Base de données

Le projet utilise **SQLite** avec **SQLAlchemy en mode asynchrone**.

Deux tables principales permettent de conserver les opérations :

- `conversions` : enregistre les conversions effectuées.
- `calculs` : enregistre les opérations arithmétiques.

Les enregistrements sont réalisés automatiquement après chaque opération.

## Objectifs pédagogiques

Ce projet permet de mettre en pratique plusieurs compétences :

- Programmation avec Python.
- Conception et implémentation d'algorithmes.
- Manipulation des nombres binaires.
- Programmation asynchrone.
- Développement d'API REST avec FastAPI.
- Validation des données avec Pydantic.
- Gestion des erreurs HTTP.
- Manipulation d'une base de données avec SQLAlchemy.
- Organisation et structuration d'un projet Python.

## Perspectives d'évolution

Plusieurs fonctionnalités pourront être ajoutées :

- Comparaison de deux nombres binaires.
- Vérification de la validité d'un nombre binaire.
- Calcul de puissance.
- Calcul modulo.
- Conversion binaire ↔ hexadécimal.
- Conversion binaire ↔ octal.
- Conversion entre différentes bases numériques.
- Statistiques sur les opérations effectuées.

## Auteur

**Mohamine Gnambre**

Étudiant en informatique appliquée Tronc commun Administreur reséau et Ingénierie logicielle.

Projet réalisé dans le cadre de l'apprentissage de Python, des algorithmes et du développement d'API REST.

## Licence

Ce projet est distribué sous la **licence MIT**.

Tu es libre d'utiliser, de copier, de modifier, de fusionner, de publier, de distribuer, de sous-licencier et de vendre des copies de ce logiciel, sous réserve de conserver la notice de copyright et la notice de permission.

Consulte le fichier [LICENSE](LICENSE) pour obtenir le texte complet de la licence.

Copyright (c) 2026 Mohamine Gnambre
