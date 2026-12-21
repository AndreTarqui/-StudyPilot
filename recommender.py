def calculate_urgency(days_until_exam):
                return (1 + 28 / (7 + days_until_exam))
def calculate_study_need(mastery):
                return 6-mastery
def calculate_priority(difficulty,mastery,days_until_exam):
    return ((difficulty+calculate_urgency(days_until_exam)+calculate_study_need(mastery))/3)