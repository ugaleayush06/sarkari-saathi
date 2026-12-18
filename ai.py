"""Use AI (Google Gemini) to understand what a person said.

If there is no API key, no internet, or the AI gives a bad answer, ai_understand() returns None
and the app falls back to the keyword rules in understand.py. The app never breaks because of AI.
"""
import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()   # reads GEMINI_API_KEY from the .env file

API_KEY = os.environ.get("GEMINI_API_KEY")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

OCCUPATIONS = ["farmer", "student", "labour", "artisan", "vendor", "business", "other"]
YES_NO = ["bpl", "no_pucca_house", "reserved_category", "pregnant", "girl_child",
          "widow", "disability", "taxpayer"]

# The exact shape of the answer we want back from the AI
SCHEMA = {
    "type": "object",
    "properties": {
        "age": {"type": "integer", "nullable": True},
        "gender": {"type": "string", "enum": ["f", "m"], "nullable": True},
        "occupation": {"type": "string", "enum": OCCUPATIONS, "nullable": True},
        "monthly_income": {"type": "integer", "nullable": True},
        "state": {"type": "string", "enum": ["MH", "OTHER"], "nullable": True},
        **{key: {"type": "boolean", "nullable": True} for key in YES_NO},
    },
}

PROMPT = """You help poor and rural people in India find government welfare schemes.
Read what the person said. It may be in Hindi, Marathi, English or Hinglish, and may contain
speech-recognition mistakes. Fill in the details about the SPEAKER.

Rules:
- Use null when a detail is not said and cannot be clearly worked out. Never guess.
- age: the speaker's own age in years (not a child's age).
- gender: "f" or "m". Work it out from words like widow or wife, or from Hindi/Marathi grammar
  (karti/karta, करती/करता, वर्षांची/वर्षांचा).
- occupation: farmer; student; labour (daily wage, construction, factory, domestic worker);
  artisan (tailor, carpenter, potter, barber, cobbler, blacksmith, weaver); vendor (street vendor,
  cart, thela, sells vegetables on the road); business (shop owner); other.
- monthly_income: the whole family's income per month in rupees. Yearly income -> divide by 12.
  "10 hazar" = 10000, "1.5 lakh" = 150000.
- state: "MH" if they live in Maharashtra or a city in it, "OTHER" for any other state, else null.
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
    if result.get("gender") in ("f", "m"):
        person["gender"] = result["gender"]
    if result.get("occupation") in OCCUPATIONS:
        person["occupation"] = result["occupation"]
    income = result.get("monthly_income")
    if isinstance(income, int) and income >= 0:
        person["monthly_income"] = income
    if result.get("state") in ("MH", "OTHER"):
        person["state"] = result["state"]
    for key in YES_NO:
        if isinstance(result.get(key), bool):
            person[key] = result[key]
    return person


def ai_understand(text):
    """Returns a dictionary of details, or None if AI is not available."""
    if not API_KEY or not text.strip():
        return None
    try:
        response = requests.post(
            URL,
            headers={"x-goog-api-key": API_KEY, "Content-Type": "application/json"},
            json={
                "contents": [{"parts": [{"text": PROMPT.replace("{text}", text[:1000])}]}],
                "generationConfig": {
                    "responseMimeType": "application/json",
                    "responseSchema": SCHEMA,
                    "temperature": 0,
                },
            },
            timeout=20,
        )
        response.raise_for_status()
        answer = response.json()["candidates"][0]["content"]["parts"][0]["text"]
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
