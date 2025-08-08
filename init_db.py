import sqlite3

conn = sqlite3.connect('users.db')
c = conn.cursor()

# Create user table
c.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
''')

conn.commit()
conn.close()
