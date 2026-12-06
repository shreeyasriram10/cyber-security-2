# Intentionally vulnerable example for teaching. Do not use.
import sqlite3

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    # VULNERABLE: SQL Injection (User input directly in query)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)

    result = cursor.fetchone()
    conn.close()
    
    if result:
        print("Login successful!")
    else:
        print("Invalid credentials.")

# Accept input from user
user = input("Enter username: ")
pwd = input("Enter password: ")

login(user, pwd)
