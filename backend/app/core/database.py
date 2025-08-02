import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()  # Loads variables from .env if present

# PostgreSQL connection using your provided credentials
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:deepak%40123@localhost:5432/enterprise_ai"
    # Note: '@' is URL-encoded as '%40'
)

# SQLAlchemy engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Session and base for ORM
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency for getting DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
