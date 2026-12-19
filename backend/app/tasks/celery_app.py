import os
from celery import Celery

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "aegis_worker",
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=["app.tasks.scheduled_tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    beat_schedule={
        "daily-system-health-check": {
            "task": "app.tasks.scheduled_tasks.run_health_check",
            "schedule": 86400.0,
        },
    },
)
