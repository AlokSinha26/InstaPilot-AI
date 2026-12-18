# InstaPilot AI — Cloud-first starter

A cloud-oriented foundation for an AI & technology Instagram content platform.

## Current scope
- FastAPI service with health and content-queue endpoints
- PostgreSQL persistence
- Redis + Celery worker and scheduler services
- Provider interfaces for trend research, script generation, media generation and publishing
- Safe publishing stub: no Instagram post is sent until official Meta credentials and an explicit implementation are added
- Six daily publishing slots (00:00, 04:00, 08:00, 12:00, 16:00, 20:00 Asia/Kolkata) as configuration, not an unconditional posting promise

## Important operating constraints
A free cloud tier is not a guaranteed always-on GPU or video-rendering service. This starter does not claim that six fully AI-generated videos/day can run indefinitely for ₹0. The first milestone is to validate the cloud deployment, topic-to-script pipeline, one sample video, and media hosting. Scale to six/day only after measuring provider quotas, storage, bandwidth, and compute.

## Architecture
- API: FastAPI
- Database: PostgreSQL
- Queue/broker: Redis + Celery
- Scheduling: Celery Beat
- Media rendering: FFmpeg (worker image)
- AI providers: adapter interfaces; select free/local/hosted providers after quota and license checks
- Publishing: official Meta Graph API adapter only (to be implemented after account setup)

## Run locally with Docker
1. Copy `.env.example` to `.env` and set a strong `APP_SECRET_KEY`.
2. Run `docker compose up --build`.
3. API docs: http://localhost:8000/docs
4. Health: http://localhost:8000/health

This is a development scaffold. Before production: add Alembic migrations, authentication, rate limiting, object storage, structured logging, monitoring, secrets management, tests, backups, and deployment-specific hardening.

## API
- `GET /health`
- `GET /api/v1/content`
- `POST /api/v1/content`
- `PATCH /api/v1/content/{content_id}/status`

## Content lifecycle
`idea -> researched -> scripted -> media_pending -> rendered -> quality_checked -> approved -> scheduled -> published`
Failed content is retained with an error reason. The publisher is intentionally a no-op until the official integration is configured and tested.

## Licensing / reuse audit
The two reference repositories are inspiration, not dependencies:
- `IlyassCODEX/Faceless-Reels-AI-Agent-for-Instagram` is MIT-licensed, but its provided workflow expects Windows-local services and local file paths; those assumptions do not fit cloud deployment without rework.
- `alsk1992/instagram-ai-agent` is MIT-licensed, but its Instagram transport uses `instagrapi` (unofficial/private API) and includes anti-detection / engagement automation. InstaPilot intentionally does **not** reuse that transport or those automation features. Only general ideas such as trend research, idea queues, quality evaluation and analytics are candidates for independent implementation.
Review all dependency and model licences before commercial monetization.
