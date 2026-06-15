# AI Fitness Coach Backend

A FastAPI-based backend that generates personalized fitness recommendations.

## Features

* BMI Calculation
* Workout Recommendations
* Diet Recommendations
* Input Validation using Pydantic
* Swagger API Documentation
* Service-Oriented Architecture

## Tech Stack

* Python
* FastAPI
* Pydantic
* Uvicorn

## API Endpoints

### Health Check

GET `/api/v1/health`

### Fitness Recommendation

POST `/api/v1/fitness`

Example Request:

```json
{
  "age": 22,
  "weight": 80,
  "height": 180,
  "goal": "weight loss"
}
```

Example Response:

```json
{
  "bmi": 24.69,
  "category": "Normal",
  "workout_plan": [
    "30 min cardio",
    "walking",
    "cycling"
  ],
  "diet_plan": [
    "high protein",
    "low sugar",
    "more vegetables"
  ],
  "ai_explanation": "Focus on consistency and regular exercise."
}
```

## Run Locally

```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Open:

http://127.0.0.1:8000/docs
