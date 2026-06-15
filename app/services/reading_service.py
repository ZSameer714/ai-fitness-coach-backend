from app.services.bmi_service import BMIService
from app.services.workout_service import WorkoutService
from app.services.diet_service import DietService
from app.services.llm_service import LLMService

class ReadingService:

    def __init__(self):

        self.bmi_service = BMIService()
        self.workout_service = WorkoutService()
        self.diet_service = DietService()
        self.llm_service = LLMService()

    async def build_reading(self, request):

        bmi, category = self.bmi_service.calculate(
            request.weight,
            request.height
        )

        workout = self.workout_service.generate(
            request.goal
        )

        diet = self.diet_service.generate(
            request.goal
        )

        explanation = await self.llm_service.explain(
            bmi,
            category,
            request.goal
        )

        return {
            "bmi": bmi,
            "category": category,
            "workout_plan": workout,
            "diet_plan": diet,
            "ai_explanation": explanation
        }