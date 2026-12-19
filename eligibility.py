from database import get_connection
from texts import reason_text

# Yes/no rules: database column -> person's detail
YES_NO_RULES = {
    "needs_bpl": "bpl",
    "needs_no_pucca_house": "no_pucca_house",
    "needs_reserved_category": "reserved_category",
    "needs_pregnant": "pregnant",
    "needs_girl_child": "girl_child",
    "needs_widow": "widow",
    "needs_disability": "disability",
}


def check_scheme(scheme, person):
    """Check one scheme against one person.

    Returns (status, reasons, missing):
      status  = "yes" (eligible), "no" (not eligible) or "maybe" (need more details)
      reasons = why the person qualifies, as pairs like ("age", 45)
      missing = details we still need to ask the person
    """
    reasons = []
    missing = []

    # 1. State (empty = all of India)
    if scheme["state"]:
        if person.get("state") is None:
            missing.append("state")
        elif person["state"] != scheme["state"]:
            return "no", [], []
        else:
            reasons.append(("state", None))

    # 2. Age limits
    if scheme["min_age"] is not None or scheme["max_age"] is not None:
        age = person.get("age")
        if age is None:
            missing.append("age")
        else:
            if scheme["min_age"] is not None and age < scheme["min_age"]:
                return "no", [], []
            if scheme["max_age"] is not None and age > scheme["max_age"]:
                return "no", [], []
            reasons.append(("age", age))

    # 3. Gender
    if scheme["gender"]:
        gender = person.get("gender")
        if gender is None:
            missing.append("gender")
        elif gender != scheme["gender"]:
            return "no", [], []
        else:
            reasons.append(("gender", None))

    # 4. Occupation (a scheme can allow several, e.g. "labour,vendor,artisan")
    if scheme["occupation"]:
        allowed = scheme["occupation"].split(",")
        occupation = person.get("occupation")
        if occupation is None:
            missing.append("occupation")
        elif occupation not in allowed:
            return "no", [], []
        else:
            reasons.append(("occupation", occupation))

    # 5. Income limit
    if scheme["max_monthly_income"] is not None:
        income = person.get("monthly_income")
        if income is None:
            missing.append("monthly_income")
        elif income > scheme["max_monthly_income"]:
            return "no", [], []
        else:
            reasons.append(("income", income))

    # 6. Yes/no rules (BPL, pregnant, widow, ...)
    for column, detail in YES_NO_RULES.items():
        if scheme[column] == 1:
            value = person.get(detail)
            if value is None and detail == "pregnant" and person.get("gender") == "m":
                value = False   # no need to ask a man if he is pregnant
            if value is None:
                missing.append(detail)
            elif value is False:
                return "no", [], []
            else:
                reasons.append((detail, None))

    # 7. Some schemes are for one caste group only, e.g. Ramai Awas = SC (including Neo-Buddhists)
    if scheme["caste_groups"]:
        groups = scheme["caste_groups"].split(",")
        caste = person.get("caste")
        if caste:
            if caste not in groups:
                return "no", [], []
            reasons.append(("caste", caste))
        elif person.get("reserved_category") is False:
            return "no", [], []
        elif "caste" not in missing:
            missing.append("caste")

    # 8. Farmland: "own" = the family must own farmland; "small" = up to 2 hectares (about 5 acres)
    if scheme["land_rule"]:
        land = person.get("land")          # "none", "small" or "big"
        if land is None:
            missing.append("land")
        elif land == "none" or (scheme["land_rule"] == "small" and land == "big"):
            return "no", [], []
        else:
            reasons.append(("land", land))

    # 9. Disability percentage on the certificate, e.g. 80% for the central disability pension
    if scheme["min_disability_percent"]:
        level = person.get("disability_level")      # "80", "40" or "low"
        if person.get("disability") is False:
            return "no", [], []
        if level is None:
            missing.append("disability_level")
        elif level == "low" or int(level) < scheme["min_disability_percent"]:
            return "no", [], []
        else:
            reasons.append(("disability_level", level))

    # 10. Income tax payers are excluded from some schemes.
    #    If we don't know, we assume the person does not pay tax (true for most of our users).
    if scheme["no_taxpayers"] == 1 and person.get("taxpayer") is True:
        return "no", [], []

    if missing:
        return "maybe", reasons, missing
    return "yes", reasons, []


def find_schemes(person, lang="en"):
    """Check every active scheme. Returns two lists: eligible and maybe.
    lang = "en", "hi" or "mr": the language of the reasons."""
    person = dict(person)
    # A known caste group also answers the general "SC / ST / OBC?" question
    if person.get("disability_level") in ("80", "40", "low"):
        person["disability"] = True       # someone who gave a disability % has a disability
    if person.get("caste") in ("SC", "ST", "OBC"):
        person["reserved_category"] = True
    elif person.get("caste") == "GEN":
        person["reserved_category"] = False

    conn = get_connection()
    schemes = conn.execute("SELECT * FROM schemes WHERE is_active = 1").fetchall()
    conn.close()

    eligible = []
    maybe = []
    for scheme in schemes:
        status, reasons, missing = check_scheme(scheme, person)
        reasons = [reason_text(r, lang) for r in reasons]   # ("age", 45) -> "you are 45 years old"
        if status == "yes":
            eligible.append({"scheme": scheme, "reasons": reasons})
        elif status == "maybe":
            maybe.append({"scheme": scheme, "reasons": reasons, "missing": missing})
    return eligible, maybe


# ---------- Test: run "python eligibility.py" ----------
if __name__ == "__main__":
    farmer = {
        "age": 45,
        "gender": "m",
        "occupation": "farmer",
        "monthly_income": 8000,
        "state": "MH",
        "bpl": True,
    }

    eligible, maybe = find_schemes(farmer)

    print(f"ELIGIBLE ({len(eligible)}):")
    for item in eligible:
        print(" -", item["scheme"]["name_en"], "| because", ", ".join(item["reasons"]))

    print(f"\nMAYBE, need more details ({len(maybe)}):")
    for item in maybe:
        print(" -", item["scheme"]["name_en"], "| need:", ", ".join(item["missing"]))
