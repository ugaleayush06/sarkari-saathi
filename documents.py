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

# Where to get each document (short, for all of India; "CSC" = Common Service Centre,
# called Aaple Sarkar Seva Kendra in Maharashtra)
WHERE_TO_GET = {
    "aadhaar": {"hi": "आधार सेवा केंद्र, या आधार वाले बैंक/डाकघर", "en": "Aadhaar Seva Kendra, or a bank/post office with Aadhaar enrolment",
                "mr": "आधार सेवा केंद्र, किंवा आधार नोंदणी असलेली बँक/पोस्ट ऑफिस"},
    "bank": {"hi": "किसी भी बैंक या डाकघर में (जन धन खाता मुफ़्त, बिना पैसे के खुलता है)", "en": "Any bank or post office (a Jan Dhan account is free, with zero balance)",
             "mr": "कोणतीही बँक किंवा पोस्ट ऑफिस (जन धन खाते मोफत, शून्य शिलकीवर)"},
    "ration": {"hi": "तहसील का आपूर्ति (राशन) कार्यालय, या राज्य की राशन वेबसाइट", "en": "The tahsil supply (ration) office, or your state's ration website",
               "mr": "तहसीलचे पुरवठा (रेशन) कार्यालय, किंवा राज्याचे रेशन संकेतस्थळ"},
    "income": {"hi": "तहसील कार्यालय या CSC केंद्र (महाराष्ट्र में आपले सरकार सेवा केंद्र)", "en": "Tahsil office or a CSC centre (Aaple Sarkar Seva Kendra in Maharashtra)",
               "mr": "तहसील कार्यालय किंवा आपले सरकार सेवा केंद्र"},
    "land": {"hi": "तलाठी/पटवारी कार्यालय, या राज्य की भूमि रिकॉर्ड वेबसाइट (महाराष्ट्र: महाभूमि)", "en": "Talathi/patwari office, or your state's land records website (Maharashtra: Mahabhumi)",
             "mr": "तलाठी कार्यालय, किंवा महाभूमी संकेतस्थळ"},
    "caste": {"hi": "तहसील/SDO कार्यालय, CSC केंद्र से आवेदन", "en": "Tahsil/SDO office; apply through a CSC centre",
              "mr": "तहसील/उपविभागीय कार्यालय; आपले सरकार सेवा केंद्रातून अर्ज"},
    "age": {"hi": "ग्राम पंचायत/नगरपालिका (जन्म प्रमाण पत्र), या स्कूल छोड़ने का प्रमाण पत्र", "en": "Gram panchayat/municipality (birth certificate), or your school leaving certificate",
            "mr": "ग्रामपंचायत/नगरपालिका (जन्म दाखला), किंवा शाळा सोडल्याचा दाखला"},
    "residence": {"hi": "तहसील कार्यालय या CSC केंद्र", "en": "Tahsil office or a CSC centre", "mr": "तहसील कार्यालय किंवा आपले सरकार सेवा केंद्र"},
    "photo": {"hi": "किसी भी फ़ोटो स्टूडियो में", "en": "Any photo studio", "mr": "कोणत्याही फोटो स्टुडिओमध्ये"},
    "mobile": {"hi": "आधार सेवा केंद्र या डाकघर में मोबाइल नंबर जुड़वाएं", "en": "Link your number at an Aadhaar Seva Kendra or post office",
               "mr": "आधार सेवा केंद्र किंवा पोस्ट ऑफिसमध्ये मोबाईल क्रमांक जोडा"},
    "work": {"hi": "आपका मालिक, यूनियन, या संबंधित बोर्ड/कार्यालय", "en": "Your employer, union, or the related board/office",
             "mr": "तुमचा मालक, संघटना, किंवा संबंधित मंडळ/कार्यालय"},
    "education": {"hi": "आपका स्कूल या कॉलेज", "en": "Your school or college", "mr": "तुमची शाळा किंवा महाविद्यालय"},
    "admission": {"hi": "आपका कॉलेज", "en": "Your college", "mr": "तुमचे महाविद्यालय"},
    "disability": {"hi": "सरकारी अस्पताल का मेडिकल बोर्ड; UDID के लिए swavlambancard.gov.in", "en": "Medical board at a government hospital; for UDID, swavlambancard.gov.in",
                   "mr": "सरकारी रुग्णालयाचे वैद्यकीय मंडळ; UDID साठी swavlambancard.gov.in"},
    "pan": {"hi": "आयकर विभाग की वेबसाइट पर आधार से मुफ़्त ई-पैन, या CSC केंद्र", "en": "Free e-PAN with Aadhaar on the Income Tax website, or a CSC centre",
            "mr": "आयकर संकेतस्थळावर आधारने मोफत ई-पॅन, किंवा आपले सरकार सेवा केंद्र"},
    "project": {"hi": "बैंक, CSC केंद्र, या ज़िला उद्योग केंद्र (DIC) मदद करते हैं", "en": "A bank, CSC centre, or District Industries Centre (DIC) can help",
                "mr": "बँक, सेवा केंद्र, किंवा जिल्हा उद्योग केंद्र (DIC) मदत करतात"},
    "mcp": {"hi": "आंगनवाड़ी, आशा दीदी या सरकारी अस्पताल में गर्भावस्था दर्ज कराने पर", "en": "Anganwadi, ASHA worker or a government hospital, when you register the pregnancy",
            "mr": "अंगणवाडी, आशा ताई किंवा सरकारी रुग्णालयात गर्भधारणा नोंदवताना"},
    "death": {"hi": "ग्राम पंचायत या नगरपालिका", "en": "Gram panchayat or municipality", "mr": "ग्रामपंचायत किंवा नगरपालिका"},
    "electricity": {"hi": "बिजली कंपनी का कार्यालय या वेबसाइट", "en": "Your electricity company's office or website",
                    "mr": "वीज कंपनीचे कार्यालय किंवा संकेतस्थळ"},
}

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
                          "count": len(used_by), "schemes": used_by,
                          "how": WHERE_TO_GET.get(key, {}).get(lang, "")})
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
