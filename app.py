import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from database import get_connection, setup_database, log_search
from eligibility import find_schemes
from admin import admin
from understand import understand
from ai import ai_understand
from documents import checklist, centres
from states import CODES as STATE_CODES, STATES
from texts import FORM_QUESTIONS, FORM_TEXT, MISSING_TEXT, glossary_for, month_year, search_text
from texts import WHERE_TEXT, QUESTION_TEXT, YES_NO_DETAILS, describe_person, where_text, category_info, CATEGORIES

app = Flask(__name__)
# The secret key protects the login session. Change it before putting the site online.
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-this-key")
app.register_blueprint(admin)


@app.template_filter("domain")
def domain(link):
    """'https://pmkisan.gov.in/abc' -> 'pmkisan.gov.in' (shown so people know which site opens)"""
    from urllib.parse import urlparse
    return urlparse(link or "").netloc.removeprefix("www.")


app.add_template_global(month_year, "month_year")


@app.context_processor
def add_states():
    """Every page can use the list of states (for the state picker)."""
    return {"all_states": STATES}

setup_database()   # creates or upgrades the database when the app starts

# Yes/no questions on the form: (detail name, Hindi question, English question)
def read_number(text):
    """'45' -> 45, empty or not a number -> None"""
    text = (text or "").strip()
    return int(text) if text.isdigit() else None


def read_yes_no(text):
    """'yes' -> True, 'no' -> False, anything else (don't know) -> None"""
    if text == "yes":
        return True
    if text == "no":
        return False
    return None


@app.route("/")
def home():
    # Count the active schemes, so the home page always shows the real number
    conn = get_connection()
    total = conn.execute("SELECT COUNT(*) FROM schemes WHERE is_active = 1").fetchone()[0]
    conn.close()
    return render_template("home.html", total=total)


@app.route("/schemes")
def schemes():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM schemes WHERE is_active = 1").fetchall()
    conn.close()
    return render_template("schemes.html", schemes=rows, categories=CATEGORIES, search_text=search_text)


@app.route("/check", methods=["GET", "POST"])
def check():
    # The page's language: sent with the form (hidden field), or ?lang= in the address
    lang = request.values.get("lang")
    lang = lang if lang in LANGUAGES else "hi"

    # GET = the person just opened the page: show the empty form
    if request.method == "GET":
        return render_template("check.html", questions=FORM_QUESTIONS, person=None, lang=lang)

    # POST = the person submitted the form: read their details
    form = request.form
    person = {
        "age": read_number(form.get("age")),
        "gender": form.get("gender") or None,
        "occupation": form.get("occupation") or None,
        "monthly_income": read_number(form.get("monthly_income")),
        "state": form.get("state") if form.get("state") in STATE_CODES else None,
    }
    for question in FORM_QUESTIONS:
        person[question["key"]] = read_yes_no(form.get(question["key"]))

    eligible, maybe = find_schemes(person, lang=lang)

    # Save the search, for the admin dashboard
    # Only work and state are kept (for the dashboard), never the sensitive yes/no answers.
    log_search("(form)", lang, "form", person, False, eligible)

    schemes_found = [item["scheme"] for item in eligible]
    for item in eligible:
        item["terms"] = glossary_for(item["scheme"], lang)
    return render_template("check.html", questions=FORM_QUESTIONS, person=person, lang=lang,
                           eligible=eligible, maybe=maybe, missing_text=MISSING_TEXT,
                           categories=CATEGORIES, t=FORM_TEXT[lang],
                           docs=checklist(schemes_found, lang),
                           places=centres(schemes_found, where_labels(lang), person.get("state")))


LANGUAGES = ("hi", "en", "mr")


def where_labels(lang):
    """{"csc": "🏢 CSC / जन सेवा केंद्र", ...} in one language"""
    return {code: names[lang] for code, names in WHERE_TEXT.items()}


@app.route("/speak")
def speak():
    return render_template("speak.html")


@app.route("/api/find", methods=["POST"])
def api_find():
    """The voice page sends {text, lang, state, answers} and gets the schemes back as JSON."""
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()[:1000]
    lang = data.get("lang") if data.get("lang") in LANGUAGES else "hi"

    person = understand(text)          # keyword rules: always work, even offline
    ai_person = ai_understand(text)    # AI: smarter, but may be unavailable
    if ai_person:
        person.update(ai_person)       # where AI found a detail, use the AI's answer
    if not person.get("state") and data.get("state") in STATE_CODES:
        person["state"] = data["state"]
    for key, value in (data.get("answers") or {}).items():   # answers to follow-up questions
        if key in YES_NO_DETAILS and isinstance(value, bool):
            person[key] = value

    eligible, maybe = find_schemes(person, lang)

    # Follow-up questions: ask first about the details that most "maybe" schemes are waiting for
    counts = {}
    for item in maybe:
        for key in item["missing"]:
            counts[key] = counts.get(key, 0) + 1
    ordered = sorted(counts, key=counts.get, reverse=True)
    questions = [{"key": k, "text": QUESTION_TEXT[k][lang]} for k in ordered if k in YES_NO_DETAILS]
    still_need = [QUESTION_TEXT[k][lang] for k in ordered if k not in YES_NO_DETAILS]

    if text and not data.get("answers"):   # save only new searches, not every answer click
        source = data.get("source") if data.get("source") in ("voice", "typed", "sample") else "typed"
        log_search(text, lang, source, person, ai_person is not None, eligible)

    return jsonify(
        understood=describe_person(person, lang),
        used_ai=ai_person is not None,
        eligible=[{
            "name": item["scheme"][f"name_{lang}"],
            "benefit": item["scheme"][f"benefit_{lang}"],
            "documents": item["scheme"][f"documents_{lang}"],
            "link": item["scheme"]["apply_link"],
            "where": where_text(item["scheme"]["apply_where"], lang),
            "category": category_info(item["scheme"]["category"], lang),
            "reasons": item["reasons"],
            "site": domain(item["scheme"]["apply_link"]),
            "checked": month_year(item["scheme"]["last_checked"], lang),
            "terms": glossary_for(item["scheme"], lang),
        } for item in eligible],
        maybe=[{"name": item["scheme"][f"name_{lang}"]} for item in maybe],
        checklist=checklist([item["scheme"] for item in eligible], lang),
        centres=centres([item["scheme"] for item in eligible], where_labels(lang), person.get("state")),
        questions=questions,
        still_need=still_need,
    )



@app.route("/api/feedback", methods=["POST"])
def api_feedback():
    """Saves a rating (1 to 5) and an optional comment."""
    data = request.get_json(silent=True) or {}
    rating = data.get("rating")
    if not isinstance(rating, int) or not 1 <= rating <= 5:
        return jsonify(ok=False), 400
    comment = (data.get("comment") or "").strip()[:500]
    conn = get_connection()
    conn.execute("INSERT INTO feedback (rating, comment) VALUES (?, ?)", (rating, comment))
    conn.commit()
    conn.close()
    return jsonify(ok=True)


# Files for "install on phone" (PWA). The service worker must be served from the top
# level of the site, so it can work for every page.
@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.route("/ping")
def ping():
    """Tiny answer used by the page to check it can really reach the server."""
    return "ok", 200, {"Cache-Control": "no-store"}


@app.route("/sw.js")
def service_worker():
    response = send_from_directory("static", "sw.js", mimetype="application/javascript")
    response.headers["Cache-Control"] = "no-cache"
    return response


@app.route("/manifest.webmanifest")
def manifest():
    return send_from_directory("static", "manifest.webmanifest", mimetype="application/manifest+json")

if __name__ == "__main__":
    app.run(debug=True)
