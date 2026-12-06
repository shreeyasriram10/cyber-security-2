# Secure Coding Demo — SQL Injection Fix

A before-and-after example of a Python login function: a version open to SQL injection, a fixed version, and a static check with Bandit.

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)

## Files
| File | What it shows |
|---|---|
| `vulnerable_login.py` | Builds the query with an f-string, so input like `' OR '1'='1' --` bypasses the login. Passwords are compared as plain text |
| `secure_login.py` | Parameterised query (`?`), bcrypt password check, and the DB path from the `DB_PATH` env var |

## Issues found and fixes
1. SQL injection, fixed with parameterised queries
2. Plain-text passwords, fixed by storing bcrypt hashes and comparing with `bcrypt.checkpw`
3. Hard-coded database path, fixed by reading the `DB_PATH` environment variable

## Run the scan
```bash
pip install bandit bcrypt
bandit vulnerable_login.py secure_login.py
```
Bandit reports B608 (SQL built from strings) for `vulnerable_login.py` and nothing for `secure_login.py`. Both scripts expect a SQLite `users` table (`username`, `password`), which is not included.

Done by team CheckMates. README and repo by [Shreeya S](https://github.com/shreeyasriram10). License: not yet specified.
