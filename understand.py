"""Understand a sentence like "मैं 45 साल का किसान हूं" and turn it into a person's details.

This is a rule-based version: it looks for numbers and keywords in Hindi, Marathi and English.
ai.py makes this smarter with AI; this version is the backup when AI is unavailable.
"""
import re

from states import find_state

DEVANAGARI_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")

AGE_UNITS = r"(साल|वर्ष|बरस|saal|sal|varsh|years?|yrs?)"
CHILD_WORDS = r"(बेटी|बेटा|बच्ची|मुलगी|मुलगा|daughter|son|beti|beta)"
LAND_UNITS = r"(एकड़|एकड|एकर|बीघा|हेक्टेयर|हेक्टर|गुंठे|गुंठा|acres?|bigha|hectares?|guntha)"

OCCUPATION_WORDS = [  # checked in this order: more specific kinds of work come first
    ("unemployed", ["बेरोज़गार", "बेरोजगार", "नौकरी नहीं", "काम नहीं मिल", "नोकरी नाही", "काम नाही", "बेकार",
                    "unemployed", "jobless", "no job", "berozgar", "naukri nahi"]),
    ("gig", ["डिलीवरी", "डिलिव्हरी", "स्विगी", "ज़ोमैटो", "जोमैटो", "झोमॅटो", "रैपिडो", "delivery", "swiggy",
             "zomato", "rapido", "blinkit", "zepto", "gig worker", "platform worker", "uber driver", "ola driver"]),
    ("driver", ["ड्राइवर", "ड्रायव्हर", "रिक्शा", "रिक्षा", "ऑटो", "टैक्सी", "टॅक्सी", "चालक", "driver",
                "rickshaw", "auto wala", "autowala", "taxi", "tempo"]),
    ("domestic", ["घरेलू काम", "घरों में काम", "घरकाम", "घरकामगार", "कामवाली", "धुनी भांडी", "maid", "domestic",
                  "house help", "gharkaam", "kaamwali", "bai ka kaam"]),
    ("sanitation", ["सफाई", "सफ़ाई", "कचरा", "स्वच्छता कर्मचारी", "sweeper", "sanitation", "safai", "waste picker",
                    "rag picker", "kachra"]),
    ("fisher", ["मछुआरा", "मछुआरे", "मछली", "मच्छीमार", "मासेमारी", "मासे", "कोळी", "fisherman", "fishermen",
                "fisher", "fishing", "fish", "machhimar", "machhli", "machli"]),
    ("artist", ["कलाकार", "कलावंत", "गायक", "लोक कला", "शाहीर", "तमाशा", "भजन", "artist", "singer", "musician",
                "dancer", "kalakar"]),
    ("artisan", ["कारीगर", "दर्जी", "बढ़ई", "लोहार", "कुम्हार", "सुनार", "मोची", "नाई", "धोबी", "राजमिस्त्री",
                 "कारागीर", "शिंपी", "सुतार", "कुंभार", "बुनकर", "विणकर", "artisan", "tailor", "carpenter",
                 "blacksmith", "potter", "cobbler", "barber", "washerman", "mason", "weaver", "karigar", "darzi"]),
    ("vendor", ["फेरीवाला", "फेरीवाले", "फेरीवाली", "ठेला", "रेहड़ी", "हातगाडी", "street vendor", "vendor",
                "hawker", "thela", "pheriwala"]),
    ("farmer", ["किसान", "खेती", "शेतकरी", "शेती", "kisan", "kheti", "farmer", "farming", "shetkari"]),
    ("livestock", ["पशुपालन", "पशुपालक", "डेयरी", "डेअरी", "दूध", "गाय", "भैंस", "बकरी", "मुर्गी", "पोल्ट्री",
                   "म्हैस", "शेळी", "कोंबडी", "दुग्ध", "dairy", "cattle", "goat", "poultry", "livestock", "buffalo",
                   "cows", "milk", "doodh", "bakri"]),
    ("student", ["छात्र", "पढ़ाई", "पढ़ता", "पढ़ती", "कॉलेज", "स्कूल", "विद्यार्थी", "शिकतो", "शिकते",
                 "student", "college", "school", "padhai", "studying"]),
    ("labour", ["मजदूर", "मज़दूर", "दिहाड़ी", "मजूर", "कामगार", "labour", "labor", "worker",
                "majdoor", "mazdoor", "daily wage", "construction"]),
    ("business", ["दुकान", "व्यापार", "बिज़नेस", "बिजनेस", "धंधा", "व्यवसाय", "shop", "business", "dukaan"]),
    ("salaried", ["नौकरी", "नोकरी", "कंपनी", "सैलरी", "पगार", "private job", "company", "salary", "salaried",
                  "employee", "naukri"]),
]

FLAG_WORDS = {
    "bpl": ["गरीब", "बीपीएल", "राशन कार्ड", "रेशन कार्ड", "अंत्योदय", "पिवळे", "bpl", "garib", "gareeb",
            "poor", "ration card"],
    "no_pucca_house": ["कच्च", "घर नहीं", "बेघर", "झोपड़ी", "घर नाही", "झोपडी", "kaccha", "kutcha",
                       "no house", "homeless", "jhopdi"],
    "reserved_category": ["पिछड़ा", "मागास", "आरक्षित"],   # exact groups (SC/ST/OBC) are found by find_caste()
    "pregnant": ["गर्भवती", "प्रेग्नेंट", "pregnant", "garbhvati"],
    "widow": ["विधवा", "widow", "vidhwa"],
    "disability": ["विकलांग", "दिव्यांग", "अपंग", "disabled", "disability", "handicap", "divyang"],
}

MAHARASHTRA_WORDS = ["महाराष्ट्र", "maharashtra", "मुंबई", "mumbai", "पुणे", "pune", "नागपूर", "नागपुर",
                     "nagpur", "नाशिक", "nashik", "औरंगाबाद", "छत्रपती संभाजीनगर", "kolhapur", "कोल्हापूर"]


def has(text, words):
    return any(word in text for word in words)


def find_age(s):
    for m in re.finditer(r"(\d{1,3})\s*" + AGE_UNITS, s):
        after = s[m.start(): m.end() + 14]
        if re.search(CHILD_WORDS, after):     # "3 साल की बेटी" is the child's age, not the person's
            continue
        return int(m.group(1))
    m = (re.search(r"(उम्र|उमर|वय|age|umar|umr)\D{0,12}(\d{1,3})", s)
         or re.search(r"\bi am (\d{1,3})\b(?!\s*(?:%|percent))", s) or re.search(r"\bi'm (\d{1,3})\b(?!\s*(?:%|percent))", s))
    return int(m.groups()[-1]) if m else None


def find_gender(s):
    female_words = ["महिला", "औरत", "स्त्री", "विधवा", "गर्भवती", "गृहिणी", "woman", "female", "lady",
                    "widow", "pregnant", "mahila", "aurat", "mother", "housewife"]
    if (has(s, female_words)
            or re.search(r"(साल|वर्ष)\s*की(?!\s*(बेटी|बच्ची))", s)           # Hindi: 32 साल की
            or re.search(r"वर्षांची(?!\s*मुलगी)", s)                         # Marathi: 32 वर्षांची
            or re.search(r"\S+ती\s+(हूं|हूँ|hu|hoon)", s)                     # Hindi verb: करती हूं
            or re.search(r"\b(saal|sal) ki\b", s) or re.search(r"\w+ti (hu|hoon|hun)\b", s)  # Hinglish
            or has(s, ["करते", "राहते", "शिकते", "विकते", "कमावते"])):          # Marathi verb: करते
        return "f"
    if (has(s, ["पुरुष", "आदमी", "purush", "aadmi", " man ", " male", "i am a man"])
            or re.search(r"(साल|वर्ष)\s*का(?=\s|,|\.|$)", s)
            or re.search(r"वर्षांचा", s)
            or re.search(r"\S+ता\s+(हूं|हूँ|hu|hoon)", s)
            or re.search(r"\b(saal|sal) ka\b", s) or re.search(r"\w+ta (hu|hoon|hun)\b", s)
            or has(s, ["करतो", "राहतो", "शिकतो", "विकतो", "कमावतो"])):
        return "m"
    return None


def find_income(s):
    """Returns the monthly family income in rupees, or None."""
    pattern = (r"(₹|rs\.?|rupees?|rupaye|rupay|रुपये|रुपए|रुपया)?\s*(\d+(?:\.\d+)?)\s*"
               r"(lakh|लाख|हज़ार|हजार|hazar|hajar|thousand|k\b)?")
    for m in re.finditer(pattern, s):
        currency, number, unit = m.group(1), m.group(2), m.group(3)
        before = s[max(0, m.start() - 30): m.start()]
        after = s[m.end(): m.end() + 30]
        if re.match(r"\s*" + AGE_UNITS, after) or re.match(r"\s*" + LAND_UNITS, after):
            continue                          # "45 साल" is an age, "2 एकड़" is land
        income_word = re.search(r"(कमाई|आय|आमदनी|उत्पन्न|पगार|कमावतो|कमावते|income|earn|salary|"
                                r"तनख्वाह|kamai|kamata|kamati|kamate|रुपये|रुपए|rupees|rupaye|₹)", before + after)
        if not currency and not unit and not income_word:
            continue
        value = float(number)
        if unit in ("lakh", "लाख"):
            value *= 100000
        elif unit:
            value *= 1000
        near = before + after
        if re.search(r"(महीन|महिन्या|महिना|month|mahine|mahina|monthly)", near):
            monthly = True
        elif re.search(r"(सालाना|वर्षाला|वार्षिक|year|annual|yearly|per annum)", near):
            monthly = False
        else:
            monthly = value < 100000          # small amounts are usually monthly
        return int(value) if monthly else int(value / 12)
    return None


def find_girl_child(s):
    m = (re.search(r"(\d{1,2})\s*(साल|वर्ष|years?|year)\D{0,8}(बेटी|बच्ची|मुलगी|daughter|beti)", s)
         or re.search(r"(बेटी|बच्ची|मुलगी|daughter|beti)\D{0,15}(\d{1,2})", s))
    if not m:
        return None                           # daughter's age unknown: the app will ask
    age = next(int(g) for g in m.groups() if g and g.isdigit())
    return age < 10


# Caste groups, checked in this order. "ST" must not match "ST bus" (the Maharashtra state bus).
CASTE_PATTERNS = [
    ("ST", r"अनुसूचित जनजाति|अनुसूचित जमाती|आदिवासी|एसटी(?! बस)|\bst\b(?! ?(bus|बस|stand|depot))"),
    ("SC", r"अनुसूचित जाति|अनुसूचित जाती|दलित|नवबौद्ध|नव-बौद्ध|neo.?buddhist|एससी|\bsc\b"),
    ("OBC", r"ओबीसी|पिछड़ा वर्ग|इतर मागास|\bobc\b"),
]


def find_caste(s):
    """'मैं अनुसूचित जाति से हूं' -> 'SC', or None"""
    for group, pattern in CASTE_PATTERNS:
        if re.search(pattern, s):
            return group
    return None


# Farmland: "2 एकड़ ज़मीन" -> "small" (up to 2 hectares), "ज़मीन नहीं" -> "none"
NO_LAND = r"ज़मीन नहीं|जमीन नहीं|जमीन नाही|भूमिहीन|no land|landless|बटाई|वाटा|किराए की ज़मीन|भाड्याची जमीन|sharecrop"
LAND_SIZES = [(r"हेक्टेयर|हेक्टर|hectare|ha\b", 1.0), (r"एकड़|एकड|एकर|acre", 0.405), (r"गुंठे|गुंठा|guntha", 0.0101)]


def find_land(s):
    if re.search(NO_LAND, s):
        return "none"
    for unit, hectares in LAND_SIZES:
        match = re.search(r"(\d+(?:\.\d+)?)\s*(?:" + unit + ")", s)
        if match:
            return "small" if float(match.group(1)) * hectares <= 2 else "big"
    return None


# Disability %: "80% दिव्यांग", "75 प्रतिशत", "60 टक्के अपंग"
def find_disability_level(s):
    match = re.search(r"(\d{2,3})\s*(?:%|प्रतिशत|टक्के|percent)", s)
    if not match or not re.search(r"दिव्यांग|विकलांग|अपंग|disab|handicap|divyang|udid", s):
        return None
    percent = int(match.group(1))
    return "80" if percent >= 80 else ("40" if percent >= 40 else "low")


def understand(text):
    """Return a dictionary with only the details found in the text."""
    s = text.translate(DEVANAGARI_DIGITS).lower()
    s = re.sub(r"(\d),(\d)", r"\1\2", s)      # 8,000 -> 8000
    s = f" {s} "
    person = {}

    age = find_age(s)
    if age is not None:
        person["age"] = age

    gender = find_gender(s)
    if gender:
        person["gender"] = gender

    for occupation, words in OCCUPATION_WORDS:
        if has(s, words):
            person["occupation"] = occupation
            break

    income = find_income(s)
    if income is not None:
        person["monthly_income"] = income

    if has(s, MAHARASHTRA_WORDS):
        person["state"] = "MH"
    elif find_state(text):                    # another state named, e.g. "गुजरात"
        person["state"] = find_state(text)

    for detail, words in FLAG_WORDS.items():
        if has(s, words):
            person[detail] = True
    caste = find_caste(s)
    if caste:
        person["caste"] = caste
        person["reserved_category"] = True

    land = find_land(s)
    if land:
        person["land"] = land
    level = find_disability_level(s)
    if level:
        person["disability_level"] = level
        person["disability"] = True

    girl = find_girl_child(s)
    if girl is not None:
        person["girl_child"] = girl

    if re.search(r"(income tax|इनकम टैक्स|आयकर)", s):
        person["taxpayer"] = not re.search(r"(नहीं|नाही|not|don't|do not|nahi)", s)

    return person


if __name__ == "__main__":
    examples = [
        "मैं 45 साल का किसान हूं, मेरे पास 2 एकड़ जमीन है और महीने की कमाई 8 हजार है",
        "मी 32 वर्षांची महिला आहे, माझ्याकडे रेशन कार्ड आहे आणि मला 3 वर्षांची मुलगी आहे",
        "I am a 20 year old OBC college student from Pune, family income 1.5 lakh per year",
        "main 28 saal ka majdoor hu, 9000 rupaye mahina kamata hu",
    ]
    for sentence in examples:
        print(sentence)
        print("  ->", understand(sentence))
