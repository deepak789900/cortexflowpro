from sqlalchemy.orm import Session
from app.models.analysis_result import AnalysisResult
from app.models.schemas import AnalysisResultCreate, AnalysisResultInDB

def create_analysis_result(db: Session, analysis: AnalysisResultCreate):
    db_obj = AnalysisResult(
        filename=analysis.filename,
        miner_type=analysis.miner_type,
        activities=analysis.activities,
        variants=analysis.variants,
        conformance=analysis.conformance,
        image_path=analysis.image_path,
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
