"""Two helpers shown under the results:

1. checklist(): one combined list of documents for all the schemes a person qualifies for.
   Each scheme lists its documents as free text ("Aadhaar, bank account, ..."), so we look for
   keywords to find the same document in different schemes, e.g. "bank account" and
   "bank passbook" are both the "bank" document. The list is sorted so the documents needed
   by the most schemes come first.

2. centres(): "near me" buttons that open Google Maps, for the places where the person can
   apply (CSC centre, bank, post office...). Google Maps uses the phone's own location, so our
   app never sees or stores where the person is.
"""
import re
from urllib.parse import quote

# key, icon, name in 3 languages, keywords to look for in the English documents text
DOCUMENTS = [
    ("aadhaar", "🪪", {"en": "Aadhaar card", "hi": "आधार कार्ड", "mr": "आधार कार्ड"},
     ["aadhaar"]),
    ("bank", "🏦", {"en": "Bank account / passbook", "hi": "बैंक खाता / पासबुक", "mr": "बँक खाते / पासबुक"},
     ["bank account", "bank passbook", "passbook"]),
    ("ration", "🌾", {"en": "Ration card", "hi": "राशन कार्ड", "mr": "रेशन कार्ड"},
     ["ration card"]),
    ("income", "💰", {"en": "Income certificate", "hi": "आय प्रमाण पत्र", "mr": "उत्पन्नाचा दाखला"},
     ["income certificate", "income proof", "income self-declaration", "income and caste"]),
    ("land", "📜", {"en": "Land records (7/12)", "hi": "ज़मीन के कागज़ (7/12)", "mr": "7/12 उतारा / जमिनीची कागदपत्रे"},
     ["land records", "7/12", "land details", "land or plot", "land/pond", "land papers"]),
    ("caste", "📋", {"en": "Caste certificate (if SC/ST/OBC)", "hi": "जाति प्रमाण पत्र (SC/ST/OBC हों तो)", "mr": "जातीचा दाखला (SC/ST/OBC असल्यास)"},
     ["caste certificate", "income and caste"]),
    ("age", "🎂", {"en": "Age proof / birth certificate", "hi": "उम्र का प्रमाण / जन्म प्रमाण पत्र", "mr": "वयाचा दाखला / जन्म दाखला"},
     ["age proof", "birth certificate"]),
    ("residence", "🏠", {"en": "Domicile / address proof", "hi": "निवास / पते का प्रमाण", "mr": "अधिवास / पत्त्याचा पुरावा"},
     ["domicile", "residence proof", "address proof"]),
    ("photo", "📷", {"en": "Passport-size photo", "hi": "पासपोर्ट साइज़ फ़ोटो", "mr": "पासपोर्ट आकाराचा फोटो"},
     ["photo"]),
    ("mobile", "📱", {"en": "Mobile number linked to Aadhaar", "hi": "आधार से जुड़ा मोबाइल नंबर", "mr": "आधारशी जोडलेला मोबाईल क्रमांक"},
     ["mobile"]),
    ("work", "🧰", {"en": "Proof of your work (ID, licence or certificate)", "hi": "काम का प्रमाण (पहचान पत्र, लाइसेंस या प्रमाण पत्र)", "mr": "कामाचा पुरावा (ओळखपत्र, परवाना किंवा दाखला)"},
     ["90 days", "employer's letter", "proof of sanitation", "proof of work in art", "proof of 15 years",
      "vending certificate", "fisher id", "fisher registration", "driving licence", "landholding certificate"]),
    ("education", "🎓", {"en": "Marksheets / education certificates", "hi": "मार्कशीट / शिक्षा प्रमाण पत्र", "mr": "गुणपत्रिका / शैक्षणिक दाखले"},
     ["marksheet", "education certificate", "educational certificates"]),
    ("admission", "🏫", {"en": "College admission letter", "hi": "कॉलेज प्रवेश पत्र", "mr": "महाविद्यालय प्रवेशपत्र"},
     ["admission"]),
    ("disability", "♿", {"en": "Disability certificate / UDID card", "hi": "दिव्यांग प्रमाण पत्र / UDID कार्ड", "mr": "दिव्यांग प्रमाणपत्र / UDID कार्ड"},
     ["disability certificate", "udid"]),
    ("pan", "🧾", {"en": "PAN card", "hi": "पैन कार्ड", "mr": "पॅन कार्ड"},
     [r"\bpan\b"]),
    ("project", "📊", {"en": "Project report / business plan", "hi": "प्रोजेक्ट रिपोर्ट / बिज़नेस प्लान", "mr": "प्रकल्प अहवाल / व्यवसाय योजना"},
     ["project report", "project details", "business plan", "quotation"]),
    ("mcp", "🤰", {"en": "Mother and child (MCP) card", "hi": "जच्चा-बच्चा (MCP) कार्ड", "mr": "माता-बाल संगोपन (MCP) कार्ड"},
     ["mcp card"]),
    ("death", "📄", {"en": "Death certificate", "hi": "मृत्यु प्रमाण पत्र", "mr": "मृत्यू दाखला"},
     ["death certificate"]),
    ("electricity", "💡", {"en": "Electricity bill", "hi": "बिजली का बिल", "mr": "वीज बिल"},
     ["electricity bill"]),
]

# Where-to-apply code -> what to search for on Google Maps
MAP_SEARCH = {
    "csc": "CSC centre",
    "bank": "bank",
    "post": "post office",
    "panchayat": "gram panchayat office",
    "hospital": "Ayushman Bharat hospital",
    "anganwadi": "anganwadi",
    "gas": "LPG gas agency",
    "ration": "ration shop",
    "tahsil": "tahsil office",
    "depot": "MSRTC bus depot",
    "rto": "RTO office",
    "labour": "labour office",
    "fisheries": "fisheries department office",
}
# "online", "college" and "employer" are left out on purpose: they are not places on a map.


def needs(document, documents_text):
    """True if a scheme's documents text mentions this document."""
    text = (documents_text or "").lower()
    return any(re.search(word, text) for word in document[3])


def checklist(schemes, lang):
    """Combined, de-duplicated document list for these schemes, most needed first."""
    items = []
    for doc in DOCUMENTS:
        key, icon, names, _ = doc
        used_by = [s[f"name_{lang}"] for s in schemes if needs(doc, s["documents_en"])]
        if used_by:
            items.append({"key": key, "icon": icon, "name": names[lang],
                          "count": len(used_by), "schemes": used_by})
    items.sort(key=lambda item: item["count"], reverse=True)   # stable: ties keep list order
    return items


def map_link(search):
    return "https://www.google.com/maps/search/?api=1&query=" + quote(search + " near me")


def centres(schemes, where_labels, state=None):
    """'Near me' map buttons for the places where these schemes can be applied for."""
    counts = {}
    for s in schemes:
        for code in (s["apply_where"] or "").split(","):
            if code in MAP_SEARCH:
                counts[code] = counts.get(code, 0) + 1
    result = []
    for code in sorted(counts, key=counts.get, reverse=True):
        search = MAP_SEARCH[code]
        if code == "csc" and state == "MH":
            search = "Aaple Sarkar Seva Kendra"   # Maharashtra's name for CSC centres
        result.append({"code": code, "label": where_labels[code], "url": map_link(search)})
    return result
