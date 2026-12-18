import sqlite3
from schemes_data import SCHEMES

DB_NAME = "sarkari_saathi.db"

# Every column of the schemes table, apart from id and is_active.
# Used when adding schemes, so the order always matches.
SCHEME_COLUMNS = [
    "name_en", "name_hi", "name_mr",
    "benefit_en", "benefit_hi", "benefit_mr",
    "documents_en", "documents_hi", "documents_mr",
    "apply_link", "state",
    "min_age", "max_age", "gender", "occupation", "max_monthly_income",
    "needs_bpl", "needs_no_pucca_house", "needs_reserved_category",
    "needs_pregnant", "needs_girl_child", "needs_widow", "needs_disability",
    "no_taxpayers",
]


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row   # lets us use row["name_en"] instead of row[1]
    return conn


def create_tables():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS schemes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name_en TEXT NOT NULL,
            name_hi TEXT NOT NULL,
            name_mr TEXT NOT NULL,
            benefit_en TEXT,
            benefit_hi TEXT,
            benefit_mr TEXT,
            documents_en TEXT,
            documents_hi TEXT,
            documents_mr TEXT,
            apply_link TEXT,
            state TEXT,
            min_age INTEGER,
            max_age INTEGER,
            gender TEXT,
            occupation TEXT,
            max_monthly_income INTEGER,
            needs_bpl INTEGER DEFAULT 0,
            needs_no_pucca_house INTEGER DEFAULT 0,
            needs_reserved_category INTEGER DEFAULT 0,
            needs_pregnant INTEGER DEFAULT 0,
            needs_girl_child INTEGER DEFAULT 0,
            needs_widow INTEGER DEFAULT 0,
            needs_disability INTEGER DEFAULT 0,
            no_taxpayers INTEGER DEFAULT 0,
            is_active INTEGER DEFAULT 1
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS searches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_text TEXT,
            language TEXT,
            schemes_found INTEGER,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS admins (
            username TEXT PRIMARY KEY,
            password_hash TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rating INTEGER,
            comment TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_schemes():
    conn = get_connection()
    count = conn.execute("SELECT COUNT(*) FROM schemes").fetchone()[0]
    if count > 0:
        conn.close()
        return count   # schemes already added, don't add them twice

    columns = ", ".join(SCHEME_COLUMNS)                 # name_en, name_hi, ...
    placeholders = ", ".join(["?"] * len(SCHEME_COLUMNS))  # ?, ?, ?, ...
    sql = f"INSERT INTO schemes ({columns}) VALUES ({placeholders})"

    for scheme in SCHEMES:
        # A rule missing from the data means "no rule": 0 for yes/no rules, None (NULL) for the rest
        values = []
        for col in SCHEME_COLUMNS:
            default = 0 if col.startswith("needs_") or col == "no_taxpayers" else None
            values.append(scheme.get(col, default))
        conn.execute(sql, values)

    conn.commit()
    count = conn.execute("SELECT COUNT(*) FROM schemes").fetchone()[0]
    conn.close()
    return count


if __name__ == "__main__":
    create_tables()
    total = add_schemes()
    print(f"Database ready! {total} schemes loaded.")
