# app/models/base.py

from app.core.database import Base
from sqlalchemy import Column, Integer, String

# Example model — update as needed
class LogMetadata(Base):
    __tablename__ = "log_metadata"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    uploaded_by = Column(String, nullable=True)
    uploaded_at = Column(String, nullable=True)
