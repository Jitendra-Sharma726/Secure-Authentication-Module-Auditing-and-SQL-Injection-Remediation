import sqlite3

# Create database and a table for users
conn = sqlite3.connect('users.db')
cursor = conn.cursor()
cursor.execute('DROP TABLE IF EXISTS users;')
cursor.execute('CREATE TABLE users (username TEXT, password TEXT);')

# Insert a test user: username "alice", password "password123"
cursor.execute('INSERT INTO users VALUES (?, ?);', ("alice", "password123"))
conn.commit()
conn.close()

print("Database setup complete: user 'alice' with password 'password123' created.")
