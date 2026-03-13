import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("""
CREATE TABLE users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
password TEXT
)
""")

conn.execute("""
CREATE TABLE incidents(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
description TEXT,
severity TEXT,
status TEXT
)
""")

conn.execute("INSERT INTO users(username,password) VALUES('admin','admin')")

conn.commit()

print("Database Created")