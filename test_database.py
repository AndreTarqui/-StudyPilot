import os
import sqlite3
from tempfile import TemporaryDirectory

from database import (
    get_all_topics,
    initialize_database,
    insert_topic,
    update_topic_mastery,
)

with TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "test.db")
    initialize_database(filename)
    assert os.path.exists(filename)
    print("test 1 bestanden!")
    assert get_all_topics(filename) == []
    print("test 2 bestanden!")
    topic_id = insert_topic(
        "Mathematik", "Ableitungen", 4, 2, "2027-01-15", filename
    )
    topics = get_all_topics(filename)
    assert topic_id == 1
    assert len(topics) == 1
    assert topics[0]["id"] == 1
    assert topics[0]["subject"] == "Mathematik"
    assert topics[0]["topic"] == "Ableitungen"
    assert topics[0]["difficulty"] == 4
    assert topics[0]["mastery"] == 2
    assert topics[0]["exam_date"] == "2027-01-15"
    print("test 3 bestanden!")
    topic_id = insert_topic(
        "Mathematik", "Integrale", 5, 1, "2027-01-20", filename
    )
    connection = sqlite3.connect(filename)
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM topics")
        result = cursor.fetchone()
        assert result[0] == 2
        cursor.execute("SELECT COUNT(*) FROM subjects")
        result = cursor.fetchone()
        assert result[0] == 1
        cursor.execute("""
            SELECT name FROM topics
            WHERE id = 2
        """)
        assert cursor.fetchone()[0] == "Integrale"
        print("test 4 bestanden!")
        updated = update_topic_mastery(1, 5, filename)
        assert updated is True
        topics = get_all_topics(filename)
        assert topics[0]["mastery"] == 5
        assert topics[1]["mastery"] == 1
        print("test 5 bestanden!")
        updated = update_topic_mastery(999, 5, filename)
        assert updated is False
        topics_test = get_all_topics(filename)
        assert topics_test == topics
        print("test 6 bestanden!")
        try:
            insert_topic(
                "Mathematik", "Funktionen", 3, 8, "2027-02-15", filename
            )
        except sqlite3.IntegrityError:
            cursor.execute("SELECT COUNT(*) FROM topics")
            result = cursor.fetchone()
            assert result[0] == 2
            print("test 7 bestanden!")
        else:
            raise AssertionError("Integrity Error wurde erwartet.")
        try:
            insert_topic("Physik", "Optik", 4, 8, "2027-02-20", filename)
        except sqlite3.IntegrityError:
            cursor.execute("SELECT COUNT(*) FROM subjects")
            result = cursor.fetchone()
            assert result[0] == 1
            cursor.execute("SELECT COUNT(*) FROM topics")
            result = cursor.fetchone()
            assert result[0] == 2
            cursor.execute(
                "SELECT * FROM subjects WHERE name = ?", ("Physik",)
            )
            result = cursor.fetchone()
            assert result is None
            print("test 8 bestanden!")

        else:
            raise AssertionError("Integrity Error wurde erwartet.")
    finally:
        connection.close()
