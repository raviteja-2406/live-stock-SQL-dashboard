import sqlite3
connect = sqlite3.connect("store_transaction.db")
cursor = connect.cursor()
cursor.execute("select * from products")
all_stocks = cursor.fetchall()
for row in all_stocks:
    print(row)
connect.close()    