import sqlite3

conn = sqlite3.connect('Day06_practice.db')
cursor = conn.cursor()
cursor.execute("SELECT order_id, city, category, status FROM orders WHERE city = 'test' OR category = 'test' OR status = 'test'")
results = cursor.fetchall()
for row in results:
    print(f'order_id: {row[0]}, city: {row[1]}, category: {row[2]}, status: {row[3]}')
conn.close()
