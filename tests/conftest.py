"""Setup shared by all tests. pytest runs this file first.

- The tests use a brand-new temporary database, never your real sarkari_saathi.db.
- The AI is switched off, so tests are fast, free and give the same result every time.
  (They test the keyword rules, which are the backup when AI is unavailable.)
"""
import os
import sys
import tempfile

import pytest

# Must happen BEFORE the app's modules are imported
TEST_DB = os.path.join(tempfile.mkdtemp(), "test.db")
os.environ["SARKARI_SAATHI_DB"] = TEST_DB
os.environ["GEMINI_API_KEY"] = ""        # load_dotenv() never overwrites this, so AI stays off

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import database  # noqa: E402

database.setup_database()


@pytest.fixture
def client():
    """A pretend browser that can visit pages of the app."""
    from app import app
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client
