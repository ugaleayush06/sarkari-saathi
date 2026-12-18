from database import get_connection

# Yes/no rules: database column -> (person's detail, reason shown to the user)
YES_NO_RULES = {
    "needs_bpl": ("bpl", "you have a BPL / ration card"),
    "needs_no_pucca_house": ("no_pucca_house", "you don't have a pucca house"),
    "needs_reserved_category": ("reserved_category", "you belong to SC / ST / OBC"),
    "needs_pregnant": ("pregnant", "you are pregnant"),
    "needs_girl_child": ("girl_child", "you have a daughter under 10"),
    "needs_widow": ("widow", "you are a widow"),
    "needs_disability": ("disability", "you have a disability"),
}


def check_scheme(scheme, person):
    """Check one scheme against one person.

    Returns (status, reasons, missing):
      status  = "yes" (eligible), "no" (not eligible) or "maybe" (need more details)
      reasons = why the person qualifies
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
            reasons.append("you live in Maharashtra")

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
            reasons.append(f"you are {age} years old")

    # 3. Gender
    if scheme["gender"]:
        gender = person.get("gender")
        if gender is None:
            missing.append("gender")
        elif gender != scheme["gender"]:
            return "no", [], []
        else:
            reasons.append("you are a woman")

    # 4. Occupation (a scheme can allow several, e.g. "labour,vendor,artisan")
    if scheme["occupation"]:
        allowed = scheme["occupation"].split(",")
        occupation = person.get("occupation")
        if occupation is None:
            missing.append("occupation")
        elif occupation not in allowed:
            return "no", [], []
        else:
            reasons.append(f"you work as a {occupation}")

    # 5. Income limit
    if scheme["max_monthly_income"] is not None:
        income = person.get("monthly_income")
        if income is None:
            missing.append("monthly_income")
        elif income > scheme["max_monthly_income"]:
            return "no", [], []
        else:
            reasons.append(f"your family earns ₹{income:,} a month, within the limit")

    # 6. Yes/no rules (BPL, pregnant, widow, ...)
    for column, (detail, reason) in YES_NO_RULES.items():
        if scheme[column] == 1:
            value = person.get(detail)
            if value is None and detail == "pregnant" and person.get("gender") == "m":
                value = False   # no need to ask a man if he is pregnant
            if value is None:
                missing.append(detail)
            elif value is False:
                return "no", [], []
            else:
                reasons.append(reason)

    # 7. Income tax payers are excluded from some schemes.
    #    If we don't know, we assume the person does not pay tax (true for most of our users).
    if scheme["no_taxpayers"] == 1 and person.get("taxpayer") is True:
        return "no", [], []

    if missing:
        return "maybe", reasons, missing
    return "yes", reasons, []


def find_schemes(person):
    """Check every active scheme. Returns two lists: eligible and maybe."""
    conn = get_connection()
    schemes = conn.execute("SELECT * FROM schemes WHERE is_active = 1").fetchall()
    conn.close()

    eligible = []
    maybe = []
    for scheme in schemes:
        status, reasons, missing = check_scheme(scheme, person)
        if status == "yes":
            eligible.append({"scheme": scheme, "reasons": reasons})
        elif status == "maybe":
            maybe.append({"scheme": scheme, "reasons": reasons, "missing": missing})
    return eligible, maybe


# ---------- Test: run "python eligibility.py" ----------
if __name__ == "__main__":
    farmer = {
        "age": 30,
        "gender": "f",
        "occupation": "vendor",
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