class WorkoutService:

    def generate(self, goal):

        plans = {
            "weight loss": [
                "30 min cardio",
                "walking",
                "cycling"
            ],

            "muscle gain": [
                "bench press",
                "squats",
                "deadlift"
            ],

            "maintenance": [
                "walking",
                "pushups",
                "stretching"
            ]
        }

        return plans.get(goal.lower(), [])