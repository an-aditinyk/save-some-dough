import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

def test_connection():
    print("--- Starting Test ---")
    url = os.getenv("DB_URL")
    print(f"Connecting to: {url}")
    
    try:
        engine = create_engine(url)
        # We query the profile directly to see if data exists
        df = pd.read_sql("SELECT * FROM sku_profile LIMIT 5", engine)
        print("--- Success! Data found: ---")
        print(df)
        
        # Try to save it
        if not os.path.exists('data_processed'):
            os.makedirs('data_processed')
        
        df.to_csv('data_processed/test_output.csv', index=False)
        print("--- File saved to data_processed/test_output.csv ---")
        
    except Exception as e:
        print(f"--- Error: {e} ---")

if __name__ == "__main__":
    test_connection()