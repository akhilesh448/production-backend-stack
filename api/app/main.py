from fastapi import FastAPI
from datetime import datetime
from celery import Celery

app = FastAPI(
    title="Production Backend Stack",
    version="1.0.0"
)

celery_app = Celery(
    "worker",
    broker="redis://redis:6379/0"
)

@app.get("/")
def root():
    return {
        "message": "Backend stack running",
        "status": "healthy",
        "timestamp": str(datetime.utcnow())
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.post("/generate-report")
def generate_report():

    task = celery_app.send_task(
        "worker.generate_report"
    )

    return {
        "message": "Report generation started",
        "task_id": task.id
    }

@app.get("/users")
def users():
    return {
        "users": [
            {
                "id": 1,
                "name": "Akhilesh"
            },
            {
                "id": 2,
                "name": "Demo User"
            }
        ]
    }