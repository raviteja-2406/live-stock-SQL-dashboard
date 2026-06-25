import sqlite3
import yfinance as yf
import matplotlib.pyplot as plt

def view_portfolio_chart():
    print("\n📊 Generating your visual volume chart...")
    connect = sqlite3.connect("store_transaction.db")
    cursor = connect.cursor()
    cursor.execute("SELECT name, quantity FROM products")
    records = cursor.fetchall()
    connect.close()
    
    stock_names = [row[0] for row in records]
    stock_volumes = [row[1] for row in records]
    
    plt.figure(figsize=(6, 6))
    plt.pie(stock_volumes, labels=stock_names, autopct='%1.1f%%', startangle=140, colors=['#ff9999','#6bbf75','#66b3ff'])
    plt.title("Portfolio Volume Distribution")
    print("📈 Opening Pie Chart window... Close it to return to menu.")
    plt.show()

def view_price_bar_graph():
    print("\n📊 Fetching live market prices for your bar graph...")
    
    portfolio = [
        ('HINDCOPPER', 'HINDCOPPER.NS'),
        ('NALCO', 'NATIONALALUM.NS'),
        ('SILVER_ETF', 'SILVER.NS')
    ]
    
    stock_names = []
    stock_prices = []
    
    for db_name, ticker_symbol in portfolio:
        try:
            live_stock = yf.Ticker(ticker_symbol)
            todays_data = live_stock.history(period="1d")
            if todays_data.empty:
                todays_data = live_stock.history(period="5d")
            
            # Extract the latest closing price
            price = round(todays_data['Close'].iloc[-1], 2)
            stock_names.append(db_name)
            stock_prices.append(price)
            print(f"-> Caught live price for {db_name}: ₹{price}")
        except Exception:
            print(f"⚠️ Could not fetch price for {db_name}. Using baseline.")
            stock_names.append(db_name)
            stock_prices.append(0)

    # Build a crisp Bar Graph
    plt.figure(figsize=(7, 5))
    bars = plt.bar(stock_names, stock_prices, color=['#4a90e2', '#50e3c2', '#b8e986'])
    
    # Add price labels on top of each bar
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, yval + 5, f"₹{yval}", ha='center', va='bottom', fontweight='bold')

    plt.ylabel("Price in INR (₹)", fontsize=12)
    plt.title("Live Portfolio Price Comparison (NSE India)", fontsize=14, fontweight='bold')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    print("📊 Opening Bar Graph window... Close it to return to menu.")
    plt.show()

def sync_live_market():
    print("\n🌐 Initiating Live Market Synchronization...")
    connect = sqlite3.connect("store_transaction.db")
    cursor = connect.cursor()
    
    portfolio = [
        ('HINDCOPPER', 'HINDCOPPER.NS'),
        ('NALCO', 'NATIONALALUM.NS'),
        ('SILVER_ETF', 'SILVER.NS')
    ]
    
    for db_name, ticker_symbol in portfolio:
        try:
            live_stock = yf.Ticker(ticker_symbol)
            todays_data = live_stock.history(period="1d")
            if todays_data.empty:
                todays_data = live_stock.history(period="5d")
                
            live_volume = int(todays_data['Volume'].iloc[-1])
            cursor.execute("UPDATE products SET quantity = ? WHERE name = ?", (live_volume, db_name))
            print(f"-> Synced {db_name} volume: {live_volume}")
        except Exception:
            print(f"⚠️ Network glitch for {db_name}. Skipping sync.")
            
    connect.commit()
    connect.close()
    print("✅ Database volumes synced perfectly!")

# Master Loop
while True:
    print("\n=====================================")
    print("   📈 ADVANCED TRADING DASHBOARD     ")
    print("=====================================")
    print("1. View Portfolio Volume Chart (Pie)")
    print("2. View Live Price Comparison (Bar)")
    print("3. Sync Database Volumes")
    print("4. Exit Terminal")
    print("=====================================")
    
    choice = input("Select an option (1-4): ")
    
    if choice == '1':
        view_portfolio_chart()
    elif choice == '2':
        view_price_bar_graph()
    elif choice == '3':
        sync_live_market()
    elif choice == '4':
        print("\n👋 Shutting down dashboard safely. Happy trading!")
        break
    else:
        print("\n❌ Invalid choice! Select 1, 2, 3, or 4.")