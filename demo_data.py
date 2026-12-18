"""Fill the dashboard with sample searches, to show it before real users have tried the app.

    python demo_data.py           add 80 demo searches spread over the last 3 weeks
    python demo_data.py --remove  delete all demo searches again (real searches are kept)

Every demo search is saved with a source starting with "demo-" (demo-voice, demo-typed...),
so the dashboard labels it "(demo)" and it is easy to remove.
Remove the demo data before you test with real people, so your results are honest.
"""
import random
import sys
from datetime import datetime, timedelta

from database import get_connection, setup_database
from eligibility import find_schemes
from understand import understand

SENTENCES = [
    ("hi", "मैं 45 साल का किसान हूं, राशन कार्ड है"),
    ("hi", "मैं 60 साल की विधवा हूं, गरीब हूं"),
    ("hi", "मैं सब्ज़ी का ठेला लगाता हूं, 32 साल"),
    ("hi", "मैं 25 साल का बेरोज़गार हूं"),
    ("hi", "मैं घरों में काम करती हूं, 40 साल"),
    ("hi", "मैं ऑटो रिक्शा चलाता हूं, 50 साल"),
    ("hi", "मैं गर्भवती हूं, 24 साल, मज़दूरी करती हूं"),
    ("mr", "मी 38 वर्षांचा शेतकरी आहे, पुणे"),
    ("mr", "मी 30 वर्षांची महिला आहे, माझ्याकडे रेशन कार्ड आहे"),
    ("mr", "मी कोळी आहे, मासेमारी करतो, 42 वर्षे"),
    ("mr", "माझ्याकडे 4 म्हशी आहेत, दूध विकतो"),
    ("en", "I am a 20 year old college student, family income 15000 a month"),
    ("en", "I am a 67 year old man, very poor"),
    ("en", "I do Swiggy delivery in Mumbai, 24 years"),
    ("en", "I am a tailor, 35 years old"),
]
SOURCES = ["voice"] * 5 + ["typed"] * 3 + ["sample"] * 2


def add(count=80):
    setup_database()
    conn = get_connection()
    now = datetime.utcnow()
    for _ in range(count):
        lang, text = random.choice(SENTENCES)
        person = understand(text)
        person.setdefault("state", "MH")
        eligible, _maybe = find_schemes(person, lang)
        when = now - timedelta(days=random.randint(0, 20), hours=random.randint(0, 12))
        conn.execute(
            """INSERT INTO searches (user_text, language, schemes_found, source, occupation, state,
                                     used_ai, scheme_names, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (text, lang, len(eligible), "demo-" + random.choice(SOURCES), person.get("occupation"), person.get("state"),
             random.choice([0, 1, 1]), "|".join(i["scheme"]["name_en"] for i in eligible),
             when.strftime("%Y-%m-%d %H:%M:%S")),
        )
    conn.commit()
    conn.close()
    print(f"Added {count} demo searches.")


def remove():
    conn = get_connection()
    deleted = conn.execute("DELETE FROM searches WHERE source LIKE 'demo-%'").rowcount
    conn.commit()
    conn.close()
    print(f"Removed {deleted} demo searches.")


if __name__ == "__main__":
    remove() if "--remove" in sys.argv else add()
