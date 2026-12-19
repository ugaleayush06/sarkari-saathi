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
    "bpl":               {"en": "you have a poor-family ration card (BPL / AAY / PHH)", "hi": "आपके पास गरीब परिवार का राशन कार्ड (BPL / AAY / PHH) है",
                          "mr": "तुमच्याकडे गरीब कुटुंबाचे रेशन कार्ड (BPL / AAY / PHH) आहे"},
    "no_pucca_house":    {"en": "you don't have a pucca house", "hi": "आपके पास पक्का घर नहीं है", "mr": "तुमच्याकडे पक्के घर नाही"},
    "reserved_category": {"en": "you belong to SC / ST / OBC", "hi": "आप SC / ST / OBC वर्ग से हैं", "mr": "तुम्ही SC / ST / OBC प्रवर्गातील आहात"},
    "land":              {"en": "your family owns farmland", "hi": "परिवार के नाम खेती की ज़मीन है", "mr": "कुटुंबाच्या नावावर शेतजमीन आहे"},
    "disability_level":  {"en": "your disability certificate shows {}% or more", "hi": "दिव्यांग प्रमाण पत्र पर {}% या ज़्यादा है", "mr": "दिव्यांग प्रमाणपत्रावर {}% किंवा जास्त आहे"},
    "caste":             {"en": "you belong to the {} group", "hi": "आप {} वर्ग से हैं", "mr": "तुम्ही {} प्रवर्गातील आहात"},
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
    "bpl":               {"en": "Do you have a BPL, Antyodaya (AAY) or Priority (PHH) ration card?",
                          "hi": "क्या आपके पास BPL, अंत्योदय (AAY) या प्राथमिकता (PHH) राशन कार्ड है?",
                          "mr": "तुमच्याकडे BPL, अंत्योदय (AAY) किंवा प्राधान्य (PHH) रेशन कार्ड आहे का?"},
    "no_pucca_house":    {"en": "Does your family have no pucca house?", "hi": "क्या आपके परिवार के पास पक्का घर नहीं है?", "mr": "तुमच्या कुटुंबाकडे पक्के घर नाही का?"},
    "reserved_category": {"en": "Are you SC / ST / OBC?", "hi": "क्या आप SC / ST / OBC वर्ग से हैं?", "mr": "तुम्ही SC / ST / OBC प्रवर्गातील आहात का?"},
    "pregnant":          {"en": "Are you pregnant?", "hi": "क्या आप गर्भवती हैं?", "mr": "तुम्ही गर्भवती आहात का?"},
    "girl_child":        {"en": "Do you have a daughter under 10?", "hi": "क्या आपकी 10 साल से छोटी बेटी है?", "mr": "तुम्हाला 10 वर्षांखालील मुलगी आहे का?"},
    "widow":             {"en": "Are you a widow?", "hi": "क्या आप विधवा हैं?", "mr": "तुम्ही विधवा आहात का?"},
    "disability":        {"en": "Do you have a disability?", "hi": "क्या आप दिव्यांग हैं?", "mr": "तुम्ही दिव्यांग आहात का?"},
    "taxpayer":          {"en": "Do you pay income tax?", "hi": "क्या आप इनकम टैक्स भरते हैं?", "mr": "तुम्ही आयकर भरता का?"},
    "caste":             {"en": "whether you are SC, ST or OBC", "hi": "आप SC, ST या OBC में से किस वर्ग से हैं", "mr": "तुम्ही SC, ST की OBC प्रवर्गातील आहात"},
    "land":              {"en": "how much farmland is in your family's name (e.g. \"2 acres\" or \"no land\")",
                          "hi": "परिवार के नाम कितनी खेती की ज़मीन है (जैसे \"2 एकड़\" या \"ज़मीन नहीं\")",
                          "mr": "कुटुंबाच्या नावावर किती शेतजमीन आहे (उदा. \"2 एकर\" किंवा \"जमीन नाही\")"},
    "disability_level":  {"en": "the disability % on your certificate", "hi": "दिव्यांग प्रमाण पत्र पर कितने प्रतिशत लिखा है",
                          "mr": "दिव्यांग प्रमाणपत्रावर किती टक्के लिहिले आहे"},
}

# Details that are answered with yes / no buttons
YES_NO_DETAILS = ["bpl", "no_pucca_house", "reserved_category", "pregnant",
                  "girl_child", "widow", "disability", "taxpayer"]

# Short labels for the "what we understood" chips
UNDERSTOOD_TEXT = {
    "age":               {"en": "Age {}", "hi": "उम्र {} साल", "mr": "वय {} वर्षे"},
    "f":                 {"en": "Woman", "hi": "महिला", "mr": "महिला"},
    "m":                 {"en": "Man", "hi": "पुरुष", "mr": "पुरुष"},
    "t":                 {"en": "Transgender / other", "hi": "ट्रांसजेंडर / अन्य", "mr": "तृतीयपंथी / इतर"},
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
        from states import state_name
        chips.append(state_name(person["state"], lang))
    for key in YES_NO_DETAILS:
        if key == "reserved_category" and person.get("caste"):
            continue   # the exact group is shown instead
        if person.get(key) is True:
            chips.append(UNDERSTOOD_TEXT[key][lang])
    if person.get("caste") in ("SC", "ST", "OBC"):
        chips.append(person["caste"])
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


# ---------- The form page (/check) ----------
# Each yes/no question: the question, why we ask it, and when to show it.
#   show: "always" | "woman_under_50" | "woman" | "adult" | "income_unknown_or_high" | "farmer" | "disabled"
# A question that is hidden is simply left as "don't know".
FORM_QUESTIONS = [
    {"key": "bpl", "show": "always",
     "q": {"hi": "क्या आपके पास BPL, अंत्योदय (AAY) या प्राथमिकता परिवार (PHH) राशन कार्ड है?",
           "en": "Do you have a BPL, Antyodaya (AAY) or Priority Household (PHH) ration card?",
           "mr": "तुमच्याकडे BPL, अंत्योदय (AAY) किंवा प्राधान्य कुटुंब (PHH) रेशन कार्ड आहे का?"},
     "why": {"hi": "ये गरीब परिवारों के कार्ड हैं; कार्ड पर इनका नाम लिखा होता है। रंग हर राज्य में अलग होता है।",
             "en": "These are cards for poor families; the type is printed on the card. Card colours differ from state to state.",
             "mr": "ही गरीब कुटुंबांची कार्डे आहेत; कार्डवर प्रकार छापलेला असतो. रंग प्रत्येक राज्यात वेगळा असतो."}},
    {"key": "no_pucca_house", "show": "always",
     "q": {"hi": "क्या आप कच्चे घर (मिट्टी/झोपड़ी) में रहते हैं, या आपका अपना कोई घर नहीं है?",
           "en": "Do you live in a kutcha (mud or hut) house, or have no house of your own?",
           "mr": "तुम्ही कच्च्या घरात (माती/झोपडी) राहता, किंवा तुमचे स्वतःचे घर नाही का?"},
     "why": {"hi": "\"हां\" = आपके परिवार का पक्का (ईंट/सीमेंट) घर नहीं है। घर बनाने की योजनाओं के लिए।",
             "en": "\"Yes\" = your family has no pucca (brick/cement) house. For house-building schemes.",
             "mr": "\"हो\" = तुमच्या कुटुंबाचे पक्के (वीट/सिमेंट) घर नाही. घर बांधण्याच्या योजनांसाठी."}},
    {"key": "caste", "show": "always", "type": "choice",
     "options": [("SC", "SC (अनुसूचित जाति)", "SC (Scheduled Caste)", "SC (अनुसूचित जाती)"),
                 ("ST", "ST (अनुसूचित जनजाति)", "ST (Scheduled Tribe)", "ST (अनुसूचित जमाती)"),
                 ("OBC", "OBC", "OBC", "OBC"),
                 ("GEN", "सामान्य / ओपन", "General / Open", "खुला / सामान्य")],
     "q": {"hi": "आप किस वर्ग से हैं?", "en": "Which category do you belong to?",
           "mr": "तुम्ही कोणत्या प्रवर्गातील आहात?"},
     "why": {"hi": "कुछ योजनाएं सिर्फ़ SC, ST या OBC के लिए हैं, और हर योजना के नियम अलग हैं। बताना ज़रूरी नहीं: \"पता नहीं\" भी चुन सकते हैं।",
             "en": "Some schemes are only for SC, ST or OBC, and each scheme's rules differ. You don't have to say: you can choose \"Don't know\".",
             "mr": "काही योजना फक्त SC, ST किंवा OBC साठी आहेत, आणि प्रत्येक योजनेचे नियम वेगळे आहेत. सांगणे आवश्यक नाही: \"माहीत नाही\" निवडू शकता."}},
    {"key": "pregnant", "show": "woman_under_50",
     "q": {"hi": "क्या आप गर्भवती हैं?", "en": "Are you pregnant?", "mr": "तुम्ही गर्भवती आहात का?"},
     "why": {"hi": "गर्भवती महिलाओं को ₹5,000 तक की मदद मिलती है।", "en": "Pregnant women can get up to ₹5,000 in help.",
             "mr": "गर्भवती महिलांना ₹5,000 पर्यंत मदत मिळते."}},
    {"key": "girl_child", "show": "adult",
     "q": {"hi": "क्या आपकी 10 साल से छोटी बेटी है?", "en": "Do you have a daughter under 10?",
           "mr": "तुम्हाला 10 वर्षांखालील मुलगी आहे का?"},
     "why": {"hi": "बेटियों के लिए बचत और मदद की योजनाएं हैं।", "en": "There are savings and help schemes for daughters.",
             "mr": "मुलींसाठी बचत व मदतीच्या योजना आहेत."}},
    {"key": "widow", "show": "woman",
     "q": {"hi": "क्या आप विधवा हैं?", "en": "Are you a widow?", "mr": "तुम्ही विधवा आहात का?"},
     "why": {"hi": "विधवा पेंशन के लिए।", "en": "For widow pensions.", "mr": "विधवा पेन्शनसाठी."}},
    {"key": "disability", "show": "always",
     "q": {"hi": "क्या आप दिव्यांग हैं?", "en": "Do you have a disability?", "mr": "तुम्ही दिव्यांग आहात का?"},
     "why": {"hi": "दिव्यांग पेंशन, उपकरण और कार्ड के लिए।", "en": "For disability pensions, aids and cards.",
             "mr": "दिव्यांग पेन्शन, उपकरणे व कार्डसाठी."}},
    {"key": "disability_level", "show": "disabled", "type": "choice",
     "options": [("80", "80% या ज़्यादा", "80% or more", "80% किंवा जास्त"),
                 ("40", "40% से 79%", "40% to 79%", "40% ते 79%"),
                 ("low", "40% से कम / प्रमाण पत्र नहीं", "Below 40% / no certificate", "40% पेक्षा कमी / प्रमाणपत्र नाही")],
     "q": {"hi": "दिव्यांग प्रमाण पत्र (UDID) पर कितने प्रतिशत लिखा है?", "en": "What % is written on your disability certificate (UDID)?",
           "mr": "दिव्यांग प्रमाणपत्रावर (UDID) किती टक्के लिहिले आहे?"},
     "why": {"hi": "दिव्यांग पेंशन के लिए 80% और उपकरणों के लिए 40% चाहिए। प्रमाण पत्र नहीं है तो UDID कार्ड बनवाएं।",
             "en": "The disability pension needs 80% and free aids need 40%. No certificate yet? Apply for a UDID card.",
             "mr": "दिव्यांग पेन्शनसाठी 80% आणि उपकरणांसाठी 40% लागते. प्रमाणपत्र नसल्यास UDID कार्ड काढा."}},
    {"key": "taxpayer", "show": "income_unknown_or_high",
     "q": {"hi": "क्या आप इनकम टैक्स भरते हैं?", "en": "Do you pay income tax?", "mr": "तुम्ही आयकर भरता का?"},
     "why": {"hi": "कुछ योजनाएं (जैसे PM-KISAN) टैक्स भरने वालों के लिए नहीं हैं। महीने में लगभग ₹1 लाख से कम कमाने वाले ज़्यादातर परिवार टैक्स नहीं भरते। पक्का न हो तो \"पता नहीं\" चुनें।",
             "en": "Some schemes (like PM-KISAN) are not for income tax payers. Most families earning less than about ₹1 lakh a month pay no income tax. If unsure, choose \"Don't know\".",
             "mr": "काही योजना (उदा. PM-KISAN) आयकर भरणाऱ्यांसाठी नाहीत. महिन्याला सुमारे ₹1 लाखापेक्षा कमी कमावणारी बहुतेक कुटुंबे आयकर भरत नाहीत. खात्री नसल्यास \"माहीत नाही\" निवडा."}},
    {"key": "land", "show": "farmer", "type": "choice",
     "options": [("none", "ज़मीन नहीं (बटाई / किराए पर खेती)", "No land (sharecropping / rented)", "जमीन नाही (वाटा / भाड्याने शेती)"),
                 ("small", "2 हेक्टेयर (5 एकड़) तक", "Up to 2 hectares (5 acres)", "2 हेक्टर (5 एकर) पर्यंत"),
                 ("big", "2 हेक्टेयर (5 एकड़) से ज़्यादा", "More than 2 hectares (5 acres)", "2 हेक्टर (5 एकर) पेक्षा जास्त")],
     "q": {"hi": "परिवार के नाम कितनी खेती की ज़मीन है?", "en": "How much farmland is in your family's name?",
           "mr": "कुटुंबाच्या नावावर किती शेतजमीन आहे?"},
     "why": {"hi": "PM-KISAN के लिए अपने नाम ज़मीन चाहिए, और किसान पेंशन के लिए 2 हेक्टेयर तक।",
             "en": "PM-KISAN needs land in your name, and the farmer pension needs up to 2 hectares.",
             "mr": "PM-KISAN साठी स्वतःच्या नावावर जमीन लागते, आणि शेतकरी पेन्शनसाठी 2 हेक्टरपर्यंत."}},
]

# What to ask for when a scheme is "maybe"
MISSING_TEXT = {
    "age": {"hi": "आपकी उम्र", "en": "your age", "mr": "तुमचे वय"},
    "gender": {"hi": "आप महिला हैं या पुरुष", "en": "whether you are a woman or a man", "mr": "तुम्ही स्त्री आहात की पुरुष"},
    "occupation": {"hi": "आप क्या काम करते हैं", "en": "what work you do", "mr": "तुम्ही काय काम करता"},
    "monthly_income": {"hi": "परिवार की महीने की कमाई", "en": "your family's monthly income", "mr": "कुटुंबाचे मासिक उत्पन्न"},
    "state": {"hi": "आप किस राज्य में रहते हैं", "en": "which state you live in", "mr": "तुम्ही कोणत्या राज्यात राहता"},
    "caste": {"hi": "आप SC, ST या OBC में से किस वर्ग से हैं", "en": "whether you are SC, ST or OBC", "mr": "तुम्ही SC, ST की OBC प्रवर्गातील आहात"},
}
for _q in FORM_QUESTIONS:
    MISSING_TEXT[_q["key"]] = _q["q"]
MISSING_TEXT["reserved_category"] = MISSING_TEXT["caste"]   # the form asks the exact group

# Words on the results part of the form page, which Flask fills in the chosen language
FORM_TEXT = {
    "hi": {
        "warning": "योजना दिलाने के नाम पर किसी एजेंट या दलाल को पैसे न दें। आवेदन मुफ़्त है, या CSC पर बहुत कम तय शुल्क लगता है।",
        "found": "योजनाएं जिनकी शर्तें आप पूरी करते दिखते हैं",
        "confirm": "रकम, तारीख़ें और नियम बदलते रहते हैं, और आख़िरी फ़ैसला सरकारी विभाग करता है। आवेदन से पहले सरकारी वेबसाइट या दफ़्तर से ज़रूर पक्का करें।",
        "get_at": "कहां मिलेगा:",
        "other_state": "अभी इस ऐप में राज्य की अपनी योजनाएं सिर्फ़ महाराष्ट्र की हैं। आपको पूरे भारत की योजनाएं दिख रही हैं। अपने राज्य की योजनाओं के लिए नीचे myScheme देखें।",
        "listen": "सुनें",
        "print": "🖨️ प्रिंट करें / PDF सेव करें",
        "none_title": "आपके जवाबों से अभी कोई योजना पक्की नहीं हुई",
        "none_help": "\"पता नहीं\" वाले सवालों का जवाब दें, या अपने जवाब बदलकर फिर देखें। नीचे सरकार की पूरी सूची का लिंक भी है।",
        "edit": "✏️ जवाब बदलें",
        "why": "क्यों मिल सकती है:", "docs": "कागज़:", "apply": "आवेदन करें →",
        "opens": "सरकारी वेबसाइट खुलेगी:", "checked": "जानकारी जांची गई:",
        "maybe": "शायद ये भी मिल सकती हैं", "tell": "बताइए:",
        "docs_title": "📋 ये कागज़ तैयार रखें", "docs_help": "जो कागज़ आपके पास है, उस पर ✓ लगाएं।",
        "for1": "1 योजना के लिए", "forN": "{} योजनाओं के लिए", "ready": "{} / {} तैयार",
        "places_title": "📍 पास में कहां जाएं", "places_help": "बटन दबाएं, Google Maps पर आपके पास की जगहें खुलेंगी।",
        "terms": "ℹ️ इन शब्दों का मतलब",
    },
    "en": {
        "warning": "Never pay an agent or middleman to get a scheme. Applying is free, or a small fixed fee at a CSC centre.",
        "found": "schemes whose conditions you seem to meet",
        "confirm": "Amounts, dates and rules change, and the government department makes the final decision. Always confirm on the official website or at the office before applying.",
        "get_at": "Where to get it:",
        "other_state": "So far, the only state-specific schemes in this app are Maharashtra's. You are seeing all-India schemes. For your own state's schemes, see myScheme below.",
        "listen": "Listen",
        "print": "🖨️ Print / save as PDF",
        "none_title": "No scheme matched your answers yet",
        "none_help": "Answer the \"Don't know\" questions, or change your answers and try again. The government's full list is linked below.",
        "edit": "✏️ Change answers",
        "why": "Why it may match:", "docs": "Documents:", "apply": "Apply →",
        "opens": "Opens the official website:", "checked": "Information checked:",
        "maybe": "You might also get these", "tell": "Tell us:",
        "docs_title": "📋 Keep these documents ready", "docs_help": "Tick the ones you already have.",
        "for1": "for 1 scheme", "forN": "for {} schemes", "ready": "{} of {} ready",
        "places_title": "📍 Where to go near you", "places_help": "Tap a button to see these places near you on Google Maps.",
        "terms": "ℹ️ What these words mean",
    },
    "mr": {
        "warning": "योजना मिळवून देण्याच्या नावाखाली कोणत्याही एजंट किंवा दलालाला पैसे देऊ नका. अर्ज मोफत आहे, किंवा CSC वर अल्प ठरलेले शुल्क लागते.",
        "found": "योजना ज्यांच्या अटी तुम्ही पूर्ण करता असे दिसते",
        "confirm": "रक्कम, तारखा आणि नियम बदलत असतात, आणि अंतिम निर्णय सरकारी विभाग घेतो. अर्ज करण्यापूर्वी अधिकृत संकेतस्थळावर किंवा कार्यालयात नक्की खात्री करा.",
        "get_at": "कुठे मिळेल:",
        "other_state": "सध्या या ॲपमध्ये राज्याच्या स्वतःच्या योजना फक्त महाराष्ट्राच्या आहेत. तुम्हाला संपूर्ण भारताच्या योजना दिसत आहेत. तुमच्या राज्याच्या योजनांसाठी खाली myScheme पहा.",
        "listen": "ऐका",
        "print": "🖨️ प्रिंट करा / PDF सेव्ह करा",
        "none_title": "तुमच्या उत्तरांवरून अजून कोणतीही योजना जुळली नाही",
        "none_help": "\"माहीत नाही\" असलेल्या प्रश्नांची उत्तरे द्या, किंवा उत्तरे बदलून पुन्हा पहा. खाली सरकारच्या पूर्ण यादीची लिंक आहे.",
        "edit": "✏️ उत्तरे बदला",
        "why": "का मिळू शकते:", "docs": "कागदपत्रे:", "apply": "अर्ज करा →",
        "opens": "अधिकृत संकेतस्थळ उघडेल:", "checked": "माहिती तपासली:",
        "maybe": "कदाचित याही मिळू शकतील", "tell": "सांगा:",
        "docs_title": "📋 ही कागदपत्रे तयार ठेवा", "docs_help": "जी कागदपत्रे तुमच्याकडे आहेत त्यावर ✓ करा.",
        "for1": "1 योजनेसाठी", "forN": "{} योजनांसाठी", "ready": "{} / {} तयार",
        "places_title": "📍 जवळ कुठे जावे", "places_help": "बटण दाबा, Google Maps वर तुमच्या जवळची ठिकाणे दिसतील.",
        "terms": "ℹ️ या शब्दांचा अर्थ",
    },
}

MONTHS = {
    "hi": ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "mr": ["जानेवारी", "फेब्रुवारी", "मार्च", "एप्रिल", "मे", "जून", "जुलै", "ऑगस्ट", "सप्टेंबर", "ऑक्टोबर", "नोव्हेंबर", "डिसेंबर"],
}


def month_year(iso_date, lang):
    """'2026-12-18', 'hi' -> 'दिसंबर 2026'"""
    if not iso_date:
        return ""
    year, month = iso_date[:4], int(iso_date[5:7])
    return f"{MONTHS[lang][month - 1]} {year}"


# ---------- Plain-language meanings of government words ----------
# Shown under a scheme card when its text uses one of these words.
GLOSSARY = [
    ("BPL", r"\bBPL\b", {"hi": "गरीबी रेखा से नीचे। ऐसे परिवारों के राशन कार्ड पर अंत्योदय (AAY), प्राथमिकता परिवार (PHH) या BPL लिखा होता है।",
                        "en": "Below Poverty Line. Such families' ration cards say Antyodaya (AAY), Priority Household (PHH) or BPL.",
                        "mr": "दारिद्र्यरेषेखालील. अशा कुटुंबांच्या रेशन कार्डवर अंत्योदय (AAY), प्राधान्य कुटुंब (PHH) किंवा BPL लिहिलेले असते."}),
    ("UDID", r"\bUDID\b", {"hi": "दिव्यांग लोगों का एक पहचान कार्ड, जो सभी दिव्यांग योजनाओं में काम आता है।",
                          "en": "A single ID card for people with disabilities, used for all disability schemes.",
                          "mr": "दिव्यांग व्यक्तींचे एक ओळखपत्र, जे सर्व दिव्यांग योजनांसाठी चालते."}),
    ("Ayushman / PM-JAY", r"PM-JAY|आयुष्मान|Ayushman", {"hi": "सरकारी स्वास्थ्य बीमा: अस्पताल में ₹5 लाख तक का मुफ़्त इलाज।",
                          "en": "Government health insurance: free hospital treatment up to ₹5 lakh.",
                          "mr": "सरकारी आरोग्य विमा: रुग्णालयात ₹5 लाखांपर्यंत मोफत उपचार."}),
    ("ESIC", r"\bESIC\b", {"hi": "कर्मचारियों का सरकारी बीमा, जिससे ESIC अस्पताल में मुफ़्त इलाज मिलता है।",
                          "en": "Government insurance for employees, giving free treatment at ESIC hospitals.",
                          "mr": "कर्मचाऱ्यांचा सरकारी विमा, ज्यामुळे ESIC रुग्णालयात मोफत उपचार मिळतात."}),
    ("NCMC", r"\bNCMC\b", {"hi": "बस और मेट्रो के लिए एक स्मार्ट कार्ड। ST बस में छूट के लिए अब ज़रूरी है।",
                          "en": "A smart card for bus and metro travel. Now needed for ST bus concessions.",
                          "mr": "बस व मेट्रोसाठी स्मार्ट कार्ड. एसटी सवलतीसाठी आता आवश्यक."}),
    ("MCP card", r"\bMCP\b", {"hi": "जच्चा-बच्चा कार्ड, जो गर्भावस्था में आंगनवाड़ी या अस्पताल से मिलता है।",
                             "en": "Mother and child card, given by the anganwadi or hospital during pregnancy.",
                             "mr": "माता-बाल कार्ड, जे गर्भावस्थेत अंगणवाडी किंवा रुग्णालयातून मिळते."}),
    ("UAN / PF", r"\bUAN\b|\bEPF|\bPF\b", {"hi": "नौकरी वालों का भविष्य निधि (PF) नंबर। आपकी कंपनी से मिलता है।",
                          "en": "Your Provident Fund (PF) number as an employee. Your employer gives it.",
                          "mr": "नोकरदारांचा भविष्य निर्वाह निधी (PF) क्रमांक. तुमच्या कंपनीकडून मिळतो."}),
    ("7/12", r"7/12", {"hi": "महाराष्ट्र में ज़मीन का रिकॉर्ड (सातबारा उतारा)। तलाठी या ऑनलाइन से मिलता है।",
                      "en": "Maharashtra's land record (satbara utara). Get it from the talathi or online.",
                      "mr": "जमिनीचा सातबारा उतारा. तलाठी कार्यालय किंवा ऑनलाइन मिळतो."}),
    ("CSC", r"\bCSC\b", {"hi": "जन सेवा केंद्र: पास की दुकान जहां सरकारी फ़ॉर्म भरने में मदद मिलती है।",
                        "en": "Common Service Centre: a nearby centre that helps you fill government forms.",
                        "mr": "आपले सरकार / CSC केंद्र: जवळचे केंद्र जिथे सरकारी अर्ज भरायला मदत मिळते."}),
    ("SC / ST / OBC", r"\bSC\b|\bOBC\b|SC/ST|SC / ST", {"hi": "अनुसूचित जाति, अनुसूचित जनजाति और अन्य पिछड़ा वर्ग। इसके लिए जाति प्रमाण पत्र लगता है।",
                          "en": "Scheduled Castes, Scheduled Tribes and Other Backward Classes. A caste certificate is needed.",
                          "mr": "अनुसूचित जाती, अनुसूचित जमाती व इतर मागास वर्ग. यासाठी जातीचा दाखला लागतो."}),
    ("EWS / SEBC", r"\bEWS\b|\bSEBC\b", {"hi": "आर्थिक रूप से कमज़ोर वर्ग (EWS) और सामाजिक व शैक्षिक रूप से पिछड़ा वर्ग (SEBC)।",
                          "en": "Economically Weaker Sections (EWS) and Socially and Educationally Backward Classes (SEBC).",
                          "mr": "आर्थिकदृष्ट्या दुर्बल घटक (EWS) आणि सामाजिक व शैक्षणिक मागास वर्ग (SEBC)."}),
    ("Domicile", r"[Dd]omicile|अधिवास", {"hi": "प्रमाण पत्र कि आप इस राज्य में रहते हैं। तहसील या ऑनलाइन बनता है।",
                          "en": "A certificate that you live in this state. Made at the tahsil office or online.",
                          "mr": "तुम्ही या राज्यात राहता याचा दाखला. तहसील कार्यालय किंवा ऑनलाइन मिळतो."}),
    ("Aadhaar-linked", r"[Aa]adhaar-linked|आधार से जुड़ा|आधार-लिंक", {"hi": "बैंक खाता या मोबाइल जो आपके आधार से जुड़ा हो, ताकि पैसा सीधे खाते में आए।",
                          "en": "A bank account or mobile number joined to your Aadhaar, so money comes straight to your account.",
                          "mr": "तुमच्या आधारशी जोडलेले बँक खाते किंवा मोबाईल, म्हणजे पैसे थेट खात्यात येतात."}),
]


def glossary_for(scheme, lang):
    """The government words used in one scheme's text, with their meanings in this language."""
    import re
    text = " ".join(str(scheme[f"{field}_{l}"] or "") for field in ("name", "benefit", "documents")
                    for l in ("en", lang))
    return [{"term": term, "meaning": meanings[lang]}
            for term, pattern, meanings in GLOSSARY if re.search(pattern, text)]


# ---------- Everyday words for the "All schemes" search ----------
# People search with ordinary words ("help for students", "इलाज", "घर"), not scheme names.
# Each category gets the words people use for it, in 3 languages.
SEARCH_WORDS = {
    "farming": "farmer farmers farm farming crop crops kisan kheti agriculture tractor seeds land "
               "किसान खेती फसल खेत बीज ज़मीन जमीन शेतकरी शेती पीक बियाणे जमीन",
    "health": "health medical medicine treatment hospital doctor operation illness sick ilaj "
              "इलाज अस्पताल दवा डॉक्टर बीमारी स्वास्थ्य ऑपरेशन उपचार रुग्णालय औषध आजार आरोग्य",
    "women": "woman women girl girls daughter mother pregnant pregnancy child children baby widow "
             "महिला औरत बेटी लड़की मां गर्भवती बच्चा बच्चे विधवा स्त्री मुलगी आई मूल मुले गरोदर",
    "pension": "pension old elderly senior aged retirement insurance accident death widow disabled "
               "पेंशन बुज़ुर्ग बुजुर्ग बूढ़े वृद्ध बीमा दुर्घटना मृत्यु पेन्शन ज्येष्ठ म्हातारे विमा अपघात",
    "work": "job jobs work employment business loan shop start money rozgar naukri skill training "
            "नौकरी रोज़गार रोजगार काम धंधा व्यापार लोन कर्ज दुकान प्रशिक्षण नोकरी व्यवसाय कर्ज",
    "education": "student students study studies college school scholarship fees education hostel padhai "
                 "पढ़ाई छात्र छात्रवृत्ति कॉलेज स्कूल फ़ीस फीस शिक्षा विद्यार्थी शिष्यवृत्ती शाळा शिक्षण वसतिगृह",
    "home": "house home housing gas cylinder lpg electricity solar toilet ghar makan "
            "घर मकान गैस सिलेंडर बिजली सोलर शौचालय घरकुल वीज",
}


def search_text(scheme):
    """Everything the search box looks through for one scheme, in lower case."""
    parts = [scheme[f"{field}_{lang}"] or "" for field in ("name", "benefit", "documents") for lang in ("en", "hi", "mr")]
    parts.append(SEARCH_WORDS.get(scheme["category"], ""))
    for code in (scheme["occupation"] or "").split(","):
        if code in OCCUPATION_NAMES:
            parts.extend(OCCUPATION_NAMES[code].values())
    return " ".join(parts).lower()


# ---------- Who can apply, in plain words (shown on every scheme card) ----------
CRITERIA_TEXT = {
    "age_range": {"hi": "उम्र {} से {} साल", "en": "Age {} to {}", "mr": "वय {} ते {} वर्षे"},
    "age_min":   {"hi": "उम्र {} साल या ज़्यादा", "en": "Age {} or more", "mr": "वय {} किंवा जास्त"},
    "age_max":   {"hi": "उम्र {} साल तक", "en": "Age up to {}", "mr": "वय {} पर्यंत"},
    "women":     {"hi": "केवल महिलाएं", "en": "Women only", "mr": "फक्त महिला"},
    "work":      {"hi": "काम: {}", "en": "Work: {}", "mr": "काम: {}"},
    "income":    {"hi": "परिवार की कमाई ₹{} महीना तक", "en": "Family income up to ₹{} a month", "mr": "कुटुंबाचे उत्पन्न दरमहा ₹{} पर्यंत"},
    "state":     {"hi": "केवल {} के निवासी", "en": "Residents of {} only", "mr": "फक्त {} चे रहिवासी"},
    "bpl":       {"hi": "गरीब परिवार का राशन कार्ड (BPL / AAY / PHH)", "en": "Poor-family ration card (BPL / AAY / PHH)",
                  "mr": "गरीब कुटुंबाचे रेशन कार्ड (BPL / AAY / PHH)"},
    "no_pucca_house": {"hi": "पक्का घर न हो", "en": "No pucca house", "mr": "पक्के घर नसावे"},
    "reserved_category": {"hi": "SC / ST / OBC", "en": "SC / ST / OBC", "mr": "SC / ST / OBC"},
    "caste":     {"hi": "केवल {}", "en": "{} only", "mr": "फक्त {}"},
    "pregnant":  {"hi": "गर्भवती महिला", "en": "Pregnant women", "mr": "गर्भवती महिला"},
    "girl_child": {"hi": "10 साल से छोटी बेटी", "en": "Daughter under 10", "mr": "10 वर्षांखालील मुलगी"},
    "widow":     {"hi": "विधवा महिला", "en": "Widows", "mr": "विधवा महिला"},
    "disability": {"hi": "दिव्यांग व्यक्ति", "en": "People with a disability", "mr": "दिव्यांग व्यक्ती"},
    "no_taxpayers": {"hi": "इनकम टैक्स भरने वाले नहीं", "en": "Not for income-tax payers", "mr": "आयकर भरणाऱ्यांसाठी नाही"},
    "land_own":  {"hi": "परिवार के नाम खेती की ज़मीन", "en": "Farmland in the family's name", "mr": "कुटुंबाच्या नावावर शेतजमीन"},
    "land_small": {"hi": "खेती की ज़मीन 2 हेक्टेयर (5 एकड़) तक", "en": "Farmland up to 2 hectares (5 acres)", "mr": "शेतजमीन 2 हेक्टर (5 एकर) पर्यंत"},
    "disability_pct": {"hi": "दिव्यांगता कम से कम {}%", "en": "Disability of at least {}%", "mr": "दिव्यांगता किमान {}%"},
    "anyone":    {"hi": "कोई भी भारतीय नागरिक", "en": "Any Indian citizen", "mr": "कोणताही भारतीय नागरिक"},
}


def key_criteria(scheme, lang):
    """The main conditions of a scheme as short phrases, e.g. ["Age 18 to 40", "Women only"]."""
    s = dict(scheme)
    out = []
    low, high = s.get("min_age"), s.get("max_age")
    if low is not None and high is not None:
        out.append(CRITERIA_TEXT["age_range"][lang].format(low, high))
    elif low is not None:
        out.append(CRITERIA_TEXT["age_min"][lang].format(low))
    elif high is not None:
        out.append(CRITERIA_TEXT["age_max"][lang].format(high))
    if s.get("gender") == "f" and not s.get("needs_pregnant") and not s.get("needs_widow"):
        out.append(CRITERIA_TEXT["women"][lang])
    if s.get("occupation"):
        names = [OCCUPATION_NAMES.get(o, {}).get(lang, o) for o in s["occupation"].split(",")]
        out.append(CRITERIA_TEXT["work"][lang].format(", ".join(names)))
    if s.get("max_monthly_income") is not None:
        out.append(CRITERIA_TEXT["income"][lang].format(f"{s['max_monthly_income']:,}"))
    if s.get("state"):
        from states import state_name
        out.append(CRITERIA_TEXT["state"][lang].format(state_name(s["state"], lang)))
    for flag in ["bpl", "no_pucca_house", "pregnant", "girl_child", "widow", "disability"]:
        if s.get("needs_" + flag):
            out.append(CRITERIA_TEXT[flag][lang])
    if s.get("land_rule") == "own":
        out.append(CRITERIA_TEXT["land_own"][lang])
    elif s.get("land_rule") == "small":
        out.append(CRITERIA_TEXT["land_small"][lang])
    if s.get("min_disability_percent"):
        out.append(CRITERIA_TEXT["disability_pct"][lang].format(s["min_disability_percent"]))
    if s.get("caste_groups"):
        out.append(CRITERIA_TEXT["caste"][lang].format(s["caste_groups"].replace(",", " / ")))
    elif s.get("needs_reserved_category"):
        out.append(CRITERIA_TEXT["reserved_category"][lang])
    if s.get("no_taxpayers"):
        out.append(CRITERIA_TEXT["no_taxpayers"][lang])
    return out or [CRITERIA_TEXT["anyone"][lang]]


# ---------- Is the link a real application page, or only official information? ----------
# These sites explain the scheme, but people apply somewhere else (bank, post office, gram panchayat, office).
INFO_SITES = {
    "myscheme.gov.in", "nrega.dord.gov.in", "sjsa.maharashtra.gov.in", "womenchild.maharashtra.gov.in",
    "msrtc.maharashtra.gov.in", "nhm.gov.in", "indiapost.gov.in", "jansuraksha.gov.in", "nsap.nic.in",
    "nfsa.gov.in", "pmjdy.gov.in", "indiaculture.gov.in", "transport.maharashtra.gov.in",
    "mahakamgar.maharashtra.gov.in", "fisheries.maharashtra.gov.in", "socialjustice.gov.in",
    "epfindia.gov.in", "esic.gov.in", "nfdb.gov.in", "mahasanskruti.org", "soilhealth.dac.gov.in",
    "umed.in", "pmmsy.dof.gov.in",
}

LINK_TEXT = {
    "apply": {"hi": "ऑनलाइन आवेदन →", "en": "Apply online →", "mr": "ऑनलाइन अर्ज →"},
    "info":  {"hi": "सरकारी जानकारी देखें →", "en": "Official information →", "mr": "अधिकृत माहिती पहा →"},
    "info_note": {"hi": "आवेदन ऊपर बताई जगह पर करें", "en": "Apply at the place shown above",
                  "mr": "अर्ज वर दिलेल्या ठिकाणी करा"},
    "apply_at": {"hi": "आवेदन यहां करें", "en": "Apply at", "mr": "अर्ज येथे करा"},
    "criteria": {"hi": "कौन आवेदन कर सकता है", "en": "Who can apply", "mr": "कोण अर्ज करू शकतो"},
    "more":     {"hi": "पूरी जानकारी", "en": "Full details", "mr": "पूर्ण माहिती"},
}


def link_kind(link):
    """'info' if the website only explains the scheme, else 'apply'."""
    from urllib.parse import urlparse
    host = urlparse(link or "").netloc.lower().removeprefix("www.")
    return "info" if host in INFO_SITES else "apply"
