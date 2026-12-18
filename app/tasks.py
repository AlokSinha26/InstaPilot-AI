from app.worker import celery_app


@celery_app.task(name="app.tasks.pipeline_tick")
def pipeline_tick():
    # Phase 1 implementation placeholder:
    # 1) ingest trend candidates
    # 2) duplicate and score
    # 3) create content ideas
    # Publishing remains deliberately disabled.
    return {"status": "queued_for_implementation", "publishing_enabled": False}
