from fastapi import FastAPI

# Ensure models are imported so SQLAlchemy can configure mappers
import app.models  # <- this makes sure User and Task classes are defined

from app.routers import task_router

app = FastAPI(title="TaskForge API")

app.include_router(task_router.router)

@app.get("/")
def root():
    return {"message": "Welcome to TaskForge API!"}
