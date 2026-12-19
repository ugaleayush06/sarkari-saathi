"""Tests for eligibility.py: does each person get the right schemes?"""
from eligibility import find_schemes


def names(person):
    eligible, _maybe = find_schemes(person, "en")
    return {item["scheme"]["name_en"] for item in eligible}


def maybe_names(person):
    _eligible, maybe = find_schemes(person, "en")
    return {item["scheme"]["name_en"] for item in maybe}


def test_farmer_gets_farmer_schemes():
    found = names({"age": 45, "gender": "m", "occupation": "farmer", "state": "MH", "taxpayer": False, "land": "small"})
    assert "PM-KISAN" in found
    assert "Kisan Credit Card" in found
    assert "Namo Shetkari Mahasanman Nidhi" in found


def test_student_does_not_get_farmer_schemes():
    found = names({"age": 20, "gender": "f", "occupation": "student", "state": "MH"})
    assert "PM-KISAN" not in found


def test_age_limits():
    # Atal Pension Yojana is for people aged 18 to 40
    assert "Atal Pension Yojana" in names({"age": 30, "state": "MH"})
    assert "Atal Pension Yojana" not in names({"age": 55, "state": "MH"})


def test_maharashtra_schemes_only_in_maharashtra():
    person = {"age": 45, "gender": "m", "occupation": "farmer", "taxpayer": False, "land": "small"}
    assert "Namo Shetkari Mahasanman Nidhi" in names({**person, "state": "MH"})
    assert "Namo Shetkari Mahasanman Nidhi" not in names({**person, "state": "OTHER"})


def test_women_only_scheme():
    assert "Mahila Sanman Yojana (half-price ST bus)" in names({"gender": "f", "state": "MH"})
    assert "Mahila Sanman Yojana (half-price ST bus)" not in names({"gender": "m", "state": "MH"})


def test_income_limit():
    # Shravanbal pension: age 65+, family income up to ₹1,750 a month
    assert "Shravanbal Seva Rajya Nivruttivetan Yojana" in names({"age": 70, "monthly_income": 1000, "state": "MH"})
    assert "Shravanbal Seva Rajya Nivruttivetan Yojana" not in names({"age": 70, "monthly_income": 20000, "state": "MH"})


def test_unknown_detail_gives_maybe_not_no():
    # Without the age we can't be sure about the pension, so it should be "maybe"
    assert "Shravanbal Seva Rajya Nivruttivetan Yojana" in maybe_names({"monthly_income": 1000, "state": "MH"})


def test_widow_pension_needs_widow():
    person = {"age": 50, "gender": "f", "bpl": True, "state": "MH"}
    assert "Widow Pension (IGNWPS)" in names({**person, "widow": True})
    assert "Widow Pension (IGNWPS)" not in names({**person, "widow": False})


def test_new_kinds_of_work():
    assert "PM Matsya Sampada Yojana (fisheries)" in names({"age": 40, "occupation": "fisher", "state": "MH"})
    assert "NAMASTE (sanitation workers & waste pickers)" in names({"age": 38, "occupation": "sanitation"})
    assert "Kisan Credit Card" in names({"age": 35, "occupation": "livestock", "state": "MH"})


def test_reasons_are_in_the_chosen_language():
    eligible, _ = find_schemes({"age": 45, "occupation": "farmer", "state": "MH", "taxpayer": False, "land": "small"}, "hi")
    kisan = next(item for item in eligible if item["scheme"]["name_en"] == "PM-KISAN")
    assert any("किसान" in reason for reason in kisan["reasons"])


# ---------- Caste groups (second usability audit) ----------
RAMAI = "Ramai Awas Gharkul Yojana"
POOR_HOMELESS = {"age": 35, "gender": "m", "state": "MH", "no_pucca_house": True, "bpl": True, "monthly_income": 5000}


def test_sc_only_scheme_is_for_sc():
    assert RAMAI in names({**POOR_HOMELESS, "caste": "SC"})


def test_obc_and_st_do_not_get_sc_only_scheme():
    assert RAMAI not in names({**POOR_HOMELESS, "caste": "OBC"})
    assert RAMAI not in names({**POOR_HOMELESS, "caste": "ST"})
    assert RAMAI not in maybe_names({**POOR_HOMELESS, "caste": "OBC"})


def test_general_category_gets_no_reserved_schemes():
    assert RAMAI not in names({**POOR_HOMELESS, "caste": "GEN"})
    assert RAMAI not in maybe_names({**POOR_HOMELESS, "caste": "GEN"})


def test_unknown_caste_is_asked_not_guessed():
    assert RAMAI in maybe_names(POOR_HOMELESS)
    # Saying only "SC / ST / OBC: yes" is not enough for an SC-only scheme: the app asks which group
    assert RAMAI in maybe_names({**POOR_HOMELESS, "reserved_category": True})


def test_transgender_person_gets_general_schemes():
    found = names({"age": 30, "gender": "t", "state": "MH"})
    assert "Atal Pension Yojana" in found
    assert "Mahila Sanman Yojana (half-price ST bus)" not in found


# ---------- Land and disability % (difficulties review) ----------
FARMER = {"age": 45, "gender": "m", "occupation": "farmer", "state": "MH", "taxpayer": False}


def test_landless_farmer_does_not_get_pm_kisan():
    assert "PM-KISAN" not in names({**FARMER, "land": "none"})
    assert "Kisan Credit Card" in names({**FARMER, "land": "none"})     # tenant farmers can get KCC


def test_unknown_land_is_asked():
    assert "PM-KISAN" in maybe_names(FARMER)


def test_farmer_pension_only_up_to_2_hectares():
    assert "PM Kisan Maandhan (farmer pension)" in names({**FARMER, "age": 30, "land": "small"})
    assert "PM Kisan Maandhan (farmer pension)" not in names({**FARMER, "age": 30, "land": "big"})
    assert "PM-KISAN" in names({**FARMER, "land": "big"})


def test_disability_pension_needs_80_percent():
    poor = {"age": 30, "state": "MH", "bpl": True, "disability": True, "monthly_income": 3000}
    assert "Disability Pension (IGNDPS)" in names({**poor, "disability_level": "80"})
    assert "Disability Pension (IGNDPS)" not in names({**poor, "disability_level": "40"})
    assert "ADIP (free aids and appliances)" in names({**poor, "disability_level": "40"})
    assert "Disability Pension (IGNDPS)" in maybe_names(poor)
