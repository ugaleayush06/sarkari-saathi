import os
from flask import Flask, render_template, request
from database import get_connection
from eligibility import find_schemes
from admin import admin

app = Flask(__name__)
# The secret key protects the login session. Change it before putting the site online.
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-this-key")
app.register_blueprint(admin)

# Yes/no questions on the form: (detail name, Hindi question, English question)
QUESTIONS = [
    ("bpl", "क्या आपके पास BPL / राशन कार्ड है?", "Do you have a BPL / ration card?"),
    ("no_pucca_house", "क्या आपके परिवार के पास पक्का घर नहीं है?", "Does your family have no pucca house?"),
    ("reserved_category", "क्या आप SC / ST / OBC वर्ग से हैं?", "Are you SC / ST / OBC?"),
    ("pregnant", "क्या आप गर्भवती हैं?", "Are you pregnant?"),
    ("girl_child", "क्या आपकी 10 साल से छोटी बेटी है?", "Do you have a daughter under 10?"),
    ("widow", "क्या आप विधवा हैं?", "Are you a widow?"),
    ("disability", "क्या आप दिव्यांग हैं?", "Do you have a disability?"),
    ("taxpayer", "क्या आप इनकम टैक्स भरते हैं?", "Do you pay income tax?"),
]

# Hindi names for details the engine may say are missing
MISSING_TEXT = {
    "age": "आपकी उम्र",
    "gender": "आप महिला हैं या पुरुष",
    "occupation": "आप क्या काम करते हैं",
    "monthly_income": "परिवार की महीने की कमाई",
    "state": "आप किस राज्य में रहते हैं",
}
for key, hindi, english in QUESTIONS:
    MISSING_TEXT[key] = hindi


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
    return ("<h1>सरकारी साथी - Sarkari Saathi</h1>"
            "<p><a href='/check'>अपनी योजनाएं खोजें (Find my schemes)</a></p>"
            "<p><a href='/schemes'>सभी योजनाएं देखें (All schemes)</a></p>")


@app.route("/schemes")
def schemes():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM schemes WHERE is_active = 1").fetchall()
    conn.close()
    return render_template("schemes.html", schemes=rows)


@app.route("/check", methods=["GET", "POST"])
def check():
    # GET = the person just opened the page: show the empty form
    if request.method == "GET":
        return render_template("check.html", questions=QUESTIONS, person=None)

    # POST = the person submitted the form: read their details
    form = request.form
    person = {
        "age": read_number(form.get("age")),
        "gender": form.get("gender") or None,
        "occupation": form.get("occupation") or None,
        "monthly_income": read_number(form.get("monthly_income")),
        "state": form.get("state") or None,
    }
    for key, hindi, english in QUESTIONS:
        person[key] = read_yes_no(form.get(key))

    eligible, maybe = find_schemes(person)

    # Save the search, for the admin dashboard later
    conn = get_connection()
    conn.execute(
        "INSERT INTO searches (user_text, language, schemes_found) VALUES (?, ?, ?)",
        (str(person), "form", len(eligible)),
    )
    conn.commit()
    conn.close()

    return render_template("check.html", questions=QUESTIONS, person=person,
                           eligible=eligible, maybe=maybe, missing_text=MISSING_TEXT)


if __name__ == "__main__":
    app.run(debug=True)