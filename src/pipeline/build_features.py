import pandas as pd
from src.pipeline.db import get_db_engine

def export_target_skus():
    """Extracts the 'Dead Stock' list from MySQL to a CSV for the scraper."""
    engine = get_db_engine()
    
    query = "SELECT * FROM v_dead_stock_targets;"
    
    print("Reading data from MySQL...")
    df = pd.read_sql(query, engine)
    
    # Save to data_processed so the scraper can find it
    output_path = 'data_processed/dead_stock_targets.csv'
    df.to_csv(output_path, index=False)
    
    print(f"✅ Success! Exported {len(df)} target SKUs to {output_path}")

if __name__ == "__main__":
    export_target_skus()