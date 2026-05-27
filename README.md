# flask-sql-alchemy

# Workout Tracker API

This project is a Flask backend API for a workout tracking application.  
It allows users to create workouts, create exercises, and connect exercises to workouts with details like reps, sets, and duration.

The project was built using Flask, SQLAlchemy, Marshmallow, and SQLite.

---

# Features

- Create workouts
- View workouts
- Delete workouts
- Create exercises
- View exercises
- Delete exercises
- Add exercises to workouts
- Store reps, sets, and duration information
- Model, schema, and database validations
- SQLite database with Flask-Migrate

---

# Technologies Used

- Python
- Flask
- Flask SQLAlchemy
- Flask Migrate
- Marshmallow
- SQLite
- Postman

---

# Project Structure

```txt
flask-sql-alchemy/
│
├── server/
│   ├── app.py
│   ├── config.py
│   ├── seed.py
│   │
│   ├── models/
│   ├── schemas/
│   └── migrations/
│
├── Pipfile
└── README.md
```

---

# Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd flask-sql-alchemy
```

Install dependencies:

```bash
pipenv install
```

Activate virtual environment:

```bash
pipenv shell
```

---

# Database Setup

Set Flask app:

### PowerShell

```powershell
$env:FLASK_APP="server.app"
```

### CMD

```cmd
set FLASK_APP=server.app
```

Initialize migrations:

```bash
pipenv run flask db init
```

Create migration:

```bash
pipenv run flask db migrate -m "initial migration"
```

Apply migrations:

```bash
pipenv run flask db upgrade
```

Seed database:

```bash
pipenv run python -m server.seed
```

---

# Running the Server

Start the Flask server:

```bash
pipenv run python -m server.app
```

Server runs on:

```txt
http://127.0.0.1:5555
```

---

# API Routes

## Workouts

| Method | Route | Description |
|---|---|---|
| GET | /workouts | Get all workouts |
| GET | /workouts/<id> | Get single workout |
| POST | /workouts | Create workout |
| DELETE | /workouts/<id> | Delete workout |

---

## Exercises

| Method | Route | Description |
|---|---|---|
| GET | /exercises | Get all exercises |
| GET | /exercises/<id> | Get single exercise |
| POST | /exercises | Create exercise |
| DELETE | /exercises/<id> | Delete exercise |

---

## Workout Exercises

| Method | Route | Description |
|---|---|---|
| POST | /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises | Add exercise to workout |

---

# Example JSON

## Create Exercise

```json
{
    "name": "Bench Press",
    "category": "Strength",
    "equipment_needed": true
}
```

---

## Create Workout

```json
{
    "date": "2026-05-27",
    "duration_minutes": 60,
    "notes": "Leg day"
}
```

---

## Add Exercise To Workout

```json
{
    "reps": 12,
    "sets": 4,
    "duration_seconds": 90
}
```

---

# Validations

Some validations included in the project:

- Exercise name must be unique
- Duration must be greater than 0
- Workout date cannot be in the future
- Reps, sets, and duration cannot be negative
- Required fields enforced through schemas and database constraints

---

# Author

Developed as a summative Flask SQLAlchemy lab project.