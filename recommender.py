from datetime import date,datetime
def calculate_urgency(days_until_exam):
                return (1 + 28 / (7 + days_until_exam))
def calculate_study_need(mastery):
                return 6-mastery
def calculate_priority(difficulty,mastery,days_until_exam):
    return ((difficulty+calculate_urgency(days_until_exam)+calculate_study_need(mastery))/3)
def calculate_days_until_exam(exam_date):
        today=date.today()
        difference=datetime.strptime(exam_date,"%d.%m.%Y").date() -today
        days_until_exam=difference.days
        return days_until_exam
def refresh_topic(topic):
    days_until_exam = calculate_days_until_exam(topic["exam_date"])
    topic["days_until_exam"] = calculate_days_until_exam(topic["exam_date"])
    if days_until_exam <0:
        return False
    topic["days_until_exam"]=calculate_days_until_exam(topic["exam_date"])
    topic["study_need"]=calculate_study_need(topic["mastery"])
    topic["urgency"]=calculate_urgency(topic["days_until_exam"])
    topic["priority"]=calculate_priority(topic["difficulty"],topic["mastery"],days_until_exam)
    return True