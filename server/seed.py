from server.app import app
from server.config import db
from server.models import Exercise, Workout
from datetime import date

with app.app_context():

    db.drop_all()
    db.create_all()

    e1 = Exercise(
        name="Push Ups",
        category="Strength",
        equipment_needed=False
    )

    e2 = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    w1 = Workout(
        date=date.today(),
        duration_minutes=45,
        notes="Morning session"
    )

    db.session.add_all([e1, e2, w1])
    db.session.commit()

    print("Database seeded!")