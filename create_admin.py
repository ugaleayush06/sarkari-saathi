from getpass import getpass
from werkzeug.security import generate_password_hash
from database import get_connection, create_tables

create_tables()   # makes sure the admins table exists

username = input("Admin username: ").strip()
password = getpass("Admin password (hidden while you type): ")

if len(username) < 3 or len(password) < 6:
    print("Username needs 3+ characters and password needs 6+ characters. Nothing saved.")
else:
    conn = get_connection()
    # Store only the hash of the password, never the password itself
    conn.execute("INSERT OR REPLACE INTO admins (username, password_hash) VALUES (?, ?)",
                 (username, generate_password_hash(password)))
    conn.commit()
    conn.close()
    print(f"Admin '{username}' saved. Log in at http://127.0.0.1:5000/admin")