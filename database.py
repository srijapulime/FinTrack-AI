import sqlite3

DB_NAME = "expenses.db"


# -----------------------------
# CREATE EXPENSE TABLE
# -----------------------------
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            category TEXT,
            amount REAL,
            description TEXT
        )
    """)

    conn.commit()
    conn.close()


# -----------------------------
# ADD EXPENSE
# -----------------------------
def add_expense(date, category, amount, description):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses(date, category, amount, description)
        VALUES (?, ?, ?, ?)
    """, (date, category, amount, description))

    conn.commit()
    conn.close()


# -----------------------------
# GET ALL EXPENSES
# -----------------------------
def get_expenses():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, date, category, amount, description
        FROM expenses
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


# -----------------------------
# TOTAL EXPENSE
# -----------------------------
def get_total_expense():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")

    total = cursor.fetchone()[0]

    conn.close()

    return total if total else 0


# -----------------------------
# CATEGORY TOTAL
# -----------------------------
def get_category_expense():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category,
               SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    data = cursor.fetchall()

    conn.close()

    return data


# -----------------------------
# HIGHEST CATEGORY
# -----------------------------
def get_highest_category():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category,
               SUM(amount) AS total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
        LIMIT 1
    """)

    data = cursor.fetchone()

    conn.close()

    return data


# -----------------------------
# DELETE ALL EXPENSES
# -----------------------------
def delete_all_expenses():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses")

    conn.commit()
    conn.close()


# -----------------------------
# CREATE BUDGET TABLE
# -----------------------------
def create_budget_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budget(
            id INTEGER PRIMARY KEY,
            amount REAL
        )
    """)

    conn.commit()
    conn.close()


# -----------------------------
# SAVE BUDGET
# -----------------------------
def set_budget(amount):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM budget")

    cursor.execute("""
        INSERT INTO budget(amount)
        VALUES(?)
    """, (amount,))

    conn.commit()
    conn.close()


# -----------------------------
# GET BUDGET
# -----------------------------
def get_budget():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT amount FROM budget LIMIT 1")

    data = cursor.fetchone()

    conn.close()

    if data:
        return data[0]

    return 0