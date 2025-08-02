from fastapi import APIRouter, UploadFile, File, Query, Depends
from fastapi.responses import JSONResponse, FileResponse
from sqlalchemy.orm import Session
from pydantic import TypeAdapter

from app.mining.miner import analyze_process
from app.core.database import get_db
from app.models.schemas import AnalysisResultCreate, AnalysisResultInDB
from app.services import analysis_crud

router = APIRouter()

@router.post("/", response_model=AnalysisResultInDB)
async def analyze_uploaded_log(
    file: UploadFile = File(...),
    miner_type: str = Query("alpha", enum=["alpha", "heuristic", "inductive"]),
    top_n: int = Query(None, description="Optional: Limit to top N variants"),
    db: Session = Depends(get_db)
):
    try:
        file_bytes = await file.read()

        # Analyze the uploaded log file
        activities, (net, im, fm), variants, image_base64, conformance, image_path = analyze_process(
            file_bytes, miner_type, top_n
        )

        # Create a new DB record from analysis result
        analysis = AnalysisResultCreate(
            filename=file.filename,
            miner_type=miner_type,
            activities=activities,
            variants=variants,
            conformance=conformance,
            image_path=image_path
        )

        db_result = analysis_crud.create_analysis_result(db, analysis)

        # ✅ Convert SQLAlchemy object into Pydantic dict using TypeAdapter (Pydantic v2 safe)
        result_dict = TypeAdapter(AnalysisResultInDB).validate_python(db_result).dict()

        # Serialize Petri net for frontend visualization
        petri_net_serialized = {
            "places": [p.name for p in net.places],
            "transitions": [t.label for t in net.transitions if t.label],
            "arcs": [{"source": arc.source.name, "target": arc.target.name} for arc in net.arcs]
        }

        return {
            **result_dict,
            "petri_net": petri_net_serialized,
            "petri_net_image_base64": image_base64
        }

    except Exception as e:
        return JSONResponse(status_code=500, content={
            "status": "error",
            "message": f"Error analyzing process: {str(e)}"
        })


@router.get("/download-image/")
async def download_petri_image(path: str):
    try:
        return FileResponse(path, filename="petri_net.png", media_type="image/png")
    except Exception as e:
        return JSONResponse(status_code=500, content={
            "status": "error",
            "message": str(e)
        })
