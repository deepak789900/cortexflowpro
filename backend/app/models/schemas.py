# app/models/schemas.py

from typing import Optional, Dict, List, Any
from pydantic import BaseModel
from datetime import datetime

class AnalysisResultBase(BaseModel):
    filename: str
    miner_type: str
    activities: Optional[Dict[str, int]]
    variants: Optional[List[Dict[str, Any]]]
    conformance: Optional[Dict[str, Any]]
    image_path: Optional[str]

class AnalysisResultCreate(AnalysisResultBase):
    pass

class AnalysisResultInDB(AnalysisResultBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
