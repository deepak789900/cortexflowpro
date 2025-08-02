from sqlalchemy.orm import Session
from app.models.log_metadata import LogMetadata
import json

def save_log_metadata(
    db: Session,
    filename: str,
    analysis_method: str,
    activities: list,
    variants: list
):
    metadata = LogMetadata(
        filename=filename,
        analysis_method=analysis_method,
        activities=json.dumps(activities),  # Store as JSON string
        variants=json.dumps(variants)       # Store as JSON string
    )
    db.add(metadata)
    db.commit()
    db.refresh(metadata)
    return metadata

def get_all_logs(db: Session):
    return db.query(LogMetadata).all()
