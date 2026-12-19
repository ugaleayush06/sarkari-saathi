"""Tests for understand.py: turning a sentence into a person's details (without AI)."""
import pytest

from understand import understand


@pytest.mark.parametrize("sentence, age", [
    ("मैं 45 साल का किसान हूं", 45),
    ("मी ३८ वर्षांचा शेतकरी आहे", 38),          # Devanagari digits
    ("I am 67 years old", 67),
    ("main 30 saal ki hu", 30),                  # Hinglish
])
def test_age(sentence, age):
    assert understand(sentence)["age"] == age


def test_child_age_is_not_the_persons_age():
    person = understand("मेरी 3 साल की बेटी है")
    assert person.get("age") != 3


@pytest.mark.parametrize("sentence, gender", [
    ("मैं विधवा हूं", "f"),
    ("मैं खेती करती हूं", "f"),
    ("मैं खेती करता हूं", "m"),
    ("मी 30 वर्षांची आहे", "f"),
    ("main 30 saal ka hu", "m"),
])
def test_gender(sentence, gender):
    assert understand(sentence)["gender"] == gender


@pytest.mark.parametrize("sentence, occupation", [
    ("मैं 45 साल का किसान हूं", "farmer"),
    ("मैं सब्ज़ी का ठेला लगाता हूं", "vendor"),
    ("मैं दर्जी हूं", "artisan"),
    ("I am a college student", "student"),
    ("मैं मज़दूर हूं", "labour"),
    ("मैं मछुआरा हूं", "fisher"),
    ("मेरे पास 5 भैंस हैं, दूध बेचता हूं", "livestock"),
    ("मी रिक्षा चालक आहे", "driver"),
    ("I do Zomato delivery", "gig"),
    ("मैं घरों में काम करती हूं, कामवाली", "domestic"),
    ("मैं सफाई कर्मचारी हूं", "sanitation"),
    ("मैं कंपनी में नौकरी करता हूं", "salaried"),
    ("मी शाहीर आहे", "artist"),
    ("मैं बेरोज़गार हूं", "unemployed"),
])
def test_occupation(sentence, occupation):
    assert understand(sentence)["occupation"] == occupation


def test_specific_work_beats_general_words():
    # "रिक्शा ड्राइवर" must be a driver, not a labourer
    assert understand("मैं रिक्शा ड्राइवर हूं")["occupation"] == "driver"
    # "नौकरी नहीं" means unemployed, even though it contains "नौकरी" (job)
    assert understand("मुझे नौकरी नहीं मिली")["occupation"] == "unemployed"
    # a farmer who also has cows stays a farmer
    assert understand("मैं किसान हूं, 2 गाय हैं")["occupation"] == "farmer"


@pytest.mark.parametrize("sentence, income", [
    ("मेरी आय 8000 रुपये महीना है", 8000),
    ("income 1.5 lakh per year", 12500),
    ("10 hazar mahina", 10000),
])
def test_income(sentence, income):
    assert understand(sentence)["monthly_income"] == income


def test_flags():
    person = understand("मैं विधवा हूं, गरीब हूं, कच्चा घर है")
    assert person["widow"] is True
    assert person["bpl"] is True
    assert person["no_pucca_house"] is True


def test_maharashtra_city_means_maharashtra():
    assert understand("I live in Pune")["state"] == "MH"


def test_empty_sentence_gives_empty_details():
    assert understand("") == {}


def test_caste_groups_are_understood():
    assert understand("मैं अनुसूचित जाति से हूं")["caste"] == "SC"
    assert understand("मी नवबौद्ध आहे")["caste"] == "SC"
    assert understand("मैं आदिवासी किसान हूं")["caste"] == "ST"
    assert understand("I am OBC")["caste"] == "OBC"


def test_st_bus_is_not_a_caste():
    person = understand("मैं एसटी बस से जाता हूं, 70 साल")
    assert "caste" not in person and "reserved_category" not in person


def test_land_is_understood():
    assert understand("मैं किसान हूं, 2 एकड़ ज़मीन है")["land"] == "small"
    assert understand("मी शेतकरी आहे, 10 हेक्टर जमीन")["land"] == "big"
    assert understand("मैं बटाई पर खेती करता हूं")["land"] == "none"
    assert understand("मेरी 3 एकड जमीन है और कमाई 8000")["monthly_income"] == 8000


def test_disability_percent_is_understood():
    assert understand("मैं 80% दिव्यांग हूं")["disability_level"] == "80"
    person = understand("I am 50 percent disabled")
    assert person["disability_level"] == "40" and "age" not in person
