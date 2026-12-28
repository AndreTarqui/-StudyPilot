import json


def save_topics(topics, filename="topics.json"):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(topics, file, indent=4, ensure_ascii=False)


def load_topics(filename="topics.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            loaded_topics = json.load(file)
        return loaded_topics
    except FileNotFoundError:
        print("Kein Thema vorhanden.")
        return []
