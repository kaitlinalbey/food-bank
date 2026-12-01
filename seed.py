import sys
from auth import check_password, hash_password
import db

BANKS = [
    (1, "Central Food Pantry", "Little Rock"),
    (2, "Northside Food Pantry", "Little Rock"),
    (3, "Westside Food Pantry", "Little Rock"),
]

USERS = [
    ("admin", 1, "admin", "admin123"),
    ("staff", 1, "staff", "demo123"),
    ("staff1", 1, "staff", "password123"),
    ("staff2", 2, "staff", "password123"),
    ("staff3", 3, "staff", "password123"),
]

ITEMS = [
    (1, "Rice", "kg", "Grains"),
    (2, "Beans", "kg", "Legumes"),
    (3, "Canned Tuna", "can", "Protein"),
    (4, "Canned Corn", "can", "Vegetables"),
    (5, "Canned Tomatoes", "can", "Vegetables"),
]

INVENTORY = [
    # bank_id, item_id, quantity, min_level, max_level
    (1, 1, 260, 20, 200), 
    (1, 2, 50, 10, 100),
    (1, 3, 3, 20, 60),
    (1, 5, 80, 10, 40),
    (2, 1, 5, 15, 150), 
    (2, 3, 90, 10, 50),
    (2, 4, 40, 10, 80),
    (3, 2, 140, 10, 120),
    (3, 5, 2, 10, 50),
]

def seed(db_path):
    db.init_db(db_path)
    conn = db.connect(db_path)

    try:
        if conn.execute("SELECT COUNT(*) FROM banks").fetchone()[0] > 0:
            with conn:
                bank_ids = {
                    row["id"] for row in conn.execute("SELECT id FROM banks")
                }
                for username, bank_id, role, password in USERS[:2]:
                    if bank_id not in bank_ids:
                        continue
                    user = conn.execute(
                        "SELECT password_hash FROM users WHERE username = ?",
                        (username,),
                    ).fetchone()
                    if user is None:
                        conn.execute(
                            "INSERT INTO users (username, bank_id, password_hash, role) VALUES (?, ?, ?, ?)",
                            (username, bank_id, hash_password(password), role),
                        )
                    elif check_password(user["password_hash"], "password123"):
                        conn.execute(
                            "UPDATE users SET password_hash = ? WHERE username = ?",
                            (hash_password(password), username),
                        )
            print(f"Ensured demo accounts in {db_path}.")
            return
        
        with conn:
            conn.executemany(
                "INSERT INTO banks (id, name, city) VALUES (?, ?, ?)", BANKS
            )
            conn.executemany(
                "INSERT INTO users (username, bank_id, password_hash, role) VALUES (?, ?, ?, ?)",
                [(u, b, hash_password(password), role) for u, b, role, password in USERS],
            )
            conn.executemany("INSERT INTO items (id, name, unit, category) VALUES (?, ?, ?, ?)", ITEMS)
            conn.executemany(
                "INSERT INTO inventory (bank_id, item_id, quantity, min_level, max_level) VALUES (?, ?, ?, ?, ?)",
                INVENTORY,
            )
        print(f"Seeded {db_path}")
    finally:
        conn.close()


if __name__ == '__main__':
    target = sys.argv[1] if len(sys.argv) > 1 else db.DEFAULT_DB
    seed(target)
