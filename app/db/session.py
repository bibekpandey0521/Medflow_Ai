from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings


if not settings.database_url:
    raise RuntimeError("Database URL is not found")

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True   
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=True,
    expire_on_commit=False
)

