from celery import Celery
from celery.schedules import crontab
from app.config import settings

celery_app = Celery(
    "instapilot",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone=settings.timezone,
    enable_utc=True,
    beat_schedule={
        # This only enqueues a pipeline tick. It does not publish automatically.
        "content-pipeline-tick-every-4-hours": {
            "task": "app.tasks.pipeline_tick",
            "schedule": crontabhminute=0, hour="0,4,8,12,16,20"),
        }
    },
)

import app.tasks  # noqa: E402,F401
