import sqlite3


def get_connection(filename="studypilot.db"):
    connection = sqlite3.connect(filename)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database(filename="studypilot.db"):
    connection = get_connection(filename)
    try:
        connection.execute("BEGIN")
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS topics (
                id INTEGER PRIMARY KEY,
                subject_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                difficulty INTEGER NOT NULL CHECK (difficulty BETWEEN 1 AND 5),
                mastery INTEGER NOT NULL CHECK (mastery BETWEEN 1 AND 5),
                exam_date TEXT NOT NULL,
                FOREIGN KEY (subject_id) REFERENCES subjects(id)
            )
        """)
        connection.commit()
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()


def get_or_create_subject(name, connection):
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id
        FROM subjects
        WHERE name = ?
        """,
        (name,),
    )

    row = cursor.fetchone()

    if row is None:
        cursor.execute(
            """
            INSERT INTO subjects (name)
            VALUES (?)
            """,
            (name,),
        )
        subject_id = cursor.lastrowid
    else:
        subject_id = row[0]

    return subject_id


def insert_topic(
    subject, topic, difficulty, mastery, exam_date, filename="studypilot.db"
):
    connection = get_connection(filename)
    try:
        cursor = connection.cursor()
        subject_id = get_or_create_subject(subject, connection)
        cursor.execute(
            """
            INSERT INTO topics (
                subject_id, name, difficulty, mastery, exam_date
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (subject_id, topic, difficulty, mastery, exam_date),
        )
        topic_id = cursor.lastrowid
        connection.commit()
        return topic_id
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()


def get_all_topics(filename="studypilot.db"):
    connection = get_connection(filename)
    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT
                topics.id,
                subjects.name AS subject,
                topics.name AS topic,
                topics.difficulty,
                topics.mastery,
                topics.exam_date
            FROM topics
            INNER JOIN subjects
                ON topics.subject_id = subjects.id
            ORDER BY topics.id ASC;
        """)
        result = cursor.fetchall()
        topics = [dict(row) for row in result]
        return topics
    finally:
        connection.close()


def update_topic_mastery(topic_id, new_mastery, filename="studypilot.db"):
    connection = get_connection(filename)
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE topics
            SET mastery = ?
            WHERE id = ?
            """,
            (new_mastery, topic_id),
        )
        updated = cursor.rowcount > 0
        connection.commit()
        return updated
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database("test.db")

    print(
        insert_topic(
            "Mathematik", "Ableitungen", 4, 2, "2027-01-15", "test.db"
        )
    )
    print(get_all_topics("test.db"))

# if __name__ == "__main__":
#   initialize_database()
#  print(get_or_create_subject("Mathematik"))
# print(get_or_create_subject("Informatik"))
# print(get_or_create_subject("Mathematik"))
