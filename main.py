import sys
print("Willkommen bei StudyPilot!")
topic=input("Welches Thema möchtest du lernen? \n")
print("Thema:", topic)
difficulty=int(input("Wie schwierig ist das Thema auf einer Skala von 1 bis 5? \n"))
mastery=int(input("Wie gut beherrschst du das Thema bereits auf einer Skala von 1 bis 5? \n"))
days_until_exam=int(input("Wie viele Tage bleiben bis zur Prüfung? \n"))
if difficulty<1 or difficulty>5 or mastery<1 or mastery>5 or days_until_exam<0:
    print("Ungültige Eingabe. Bitte gib gültige Werte ein.")
    sys.exit(1)
study_need=(6-mastery)
urgency = 1 + 28 / (7 + days_until_exam)
priority=(difficulty+study_need+urgency)/3
print("")
print("Lernbedarf:", study_need)
print("Dringlichkeit:", urgency)
print("Priorität:", priority)
