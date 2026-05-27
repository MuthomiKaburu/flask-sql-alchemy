from marshmallow import Schema, fields, validate

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    reps = fields.Int(validate=validate.Range(min=0))

    sets = fields.Int(validate=validate.Range(min=0))

    duration_seconds = fields.Int(
        validate=validate.Range(min=0)
    )