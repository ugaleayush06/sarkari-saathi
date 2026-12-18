# All the words the app shows to users, in English (en), Hindi (hi) and Marathi (mr).
# Keeping them in one file makes adding a new language easy.

OCCUPATION_NAMES = {
    "farmer":   {"en": "farmer",          "hi": "किसान",      "mr": "शेतकरी"},
    "student":  {"en": "student",         "hi": "छात्र",       "mr": "विद्यार्थी"},
    "labour":   {"en": "labourer",        "hi": "मज़दूर",      "mr": "मजूर"},
    "artisan":  {"en": "artisan",         "hi": "कारीगर",     "mr": "कारागीर"},
    "business": {"en": "business owner",  "hi": "दुकानदार",    "mr": "व्यावसायिक"},
    "vendor":   {"en": "street vendor",   "hi": "फेरीवाले",    "mr": "फेरीवाले"},
    "fisher":     {"en": "fisherman / fish farmer", "hi": "मछुआरे / मछली पालक", "mr": "मच्छीमार / मत्स्यपालक"},
    "livestock":  {"en": "dairy / livestock farmer", "hi": "पशुपालक (डेयरी, बकरी, मुर्गी)", "mr": "पशुपालक (दुग्ध, शेळी, कोंबडी)"},
    "driver":     {"en": "auto / taxi / vehicle driver", "hi": "ड्राइवर (ऑटो, टैक्सी)", "mr": "चालक (रिक्षा, टॅक्सी)"},
    "gig":        {"en": "delivery / app-based (gig) worker", "hi": "डिलीवरी / ऐप वाला (गिग) काम", "mr": "डिलिव्हरी / ॲप-आधारित (गिग) काम"},
    "domestic":   {"en": "domestic worker", "hi": "घरेलू कामगार", "mr": "घरकामगार"},
    "sanitation": {"en": "sanitation worker / waste picker", "hi": "सफ़ाई कर्मचारी / कचरा बीनने वाले", "mr": "सफाई कामगार / कचरावेचक"},
    "salaried":   {"en": "salaried employee", "hi": "नौकरीपेशा (कंपनी में नौकरी)", "mr": "नोकरदार (कंपनीत नोकरी)"},
    "artist":     {"en": "artist / performer", "hi": "कलाकार", "mr": "कलावंत"},
    "unemployed": {"en": "looking for work", "hi": "बेरोज़गार (काम की तलाश)", "mr": "बेरोजगार (कामाच्या शोधात)"},
    "other":    {"en": "other work",      "hi": "अन्य काम",    "mr": "इतर काम"},
}

# Why a person qualifies. {} is replaced with a value, e.g. the age.
REASON_TEXT = {
    "state":             {"en": "you live in Maharashtra", "hi": "आप महाराष्ट्र में रहते हैं", "mr": "तुम्ही महाराष्ट्रात राहता"},
    "age":               {"en": "you are {} years old", "hi": "आपकी उम्र {} साल है", "mr": "तुमचे वय {} वर्षे आहे"},
    "gender":            {"en": "you are a woman", "hi": "आप महिला हैं", "mr": "तुम्ही महिला आहात"},
    "occupation":        {"en": "you work as a {}", "hi": "आप {} हैं", "mr": "तुम्ही {} आहात"},
    "income":            {"en": "your family earns ₹{} a month, within the limit",
                          "hi": "परिवार की कमाई ₹{} महीना है, सीमा के अंदर",
                          "mr": "कुटुंबाचे उत्पन्न दरमहा ₹{} आहे, मर्यादेत"},
    "bpl":               {"en": "you have a BPL / ration card", "hi": "आपके पास BPL / राशन कार्ड है", "mr": "तुमच्याकडे BPL / रेशन कार्ड आहे"},
    "no_pucca_house":    {"en": "you don't have a pucca house", "hi": "आपके पास पक्का घर नहीं है", "mr": "तुमच्याकडे पक्के घर नाही"},
    "reserved_category": {"en": "you belong to SC / ST / OBC", "hi": "आप SC / ST / OBC वर्ग से हैं", "mr": "तुम्ही SC / ST / OBC प्रवर्गातील आहात"},
    "pregnant":          {"en": "you are pregnant", "hi": "आप गर्भवती हैं", "mr": "तुम्ही गर्भवती आहात"},
    "girl_child":        {"en": "you have a daughter under 10", "hi": "आपकी 10 साल से छोटी बेटी है", "mr": "तुम्हाला 10 वर्षांखालील मुलगी आहे"},
    "widow":             {"en": "you are a widow", "hi": "आप विधवा हैं", "mr": "तुम्ही विधवा आहात"},
    "disability":        {"en": "you have a disability", "hi": "आप दिव्यांग हैं", "mr": "तुम्ही दिव्यांग आहात"},
}

# Follow-up questions for details the app still needs
QUESTION_TEXT = {
    "age":               {"en": "your age", "hi": "आपकी उम्र", "mr": "तुमचे वय"},
    "gender":            {"en": "whether you are a woman or a man", "hi": "आप महिला हैं या पुरुष", "mr": "तुम्ही महिला आहात की पुरुष"},
    "occupation":        {"en": "what work you do", "hi": "आप क्या काम करते हैं", "mr": "तुम्ही काय काम करता"},
    "monthly_income":    {"en": "your family's monthly income", "hi": "परिवार की महीने की कमाई", "mr": "कुटुंबाचे मासिक उत्पन्न"},
    "state":             {"en": "which state you live in", "hi": "आप किस राज्य में रहते हैं", "mr": "तुम्ही कोणत्या राज्यात राहता"},
    "bpl":               {"en": "Do you have a BPL / ration card?", "hi": "क्या आपके पास BPL / राशन कार्ड है?", "mr": "तुमच्याकडे BPL / रेशन कार्ड आहे का?"},
    "no_pucca_house":    {"en": "Does your family have no pucca house?", "hi": "क्या आपके परिवार के पास पक्का घर नहीं है?", "mr": "तुमच्या कुटुंबाकडे पक्के घर नाही का?"},
    "reserved_category": {"en": "Are you SC / ST / OBC?", "hi": "क्या आप SC / ST / OBC वर्ग से हैं?", "mr": "तुम्ही SC / ST / OBC प्रवर्गातील आहात का?"},
    "pregnant":          {"en": "Are you pregnant?", "hi": "क्या आप गर्भवती हैं?", "mr": "तुम्ही गर्भवती आहात का?"},
    "girl_child":        {"en": "Do you have a daughter under 10?", "hi": "क्या आपकी 10 साल से छोटी बेटी है?", "mr": "तुम्हाला 10 वर्षांखालील मुलगी आहे का?"},
    "widow":             {"en": "Are you a widow?", "hi": "क्या आप विधवा हैं?", "mr": "तुम्ही विधवा आहात का?"},
    "disability":        {"en": "Do you have a disability?", "hi": "क्या आप दिव्यांग हैं?", "mr": "तुम्ही दिव्यांग आहात का?"},
    "taxpayer":          {"en": "Do you pay income tax?", "hi": "क्या आप इनकम टैक्स भरते हैं?", "mr": "तुम्ही आयकर भरता का?"},
}

# Details that are answered with yes / no buttons
YES_NO_DETAILS = ["bpl", "no_pucca_house", "reserved_category", "pregnant",
                  "girl_child", "widow", "disability", "taxpayer"]

# Short labels for the "what we understood" chips
UNDERSTOOD_TEXT = {
    "age":               {"en": "Age {}", "hi": "उम्र {} साल", "mr": "वय {} वर्षे"},
    "f":                 {"en": "Woman", "hi": "महिला", "mr": "महिला"},
    "m":                 {"en": "Man", "hi": "पुरुष", "mr": "पुरुष"},
    "income":            {"en": "₹{} a month", "hi": "₹{} महीना", "mr": "दरमहा ₹{}"},
    "MH":                {"en": "Maharashtra", "hi": "महाराष्ट्र", "mr": "महाराष्ट्र"},
    "OTHER":             {"en": "Other state", "hi": "दूसरा राज्य", "mr": "इतर राज्य"},
    "bpl":               {"en": "Ration card", "hi": "राशन कार्ड", "mr": "रेशन कार्ड"},
    "no_pucca_house":    {"en": "No pucca house", "hi": "पक्का घर नहीं", "mr": "पक्के घर नाही"},
    "reserved_category": {"en": "SC / ST / OBC", "hi": "SC / ST / OBC", "mr": "SC / ST / OBC"},
    "pregnant":          {"en": "Pregnant", "hi": "गर्भवती", "mr": "गर्भवती"},
    "girl_child":        {"en": "Daughter under 10", "hi": "10 से छोटी बेटी", "mr": "10 वर्षांखालील मुलगी"},
    "widow":             {"en": "Widow", "hi": "विधवा", "mr": "विधवा"},
    "disability":        {"en": "Disability", "hi": "दिव्यांग", "mr": "दिव्यांग"},
    "taxpayer":          {"en": "Pays income tax", "hi": "इनकम टैक्स भरते हैं", "mr": "आयकर भरता"},
}


def reason_text(reason, lang):
    """reason is a pair like ("age", 45) -> "you are 45 years old" in the chosen language."""
    key, value = reason
    template = REASON_TEXT[key][lang]
    if key == "occupation":
        value = OCCUPATION_NAMES.get(value, {}).get(lang, value)
    if key == "income":
        value = f"{value:,}"
    return template.format(value) if "{}" in template else template


def describe_person(person, lang):
    """A short list of what the app understood, e.g. ["उम्र 45 साल", "पुरुष", "किसान"]."""
    chips = []
    if person.get("age") is not None:
        chips.append(UNDERSTOOD_TEXT["age"][lang].format(person["age"]))
    if person.get("gender"):
        chips.append(UNDERSTOOD_TEXT[person["gender"]][lang])
    if person.get("occupation"):
        chips.append(OCCUPATION_NAMES[person["occupation"]][lang])
    if person.get("monthly_income") is not None:
        chips.append(UNDERSTOOD_TEXT["income"][lang].format(f"{person['monthly_income']:,}"))
    if person.get("state"):
        chips.append(UNDERSTOOD_TEXT[person["state"]][lang])
    for key in YES_NO_DETAILS:
        if person.get(key) is True:
            chips.append(UNDERSTOOD_TEXT[key][lang])
    return chips


# Where a person can apply for a scheme
WHERE_TEXT = {
    "csc":       {"en": "🏢 CSC centre", "hi": "🏢 CSC / जन सेवा केंद्र", "mr": "🏢 CSC / आपले सरकार सेवा केंद्र"},
    "bank":      {"en": "🏦 Bank", "hi": "🏦 बैंक", "mr": "🏦 बँक"},
    "post":      {"en": "📮 Post office", "hi": "📮 डाकघर", "mr": "📮 पोस्ट ऑफिस"},
    "panchayat": {"en": "🏛️ Gram panchayat / municipal office", "hi": "🏛️ ग्राम पंचायत / नगर पालिका", "mr": "🏛️ ग्रामपंचायत / नगरपालिका"},
    "online":    {"en": "💻 Online", "hi": "💻 ऑनलाइन", "mr": "💻 ऑनलाइन"},
    "hospital":  {"en": "🏥 Hospital (Ayushman Mitra desk)", "hi": "🏥 अस्पताल (आयुष्मान मित्र)", "mr": "🏥 रुग्णालय (आयुष्मान मित्र)"},
    "anganwadi": {"en": "👩‍👧 Anganwadi", "hi": "👩‍👧 आंगनवाड़ी", "mr": "👩‍👧 अंगणवाडी"},
    "gas":       {"en": "🔥 LPG gas agency", "hi": "🔥 गैस एजेंसी", "mr": "🔥 गॅस एजन्सी"},
    "ration":    {"en": "🌾 Ration shop", "hi": "🌾 राशन की दुकान", "mr": "🌾 रेशन दुकान"},
    "tahsil":    {"en": "🏢 Tahsil / Talathi office", "hi": "🏢 तहसील / तलाठी कार्यालय", "mr": "🏢 तहसील / तलाठी कार्यालय"},
    "depot":     {"en": "🚌 ST bus depot", "hi": "🚌 ST बस डिपो", "mr": "🚌 एसटी आगार"},
    "college":   {"en": "🎓 Your college", "hi": "🎓 अपना कॉलेज", "mr": "🎓 तुमचे महाविद्यालय"},
    "rto":       {"en": "🚗 RTO office", "hi": "🚗 RTO कार्यालय", "mr": "🚗 आरटीओ कार्यालय"},
    "labour":    {"en": "🏢 Labour office", "hi": "🏢 श्रम (कामगार) कार्यालय", "mr": "🏢 कामगार कार्यालय"},
    "fisheries": {"en": "🐟 Fisheries office / fishermen's society", "hi": "🐟 मत्स्य विभाग / मछुआरा सहकारी संस्था", "mr": "🐟 मत्स्यव्यवसाय कार्यालय / मच्छीमार संस्था"},
    "employer":  {"en": "🏭 Through your employer (HR)", "hi": "🏭 अपने मालिक/कंपनी (HR) के ज़रिए", "mr": "🏭 तुमच्या मालक/कंपनी (HR) मार्फत"},
}


def where_text(codes, lang):
    """"csc,bank" -> ["🏢 CSC / जन सेवा केंद्र", "🏦 बैंक"]"""
    return [WHERE_TEXT[c][lang] for c in (codes or "").split(",") if c in WHERE_TEXT]


# Scheme categories: icon, colour and name in 3 languages
CATEGORIES = {
    "farming":   {"icon": "🌾", "color": "#2e7d32", "en": "Farming", "hi": "खेती-किसानी", "mr": "शेती"},
    "health":    {"icon": "🏥", "color": "#d32f2f", "en": "Health", "hi": "स्वास्थ्य", "mr": "आरोग्य"},
    "women":     {"icon": "👩‍👧", "color": "#8e24aa", "en": "Women & children", "hi": "महिला और बच्चे", "mr": "महिला व मुले"},
    "pension":   {"icon": "🛡️", "color": "#1565c0", "en": "Pension & insurance", "hi": "पेंशन और बीमा", "mr": "पेन्शन व विमा"},
    "work":      {"icon": "🛠️", "color": "#ef6c00", "en": "Work & business", "hi": "काम-धंधा", "mr": "काम-व्यवसाय"},
    "education": {"icon": "🎓", "color": "#3949ab", "en": "Education & youth", "hi": "पढ़ाई और युवा", "mr": "शिक्षण व युवा"},
    "home":      {"icon": "🏠", "color": "#00897b", "en": "Home, food & bank", "hi": "घर, राशन और बैंक", "mr": "घर, रेशन व बँक"},
}


def category_info(code, lang):
    """"farming" -> {"key": "farming", "icon": "🌾", "color": "#2e7d32", "name": "खेती-किसानी"}"""
    c = CATEGORIES.get(code or "", {"icon": "📌", "color": "#555555", "en": "Other", "hi": "अन्य", "mr": "इतर"})
    return {"key": code or "other", "icon": c["icon"], "color": c["color"], "name": c[lang]}
