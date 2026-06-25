# Live Indian Stock Market Analytics Dashboard

A Python-based backend pipeline that automates live financial data ingestion from the National Stock Exchange (NSE) into a local SQLite database, featuring an interactive CLI menu and data visualization dashboards.

## 🔥 Features
* **Live API Integration:** Fetches real-time stock prices and volumes using `yfinance`.
* **Robust Database Management:** Built with an SQLite3 backend handling full CRUD operations.
* **Fault-Tolerant Automation:** Implements historical data fallbacks and try-except blocks to counter network/404 API drops.
* **Data Visualization:** Spins up interactive GUI charts (`matplotlib` pie charts and bar graphs) on demand.

## 🛠️ Tech Stack
* **Language:** Python 3
* **Database:** SQLite3
* **Libraries:** Matplotlib, YFinance

## 🚀 How to Run
1. Install dependencies: `pip install yfinance matplotlib`
2. Run the master app: `python main.py`
