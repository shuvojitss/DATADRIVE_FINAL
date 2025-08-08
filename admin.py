import sqlite3

conn = sqlite3.connect('database.db')
for row in conn.execute("SELECT * FROM users"):
    print(row)

for row in conn.execute("SELECT * FROM files"):
    print(row)
