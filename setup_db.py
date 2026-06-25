import sqlite3
connect = sqlite3.connect("store_transaction.db")
cursor = connect.cursor()
cursor.execute("""create table if not exists products(
         product_id INTEGER PRIMARY KEY,
          name text,
          quantity INTEGER             
)          
""")
connect.commit()
connect.close()