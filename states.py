"""All 28 states and 8 union territories of India, with their names in 3 languages.

Codes are the short codes used on vehicle number plates (MH, GJ, KA...), which most people know.
Schemes store "MH" for Maharashtra-only schemes; central schemes have no state.
"OTHER" is still accepted, from before the full list existed: it means "not Maharashtra".
"""
import re

# code, English, Hindi, Marathi.  Maharashtra first, then the rest in English alphabetical order.
STATES = [
    ("MH", "Maharashtra", "महाराष्ट्र", "महाराष्ट्र"),
    ("AN", "Andaman and Nicobar Islands", "अंडमान और निकोबार द्वीप समूह", "अंदमान आणि निकोबार बेटे"),
    ("AP", "Andhra Pradesh", "आंध्र प्रदेश", "आंध्र प्रदेश"),
    ("AR", "Arunachal Pradesh", "अरुणाचल प्रदेश", "अरुणाचल प्रदेश"),
    ("AS", "Assam", "असम", "आसाम"),
    ("BR", "Bihar", "बिहार", "बिहार"),
    ("CH", "Chandigarh", "चंडीगढ़", "चंदीगड"),
    ("CG", "Chhattisgarh", "छत्तीसगढ़", "छत्तीसगड"),
    ("DN", "Dadra and Nagar Haveli and Daman and Diu", "दादरा और नगर हवेली और दमन और दीव", "दादरा आणि नगर हवेली आणि दमण आणि दीव"),
    ("DL", "Delhi", "दिल्ली", "दिल्ली"),
    ("GA", "Goa", "गोवा", "गोवा"),
    ("GJ", "Gujarat", "गुजरात", "गुजरात"),
    ("HR", "Haryana", "हरियाणा", "हरियाणा"),
    ("HP", "Himachal Pradesh", "हिमाचल प्रदेश", "हिमाचल प्रदेश"),
    ("JK", "Jammu and Kashmir", "जम्मू और कश्मीर", "जम्मू आणि काश्मीर"),
    ("JH", "Jharkhand", "झारखंड", "झारखंड"),
    ("KA", "Karnataka", "कर्नाटक", "कर्नाटक"),
    ("KL", "Kerala", "केरल", "केरळ"),
    ("LA", "Ladakh", "लद्दाख", "लडाख"),
    ("LD", "Lakshadweep", "लक्षद्वीप", "लक्षद्वीप"),
    ("MP", "Madhya Pradesh", "मध्य प्रदेश", "मध्य प्रदेश"),
    ("MN", "Manipur", "मणिपुर", "मणिपूर"),
    ("ML", "Meghalaya", "मेघालय", "मेघालय"),
    ("MZ", "Mizoram", "मिज़ोरम", "मिझोरम"),
    ("NL", "Nagaland", "नागालैंड", "नागालँड"),
    ("OD", "Odisha", "ओडिशा", "ओडिशा"),
    ("PY", "Puducherry", "पुडुचेरी", "पुदुच्चेरी"),
    ("PB", "Punjab", "पंजाब", "पंजाब"),
    ("RJ", "Rajasthan", "राजस्थान", "राजस्थान"),
    ("SK", "Sikkim", "सिक्किम", "सिक्कीम"),
    ("TN", "Tamil Nadu", "तमिलनाडु", "तमिळनाडू"),
    ("TS", "Telangana", "तेलंगाना", "तेलंगणा"),
    ("TR", "Tripura", "त्रिपुरा", "त्रिपुरा"),
    ("UP", "Uttar Pradesh", "उत्तर प्रदेश", "उत्तर प्रदेश"),
    ("UK", "Uttarakhand", "उत्तराखंड", "उत्तराखंड"),
    ("WB", "West Bengal", "पश्चिम बंगाल", "पश्चिम बंगाल"),
]

CODES = {code for code, *_ in STATES} | {"OTHER"}

NAMES = {code: {"en": en, "hi": hi, "mr": mr} for code, en, hi, mr in STATES}
NAMES["OTHER"] = {"en": "Other state", "hi": "दूसरा राज्य", "mr": "इतर राज्य"}


def state_name(code, lang):
    """'GJ', 'hi' -> 'गुजरात'"""
    return NAMES.get(code, {}).get(lang, code or "")


def options(lang):
    """[(code, name), ...] in this language, for a drop-down list."""
    return [(code, NAMES[code][lang]) for code, *_ in STATES]


def find_state(text):
    """The state named in a sentence, e.g. 'मैं गुजरात में रहता हूं' -> 'GJ', else None.
    Maharashtra cities are found separately, in understand.py."""
    lowered = text.lower()
    for code, en, hi, mr in STATES:
        if code == "MH":
            continue
        for name in (en.lower(), hi, mr):
            # whole words only: "Goa" must not match "goal", "असम" must not match "असमर्थ"
            # Marathi adds endings to place names: कर्नाटकात, गुजरातमध्ये, केरळमधील
            ending = "(?:ात|मध्ये|मधील|तील|च्या|त)?"
            if re.search(rf"(?<![\w\u0900-\u097F]){re.escape(name)}{ending}(?![\w\u0900-\u097F])", lowered):
                return code
    return None
