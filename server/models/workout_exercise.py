from server.config import db
from sqlalchemy.orm import validates

class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )

    reps = db.Column(db.Integer)

    sets = db.Column(db.Integer)

    duration_seconds = db.Column(db.Integer)

    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises"
    )

    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )

    @validates("reps")
    def validate_reps(self, key, value):
        if value is not None and value < 0:
            raise ValueError("Reps cannot be negative")
        return value

    @validates("sets")
    def validate_sets(self, key, value):
        if value is not None and value < 0:
            raise ValueError("Sets cannot be negative")
        return value

    @validates("duration_seconds")
    def validate_duration(self, key, value):
        if value is not None and value < 0:
            raise ValueError("Duration cannot be negative")
        return value