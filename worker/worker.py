from celery import Celery
import time
from datetime import datetime

app = Celery(
    "worker",
    broker="redis://redis:6379/0"
)

@app.task(name="worker.generate_report")
def generate_report():

    print("Starting report generation...")

    time.sleep(5)

    print("Report generated successfully")
    print(f"Completed at: {datetime.utcnow()}")

    return {
        "status": "completed"
    }