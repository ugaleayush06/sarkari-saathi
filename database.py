import os
import sqlite3
from schemes_data import SCHEMES, LAST_CHECKED

# Full path, so the same database is used however the app is started (laptop or PythonAnywhere).
# Tests set SARKARI_SAATHI_DB to use a separate, temporary database.
DB_NAME = os.environ.get("SARKARI_SAATHI_DB") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "sarkari_saathi.db")

# Every column of the schemes table, apart from id and is_active.
# Used when adding schemes, so the order always matches.
SCHEME_COLUMNS = [
    "name_en", "name_hi", "name_mr",
    "benefit_en", "benefit_hi", "benefit_mr",
    "documents_en", "documents_hi", "documents_mr",
    "apply_link", "apply_where", "category", "state",
    "min_age", "max_age", "gender", "occupation", "max_monthly_income",
    "needs_bpl", "needs_no_pucca_house", "needs_reserved_category",
    "needs_pregnant", "needs_girl_child", "needs_widow", "needs_disability",
    "no_taxpayers",
    "caste_groups",   # e.g. "SC" or "SC,ST" when a scheme is only for some caste groups
    "land_rule",      # "own" or "small" (up to 2 hectares) for farmland schemes
    "min_disability_percent",   # e.g. 80 for the central disability pension
    "last_checked",   # date the scheme was last checked against official sources, e.g. "2026-12-18"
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
            apply_where TEXT,
            category TEXT,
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
    """Add every scheme from schemes_data.py that is not in the database yet.

    Schemes are matched by their English name, so running this again never adds
    a scheme twice, and a new scheme added to schemes_data.py reaches an old
    database too. Schemes an admin has edited or switched off are left alone.
    """
    conn = get_connection()
    existing = {row[0] for row in conn.execute("SELECT name_en FROM schemes")}

    columns = ", ".join(SCHEME_COLUMNS)                 # name_en, name_hi, ...
    placeholders = ", ".join(["?"] * len(SCHEME_COLUMNS))  # ?, ?, ?, ...
    sql = f"INSERT INTO schemes ({columns}) VALUES ({placeholders})"

    for scheme in SCHEMES:
        if scheme["name_en"] in existing:
            continue   # already in the database
        # A rule missing from the data means "no rule": 0 for yes/no rules, None (NULL) for the rest
        values = []
        for col in SCHEME_COLUMNS:
            default = 0 if col.startswith("needs_") or col == "no_taxpayers" else None
            if col == "last_checked":
                default = LAST_CHECKED
            values.append(scheme.get(col, default))
        conn.execute(sql, values)

    conn.commit()
    count = conn.execute("SELECT COUNT(*) FROM schemes").fetchone()[0]
    conn.close()
    return count



def upgrade_database():
    """Add columns that newer versions need, without deleting any data (like admin accounts)."""
    conn = get_connection()
    columns = [row["name"] for row in conn.execute("PRAGMA table_info(schemes)")]
    for new_column in ("apply_where", "category"):
        if new_column not in columns:
            conn.execute(f"ALTER TABLE schemes ADD COLUMN {new_column} TEXT")
            for scheme in SCHEMES:   # fill the new column for the schemes we already have
                conn.execute(f"UPDATE schemes SET {new_column} = ? WHERE name_en = ?",
                             (scheme.get(new_column), scheme["name_en"]))

    # Newer rule columns: add them, then fill them from the scheme data for schemes we already have
    for new_column, kind in [("caste_groups", "TEXT"), ("land_rule", "TEXT"), ("min_disability_percent", "INTEGER")]:
        if new_column not in columns:
            conn.execute(f"ALTER TABLE schemes ADD COLUMN {new_column} {kind}")
            for scheme in SCHEMES:
                if scheme.get(new_column) is not None:
                    conn.execute(f"UPDATE schemes SET {new_column} = ? WHERE name_en = ?",
                                 (scheme[new_column], scheme["name_en"]))

    # The date each scheme was last checked; schemes added before this column get the batch date
    if "last_checked" not in columns:
        conn.execute("ALTER TABLE schemes ADD COLUMN last_checked TEXT")
        conn.execute("UPDATE schemes SET last_checked = ?", (LAST_CHECKED,))

    # Extra details saved with each search, for the analytics dashboard.
    # Old searches simply have these columns empty.
    columns = [row["name"] for row in conn.execute("PRAGMA table_info(searches)")]
    for new_column, kind in (("source", "TEXT"),        # voice, typed, sample, form or demo
                             ("occupation", "TEXT"),
                             ("state", "TEXT"),
                             ("used_ai", "INTEGER"),    # 1 = AI understood it, 0 = keyword rules
                             ("scheme_names", "TEXT")):  # English names of the schemes found, joined by |
        if new_column not in columns:
            conn.execute(f"ALTER TABLE searches ADD COLUMN {new_column} {kind}")
    conn.commit()
    conn.close()


KEEP_SEARCHES_DAYS = 90
KEEP_FEEDBACK_DAYS = 365


def log_search(user_text, language, source, person, used_ai, eligible):
    """Save one search, so the admin dashboard can show how the app is used."""
    conn = get_connection()
    conn.execute(
        """INSERT INTO searches (user_text, language, schemes_found, source, occupation, state,
                                 used_ai, scheme_names)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (user_text, language, len(eligible), source, person.get("occupation"), person.get("state"),
         1 if used_ai else 0, "|".join(item["scheme"]["name_en"] for item in eligible)),
    )
    # Keep searches for 90 days only (as the privacy page promises)
    conn.execute(f"DELETE FROM searches WHERE created_at < datetime('now', '-{KEEP_SEARCHES_DAYS} days')")
    conn.commit()
    conn.close()


def setup_database():
    """Everything needed so the app can start: tables, upgrades and the scheme list."""
    create_tables()
    upgrade_database()
    return add_schemes()

if __name__ == "__main__":
    total = setup_database()
    print(f"Database ready! {total} schemes loaded.")
