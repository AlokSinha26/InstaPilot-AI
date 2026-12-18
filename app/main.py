from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import ContentItem
from app.schemas import ContentCreate, ContentRead, ContentStatusUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    # For the starter only. Replace with Alembic migrations before production.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="InstaPilot AI API",
    version="0.1.0",
    description="Cloud-first AI content intelligence and publishing platform.",
    lifespan=lifespan,
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "instapilot-api", "version": "0.1.0"}


@app.post("/api/v1/content", response_model=ContentRead, status_code=201)
def create_content(payload: ContentCreate, db: Session = Depends(get_db)):
    item = ContentItem(topic=payload.topic, source_url=payload.source_url)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@app.get("/api/v1/content", response_model=list[ContentRead])
def list_content(limit: int = 50, db: Session = Depends(get_db)):
    if limit < 1 or limit > 200:
        raise HTTPException(status_code=400, detail="limit must be between 1 and 200")
    return list(db.scalars(select(ContentItem).order_by(ContentItem.created_at.desc()).limit(limit)))


@app.patch("/api/v1/content/{content_id}/status", response_model=ContentRead)
def update_status(content_id: int, payload: ContentStatusUpdate, db: Session = Depends(get_db)):
    item = db.get(ContentItem, content_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Content item not found")
    item.status = payload.status
    db.commit()
    db.refresh(item)
    return item
