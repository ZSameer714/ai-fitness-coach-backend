class LLMService:

    async def explain(
        self,
        bmi,
        category,
        goal
    ):

        return (
            f"Your BMI is {bmi:.2f}. "
            f"You fall into {category}. "
            f"Your current goal is {goal}. "
            f"Focus on consistency."
        )