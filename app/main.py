from contextlib import asyncontextmanager
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import ContentItem
from app.schemas import ContentCreate, ContentRead, ContentStatusUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    # For the starter only. Replace with Alembic migrations before production.

