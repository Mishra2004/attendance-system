from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# SQLite database URL
DATABASE_URL = "sqlite:///./attendance.db"

# Database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Session
SessionLocal = sessionmaker(bind=engine)

# Base class (SQLAlchemy 2.x way)
class Base(DeclarativeBase):
    pass
