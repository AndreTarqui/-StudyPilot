from datetime import date, timedelta

from recommender import (
    calculate_days_until_exam,
    calculate_priority,
    calculate_study_need,
    calculate_urgency,
    convert_exam_date,
    format_exam_date,
    refresh_topic,
)

# Lernbedarf
assert calculate_study_need(5) == 1
assert calculate_study_need(1) == 5
assert calculate_study_need(3) == 3

# Dringlichkeit
assert calculate_urgency(0) == 5
assert calculate_urgency(7) == 3
assert calculate_urgency(21) == 2

# Priorität
assert calculate_priority(5, 1, 0) == 5
assert calculate_priority(3, 3, 7) == 3
assert calculate_priority(4, 5, 7) < calculate_priority(4, 1, 7)

# Prüfungstermine
today = date.today()
tomorrow = today + timedelta(days=1)
next_week = today + timedelta(days=7)
yesterday = today - timedelta(days=1)

assert calculate_days_until_exam(today.isoformat()) == 0
assert calculate_days_until_exam(tomorrow.isoformat()) == 1
assert calculate_days_until_exam(next_week.isoformat()) == 7
assert calculate_days_until_exam(yesterday.isoformat()) == -1

# Aktualisierung eines aktiven Themas
test_topic = {
    "subject": "Mathematik",
    "topic": "Ableitungen",
    "difficulty": 4,
    "mastery": 2,
    "exam_date": next_week.isoformat(),
}

assert refresh_topic(test_topic) is True
assert test_topic["days_until_exam"] == 7
assert test_topic["study_need"] == 4
assert test_topic["urgency"] == 3
assert test_topic["priority"] == calculate_priority(4, 2, 7)

# Wissensstand aktualisieren
previous_priority = test_topic["priority"]

test_topic["mastery"] = 5
assert refresh_topic(test_topic) is True
assert test_topic["study_need"] == 1
assert test_topic["priority"] < previous_priority

# Vergangene Prüfung
test_topic["exam_date"] = yesterday.isoformat()

assert refresh_topic(test_topic) is False
assert test_topic["days_until_exam"] == -1


# Datumsformat konvertieren

assert convert_exam_date("15.01.2027") == "2027-01-15"
assert convert_exam_date("29.02.2028") == "2028-02-29"
assert format_exam_date("2027-01-15") == "15.01.2027"
assert format_exam_date("2028-02-29") == "29.02.2028"

try:
    convert_exam_date("31.02.2027")
except ValueError:
    print("Test für ungültige Datumsangaben bestanden!")
else:
    raise AssertionError("Value Error wurde erwartet.")

assert format_exam_date(convert_exam_date("15.01.2027")) == "15.01.2027"
print("Alle test bestanden!")
