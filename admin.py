import time
from datetime import date
from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, session, abort
from werkzeug.security import check_password_hash
from database import get_connection, SCHEME_COLUMNS

# A Blueprint is a group of routes. Every route here starts with /admin
admin = Blueprint("admin", __name__, url_prefix="/admin")

# The fields on the add / edit form: (database column, label)
TEXT_FIELDS = [
    ("name_en", "Name (English)"), ("name_hi", "नाम (हिंदी)"), ("name_mr", "नाव (मराठी)"),
    ("benefit_en", "Benefit (English)"), ("benefit_hi", "लाभ (हिंदी)"), ("benefit_mr", "लाभ (मराठी)"),
    ("documents_en", "Documents (English)"), ("documents_hi", "कागज़ (हिंदी)"), ("documents_mr", "कागदपत्रे (मराठी)"),
    ("apply_link", "Apply link"),
]
NUMBER_FIELDS = [
    ("min_age", "Minimum age"), ("max_age", "Maximum age"),
    ("max_monthly_income", "Maximum family income per month (₹)"),
    ("min_disability_percent", "Minimum disability % on the certificate"),
]
YES_NO_FIELDS = [
    ("needs_bpl", "Needs BPL / ration card"),
    ("needs_no_pucca_house", "Only families without a pucca house"),
    ("needs_reserved_category", "Only SC / ST / OBC"),
    ("needs_pregnant", "Only pregnant women"),
    ("needs_girl_child", "Only families with a daughter under 10"),
    ("needs_widow", "Only widows"),
    ("needs_disability", "Only people with a disability"),
    ("no_taxpayers", "Income tax payers cannot apply"),
]
OCCUPATIONS = ["farmer", "student", "labour", "artisan", "business", "vendor", "fisher", "livestock", "driver",
               "gig", "domestic", "sanitation", "salaried", "artist", "unemployed"]
CATEGORY_CODES = ["farming", "health", "women", "pension", "work", "education", "home"]
APPLY_PLACES = ["csc", "bank", "post", "panchayat", "online", "hospital", "anganwadi", "gas", "ration", "tahsil", "depot", "college",
                "rto", "labour", "fisheries", "employer"]

FORM_FIELDS = dict(text_fields=TEXT_FIELDS, number_fields=NUMBER_FIELDS,
                   yes_no_fields=YES_NO_FIELDS, occupations=OCCUPATIONS,
                   apply_places=APPLY_PLACES, category_codes=CATEGORY_CODES)


def login_required(view):
    """Put @login_required above a route to allow only logged-in admins."""
    @wraps(view)
    def wrapper(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("admin.login"))
        return view(*args, **kwargs)
    return wrapper


# ---------- Stop password guessing: 5 wrong tries from one address = locked for 15 minutes ----------
MAX_TRIES = 5
LOCK_SECONDS = 15 * 60
failed_logins = {}          # address -> list of times of wrong tries (kept in memory)


def client_address():
    # PythonAnywhere passes the visitor's real address in X-Real-IP
    return request.headers.get("X-Real-IP") or request.remote_addr or "unknown"


def recent_failures(address):
    now = time.time()
    tries = [t for t in failed_logins.get(address, []) if now - t < LOCK_SECONDS]
    failed_logins[address] = tries
    return tries


@admin.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST" and len(recent_failures(client_address())) >= MAX_TRIES:
        return render_template("admin/login.html", error="Too many wrong tries. Please wait 15 minutes."), 429
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        conn = get_connection()
        row = conn.execute("SELECT * FROM admins WHERE username = ?", (username,)).fetchone()
        conn.close()
        # We never store the password itself, only its hash, and compare hashes
        if row and check_password_hash(row["password_hash"], password):
            failed_logins.pop(client_address(), None)
            session.clear()                 # start a fresh session after logging in
            session.permanent = True        # ends after 2 hours (see app.py)
            session["admin"] = username
            return redirect(url_for("admin.scheme_list"))
        failed_logins.setdefault(client_address(), []).append(time.time())
        error = "Wrong username or password"
    return render_template("admin/login.html", error=error)


@admin.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin.login"))


@admin.route("/")
@login_required
def scheme_list():
    conn = get_connection()
    schemes = conn.execute("SELECT id, name_en, name_hi, state, is_active FROM schemes ORDER BY id").fetchall()
    total_searches = conn.execute("SELECT COUNT(*) FROM searches").fetchone()[0]
    conn.close()
    return render_template("admin/list.html", schemes=schemes, total_searches=total_searches)


@admin.route("/stats")
@login_required
def stats():
    """Analytics dashboard: how people use the app."""
    from analytics import dashboard_data
    conn = get_connection()
    data = dashboard_data(conn)
    conn.close()
    return render_template("admin/stats.html", data=data)


@admin.route("/scheme/<int:scheme_id>/toggle", methods=["POST"])
@login_required
def toggle(scheme_id):
    # 1 - 1 = 0 and 1 - 0 = 1, so this switches active <-> disabled
    conn = get_connection()
    conn.execute("UPDATE schemes SET is_active = 1 - is_active WHERE id = ?", (scheme_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("admin.scheme_list"))


def read_scheme_form(form):
    """Turn the submitted form into a dictionary of column -> value."""
    values = {}
    for column, label in TEXT_FIELDS:
        values[column] = form.get(column, "").strip() or None
    for column, label in NUMBER_FIELDS:
        text = form.get(column, "").strip()
        values[column] = int(text) if text.isdigit() else None
    for column, label in YES_NO_FIELDS:
        values[column] = 1 if form.get(column) else 0   # a ticked checkbox is sent, an unticked one is not
    values["state"] = form.get("state") or None
    values["gender"] = form.get("gender") or None
    values["land_rule"] = form.get("land_rule") if form.get("land_rule") in ("own", "small") else None
    values["category"] = form.get("category") if form.get("category") in CATEGORY_CODES else None
    chosen = form.getlist("occupation")                  # all ticked occupations
    values["occupation"] = ",".join(chosen) if chosen else None
    groups = [g for g in form.getlist("caste_groups") if g in ("SC", "ST", "OBC")]
    values["caste_groups"] = ",".join(groups) if groups else None
    places = form.getlist("apply_where")                 # all ticked places to apply
    values["apply_where"] = ",".join(places) if places else None
    values["last_checked"] = date.today().isoformat()   # saving a scheme = an admin has just checked it
    return values


def form_error(values):
    if not (values["name_en"] and values["name_hi"] and values["name_mr"]):
        return "Please fill in the name in all three languages."
    if values["min_age"] is not None and values["max_age"] is not None and values["min_age"] > values["max_age"]:
        return "Minimum age cannot be more than maximum age."
    return None


@admin.route("/scheme/new", methods=["GET", "POST"])
@login_required
def new_scheme():
    if request.method == "POST":
        values = read_scheme_form(request.form)
        error = form_error(values)
        if error:
            return render_template("admin/form.html", scheme=values, error=error, **FORM_FIELDS)

        columns = ", ".join(SCHEME_COLUMNS)
        placeholders = ", ".join(["?"] * len(SCHEME_COLUMNS))
        conn = get_connection()
        conn.execute(f"INSERT INTO schemes ({columns}) VALUES ({placeholders})",
                     [values[c] for c in SCHEME_COLUMNS])
        conn.commit()
        conn.close()
        return redirect(url_for("admin.scheme_list"))

    return render_template("admin/form.html", scheme=None, error=None, **FORM_FIELDS)


@admin.route("/scheme/<int:scheme_id>/edit", methods=["GET", "POST"])
@login_required
def edit_scheme(scheme_id):
    conn = get_connection()

    if request.method == "POST":
        values = read_scheme_form(request.form)
        error = form_error(values)
        if error:
            conn.close()
            values["id"] = scheme_id
            return render_template("admin/form.html", scheme=values, error=error, **FORM_FIELDS)

        set_part = ", ".join(f"{c} = ?" for c in SCHEME_COLUMNS)   # name_en = ?, name_hi = ?, ...
        conn.execute(f"UPDATE schemes SET {set_part} WHERE id = ?",
                     [values[c] for c in SCHEME_COLUMNS] + [scheme_id])
        conn.commit()
        conn.close()
        return redirect(url_for("admin.scheme_list"))

    scheme = conn.execute("SELECT * FROM schemes WHERE id = ?", (scheme_id,)).fetchone()
    conn.close()
    if scheme is None:
        abort(404)
    return render_template("admin/form.html", scheme=dict(scheme), error=None, **FORM_FIELDS)
