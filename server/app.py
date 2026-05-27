from flask import Flask, request, jsonify
from server.config import db, migrate

from server.models import (
    Exercise,
    Workout,
    WorkoutExercise
)

from server.schemas import (
    ExerciseSchema,
    WorkoutSchema,
    WorkoutExerciseSchema
)

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workout.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate.init_app(app, db)

exercise_schema = ExerciseSchema()
workout_schema = WorkoutSchema()
workout_exercise_schema = WorkoutExerciseSchema()

exercises_schema = ExerciseSchema(many=True)
workouts_schema = WorkoutSchema(many=True)

@app.route("/")
def home():
    return {"message": "Workout API Running"}

# =========================
# WORKOUT ROUTES
# =========================

@app.route("/workouts", methods=["GET"])
def get_workouts():

    workouts = Workout.query.all()

    result = []

    for workout in workouts:
        result.append({
            "id": workout.id,
            "date": workout.date,
            "duration_minutes": workout.duration_minutes,
            "notes": workout.notes
        })

    return jsonify(result), 200


@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):

    workout = Workout.query.get(id)

    if not workout:
        return {"error": "Workout not found"}, 404

    data = {
        "id": workout.id,
        "date": workout.date,
        "duration_minutes": workout.duration_minutes,
        "notes": workout.notes,
        "exercises": []
    }

    for we in workout.workout_exercises:
        data["exercises"].append({
            "exercise_id": we.exercise.id,
            "exercise_name": we.exercise.name,
            "category": we.exercise.category,
            "reps": we.reps,
            "sets": we.sets,
            "duration_seconds": we.duration_seconds
        })

    return jsonify(data), 200


@app.route("/workouts", methods=["POST"])
def create_workout():

    try:

        data = workout_schema.load(request.json)

        workout = Workout(**data)

        db.session.add(workout)

        db.session.commit()

        return workout_schema.dump(workout), 201

    except Exception as e:
        return {"error": str(e)}, 400


@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):

    workout = Workout.query.get(id)

    if not workout:
        return {"error": "Workout not found"}, 404

    db.session.delete(workout)

    db.session.commit()

    return {}, 204

# =========================
# EXERCISE ROUTES
# =========================

@app.route("/exercises", methods=["GET"])
def get_exercises():

    exercises = Exercise.query.all()

    return exercises_schema.dump(exercises), 200


@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):

    exercise = Exercise.query.get(id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    data = {
        "id": exercise.id,
        "name": exercise.name,
        "category": exercise.category,
        "equipment_needed": exercise.equipment_needed,
        "workouts": []
    }

    for we in exercise.workout_exercises:
        data["workouts"].append({
            "workout_id": we.workout.id,
            "date": we.workout.date,
            "reps": we.reps,
            "sets": we.sets,
            "duration_seconds": we.duration_seconds
        })

    return jsonify(data), 200


@app.route("/exercises", methods=["POST"])
def create_exercise():

    try:

        data = exercise_schema.load(request.json)

        exercise = Exercise(**data)

        db.session.add(exercise)

        db.session.commit()

        return exercise_schema.dump(exercise), 201

    except Exception as e:
        return {"error": str(e)}, 400


@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):

    exercise = Exercise.query.get(id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    db.session.delete(exercise)

    db.session.commit()

    return {}, 204

# =========================
# WORKOUT EXERCISE ROUTE
# =========================

@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = Workout.query.get(workout_id)

    exercise = Exercise.query.get(exercise_id)

    if not workout or not exercise:
        return {"error": "Workout or Exercise not found"}, 404

    try:

        data = workout_exercise_schema.load(request.json)

        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            reps=data.get("reps"),
            sets=data.get("sets"),
            duration_seconds=data.get("duration_seconds")
        )

        db.session.add(workout_exercise)

        db.session.commit()

        return {
            "message": "Exercise added to workout"
        }, 201

    except Exception as e:
        return {"error": str(e)}, 400


if __name__ == "__main__":
    app.run(port=5555, debug=True)