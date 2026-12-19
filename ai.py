"""Use AI (Google Gemini) to understand what a person said.

If there is no API key, no internet, or the AI gives a bad answer, ai_understand() returns None
and the app falls back to the keyword rules in understand.py. The app never breaks because of AI.
"""
import json
import os

import requests
from dotenv import load_dotenv

from states import CODES as STATE_CODES

load_dotenv()   # reads GEMINI_API_KEY from the .env file

API_KEY = os.environ.get("GEMINI_API_KEY")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

OCCUPATIONS = ["farmer", "student", "labour", "artisan", "vendor", "business", "fisher", "livestock", "driver",
               "gig", "domestic", "sanitation", "salaried", "artist", "unemployed", "other"]
YES_NO = ["bpl", "no_pucca_house", "reserved_category", "pregnant", "girl_child",
          "widow", "disability", "taxpayer"]

# The exact shape of the answer we want back from the AI
SCHEMA = {
    "type": "object",
    "properties": {
        "age": {"type": "integer", "nullable": True},
        "gender": {"type": "string", "enum": ["f", "m", "t"], "nullable": True},
        "occupation": {"type": "string", "enum": OCCUPATIONS, "nullable": True},
        "monthly_income": {"type": "integer", "nullable": True},
        "caste": {"type": "string", "enum": ["SC", "ST", "OBC", "GEN"], "nullable": True},
        "state": {"type": "string", "enum": sorted(STATE_CODES - {"OTHER"}), "nullable": True},
        **{key: {"type": "boolean", "nullable": True} for key in YES_NO},
    },
}

PROMPT = """You help poor and rural people in India find government welfare schemes.
Read what the person said. It may be in Hindi, Marathi, English or Hinglish, and may contain
speech-recognition mistakes. Fill in the details about the SPEAKER.

Rules:
- Use null when a detail is not said and cannot be clearly worked out. Never guess.
- age: the speaker's own age in years (not a child's age).
- gender: "f" or "m", or "t" if they say they are transgender. Work it out from words like widow or wife, or from Hindi/Marathi grammar
  (karti/karta, करती/करता, वर्षांची/वर्षांचा).
- occupation: farmer (grows crops); fisher (fishing or fish farming); livestock (dairy, cows, buffaloes,
  goats, poultry, as their main work); student; labour (daily wage, construction, factory, farm labour);
  domestic (works in other people's homes: cooking, cleaning, maid); sanitation (sweeper, sewer or
  septic tank cleaning, waste picker); driver (auto-rickshaw, taxi, tempo, truck); gig (delivery or
  app-based work: Swiggy, Zomato, Uber, Ola, Rapido); artisan (tailor, carpenter, potter, barber,
  cobbler, blacksmith, weaver); vendor (street vendor, cart, thela, sells vegetables on the road);
  business (shop owner, own small business); salaried (regular job with a salary in a company or
  office); artist (singer, folk artist, musician, dancer, writer); unemployed (looking for work);
  other. A farmer who also keeps a few animals is "farmer".
- monthly_income: the whole family's income per month in rupees. Yearly income -> divide by 12.
  "10 hazar" = 10000, "1.5 lakh" = 150000.
- caste: "SC", "ST" or "OBC" only if they clearly say so (Dalit or Neo-Buddhist = SC, Adivasi = ST),
  "GEN" if they say general / open category, else null. Never guess it from a name or surname.
- state: the two-letter code of the Indian state or union territory they live in (MH = Maharashtra,
  GJ = Gujarat, KA = Karnataka, UP = Uttar Pradesh, DL = Delhi...), also when they name a city in it; else null.
- bpl: true if they have a BPL, Antyodaya, yellow or orange ration card, or say they are very poor.
- no_pucca_house: true if they live in a kutcha house or hut, or have no house.
- reserved_category: true if SC, ST, OBC, Dalit or Adivasi.
- widow: true if her husband has died (e.g. "pati nahi rahe", "pati ka dehant ho gaya").
- pregnant, disability: true or false only if said.
- girl_child: true if they have a daughter under 10, false if their only daughter is 10 or older.
- taxpayer: true if they pay income tax, false if they say they don't.

What the person said:
\"\"\"{text}\"\"\"
"""


def clean(result):
    """Keep only valid details, so a strange AI answer can't break the app."""
    person = {}
    age = result.get("age")
    if isinstance(age, int) and 0 < age <= 120:
        person["age"] = age
    if result.get("gender") in ("f", "m", "t"):
        person["gender"] = result["gender"]
    if result.get("occupation") in OCCUPATIONS:
        person["occupation"] = result["occupation"]
    income = result.get("monthly_income")
    if isinstance(income, int) and income >= 0:
        person["monthly_income"] = income
    if result.get("caste") in ("SC", "ST", "OBC", "GEN"):
        person["caste"] = result["caste"]
    if result.get("state") in STATE_CODES:
        person["state"] = result["state"]
    for key in YES_NO:
        if isinstance(result.get(key), bool):
            person[key] = result[key]
    return person


FIELDS_HELP = """
Reply with ONLY a JSON object with exactly these keys (use null when unknown):
age (number), gender ("f", "m" or "t"), occupation (one of: farmer, student, labour, artisan,
vendor, business, fisher, livestock, driver, gig, domestic, sanitation, salaried, artist,
unemployed, other), monthly_income (number), state (two-letter Indian state code such as "MH", or null),
caste ("SC", "ST", "OBC", "GEN" for general, or null),
bpl, no_pucca_house, reserved_category, pregnant, girl_child, widow, disability, taxpayer
(each true, false or null).
"""


def ask_gemini(prompt, use_schema):
    """Send one request to Gemini. Returns the reply text, or raises an error."""
    config = {"responseMimeType": "application/json", "temperature": 0}
    if use_schema:
        config["responseSchema"] = SCHEMA
    response = requests.post(
        URL,
        headers={"x-goog-api-key": API_KEY, "Content-Type": "application/json"},
        json={"contents": [{"parts": [{"text": prompt}]}], "generationConfig": config},
        timeout=10,
    )
    if response.status_code != 200:
        # Show Google's own explanation, so problems are easy to fix
        raise RuntimeError(f"{response.status_code}: {response.text[:300]}")
    return response.json()["candidates"][0]["content"]["parts"][0]["text"]


def ai_understand(text):
    """Returns a dictionary of details, or None if AI is not available."""
    if not API_KEY or not text.strip():
        return None
    prompt = PROMPT.replace("{text}", text[:1000])
    try:
        try:
            answer = ask_gemini(prompt, use_schema=True)
        except RuntimeError as error:
            if not str(error).startswith("400"):
                raise
            # Some models don't accept our schema format: ask again with the keys
            # listed in the prompt instead. clean() still checks every value.
            answer = ask_gemini(prompt + FIELDS_HELP, use_schema=False)
        answer = answer.strip().removeprefix("```json").removeprefix("```").removesuffix("```")
        return clean(json.loads(answer))
    except Exception as error:
        print("AI not used:", error)   # shows in the terminal, the user never sees it
        return None


# ---------- Test: run "python ai.py" ----------
if __name__ == "__main__":
    if not API_KEY:
        print("No GEMINI_API_KEY found. Put it in the .env file first.")
    examples = [
        "mere pati nahi rahe, main 58 saal ki hoon aur ghar mein bahut garibi hai",
        "main sabzi ka thela lagata hoon, 35 saal ka hoon, Pune mein rehta hoon",
        "ghar mein 5 log hain, sab milake 10 hazar kamate hain, kachcha makaan hai",
        "मी शिवणकाम करते, वय 40, नवरा शेतमजूर आहे",
    ]
    for sentence in examples:
        print(sentence)
        print("  ->", ai_understand(sentence))
