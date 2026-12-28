import os
from tempfile import TemporaryDirectory

from storage import load_topics, save_topics

with TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "test_topics.json")

    assert load_topics(filename) == []
    assert not os.path.exists(filename)
    print("Test 1 erfolgreich bestanden!")

    test_topics = [
        {
            "subject": "Mathematik",
            "topic": "Ableitungen",
            "difficulty": 4,
            "mastery": 2,
            "exam_date": "15.02.2027",
        }
    ]
    save_topics(test_topics, filename)
    assert os.path.exists(filename)
    assert test_topics == load_topics(filename)
    print("Test 2 erfolgreich bestanden!")
    test_topics[0]["mastery"] = 5
    save_topics(test_topics, filename)
    assert load_topics(filename) == test_topics
    print("Test 3 erfolgreich bestanden!")
