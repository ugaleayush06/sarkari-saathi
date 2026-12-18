# All the words the app shows to users, in English (en), Hindi (hi) and Marathi (mr).
# Keeping them in one file makes adding a new language easy.

OCCUPATION_NAMES = {
    "farmer":   {"en": "farmer",          "hi": "किसान",      "mr": "शेतकरी"},
    "student":  {"en": "student",         "hi": "छात्र",       "mr": "विद्यार्थी"},
    "labour":   {"en": "labourer",        "hi": "मज़दूर",      "mr": "मजूर"},
    "artisan":  {"en": "artisan",         "hi": "कारीगर",     "mr": "कारागीर"},
    "business": {"en": "business owner",  "hi": "दुकानदार",    "mr": "व्यावसायिक"},
    "vendor":   {"en": "street vendor",   "hi": "फेरीवाले",    "mr": "फेरीवाले"},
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
