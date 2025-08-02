from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
import tempfile
import os
import pandas as pd

from pm4py.objects.log.util import dataframe_utils
from pm4py.objects.conversion.log import converter as log_converter
from pm4py.algo.discovery.alpha import algorithm as alpha_miner
from pm4py.visualization.petri_net import visualizer as pn_visualizer

router = APIRouter()

@router.post("/analyze/download-image/")
async def download_petri_net_image(file: UploadFile = File(...)):
    try:
        # Read and process uploaded CSV file
        df = pd.read_csv(file.file)

        # Rename columns
        column_map = {
            "case_id": "case:concept:name",
            "activity": "concept:name",
            "timestamp": "time:timestamp"
        }
        df.rename(columns=column_map, inplace=True)

        # Ensure required columns exist
        required_cols = {"case:concept:name", "concept:name", "time:timestamp"}
        if not required_cols.issubset(df.columns):
            return {"status": "error", "message": f"Missing columns: {required_cols - set(df.columns)}"}

        df = dataframe_utils.convert_timestamp_columns_in_df(df)
        event_log = log_converter.apply(df)

        # Discover Petri net using alpha miner (default for this endpoint)
        net, im, fm = alpha_miner.apply(event_log)

        # Create temporary image file
        gviz = pn_visualizer.apply(net, im, fm, parameters={"format": "png"})
        with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
            image_path = tmp.name
            pn_visualizer.save(gviz, image_path)

        # Return image as downloadable file
        return FileResponse(path=image_path, media_type="image/png", filename="petri_net.png")

    except Exception as e:
        return {"status": "error", "message": f"Error generating image: {str(e)}"}
