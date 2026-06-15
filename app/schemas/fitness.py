from pydantic import BaseModel, Field

from pydantic import BaseModel, Field

class FitnessRequest(BaseModel):
    age: int = Field(
        ...,
        ge=1,
        le=120,
        description="Age between 1 and 120"
    )

    weight: float = Field(
        ...,
        gt=0,
        description="Weight in kg"
    )

    height: float = Field(
        ...,
        gt=0,
        description="Height in cm"
    )

    goal: str = Field(
        ...,
        description="weight loss, muscle gain, maintenance"
    )

class FitnessResponse(BaseModel):
    bmi: float
    category: str
    workout_plan: list[str]
    diet_plan: list[str]
    ai_explanation: str