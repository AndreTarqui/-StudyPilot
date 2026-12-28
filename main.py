import sqlite3

from database import (
    get_all_topics,
    initialize_database,
    insert_topic,
    update_topic_mastery,
)
from recommender import (
    calculate_days_until_exam,
    convert_exam_date,
    format_exam_date,
    refresh_topic,
)


def update_mastery():
    topics = get_all_topics()

    if not topics:
        print("Kein Thema vorhanden.")
        return

    show_topics(topics)

    try:
        topic_to_modify = int(input("Wähle das Thema zum Bearbeiten aus: \n"))

        if not 1 <= topic_to_modify <= len(topics):
            print("Das ausgewählte Thema existiert nicht.")
            return

        selected_topic = topics[topic_to_modify - 1]

        if not refresh_topic(selected_topic):
            print("Die Prüfung ist bereits vorbei.")
            return

        new_mastery = int(input("Gib den neuen Wissensstand ein: \n"))

        if not 1 <= new_mastery <= 5:
            print("Der eingegebene Wert ist ungültig.")
            return

        updated = update_topic_mastery(
            selected_topic["id"],
            new_mastery,
        )

        if not updated:
            print("Wissensstand konnte nicht aktualisiert werden.")
            return

        print("Wissensstand erfolgreich aktualisiert!")

    except ValueError:
        print("Der eingegebene Wert ist ungültig.")
        return


def show_menu():
    print(
        "1. Thema hinzufügen\n"
        "2. Alle Themen anzeigen\n"
        "3. Lernempfehlungen anzeigen\n"
        "4. Wissensstand aktualisieren\n"
        "0. Programm beenden"
    )


def show_recommendations():
    topics = get_all_topics()
    active_topics = []

    for topic in topics:
        if refresh_topic(topic):
            active_topics.append(topic)

    if not active_topics:
        print("Keine aktiven Lernthemen vorhanden.")
        return

    active_topics.sort(key=lambda t: t["priority"], reverse=True)

    print("\nDeine Lernempfehlungen")
    print("-" * 25, "\n")

    for index, active_topic in enumerate(active_topics, start=1):
        print(f"\n{index}. {active_topic['topic']}")
        print(f"Fach: {active_topic['subject']}")
        print(f"Priorität: {active_topic['priority']:.2f}")

    print("-" * 25, "\n")
    print(f"Empfohlenes Lernthema: {active_topics[0]['topic']}")


def add_topic():

    while True:
        subject = input("Welches Fach möchtest du lernen? \n").strip()
        if not subject:
            print("Das Fach darf nicht leer sein")
            continue

        break

    print("Fach:", subject)

    while True:
        topic = input("Welches Thema möchtest du lernen? \n").strip()

        if not topic:
            print("Das Thema darf nicht leer sein")
            continue

        break

    print("Thema:", topic)

    while True:
        try:
            difficulty = int(
                input(
                    "Wie schwierig ist das Thema "
                    "auf einer Skala von 1 bis 5? \n"
                )
            )

            mastery = int(
                input(
                    "Wie gut beherrschst du das Thema bereits "
                    "auf einer Skala von 1 bis 5? \n"
                )
            )

            exam_date = input(
                "Wann findet deine Prüfung statt? (TT.MM.JJJJ)\n"
            )

            exam_date = convert_exam_date(exam_date)
            days_until_exam = calculate_days_until_exam(exam_date)

            if (
                not 1 <= difficulty <= 5
                or not 1 <= mastery <= 5
                or days_until_exam < 0
            ):
                print("Ungültige Eingabe. Bitte gib gültige Werte ein.")
                continue

            break

        except ValueError:
            print("Ungültige Eingabe. Überprüfe deine Angaben.")
            continue

    insert_topic(subject, topic, difficulty, mastery, exam_date)
    print("Thema erfolgreich hinzugefügt!")


def show_topics(topics=None):
    if topics is None:
        topics = get_all_topics()

    if not topics:
        print("Kein Thema vorhanden.")
        return

    print("\nDeine Lernthemen")
    print("-" * 25)

    for index, topic in enumerate(topics, start=1):
        print(f"{index}. {topic['topic']}")
        print(f"Fach: {topic['subject']}")
        print(f"Schwierigkeitsgrad: {topic['difficulty']}")
        print(f"Wissensstand: {topic['mastery']}")
        print(f"Prüfungsdatum: {format_exam_date(topic['exam_date'])}")

        if refresh_topic(topic):
            print(f"Tage bis zur Prüfung: {topic['days_until_exam']}")
        else:
            print("Die Prüfung ist bereits vorbei.\n")

    print("\n" + "-" * 25)
    print(f"Anzahl der Themen: {len(topics)}")


def main():
    print("Willkommen bei StudyPilot!")
    try:
        initialize_database()
    except sqlite3.Error as error:
        print("Die Datenbank konnte nicht initialisiert werden.")
        print(f"Fehlerdetails: {error}")
        return

    while True:
        show_menu()
        option = input("Wähle eine Option:\n")

        try:
            if option == "1":
                add_topic()

            elif option == "2":
                show_topics()

            elif option == "3":
                show_recommendations()

            elif option == "4":
                print("Wissensstand aktualisieren")
                update_mastery()

            elif option == "0":
                print("Programm beenden")
                break

            else:
                print("Ungültige Option, versuche es erneut.")

        except sqlite3.Error as error:
            print("Ein Datenbankfehler ist aufgetreten.")
            print(f"Fehlerdetails: {error}")


if __name__ == "__main__":
    main()
