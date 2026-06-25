import sqlite3
connect = sqlite3.connect('store_transaction.db')
cursor = connect.cursor()
incoming_products = [
    (1,'HINDCOPPER',1500),
    (2,'NALCO',3200),
    (3,'SILVER_ETF',450)
]

for stock in incoming_products:
    cursor.execute("INSERT INTO products values(?,?,?)",stock)
connect.commit()
connect.close()
print("Stock data iserted successfully!")
