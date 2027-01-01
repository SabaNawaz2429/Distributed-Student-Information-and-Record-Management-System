import getpass
import psycopg
from werkzeug.security import generate_password_hash
from config import CAMPUSES, DB_USER, DB_HOST, DB_PORT

db_password = getpass.getpass("PostgreSQL password: ")
username = input("Admin username [admin]: ").strip() or "admin"
new_password = getpass.getpass("New admin password: ")
if not new_password or new_password != getpass.getpass("Repeat it: "):
    raise SystemExit("Passwords are empty or do not match.")

new_hash = generate_password_hash(new_password)
for campus in CAMPUSES.values():
    name = campus["database"]
    with psycopg.connect(dbname=name, user=DB_USER, password=db_password,
                         host=DB_HOST, port=DB_PORT) as conn:
        cur = conn.execute(
            "UPDATE users SET password_hash=%s WHERE username=%s",
            (new_hash, username))
        print(name, "updated" if cur.rowcount else "username not found")