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
