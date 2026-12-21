import sys

print("Willkommen bei StudyPilot!")
topics = []
def calculate_urgency(days_until_exam):
            urgency = (1 + 28 / (7 + days_until_exam))
            return urgency
def calculate_study_need(mastery):
            study_need = (6-mastery)
            return study_need
def calculate_priority(difficulty,mastery,days_until_exam):
        priority = ((difficulty+study_need+urgency)/3)
        return priority

while True:
    subject=input("Welches Fach möchtest du lernen? \n")
    print("Fach:", subject)
    topic=input("Welches Thema möchtest du lernen? \n")
    print("Thema:", topic)

    difficulty=int(input("Wie schwierig ist das Thema auf einer Skala von 1 bis 5? \n"))
    mastery=int(input("Wie gut beherrschst du das Thema bereits auf einer Skala von 1 bis 5? \n"))
    days_until_exam=int(input("Wie viele Tage bleiben bis zur Prüfung? \n"))

    if difficulty<1 or difficulty>5 or mastery<1 or mastery>5 or days_until_exam<0:
        print("Ungültige Eingabe. Bitte gib gültige Werte ein.")
        sys.exit(1)

    study_need=calculate_study_need(mastery)
    urgency = calculate_urgency(days_until_exam)
    priority=calculate_priority(mastery,days_until_exam,difficulty)

    topic_data = {
        "subject": subject,
        "topic": topic,
        "difficulty": difficulty,
        "mastery": mastery,
        "days_until_exam": days_until_exam,
        "study_need": study_need,
        "urgency": urgency,
        "priority": priority 
    }

    topics.append(topic_data)
    more_topics=input("Möchtest du ein weiteres Thema hinzufügen? (ja/nein) \n")

    if more_topics != "ja":
        break

print("Anzahl der Themen:", len(topics))

print("Deine Lernempfehlungen: \n --------------------------")

for topics_item in sorted(topics, key=lambda t: t["priority"], reverse=True):
    print("Thema: " + str(topics_item["topic"]))
    print("Priorität: " + str(round(topics_item["priority"], 2)))

topics.sort(key=lambda t: t["priority"], reverse=True)
print("Empfohlenes Lernthema: ", topics[0]["topic"])