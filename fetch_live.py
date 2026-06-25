import yfinance as yf

# 1. Choose the NSE ticker symbol for Hindustan Copper
ticker_symbol = "HINDCOPPER.NS"

# 2. Connect to Yahoo Finance and download the stock information
live_stock = yf.Ticker(ticker_symbol)

# 3. Pull today's data records (history for the last 1 day)
todays_data = live_stock.history(period="1d")

# 4. Extract the closing price and the trading volume
live_price = todays_data['Close'].iloc[0]
live_volume = todays_data['Volume'].iloc[0]

# 5. Print it out to see it live!
print(f"Ticker: {ticker_symbol}")
print(f"Today's Live Price: {live_price}")
print(f"Today's Market Volume: {live_volume}")