from fastapi import APIRouter

from app.schemas.fitness import FitnessRequest, FitnessResponse
from app.services.reading_service import ReadingService

router = APIRouter(
    prefix="/api/v1"
)

service = ReadingService()


@router.get(
    "/health",
    tags=["System"]
)
async def health():
    return {
        "status": "ok",
        "service": "ai-fitness-coach"
    }


@router.post(
    "/fitness",
    response_model=FitnessResponse,
    tags=["Fitness"],
    summary="Generate personalized fitness recommendations"
)
async def generate_fitness(
    payload: FitnessRequest
):
    return await service.build_reading(payload)