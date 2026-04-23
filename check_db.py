import sqlite3

conn = sqlite3.connect('amazon_offers_history.db')
cursor = conn.cursor()
cursor.execute("SELECT id, variant_name, price, timestamp FROM cheapest_offers_history WHERE variant_name LIKE '%XBOX%' ORDER BY id DESC")
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close()
