class DietService:

    def generate(self, goal):

        plans = {
            "weight loss": [
                "high protein",
                "low sugar",
                "more vegetables"
            ],

            "muscle gain": [
                "protein rich meals",
                "eggs",
                "chicken"
            ],

            "maintenance": [
                "balanced diet"
            ]
        }

        return plans.get(goal.lower(), [])