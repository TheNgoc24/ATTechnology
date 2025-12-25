import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "shop.db")

db = sqlite3.connect(DB_PATH)

# thêm cột role nếu chưa có
try:
    db.execute("ALTER TABLE users ADD COLUMN role TEXT")
except:
    pass

# cập nhật admin
db.execute("UPDATE users SET role='admin' WHERE username='admin'")

# tạo user thường (nếu chưa có)
exists = db.execute(
    "SELECT COUNT(*) FROM users WHERE username='user1'"
).fetchone()[0]

if exists == 0:
    db.execute(
        "INSERT INTO users(username,password,role) VALUES (?,?,?)",
        ("user1", "123", "user")
    )

db.commit()
db.close()

print("✅ Update DB xong")
