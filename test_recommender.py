from recommender import (
    calculate_urgency,
    calculate_priority,
    calculate_study_need,
    calculate_days_until_exam,
    refresh_topic
)
from datetime import date, timedelta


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

assert calculate_days_until_exam(today.strftime("%d.%m.%Y")) == 0
assert calculate_days_until_exam(tomorrow.strftime("%d.%m.%Y")) == 1
assert calculate_days_until_exam(next_week.strftime("%d.%m.%Y")) == 7
assert calculate_days_until_exam(yesterday.strftime("%d.%m.%Y")) == -1

# Aktualisierung eines aktiven Themas
test_topic = {
    "subject": "Mathematik",
    "topic": "Ableitungen",
    "difficulty": 4,
    "mastery": 2,
    "exam_date": next_week.strftime("%d.%m.%Y")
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
test_topic["exam_date"] = yesterday.strftime("%d.%m.%Y")

assert refresh_topic(test_topic) is False
assert test_topic["days_until_exam"] == -1

print("bestanden")
