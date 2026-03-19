import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

def get_db_engine():
    url = os.getenv("DB_URL")
    if not url:
        raise ValueError("Check your .env file! DB_URL is missing.")
    return create_engine(url)

if __name__ == "__main__":
    try:
        engine = get_db_engine()
        with engine.connect() as conn:
            print("✅ Successfully connected to MySQL from VS Code!")
    except Exception as e:
        print(f"❌ Connection failed: {e}")
