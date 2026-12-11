from fastapi import FastAPI

from api.routes import router
from config import settings


app = FastAPI(
    title="GradeGenius Leadership Board API",
    description="SCRUM-209 Leadership Board Service",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "service": "GradeGenius Leadership Board",
        "status": "running"
    }