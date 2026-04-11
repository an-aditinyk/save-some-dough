<p align="center">
  <img src="docs/images/hero-banner.png" alt="Save Some Dough — Smart Inventory Recovery" width="100%">
</p>

<h1 align="center">💰 Save Some Dough</h1>

<p align="center">
  <strong>Smart inventory recovery for products that have been sitting on the shelf like they pay rent.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" alt="MySQL">
  <img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/BeautifulSoup4-informational?style=flat-square" alt="BeautifulSoup">
  <img src="https://img.shields.io/badge/aiohttp-async-009688?style=flat-square" alt="aiohttp">
</p>

***

## 🤔 Why This Exists

Every retail business has that one product.

You know the one. It arrived full of hope, got a shelf spot, and has been quietly collecting dust ever since — generating zero revenue but very generously consuming storage space and working capital.

**Save Some Dough** identifies that product. Then the next 50. Then it estimates how much money they're silently eating. Then it tells you exactly what to do about it.

This project combines SQL-driven inventory intelligence, Python-based strategy automation, asynchronous market-price scraping, and an interactive Streamlit dashboard — so you can stop guessing and start recovering.

> *Because dead stock doesn't just cost shelf space. It costs you money you don't even know you're losing.*

***

## ✨ Features

| Feature | What it does |
|---|---|
| 🔍 **Dead Stock Detection** | Flags SKUs with zero sales activity beyond a configurable aging threshold |
| 💸 **Financial Impact Analysis** | Calculates storage waste using an industry-standard 20% annual carrying-cost model |
| 🤖 **Automated Strategy Engine** | Recommends Bundle, Reprice, or Clearance actions per SKU using rule-based logic |
| 🌐 **Async Market Scraping** | Benchmarks your prices against the current market using non-blocking HTTP requests |
| 📊 **Streamlit Dashboard** | Renders actionable metrics and a searchable, filterable recovery table |
| 📄 **CSV Export** | Dumps the final strategy to `final_strategy.csv` for integration with any downstream tool |

***

## 🧠 How It Decides What To Do

Three rules. No drama.

```
Days since last sale > 180 days?
    ├── YES → 🎁  BUNDLE: Free with a top-selling item
    └── NO  → Is the current market price lower than yours?
                  ├── YES → 💲  REPRICE: Match Market
                  └── NO  →  🏷️  CLEARANCE SALE
```

The financial impact is estimated with a deceptively simple but powerful formula:

$$
\text{Storage Waste} = \left( \text{Total Revenue} \times 0.20 \right) \times \frac{\text{Days Since Last Sale}}{365}
$$

A 20% annual carrying cost is the standard logistics industry benchmark — covering warehousing, capital lock-up, insurance, and the existential dread of Q4 stock counts.

***

## 🏗️ Pipeline Architecture

<p align="center">
  <img src="docs/images/pipeline-arch.png" alt="Pipeline Architecture" width="90%">
</p>

The pipeline flows in one direction: raw data in, actionable strategy out.

```
MySQL Database
    ↓
SQL Views  (Create Tables → Financial Impact → Strategy Inputs)
    ↓
build_features.py  (Extract target SKUs)
    ↓
strategy_engine.py  (Async scraping + decision logic)
    ↓
data_processed/final_strategy.csv
    ↓
app.py  (Streamlit Dashboard)
```

***

## 📁 Project Structure

```
save-some-dough/
│
├── 📄 app.py                          # Streamlit dashboard entry point
├── 📄 requirements.txt                # Dependencies
├── 📄 test_db.py                      # Database connection test
│
├── 📂 data_raw/                       # Raw inventory data
│
├── 📂 sql/
│   ├── 01_create_tables.sql           # Schema setup
│   ├── 02_financial_impact.sql        # Carrying-cost waste calculations
│   └── 03_automated_strategy.sql      # Strategy input views
│
└── 📂 src/
    └── 📂 pipeline/
        ├── build_features.py          # Feature extraction from MySQL
        ├── db.py                      # Database connection config
        └── strategy_engine.py         # Strategy logic + async scraping
```

***

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- MySQL installed and running
- A coffee. Optional but recommended.

### Installation

**1. Clone the repo**

```bash
git clone https://github.com/an-aditinyk/save-some-dough.git
cd save-some-dough
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure your database connection**

Update `src/pipeline/db.py` with your MySQL credentials:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "your_username",
    "password": "your_password",
    "database": "your_database_name"
}
```

***

## 🗄️ Database Setup

Run the SQL files **in order**. Order matters here — just like how you can't serve dessert before taking the order.

```bash
# In MySQL Workbench, CLI, or your preferred MySQL client:

SOURCE sql/01_create_tables.sql;
SOURCE sql/02_financial_impact.sql;
SOURCE sql/03_automated_strategy.sql;
```

***

## ▶️ Running the Project

### Step 1: Generate the strategy output

```bash
python -m src.pipeline.strategy_engine
```

This runs the full pipeline: reads inventory data from MySQL, scrapes market prices asynchronously, applies decision rules, and writes the output to:

```
data_processed/final_strategy.csv
```

### Step 2: Launch the dashboard

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501` and watch your dead stock get a performance review.

***

## 📊 Dashboard Overview

> **📸 Screenshot placeholder** — Take a screenshot of your running Streamlit dashboard and save it to `docs/images/dashboard-overview.png`, then replace this block with:
> `![Dashboard Overview](docs/images/dashboard-overview.png)`

The dashboard surfaces:

- **📦 Total Storage Waste** — the money quietly leaking out of your warehouse
- **💰 Recoverable Capital** — what you can actually get back if you act now
- **🎁 Bundling Opportunities** — count of products ready for bundle recovery
- **📋 Action Table** — searchable, SKU-level strategy recommendations

***

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Dashboard** | Streamlit |
| **Data Manipulation** | Pandas |
| **Database** | MySQL |
| **ORM / Connector** | SQLAlchemy + PyMySQL |
| **Async HTTP** | aiohttp |
| **Web Scraping** | BeautifulSoup4 |
| **Language** | Python 3.10+ |

***

## 🔮 Future Improvements

The rule-based engine works well, but there's a clear upgrade path:

- [ ] **ML-based demand forecasting** — replace hard thresholds with predicted sell-through probability
- [ ] **Smarter bundle logic** — affinity-based pairing using co-purchase data
- [ ] **Category-aware pricing rules** — different strategies for perishables vs. durables
- [ ] **Expanded market data sources** — multi-source price benchmarking for robustness
- [ ] **Scheduled pipeline runs** — cron or Airflow for automated weekly reviews
- [ ] **Docker + Streamlit Cloud deployment** — one-click public deployment
- [ ] **Alerting** — email/Slack notifications when high-waste SKUs cross a threshold

***

## 👩‍💻 Authors

Built with data, Python, and strong opinions about carrying costs by:

**Aditi Nayak** — [GitHub](https://github.com/an-aditinyk) · OUTR Bhubaneswar

***

## 📜 License

This project is open source. Add your preferred license (e.g. [MIT](https://opensource.org/licenses/MIT)) here.

***

<p align="center">
  <em>Inventory doesn't become profitable by being emotionally supported.</em><br>
  <em>It becomes profitable when you act on it.</em>
</p>

<p align="center">
  Made with 🧠 + ☕ in Bhubaneswar
</p>
