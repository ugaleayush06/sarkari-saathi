"""Numbers for the admin dashboard, worked out from the searches and feedback tables.

Every function takes an open database connection and returns plain Python lists and dicts,
which the dashboard page turns into charts (Chart.js).
"""
from collections import Counter
from datetime import date, timedelta

from states import NAMES as STATE_NAMES

LANGUAGE_NAMES = {"hi": "Hindi", "en": "English", "mr": "Marathi"}
SOURCE_NAMES = {"voice": "🎤 Voice", "typed": "⌨️ Typed", "sample": "👆 Example tapped",
                "form": "📝 Form page", None: "Not recorded",
                "demo-voice": "🎤 Voice (demo)", "demo-typed": "⌨️ Typed (demo)",
                "demo-sample": "👆 Example tapped (demo)"}


def searches_per_day(conn, days=30):
    """[("2026-12-01", 4), ...] for the last 30 days, with 0 for days without searches."""
    rows = conn.execute(
        "SELECT date(created_at) AS day, COUNT(*) AS n FROM searches "
        "WHERE date(created_at) >= date('now', ?) GROUP BY day", (f"-{days - 1} days",)
    ).fetchall()
    counts = {row["day"]: row["n"] for row in rows}
    today = date.today()
    result = []
    for i in range(days - 1, -1, -1):
        day = (today - timedelta(days=i)).isoformat()
        result.append((day, counts.get(day, 0)))
    return result


def count_by(conn, column, names=None):
    """How many searches for each value of one column, e.g. language -> {"Hindi": 12, ...}."""
    rows = conn.execute(f"SELECT {column} AS value, COUNT(*) AS n FROM searches GROUP BY {column} "
                        "ORDER BY n DESC").fetchall()
    result = {}
    for row in rows:
        label = names.get(row["value"], row["value"]) if names else (row["value"] or "Not said")
        result[label] = result.get(label, 0) + row["n"]
    return dict(sorted(result.items(), key=lambda pair: pair[1], reverse=True))   # biggest first


def top_schemes(conn, limit=10):
    """The schemes found most often: [("PM-KISAN", 31), ...]."""
    counter = Counter()
    for row in conn.execute("SELECT scheme_names FROM searches WHERE scheme_names IS NOT NULL"):
        counter.update(name for name in row["scheme_names"].split("|") if name)
    return counter.most_common(limit)


def ratings(conn):
    """Feedback counts for 1 (sad), 3 (okay) and 5 (happy), plus the average."""
    rows = conn.execute("SELECT rating, COUNT(*) AS n FROM feedback GROUP BY rating").fetchall()
    counts = {row["rating"]: row["n"] for row in rows}
    total = sum(counts.values())
    average = sum(r * n for r, n in counts.items()) / total if total else None
    return {"sad": counts.get(1, 0), "okay": counts.get(3, 0), "happy": counts.get(5, 0),
            "total": total, "average": average}


def summary(conn):
    """The four headline numbers at the top of the dashboard."""
    row = conn.execute(
        "SELECT COUNT(*) AS total, AVG(schemes_found) AS avg_found, "
        "SUM(CASE WHEN schemes_found = 0 THEN 1 ELSE 0 END) AS zero, "
        "SUM(CASE WHEN used_ai = 1 THEN 1 ELSE 0 END) AS ai, "
        "SUM(CASE WHEN used_ai IS NOT NULL AND source != 'form' THEN 1 ELSE 0 END) AS ai_possible "
        "FROM searches"
    ).fetchone()
    total = row["total"] or 0
    return {
        "total": total,
        "avg_found": round(row["avg_found"] or 0, 1),
        "zero": row["zero"] or 0,
        "ai_percent": round(100 * (row["ai"] or 0) / row["ai_possible"]) if row["ai_possible"] else None,
    }


def recent(conn, limit=10):
    searches = conn.execute(
        "SELECT created_at, user_text, language, source, schemes_found FROM searches "
        "ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    comments = conn.execute(
        "SELECT created_at, rating, comment FROM feedback WHERE comment != '' "
        "ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    return searches, comments


def dashboard_data(conn):
    """Everything the dashboard page needs, in one dict."""
    from texts import OCCUPATION_NAMES
    occupation_names = {code: names["en"] for code, names in OCCUPATION_NAMES.items()}
    searches, comments = recent(conn)
    return {
        "summary": summary(conn),
        "per_day": searches_per_day(conn),
        "languages": count_by(conn, "language", {**LANGUAGE_NAMES, None: "Not recorded"}),
        "sources": count_by(conn, "source", SOURCE_NAMES),
        "occupations": count_by(conn, "occupation", {**occupation_names, None: "Not said"}),
        "states": count_by(conn, "state", {**{code: names["en"] for code, names in STATE_NAMES.items()},
                                           None: "Not said"}),
        "top_schemes": top_schemes(conn),
        "ratings": ratings(conn),
        "recent_searches": searches,
        "recent_comments": comments,
    }
