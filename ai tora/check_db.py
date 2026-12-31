import sqlite3

db = sqlite3.connect("database/quiz.db")

print("\n===== TOPIC DETAILS =====")
topics = db.execute(
    "SELECT id, title, category FROM learning_topics WHERE id = ?",
    (1863,)
).fetchall()

for topic in topics:
    print(topic)

print("\n===== PYTHON QUESTIONS =====")
questions = db.execute(
    """
    SELECT id, category, subtopic, question
    FROM questions
    WHERE LOWER(category) LIKE ?
    LIMIT 10
    """,
    ("%python%",)
).fetchall()

for question in questions:
    print(question)

print("\n===== TOTAL QUESTIONS =====")
total = db.execute("SELECT COUNT(*) FROM questions").fetchone()
print(total[0])

db.close()
