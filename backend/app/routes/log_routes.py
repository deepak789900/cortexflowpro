# app/api/routes/log_routes.py

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session

from app.etl.log_loader import load_csv_log
from app.services.log_metadata_service import save_log_metadata
from app.core.database import get_db  # DB session dependency

router = APIRouter()

@router.post("/upload-log")
async def upload_log(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Validate file format
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are supported.")

    # Read and parse the uploaded file
    contents = await file.read()
    success, message, df = load_csv_log(contents)

    if not success:
        raise HTTPException(status_code=400, detail=message)

    # Extract unique activities and variants
    activities = df['activity'].unique().tolist() if 'activity' in df.columns else []
    variants = df['variant'].unique().tolist() if 'variant' in df.columns else []

    # Save metadata to the database
    metadata = save_log_metadata(
        db=db,
        filename=file.filename,
        analysis_method="default",  # Can be updated later with actual analysis method
        activities=activities,
        variants=variants
    )

    # Return metadata and sample log rows
    return {
        "filename": metadata.filename,
        "message": "Log uploaded and metadata saved successfully.",
        "sample_rows": df.head(5).to_dict(orient="records")
    }
