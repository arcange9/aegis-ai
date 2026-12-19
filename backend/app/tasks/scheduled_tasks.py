import asyncio
import os
import httpx
from app.tasks.celery_app import celery_app

API_BASE_URL = os.getenv("BACKEND_API_URL", "http://localhost:8000/api/v1")


@celery_app.task(name="app.tasks.scheduled_tasks.run_health_check")
def run_health_check():
    async def _execute():
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{API_BASE_URL}/chat",
                json={"prompt": "Perform an automated 24/7 system diagnostic and report any anomalies."},
            )
            return response.json()

    return asyncio.run(_execute())
