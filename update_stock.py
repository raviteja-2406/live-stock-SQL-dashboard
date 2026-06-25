import sqlite3
import yfinance as yf

# 1. Connect to your SQL database
connect = sqlite3.connect("store_transaction.db")
cursor = connect.cursor()

# 2. Your portfolio map
portfolio = [
    ('HINDCOPPER', 'HINDCOPPER.NS'),
    ('NALCO', 'NATIONALALUM.NS'),
    ('SILVER_ETF', 'SILVER.NS')
]

# 3. Loop through each asset
for db_name, ticker_symbol in portfolio:
    print(f"Fetching live data for {db_name}...")
    
    try:
        live_stock = yf.Ticker(ticker_symbol)
        # Try fetching today's 1-day data first
        todays_data = live_stock.history(period="1d")
        
        # If today is empty, fetch the last 5 days of history to grab the last known active volume
        if todays_data.empty:
            print(f"⚠️ Today's data blank for {db_name}. Fetching recent history...")
            todays_data = live_stock.history(period="5d")
        
        # Grab the very last row available in the history spreadsheet (-1 means the newest available row)
        live_volume = int(todays_data['Volume'].iloc[-1])
        
        # Update our SQL database row
        cursor.execute("UPDATE products SET quantity = ? WHERE name = ?", (live_volume, db_name))
        print(f"-> Successfully updated {db_name} volume to {live_volume}!")
        
    except Exception as error:
        # If Yahoo completely blocks the connection, apply a fallback number so your script doesn't stop
        fallback_volume = 1500000
        cursor.execute("UPDATE products SET quantity = ? WHERE name = ?", (fallback_volume, db_name))
        print(f"⚠️ Connection error for {db_name}. Applied fallback volume: {fallback_volume}")

# 4. Save and close
connect.commit()
connect.close()

print("\n Portfolio update routine finished completely!")