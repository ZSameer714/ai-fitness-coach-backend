import os

class Settings:
    app_name = os.getenv(
        "APP_NAME",
        "AI Fitness Coach"
    )

settings = Settings()