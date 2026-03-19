# AI-Powered Inventory Optimizer
**An Automated Supply Chain Recovery System**

Built by **[PritiPratyush Mohapatra](https://github.com/your-username) & [Aditi Nayak](https://github.com/aditinayak)  ** | Students at **OUTR Bhubaneswar**

## Overview
This project solves the "Toxic Inventory" problem in retail. It uses a **Self-Healing Pipeline** to identify dead stock and automatically generate recovery strategies using real-time market data.

### Key Features
* **ABC/XYZ Analysis:** Automatically classifies 187+ items based on revenue and demand volatility.
* **Asynchronous Web Scraper:** Uses `aiohttp` to check Google Shopping for competitive benchmarks.
* **180-Day Logic Gate:** * **> 180 Days:** Triggers a **Bundle Strategy** with high-demand "Star" products.
    * **< 180 Days:** Triggers **Dynamic Repricing** based on scraped market data.
* **Financial Dashboard:** A Streamlit UI that calculates **Storage Waste** (20% carrying cost) and **Loss Prevented**.

## Tech Stack
* **Language:** Python 3.10+
* **Database:** MySQL (Complex Views & Window Functions)
* **Web Framework:** Streamlit
* **Async Scraper:** aiohttp & BeautifulSoup4

## Strategic Logic
The system calculates loss prevention using the formula:
$$Storage\ Waste = (Total\ Revenue \times 0.20) \times \frac{Days\ Since\ Last\ Sale}{365}$$

## How to Run
1. Clone the repo: `git clone https://github.com/your-username/inventory-optimizer.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Initialize the DB: Run `sql/schema_views.sql` in MySQL.
4. Run Engine: `python -m src.pipeline.strategy_engine`
5. Launch App: `streamlit run app.py`
