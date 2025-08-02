# test_db.py
import sys
import os
from sqlalchemy import text  # ✅ IMPORT text from SQLAlchemy

# Add the parent directory to the Python path so 'app' can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.database import SessionLocal

def test_connection():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))  # ✅ wrap SQL in text()
        print("✅ Database connection successful!")
    except Exception as e:
        print("❌ Database connection failed:", e)
    finally:
        db.close()

if __name__ == "__main__":
    test_connection()
