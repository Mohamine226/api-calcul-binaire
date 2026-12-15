# API de Calcul et de Conversion Binaire

## Description

Ce projet consiste à développer une API REST avec **FastAPI** permettant d'effectuer des opérations arithmétiques sur des nombres binaires ainsi que des conversions entre le système décimal et le système binaire.

L'API permet de convertir des nombres, d'effectuer des calculs binaires et de récupérer les résultats au format JSON.

## Fonctionnalités

### 1. Conversion de nombres

L'API propose deux types de conversion :

- **Décimal vers Binaire (`b`)** : transforme un nombre décimal en nombre binaire.
- **Binaire vers Décimal (`n`)** : transforme un nombre binaire en nombre décimal.

**Endpoint :**

`POST /binaire/convertion`

**Exemple de requête :**

```json
{
  "nombre": 10,
  "carracter": "b"
}
```

### 2. Calculs binaires

L'API permet d'effectuer quatre opérations arithmétiques :

- Addition (`+`)
- Soustraction (`-`)
- Multiplication (`*`)
- Division (`/`)

**Endpoint :**

`POST /binaire/calcul`

**Exemple de requête :**

```json
{
  "nombre1": 101,
  "nombre2": 10,
  "carracter": "+"
}
```

### 3. Gestion des erreurs

L'API prend en compte certaines erreurs :

- Opérateur non reconnu.
- Caractère de conversion non reconnu.
- Division par zéro impossible.

## Technologies utilisées

- Python
- FastAPI
- Pydantic
- Uvicorn

## Structure du projet

```text
projet/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── bit.py
│   ├── schema.py
│   └── routes/
│       └── binaire.py
│
├── README.md
└── requirements.txt
```

## Installation

### 1. Cloner le projet

```bash
git clone URL_DU_DEPOT
```

### 2. Accéder au dossier

```bash
cd nom-du-projet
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
pip install fastapi uvicorn
```

### 6. Lancer le serveur

```bash
uvicorn app.main:app --reload
```

## Documentation de l'API

Une fois le serveur démarré, accéder à la documentation interactive :

- **Swagger UI :** http://127.0.0.1:8000/docs
- **ReDoc :** http://127.0.0.1:8000/redoc

Ces interfaces permettent de tester directement les différents endpoints.

## Objectif du projet

Ce projet a pour objectif de mettre en pratique :

- La programmation en Python.
- Les algorithmes de conversion binaire.
- Les opérations arithmétiques en binaire.
- La création d'API REST avec FastAPI.
- La validation des données avec Pydantic.
- La gestion des erreurs HTTP.

## Auteur

**Mohamine Gnambre**
