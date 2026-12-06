import sqlite3
import bcrypt
import os

def secure_login(username, password):
    conn = sqlite3.connect(os.getenv("DB_PATH", "users.db"))
    cursor = conn.cursor()

    # Secure: Use Parameterized Queries (Prevents SQL Injection)
    query = "SELECT password FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    result = cursor.fetchone()

    if result and bcrypt.checkpw(password.encode(), result[0]):
        print("Login successful!")
    else:
        print("Invalid credentials.")

    conn.close()

# Accept input from user securely
user = input("Enter username: ")
pwd = input("Enter password: ")

secure_login(user, pwd)
