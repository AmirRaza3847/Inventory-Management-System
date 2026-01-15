import sqlite3

def create_tables():
    con = sqlite3.connect("ims.db")
    cur = con.cursor()

    # ================= EMPLOYEE TABLE =================
    cur.execute("""
        CREATE TABLE IF NOT EXISTS employee (
            eid TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            gender TEXT,
            contact TEXT,
            dob TEXT,
            doj TEXT,
            pass TEXT,
            utype TEXT,
            address TEXT,
            salary TEXT
        )
    """)

    # ================= SUPPLIER TABLE =================
    cur.execute("""
        CREATE TABLE IF NOT EXISTS supplier (
            invoice TEXT PRIMARY KEY,
            name TEXT,
            contact TEXT,
            description TEXT
        )
    """)

    # ================= CATEGORY TABLE =================
    cur.execute("""
        CREATE TABLE IF NOT EXISTS category (
            cid INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT
        )
    """)

    # ================= PRODUCT TABLE =================
    cur.execute("""
        CREATE TABLE IF NOT EXISTS product (
            pid INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            category TEXT,
            supplier TEXT,
            price TEXT,
            qty TEXT,
            status TEXT
        )
    """)

    # ================= LOGIN / USERS TABLE =================
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            question TEXT,
            answer TEXT,
            role TEXT
        )
    """)

    # ================= DEFAULT ADMIN USER =================
    cur.execute("""
        INSERT OR IGNORE INTO users
        (username,password,question,answer,role)
        VALUES (?,?,?,?,?)
    """, ("admin", "1234", "Your pet name?", "cat", "Admin"))

    con.commit()
    con.close()

    print("All tables (Employee, Supplier, Category, Product, Users) created successfully")

# ================= RUN FUNCTION =================
create_tables()