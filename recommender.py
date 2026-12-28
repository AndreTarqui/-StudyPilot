from datetime import date, datetime


def calculate_urgency(days_until_exam):
    return 1 + 28 / (7 + days_until_exam)


def calculate_study_need(mastery):
    return 6 - mastery


def calculate_priority(difficulty, mastery, days_until_exam):
    urgency = calculate_urgency(days_until_exam)
    study_need = calculate_study_need(mastery)

    return (difficulty + urgency + study_need) / 3


def calculate_days_until_exam(exam_date):
    today = date.today()
    difference = date.fromisoformat(exam_date) - today
    days_until_exam = difference.days
    return days_until_exam


def refresh_topic(topic):
    days_until_exam = calculate_days_until_exam(topic["exam_date"])
    topic["days_until_exam"] = days_until_exam
    if days_until_exam < 0:
        return False
    topic["study_need"] = calculate_study_need(topic["mastery"])
    topic["urgency"] = calculate_urgency(topic["days_until_exam"])
    topic["priority"] = calculate_priority(
        topic["difficulty"], topic["mastery"], days_until_exam
    )
    return True


def convert_exam_date(exam_date):
    exam_date = datetime.strptime(exam_date, "%d.%m.%Y").date()
    return exam_date.isoformat()


def format_exam_date(exam_date):
    exam_date = date.fromisoformat(exam_date)
    return exam_date.strftime("%d.%m.%Y")
