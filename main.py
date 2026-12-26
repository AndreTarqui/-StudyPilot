from recommender import (calculate_study_need, calculate_priority, calculate_urgency,calculate_days_until_exam, refresh_topic)
from storage import save_topics, load_topics
def update_mastery(topics):
    if not topics:
            print("Kein Thema vorhanden.")
            return
    show_topics(topics)
    try:
        topic_to_modify=int(input("Wähle das Thema zum Bearbeiten aus: \n"))
        if 1 <= topic_to_modify <= len(topics):
            selected_topic = topics[topic_to_modify - 1]
            if not refresh_topic(selected_topic):            
                print("Die Prüfung ist bereits vorbei.")
                return
            new_mastery=int(input("Gib den neuen Wissensstand ein: \n"))
            if 1<= new_mastery <=5:
                selected_topic["mastery"] = new_mastery
                refresh_topic(selected_topic)
                save_topics(topics)
                print("Wissensstand korrekt angepasst")
            else:
                print("Der eingegebene Wert ist ungültig.")
        else:
            print("Das ausgewählte Thema existiert nicht.")
        return
    except ValueError:
        print("Der eingegebene Wert ist ungültig.")
def show_menu():    
    print("1. Thema hinzufügen\n2. Alle Themen anzeigen\n3. Lernempfehlungen anzeigen\n4. Wissensstand aktualisieren\n0. Programm beenden")
def show_recommendations(topics):
    active_topics = []
    for topics_item in topics:
        if refresh_topic(topics_item):
            active_topics.append(topics_item)
    if not active_topics:
        print("Keine aktiven Lernthemen vorhanden.")
        return
    active_topics.sort(key=lambda t: t["priority"], reverse=True)
    print("Deine Lernempfehlungen: \n --------------------------")
    for topics_item in active_topics:
        print("Thema: " + str(topics_item["topic"]))
        print("Priorität: " + str(round(topics_item["priority"], 2)))
    print("Empfohlenes Lernthema: ", active_topics[0]["topic"],)
def add_topic(topics):
    subject=input("Welches Fach möchtest du lernen? \n")
    print("Fach:", subject)
    topic=input("Welches Thema möchtest du lernen? \n")
    print("Thema:", topic)
    while True:
        try:
            difficulty=int(input("Wie schwierig ist das Thema auf einer Skala von 1 bis 5? \n"))
            mastery=int(input("Wie gut beherrschst du das Thema bereits auf einer Skala von 1 bis 5? \n"))
            exam_date = input("Wann findet deine Prüfung statt? (TT.MM.JJJJ)\n")
            days_until_exam = calculate_days_until_exam(exam_date)
            if difficulty<1 or difficulty>5 or mastery<1 or mastery>5 or days_until_exam<0:
                print("Ungültige Eingabe. Bitte gib gültige Werte ein.")
                continue
            else:
                break
        except ValueError:
            print("Ungültige Eingabe. Überprüfe deine Angaben.")
            continue

    study_need=calculate_study_need(mastery)
    urgency = calculate_urgency(days_until_exam)
    priority=calculate_priority(difficulty,mastery,days_until_exam)

    topic_data = {
        "subject": subject,
        "topic": topic,
        "difficulty": difficulty,
        "mastery": mastery,
        "days_until_exam": days_until_exam,
        "study_need": study_need,
        "urgency": urgency,
        "priority": priority,
        "exam_date": exam_date
    }

    topics.append(topic_data)
    save_topics(topics)
    print("Thema erfolgreich hinzugefügt!")
def show_topics(topics):
    if not topics:
        print("Kein Thema vorhanden.")
        return
    for index, topics_item in enumerate(topics, start=1):
        print(str(index)+".",topics_item["topic"])
        print("Fach:",topics_item["subject"])
        print("Schwierigkeitsgrad:",topics_item["difficulty"])
        print("Wissensstand:",topics_item["mastery"])
        if refresh_topic(topics_item):
            print("Tage bis zur Prüfung:",topics_item["days_until_exam"])
        else:
            print("Die Prüfung ist bereits vorbei.\n")
def main():
    print("Willkommen bei StudyPilot!")
    topics=load_topics()
    while True:
        show_menu()
        option = input("Wähle eine Option:\n")
        if option == "1":
            add_topic(topics)
        elif option =="2":
            show_topics(topics)
        elif option =="3":
            show_recommendations(topics)
        elif option =="4":
            print("Wissensstand aktualisieren")
            update_mastery(topics)
        elif option =="0":
            print("Programm beenden")
            break
        else:
            print("Ungültige Option, versuche es erneut.")
    print("Anzahl der Themen:", len(topics))
if __name__ == "__main__":
    main()