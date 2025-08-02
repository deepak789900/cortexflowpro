# app/models/log_metadata.py

from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from app.core.database import Base

class LogMetadata(Base):
    __tablename__ = "log_metadata"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    analysis_method = Column(String(100), nullable=False)
    activities = Column(Text, nullable=True)  # Store as comma-separated or JSON string
    variants = Column(Text, nullable=True)    # Optional: store top N variants
    created_at = Column(DateTime(timezone=True), server_default=func.now())
