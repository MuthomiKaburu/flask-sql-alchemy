from server.config import db
from sqlalchemy.orm import validates

class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False, unique=True)

    category = db.Column(db.String(50), nullable=False)

    equipment_needed = db.Column(db.Boolean, nullable=False)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )

    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        back_populates="exercises",
        viewonly=True
    )

    @validates("name")
    def validate_name(self, key, value):
        if not value or len(value) < 2:
            raise ValueError("Exercise name must be at least 2 characters")
        return value

    @validates("category")
    def validate_category(self, key, value):
        allowed = ["Strength", "Cardio", "Flexibility", "Mobility"]

        if value not in allowed:
            raise ValueError("Invalid category")

        return value