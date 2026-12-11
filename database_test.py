import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    number1 REAL,
    operator TEXT,
    number2 REAL,
    result REAL
)
""")

cursor.execute("""
INSERT INTO history (number1, operator, number2, result)
VALUES (?, ?, ?, ?)
""", (10, "+", 3, 13))

conn.commit()

cursor.execute("SELECT * FROM history")

data = cursor.fetchall()

for row in data:
    print(row)

conn.close()