import pandas as pd
from typing import Tuple
from io import StringIO

REQUIRED_COLUMNS = {"case_id", "activity", "timestamp"}

def load_csv_log(file_content: bytes) -> Tuple[bool, str, pd.DataFrame]:
    """
    Parses CSV content from uploaded file and validates required columns.
    
    Returns:
        (success: bool, message: str, dataframe: pd.DataFrame)
    """
    try:
        csv_str = file_content.decode("utf-8")
        df = pd.read_csv(StringIO(csv_str))

        if not REQUIRED_COLUMNS.issubset(df.columns):
            return False, f"Missing required columns. Required: {REQUIRED_COLUMNS}", pd.DataFrame()

        # Convert timestamp column to datetime
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        if df["timestamp"].isnull().any():
            return False, "Invalid timestamp format detected.", pd.DataFrame()

        return True, "Log successfully loaded.", df
    except Exception as e:
        return False, f"Error reading CSV: {str(e)}", pd.DataFrame()
