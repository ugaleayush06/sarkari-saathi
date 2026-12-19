"""What the app handles, field by field, for the privacy page.

Each row: what it is, why, where it is processed, and whether / how long it is kept.
Every text is in Hindi, English and Marathi. Keep this in step with database.py and app.py.
"""

CONTACT_URL = "https://github.com/ugaleayush06/sarkari-saathi/issues"


def row(what, why, where, kept):
    return {"what": what, "why": why, "where": where, "kept": kept}


PRIVACY_ROWS = [
    row({"hi": "आपकी आवाज़", "en": "Your voice (audio)", "mr": "तुमचा आवाज"},
        {"hi": "बोली को अक्षरों में बदलना", "en": "To turn speech into text", "mr": "बोलणे अक्षरांत बदलण्यासाठी"},
        {"hi": "आपका ब्राउज़र और उसकी सेवा (Chrome में Google)", "en": "Your browser and its service (Google, in Chrome)",
         "mr": "तुमचा ब्राउझर आणि त्याची सेवा (Chrome मध्ये Google)"},
        {"hi": "हमारे सर्वर पर कभी नहीं आती", "en": "Never reaches our server", "mr": "आमच्या सर्व्हरवर कधीच येत नाही"}),
    row({"hi": "बोला या लिखा हुआ वाक्य", "en": "The sentence you said or typed", "mr": "म्हटलेले किंवा लिहिलेले वाक्य"},
        {"hi": "योजनाएं ढूंढना, और ऐप की समझ सुधारना", "en": "To find schemes, and to improve how the app understands people",
         "mr": "योजना शोधणे, आणि ॲपची समज सुधारणे"},
        {"hi": "हमारा सर्वर; AI चालू हो तो Google Gemini भी", "en": "Our server; also Google Gemini when AI is on",
         "mr": "आमचा सर्व्हर; AI चालू असल्यास Google Gemini सुद्धा"},
        {"hi": "हां, 90 दिन", "en": "Yes, 90 days", "mr": "हो, 90 दिवस"}),
    row({"hi": "भाषा, समझा गया काम और राज्य", "en": "Language, and the work and state we understood",
         "mr": "भाषा, समजलेले काम आणि राज्य"},
        {"hi": "कुल आंकड़े (कौन-से लोग ऐप इस्तेमाल करते हैं)", "en": "Totals (which groups use the app)",
         "mr": "एकूण आकडे (कोणते लोक ॲप वापरतात)"},
        {"hi": "हमारा सर्वर", "en": "Our server", "mr": "आमचा सर्व्हर"},
        {"hi": "हां, 90 दिन", "en": "Yes, 90 days", "mr": "हो, 90 दिवस"}),
    row({"hi": "मिली योजनाओं की संख्या और नाम", "en": "How many schemes were found, and their names",
         "mr": "मिळालेल्या योजनांची संख्या व नावे"},
        {"hi": "कौन-सी योजनाएं ज़्यादा काम आती हैं", "en": "To see which schemes help most", "mr": "कोणत्या योजना जास्त उपयोगी आहेत"},
        {"hi": "हमारा सर्वर", "en": "Our server", "mr": "आमचा सर्व्हर"},
        {"hi": "हां, 90 दिन", "en": "Yes, 90 days", "mr": "हो, 90 दिवस"}),
    row({"hi": "खोज का तरीका (आवाज़ / लिखना / फ़ॉर्म) और AI इस्तेमाल हुआ या नहीं",
         "en": "How you searched (voice / typing / form) and whether AI was used",
         "mr": "शोधाची पद्धत (आवाज / लिहिणे / फॉर्म) आणि AI वापरले का"},
        {"hi": "ऐप को बेहतर बनाना", "en": "To improve the app", "mr": "ॲप सुधारण्यासाठी"},
        {"hi": "हमारा सर्वर", "en": "Our server", "mr": "आमचा सर्व्हर"},
        {"hi": "हां, 90 दिन", "en": "Yes, 90 days", "mr": "हो, 90 दिवस"}),
    row({"hi": "फ़ॉर्म के जवाब: उम्र, लिंग, कमाई, जाति, गर्भावस्था, विधवा, दिव्यांग आदि",
         "en": "Form answers: age, gender, income, caste, pregnancy, widowhood, disability etc.",
         "mr": "फॉर्मची उत्तरे: वय, लिंग, उत्पन्न, जात, गर्भावस्था, विधवा, दिव्यांग इ."},
        {"hi": "सिर्फ़ उसी समय योजनाएं जांचने के लिए", "en": "Only to check schemes at that moment",
         "mr": "फक्त त्या क्षणी योजना तपासण्यासाठी"},
        {"hi": "हमारा सर्वर (किसी AI को नहीं भेजे जाते)", "en": "Our server (never sent to any AI)",
         "mr": "आमचा सर्व्हर (कोणत्याही AI ला पाठवली जात नाहीत)"},
        {"hi": "नहीं रखे जाते (सिर्फ़ काम और राज्य, ऊपर की तरह)", "en": "Not kept (only work and state, as above)",
         "mr": "ठेवली जात नाहीत (फक्त काम व राज्य, वरीलप्रमाणे)"}),
    row({"hi": "रेटिंग 😊 😐 ☹️ और टिप्पणी", "en": "Rating 😊 😐 ☹️ and comment", "mr": "रेटिंग 😊 😐 ☹️ आणि टिप्पणी"},
        {"hi": "ऐप कितना काम का है, यह जानना", "en": "To learn how useful the app is", "mr": "ॲप किती उपयोगी आहे हे जाणणे"},
        {"hi": "हमारा सर्वर", "en": "Our server", "mr": "आमचा सर्व्हर"},
        {"hi": "हां, 1 साल", "en": "Yes, 1 year", "mr": "हो, 1 वर्ष"}),
    row({"hi": "IP पता, खोला गया पेज, समय और ब्राउज़र का नाम", "en": "IP address, page opened, time and browser name",
         "mr": "IP पत्ता, उघडलेले पान, वेळ आणि ब्राउझरचे नाव"},
        {"hi": "वेबसाइट चलाना और गड़बड़ी ढूंढना", "en": "To run the website and find errors", "mr": "वेबसाइट चालवणे आणि त्रुटी शोधणे"},
        {"hi": "होस्टिंग कंपनी PythonAnywhere के सर्वर लॉग", "en": "Server logs of the hosting company, PythonAnywhere",
         "mr": "होस्टिंग कंपनी PythonAnywhere चे सर्व्हर लॉग"},
        {"hi": "हां, कुछ समय, PythonAnywhere के नियमों के अनुसार; हम इन्हें खोज से नहीं जोड़ते",
         "en": "Yes, for a limited time under PythonAnywhere's rules; we don't link them to searches",
         "mr": "हो, काही काळ, PythonAnywhere च्या नियमांनुसार; आम्ही ते शोधांशी जोडत नाही"}),
    row({"hi": "चुनी हुई भाषा, चेकलिस्ट के ✓", "en": "Chosen language, checklist ticks", "mr": "निवडलेली भाषा, यादीतील ✓"},
        {"hi": "अगली बार याद रखना", "en": "To remember them next time", "mr": "पुढच्या वेळी लक्षात ठेवण्यासाठी"},
        {"hi": "सिर्फ़ आपका फ़ोन", "en": "Only your phone", "mr": "फक्त तुमचा फोन"},
        {"hi": "जब तक आप ब्राउज़र डेटा साफ़ न करें", "en": "Until you clear the browser's data", "mr": "ब्राउझर डेटा साफ करेपर्यंत"}),
]

HEADINGS = {
    "what": {"hi": "जानकारी", "en": "Information", "mr": "माहिती"},
    "why": {"hi": "किसलिए", "en": "Why", "mr": "कशासाठी"},
    "where": {"hi": "कहां प्रोसेस होती है", "en": "Where it is processed", "mr": "कुठे प्रक्रिया होते"},
    "kept": {"hi": "रखी जाती है? कितने समय?", "en": "Kept? How long?", "mr": "ठेवली जाते? किती काळ?"},
}
