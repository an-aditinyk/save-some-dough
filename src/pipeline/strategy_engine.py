import pandas as pd
import asyncio
import aiohttp
from bs4 import BeautifulSoup
import os
import time
from src.pipeline.db import get_db_engine

# Professional headers to avoid blocking
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Referer": "https://www.google.com/"
}

# Limit concurrent requests to 5 to stay under the radar
semaphore = asyncio.Semaphore(5)

async def fetch_market_price(session, desc):
    """Asynchronously scrapes Google Shopping for a price."""
    url = f"https://www.google.com/search?tbm=shop&q={desc}"
    async with semaphore:
        try:
            # Random delay between 1-2 seconds to mimic human behavior
            await asyncio.sleep(1)
            async with session.get(url, headers=HEADERS, timeout=10) as response:
                if response.status == 429:
                    return None # Rate limited
                
                html = await response.text()
                soup = BeautifulSoup(html, "html.parser")
                # Common Google Shopping price selectors for 2026
                price_tag = soup.select_one(".aULzUe") or soup.select_one(".H8Y9Ec") or soup.select_one(".a8Pemb")
                
                if price_tag:
                    p = price_tag.text.replace('£','').replace('₹','').replace(',','').strip()
                    return float(p)
        except:
            return None
    return None

async def run_automated_strategy():
    engine = get_db_engine()
    os.makedirs('data_processed', exist_ok=True)
    
    df = pd.read_sql("SELECT * FROM v_strategy_input", engine)
    star_res = pd.read_sql("SELECT Description FROM v_star_anchor", engine)
    star_name = star_res.iloc[0,0] if not star_res.empty else "Top Seller"

    print(f"🚀 Starting Engine for {len(df)} items...")
    
    async with aiohttp.ClientSession() as session:
        # Create a list of scraping tasks
        tasks = [fetch_market_price(session, row['Description']) for _, row in df.iterrows()]
        
        # Run all tasks and gather results
        prices = await asyncio.gather(*tasks)

    results = []
    for (index, row), mkt_price in zip(df.iterrows(), prices):
        # 180-Day Business Logic
        if row['days_since_last_sale'] > 180:
            strategy = f"BUNDLE: Free with {star_name}"
            recovery = row['storage_waste_cost']
        else:
            if mkt_price and mkt_price < row['Price']:
                strategy = f"REPRICE: Match Market (£{mkt_price})"
                recovery = row['Price'] - mkt_price
            else:
                strategy = "Opt for Clearance Sale"
                recovery = row['Price'] * 0.30

        results.append({
            'StockCode': row['StockCode'], 
            'Strategy': strategy, 
            'Recovery_Potential': round(recovery, 2)
        })

    final_df = pd.merge(df, pd.DataFrame(results), on='StockCode')
    final_df.to_csv('data_processed/final_strategy.csv', index=False)
    print("✅ Strategy Engine: final_strategy.csv generated successfully.")

if __name__ == "__main__":
    asyncio.run(run_automated_strategy())
