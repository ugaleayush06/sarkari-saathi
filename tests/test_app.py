"""Tests for the website itself: pages, the voice API, the checklist, the admin login and the database."""
import database
from documents import checklist
from schemes_data import SCHEMES


def test_pages_open(client):
    for page in ["/", "/speak", "/check", "/schemes", "/admin/login", "/sw.js", "/manifest.webmanifest"]:
        assert client.get(page).status_code == 200, page


def test_home_page_shows_real_scheme_count(client):
    assert f"{len(SCHEMES)} schemes".encode() in client.get("/").data


def test_all_schemes_page_lists_every_scheme(client):
    assert client.get("/schemes").data.count(b'<article class="scheme"') == len(SCHEMES)


def test_voice_api_finds_schemes(client):
    reply = client.post("/api/find", json={"text": "मैं 45 साल का किसान हूं", "lang": "hi", "state": "MH"}).get_json()
    assert len(reply["eligible"]) > 5
    assert reply["used_ai"] is False                    # AI is switched off in tests
    assert reply["checklist"][0]["key"] == "aadhaar"    # needed by the most schemes
    assert reply["centres"]                             # at least one "near me" button


def test_voice_api_handles_bad_input(client):
    assert client.post("/api/find", data="not json").status_code == 200
    assert client.post("/api/find", json={"text": "", "lang": "xx"}).status_code == 200


def test_answering_a_question_changes_results(client):
    text = {"text": "मैं 30 साल की महिला हूं", "lang": "hi", "state": "MH"}
    before = client.post("/api/find", json=text).get_json()
    after = client.post("/api/find", json={**text, "answers": {"pregnant": True}}).get_json()
    assert len(after["eligible"]) > len(before["eligible"])


def test_form_page_shows_results(client):
    page = client.post("/check", data={"age": "45", "gender": "m", "occupation": "farmer", "state": "MH"})
    assert page.status_code == 200
    assert b"PM-KISAN" in page.data or "पीएम किसान".encode() in page.data
    assert b'id="checklist"' in page.data


def test_feedback(client):
    assert client.post("/api/feedback", json={"rating": 5, "comment": "accha"}).get_json()["ok"] is True
    assert client.post("/api/feedback", json={"rating": 9}).status_code == 400


def test_admin_pages_need_login(client):
    for page in ["/admin/", "/admin/stats"]:
        reply = client.get(page)
        assert reply.status_code == 302 and "/admin/login" in reply.headers["Location"]


def test_wrong_password_is_refused(client):
    reply = client.post("/admin/login", data={"username": "nobody", "password": "wrong"})
    assert b"/admin/stats" not in reply.data


def test_searches_are_logged_for_the_dashboard(client):
    client.post("/api/find", json={"text": "I am a fisherman", "lang": "en", "state": "MH", "source": "voice"})
    conn = database.get_connection()
    row = conn.execute("SELECT * FROM searches ORDER BY id DESC LIMIT 1").fetchone()
    conn.close()
    assert row["source"] == "voice" and row["occupation"] == "fisher" and row["schemes_found"] > 0


def test_setup_twice_does_not_duplicate_schemes():
    database.setup_database()
    database.setup_database()
    conn = database.get_connection()
    count = conn.execute("SELECT COUNT(*) FROM schemes").fetchone()[0]
    conn.close()
    assert count == len(SCHEMES)


def test_checklist_merges_the_same_document():
    schemes = [{"name_en": "A", "documents_en": "Aadhaar, bank account"},
               {"name_en": "B", "documents_en": "Aadhaar card, bank passbook, photo"}]
    items = {item["key"]: item["count"] for item in checklist(schemes, "en")}
    assert items == {"aadhaar": 2, "bank": 2, "photo": 1}


def test_every_scheme_has_all_three_languages():
    for scheme in SCHEMES:
        for field in ("name", "benefit", "documents"):
            for lang in ("en", "hi", "mr"):
                assert scheme.get(f"{field}_{lang}"), f"{scheme['name_en']} has no {field}_{lang}"
        assert scheme["apply_link"].startswith("https://"), scheme["name_en"]


# ---------- Changes from the usability audit (19 Dec 2026) ----------
from states import find_state
from texts import glossary_for


def test_ping_and_privacy_pages(client):
    assert client.get("/ping").data == b"ok"
    assert client.get("/privacy").status_code == 200
    assert b"/privacy" in client.get("/").data            # footer link on every page


def test_no_offline_text_in_the_page(client):
    # The audit saw "No internet" on working pages: the words must not be in the HTML
    assert b"No internet" not in client.get("/").data


def test_every_state_is_offered(client):
    page = client.get("/check").data.decode()
    for name in ("Gujarat", "Bihar", "Tamil Nadu", "Ladakh", "Delhi"):
        assert name in page


def test_other_state_gets_no_maharashtra_schemes(client):
    page = client.post("/check", data={"age": "45", "occupation": "farmer", "state": "GJ", "lang": "en"}).data
    assert b"Namo Shetkari" not in page
    assert b"PM-KISAN" in page


def test_form_works_in_english_and_marathi(client):
    english = client.post("/check", data={"age": "45", "occupation": "farmer", "state": "MH", "lang": "en"}).data
    marathi = client.post("/check", data={"age": "45", "occupation": "farmer", "state": "MH", "lang": "mr"}).data
    assert b"schemes whose conditions you seem to meet" in english
    assert "योजना ज्यांच्या अटी".encode() in marathi


def test_form_does_not_store_sensitive_answers(client):
    client.post("/check", data={"age": "30", "gender": "f", "pregnant": "yes", "caste": "SC",
                                "state": "MH"})
    conn = database.get_connection()
    row = conn.execute("SELECT user_text FROM searches ORDER BY id DESC LIMIT 1").fetchone()
    conn.close()
    assert row["user_text"] == "(form)"


def test_old_searches_are_deleted_after_90_days(client):
    conn = database.get_connection()
    conn.execute("INSERT INTO searches (user_text, language, schemes_found, created_at) "
                 "VALUES ('old', 'hi', 1, datetime('now', '-100 days'))")
    conn.commit()
    conn.close()
    client.post("/api/find", json={"text": "मैं किसान हूं", "lang": "hi"})   # any new search cleans up
    conn = database.get_connection()
    left = conn.execute("SELECT COUNT(*) FROM searches WHERE user_text = 'old'").fetchone()[0]
    conn.close()
    assert left == 0


def test_results_show_site_and_checked_date(client):
    reply = client.post("/api/find", json={"text": "मैं 45 साल का किसान हूं, 2 एकड़ ज़मीन है", "lang": "en", "state": "MH"}).get_json()
    kisan = next(s for s in reply["eligible"] if s["name"] == "PM-KISAN")
    assert kisan["site"] == "pmkisan.gov.in"
    assert kisan["checked"] == "December 2026"


def test_glossary_explains_government_words():
    scheme = {"name_en": "X", "name_hi": "X", "benefit_en": "For BPL families", "benefit_hi": "",
              "documents_en": "UDID card, 7/12 extract", "documents_hi": ""}
    terms = {g["term"] for g in glossary_for(scheme, "hi")}
    assert terms == {"BPL", "UDID", "7/12"}


def test_state_names_are_found_as_whole_words():
    assert find_state("मैं गुजरात में रहता हूं") == "GJ"
    assert find_state("मी कर्नाटकात राहतो") == "KA"
    assert find_state("my goal is a job") is None          # "goal" is not Goa
    assert find_state("मैं असमर्थ हूं") is None             # "असमर्थ" is not असम


# ---------- Second usability audit ----------
def test_voice_page_has_other_ways_and_notice(client):
    page = client.get("/speak").get_data(as_text=True)
    assert 'id="typeinstead"' in page and 'href="/check"' in page
    assert "voice-privacy" in page and 'id="countdown"' in page


def test_form_has_caste_and_gender_choices(client):
    page = client.get("/check?lang=en").get_data(as_text=True)
    for value in ['name="caste" value="SC"', 'name="caste" value="ST"', 'name="caste" value="OBC"',
                  'name="caste" value="GEN"', 'name="gender" value="t"']:
        assert value in page
    assert "Antyodaya (AAY)" in page and "orange" not in page


def test_form_with_caste_sc_finds_sc_scheme(client):
    page = client.post("/check", data={"lang": "en", "age": "35", "gender": "m", "state": "MH", "caste": "SC",
                                       "bpl": "yes", "no_pucca_house": "yes", "monthly_income": "5000"}).get_data(as_text=True)
    assert "Ramai Awas" in page
    page = client.post("/check", data={"lang": "en", "age": "35", "gender": "m", "state": "MH", "caste": "OBC",
                                       "bpl": "yes", "no_pucca_house": "yes", "monthly_income": "5000"}).get_data(as_text=True)
    assert "Ramai Awas" not in page


def test_bpl_glossary_uses_correct_card_names():
    from texts import GLOSSARY
    bpl = [g for g in GLOSSARY if g[0] == "BPL"][0][2]
    assert "AAY" in bpl["en"] and "orange" not in bpl["en"]


def test_key_criteria_in_plain_words():
    from texts import key_criteria
    from schemes_data import SCHEMES
    apy = [s for s in SCHEMES if s["name_en"] == "Atal Pension Yojana"][0]
    assert "Age 18 to 40" in key_criteria(apy, "en")
    ramai = [s for s in SCHEMES if s["name_en"] == "Ramai Awas Gharkul Yojana"][0]
    assert "SC only" in key_criteria(ramai, "en")


def test_information_links_are_not_called_apply():
    from texts import link_kind
    assert link_kind("https://nrega.dord.gov.in") == "info"        # VB-G RAM G: apply at the gram panchayat
    assert link_kind("https://www.myscheme.gov.in") == "info"
    assert link_kind("https://pmkisan.gov.in") == "apply"


def test_api_sends_criteria_and_link_kind(client):
    data = client.post("/api/find", json={"text": "मैं 45 साल का किसान हूं, महाराष्ट्र", "lang": "en"}).get_json()
    first = data["eligible"][0]
    assert first["criteria"] and first["kind"] in ("apply", "info") and first["link_label"]


def test_directory_shows_criteria_and_details(client):
    page = client.get("/schemes").get_data(as_text=True)
    assert page.count('class="criteria"') >= 70
    assert 'details class="more"' in page
    assert "सरकारी जानकारी देखें" in page and "ऑनलाइन आवेदन" in page


def test_privacy_page_has_table_and_contact(client):
    page = client.get("/privacy").get_data(as_text=True)
    assert "privacy-table" in page
    assert "IP address" in page and "PythonAnywhere" in page
    assert "github.com/ugaleayush06/sarkari-saathi/issues" in page


def test_old_feedback_is_deleted_after_a_year(client):
    conn = database.get_connection()
    conn.execute("INSERT INTO feedback (rating, comment, created_at) VALUES (3, 'old', datetime('now', '-400 days'))")
    conn.commit()
    conn.close()
    client.post("/api/feedback", json={"rating": 5})
    conn = database.get_connection()
    left = conn.execute("SELECT COUNT(*) FROM feedback WHERE comment = 'old'").fetchone()[0]
    conn.close()
    assert left == 0


def test_admin_login_cookie_is_safe_and_expires(client):
    from werkzeug.security import generate_password_hash
    from app import app
    conn = database.get_connection()
    conn.execute("INSERT OR REPLACE INTO admins (username, password_hash) VALUES (?, ?)",
                 ("tester", generate_password_hash("test-pass-123")))
    conn.commit()
    conn.close()
    reply = client.post("/admin/login", data={"username": "tester", "password": "test-pass-123"})
    cookie = reply.headers.get("Set-Cookie", "")
    assert "HttpOnly" in cookie and "SameSite=Lax" in cookie and "Expires=" in cookie
    assert app.permanent_session_lifetime.total_seconds() == 2 * 60 * 60


# ---------- Difficulties review ----------
def test_voice_page_warns_when_browser_cannot_hear(client):
    page = client.get("/speak").get_data(as_text=True)
    assert 'id="novoice"' in page and "noVoice" in page


def test_house_question_has_no_double_negative(client):
    page = client.get("/check?lang=en").get_data(as_text=True)
    assert "have no pucca" not in page
    assert "kutcha" in page and "daily" in page.lower()


def test_land_and_disability_questions(client):
    page = client.get("/check?lang=en").get_data(as_text=True)
    assert 'name="land" value="small"' in page and 'name="disability_level" value="80"' in page
    reply = client.post("/check", data={"lang": "en", "age": "45", "gender": "m", "state": "MH",
                                        "occupation": "farmer", "land": "none", "taxpayer": "no"}).get_data(as_text=True)
    assert "<h3>PM-KISAN</h3>" not in reply and "<h3>Kisan Credit Card</h3>" in reply


def test_other_state_users_are_told(client):
    page = client.post("/check", data={"lang": "en", "age": "30", "state": "GJ"}).get_data(as_text=True)
    assert "only state-specific schemes in this app are Maharashtra" in page
    page = client.post("/check", data={"lang": "en", "age": "30", "state": "MH"}).get_data(as_text=True)
    assert "only state-specific schemes in this app are Maharashtra" not in page
    data = client.post("/api/find", json={"text": "I am 30, I live in Bihar", "lang": "en"}).get_json()
    assert data["other_state"] is True


def test_results_have_listen_print_and_where_to_get(client):
    page = client.post("/check", data={"lang": "en", "age": "30", "state": "MH", "bpl": "yes"}).get_data(as_text=True)
    assert "data-say=" in page and "window.print()" in page
    assert "Where to get it:" in page and "Amounts, dates and rules change" in page


def test_footer_has_no_admin_link_and_home_says_not_official(client):
    page = client.get("/").get_data(as_text=True)
    assert 'href="/admin"' not in page
    assert "not a government website" in page


def test_admin_login_locks_after_five_wrong_tries(client):
    import admin
    admin.failed_logins.clear()
    for _ in range(5):
        assert client.post("/admin/login", data={"username": "x", "password": "wrong"}).status_code == 200
    assert client.post("/admin/login", data={"username": "x", "password": "wrong"}).status_code == 429
    admin.failed_logins.clear()


def test_form_language_wins_over_address(client):
    # Opened as /check?lang=en, but the phone's language is Hindi: the answer must come back in Hindi
    page = client.post("/check?lang=en", data={"lang": "hi", "age": "30", "state": "MH"}).get_data(as_text=True)
    assert "योजनाएं जिनकी शर्तें" in page
