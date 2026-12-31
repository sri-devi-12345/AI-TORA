"""
AI Tora database seeder.

Run from the project root:
    python -m database.seed

This script:
- Creates the database tables if they do not exist.
- Preserves existing users, leaderboard, progress and questions.
- Creates 18 learning topics.
- Generates quiz questions from the lesson content below.
- Avoids inserting duplicate questions.
"""

import os
import sqlite3
from collections import Counter

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, "database", "quiz.db")


# ---------------------------------------------------------
# CURRICULUM
# Add detailed lessons in learning_content.py.
# Keep category names consistent with the quiz categories.
# ---------------------------------------------------------

CURRICULUM = {
    "Python Programming": {
        "title": "Python Programming",
        "category": "Python",
        "description": "Learn Python from fundamentals to advanced programming.",
        "level": "Beginner to Advanced",
        "icon": "🐍",
        "lessons": [
            {
                "title": "Introduction to Python",
                "explanation": (
                    "Python is a high-level, general-purpose programming "
                    "language used in automation, web development, data "
                    "science, and artificial intelligence."
                ),
                "example": "print('Hello, AI Tora!')",
                "practice": [
                    {
                        "question": "Which function displays output in Python?",
                        "options": ["print()", "echo()", "show()", "write()"],
                        "answer": 1,
                        "explanation": "print() displays output."
                    }
                ]
            },
            {
                "title": "Variables and Data Types",
                "explanation": (
                    "Variables refer to values used by a program. Python "
                    "supports integers, floating-point numbers, strings, "
                    "booleans, lists, tuples, sets and dictionaries."
                ),
                "example": (
                    "name = 'Sri Devi'\n"
                    "age = 20\n"
                    "marks = 85.5\n"
                    "is_student = True"
                ),
                "practice": [
                    {
                        "question": "Which Python type represents True or False?",
                        "options": ["str", "bool", "list", "dict"],
                        "answer": 2,
                        "explanation": "bool represents True and False."
                    }
                ]
            }
        ]
    },

    "C Programming": {
        "title": "C Programming",
        "category": "C",
        "description": "Learn structured programming using C.",
        "level": "Beginner to Advanced",
        "icon": "💻",
        "lessons": [
            {
                "title": "Introduction to C",
                "explanation": (
                    "C is a general-purpose programming language commonly "
                    "used for systems programming and embedded software."
                ),
                "example": '#include <stdio.h>\nint main(void) {\n    printf("Hello!");\n    return 0;\n}',
                "practice": [
                    {
                        "question": "Which function commonly prints text in C?",
                        "options": ["printf()", "print()", "echo()", "display()"],
                        "answer": 1,
                        "explanation": "printf() prints formatted output in C."
                    }
                ]
            }
        ]
    },

    "C++ Programming": {
        "title": "C++ Programming",
        "category": "C++",
        "description": "Learn C++ programming and object-oriented concepts.",
        "level": "Beginner to Advanced",
        "icon": "⚙️",
        "lessons": [
            {
                "title": "Introduction to C++",
                "explanation": (
                    "C++ is a general-purpose language supporting procedural, "
                    "object-oriented and generic programming."
                ),
                "example": '#include <iostream>\nint main() {\n    std::cout << "Hello!";\n    return 0;\n}',
                "practice": [
                    {
                        "question": "Which stream commonly displays output in C++?",
                        "options": ["std::cout", "std::cin", "printfln", "echo"],
                        "answer": 1,
                        "explanation": "std::cout is the standard output stream."
                    }
                ]
            }
        ]
    },

    "Java Programming": {
        "title": "Java Programming",
        "category": "Java",
        "description": "Learn Java fundamentals, OOP and application development.",
        "level": "Beginner to Advanced",
        "icon": "☕",
        "lessons": [
            {
                "title": "Introduction to Java",
                "explanation": (
                    "Java is a general-purpose programming language widely "
                    "used for enterprise software and many application types."
                ),
                "example": (
                    'public class Main {\n'
                    '    public static void main(String[] args) {\n'
                    '        System.out.println("Hello!");\n'
                    '    }\n'
                    '}'
                ),
                "practice": [
                    {
                        "question": "Which method is the usual Java program entry point?",
                        "options": ["main()", "start()", "runApp()", "begin()"],
                        "answer": 1,
                        "explanation": "The standard entry point is main()."
                    }
                ]
            }
        ]
    },

    "PHP Programming": {
        "title": "PHP Programming",
        "category": "PHP",
        "description": "Learn PHP for server-side web development.",
        "level": "Beginner to Advanced",
        "icon": "🐘",
        "lessons": [
            {
                "title": "Introduction to PHP",
                "explanation": (
                    "PHP is a server-side scripting language often used "
                    "to create dynamic web applications."
                ),
                "example": "<?php\necho 'Hello, AI Tora!';\n?>",
                "practice": [
                    {
                        "question": "Which keyword can display text in PHP?",
                        "options": ["echo", "displayText", "console.log", "cout"],
                        "answer": 1,
                        "explanation": "echo outputs text in PHP."
                    }
                ]
            }
        ]
    },

    "SQL": {
        "title": "SQL",
        "category": "SQL",
        "description": "Learn database queries, relationships and transactions.",
        "level": "Beginner to Advanced",
        "icon": "🗄️",
        "lessons": [
            {
                "title": "Introduction to SQL",
                "explanation": (
                    "SQL is a language used to query and manage relational "
                    "databases."
                ),
                "example": "SELECT * FROM students;",
                "practice": [
                    {
                        "question": "Which SQL statement retrieves data?",
                        "options": ["SELECT", "INSERT", "UPDATE", "DELETE"],
                        "answer": 1,
                        "explanation": "SELECT retrieves data from a database."
                    }
                ]
            }
        ]
    },

    "JavaScript": {
        "title": "JavaScript",
        "category": "JavaScript",
        "description": "Learn JavaScript for interactive web applications.",
        "level": "Beginner to Advanced",
        "icon": "🟨",
        "lessons": [
            {
                "title": "Introduction to JavaScript",
                "explanation": (
                    "JavaScript is a programming language used to create "
                    "interactive web pages and other applications."
                ),
                "example": "console.log('Hello, AI Tora!');",
                "practice": [
                    {
                        "question": "Which method writes a message to the browser console?",
                        "options": [
                            "console.log()",
                            "print()",
                            "echo()",
                            "document.writeLine()"
                        ],
                        "answer": 1,
                        "explanation": "console.log() writes to the console."
                    }
                ]
            }
        ]
    },

    "Web Development": {
        "title": "Web Development",
        "category": "Web Development",
        "description": "Learn frontend, backend, databases and deployment.",
        "level": "Beginner to Advanced",
        "icon": "🌐",
        "lessons": [
            {
                "title": "How Websites Work",
                "explanation": (
                    "Websites use browsers, servers and network protocols "
                    "to deliver pages and application functionality."
                ),
                "example": "Browser → HTTP request → Server → HTTP response",
                "practice": [
                    {
                        "question": "Which application commonly requests a web page?",
                        "options": ["Web browser", "Compiler only", "Keyboard driver", "Text editor only"],
                        "answer": 1,
                        "explanation": "A browser requests and displays web pages."
                    }
                ]
            }
        ]
    },

    "Web Designing": {
        "title": "Web Designing",
        "category": "Web Designing",
        "description": "Learn visual design, layouts and responsive interfaces.",
        "level": "Beginner to Advanced",
        "icon": "🎨",
        "lessons": [
            {
                "title": "Principles of Web Design",
                "explanation": (
                    "Web design combines visual hierarchy, typography, "
                    "spacing, color and usability to create effective interfaces."
                ),
                "example": "Use consistent spacing and readable text sizes.",
                "practice": [
                    {
                        "question": "What helps establish visual hierarchy?",
                        "options": [
                            "Size and contrast",
                            "Random spacing",
                            "Unreadable text",
                            "Unrelated colors only"
                        ],
                        "answer": 1,
                        "explanation": "Size and contrast help users identify important content."
                    }
                ]
            }
        ]
    },

    "App Development": {
        "title": "App Development",
        "category": "App Development",
        "description": "Learn application architecture, interfaces, APIs and testing.",
        "level": "Beginner to Advanced",
        "icon": "📱",
        "lessons": [
            {
                "title": "Introduction to App Development",
                "explanation": (
                    "App development involves designing, building, testing "
                    "and maintaining applications for specific platforms."
                ),
                "example": "Plan the screens before implementing navigation.",
                "practice": [
                    {
                        "question": "Why test an application?",
                        "options": [
                            "To find defects",
                            "To guarantee zero future bugs",
                            "To remove every feature",
                            "To avoid user feedback"
                        ],
                        "answer": 1,
                        "explanation": "Testing helps identify defects and verify behavior."
                    }
                ]
            }
        ]
    },

    "UI/UX Design": {
        "title": "UI/UX Design",
        "category": "UI/UX Design",
        "description": "Learn user research, interface design and usability testing.",
        "level": "Beginner to Advanced",
        "icon": "🖌️",
        "lessons": [
            {
                "title": "Understanding UI and UX",
                "explanation": (
                    "UI focuses on interface elements and presentation. UX "
                    "focuses on the user's overall experience with a product."
                ),
                "example": "Test whether users can complete a sign-up task easily.",
                "practice": [
                    {
                        "question": "What does UX primarily focus on?",
                        "options": [
                            "The user's overall experience",
                            "Only the logo color",
                            "Only source-code formatting",
                            "Only database indexes"
                        ],
                        "answer": 1,
                        "explanation": "UX considers the user's overall experience."
                    }
                ]
            }
        ]
    },

    "Artificial Intelligence": {
        "title": "Artificial Intelligence",
        "category": "Artificial Intelligence",
        "description": "Explore intelligent systems, search, reasoning and generative AI.",
        "level": "Beginner to Advanced",
        "icon": "🤖",
        "lessons": [
            {
                "title": "Introduction to AI",
                "explanation": (
                    "Artificial intelligence studies systems that perform "
                    "tasks requiring capabilities associated with intelligence."
                ),
                "example": "A classifier can categorize incoming email as spam or not spam.",
                "practice": [
                    {
                        "question": "Which is an example of an AI application?",
                        "options": [
                            "Email spam classification",
                            "A blank text file",
                            "A disconnected monitor",
                            "An unpowered keyboard"
                        ],
                        "answer": 1,
                        "explanation": "Spam classification can use machine-learning models."
                    }
                ]
            }
        ]
    },

    "Machine Learning": {
        "title": "Machine Learning",
        "category": "Machine Learning",
        "description": "Learn data preparation, algorithms and model evaluation.",
        "level": "Beginner to Advanced",
        "icon": "📊",
        "lessons": [
            {
                "title": "Introduction to Machine Learning",
                "explanation": (
                    "Machine learning uses data and algorithms to learn "
                    "patterns that can support predictions or decisions."
                ),
                "example": "Train a model to estimate house prices from past examples.",
                "practice": [
                    {
                        "question": "What does a training dataset help a model do?",
                        "options": [
                            "Learn patterns",
                            "Guarantee perfect predictions",
                            "Remove the need for evaluation",
                            "Automatically prove causation"
                        ],
                        "answer": 1,
                        "explanation": "Training data helps a model learn patterns."
                    }
                ]
            }
        ]
    },

    "Computer Science": {
        "title": "Computer Science",
        "category": "Computer Science",
        "description": "Learn algorithms, operating systems, architecture and networks.",
        "level": "Beginner to Advanced",
        "icon": "🧠",
        "lessons": [
            {
                "title": "Introduction to Computer Science",
                "explanation": (
                    "Computer science studies computation, algorithms, "
                    "information and the design of computing systems."
                ),
                "example": "An algorithm describes steps for sorting a list.",
                "practice": [
                    {
                        "question": "What is an algorithm?",
                        "options": [
                            "A sequence of steps to solve a problem",
                            "A type of monitor",
                            "A physical cable",
                            "A database row only"
                        ],
                        "answer": 1,
                        "explanation": "An algorithm defines steps to solve a problem."
                    }
                ]
            }
        ]
    },

    "Data Structures": {
        "title": "Data Structures",
        "category": "Data Structures",
        "description": "Learn ways to organize, access and process data.",
        "level": "Beginner to Advanced",
        "icon": "🌳",
        "lessons": [
            {
                "title": "Introduction to Data Structures",
                "explanation": (
                    "Data structures organize information to support "
                    "efficient operations such as lookup, insertion and deletion."
                ),
                "example": "A stack follows the last-in, first-out principle.",
                "practice": [
                    {
                        "question": "Which principle does a stack follow?",
                        "options": [
                            "Last in, first out",
                            "First in, first out",
                            "Random access only",
                            "Smallest value first"
                        ],
                        "answer": 1,
                        "explanation": "A stack removes the most recently added item first."
                    }
                ]
            }
        ]
    },

    "Cyber Security": {
        "title": "Cyber Security",
        "category": "Cyber Security",
        "description": "Learn defensive security, authentication and secure coding.",
        "level": "Beginner to Advanced",
        "icon": "🔐",
        "lessons": [
            {
                "title": "Introduction to Cyber Security",
                "explanation": (
                    "Cyber security protects systems, networks and information "
                    "from unauthorized access, damage and disruption."
                ),
                "example": "Use multi-factor authentication to add an account security layer.",
                "practice": [
                    {
                        "question": "What does multi-factor authentication provide?",
                        "options": [
                            "An additional verification factor",
                            "A guarantee that phishing is impossible",
                            "Automatic data recovery in every case",
                            "Unlimited account access"
                        ],
                        "answer": 1,
                        "explanation": "MFA requires additional verification beyond one factor."
                    }
                ]
            }
        ]
    },

    "Prompt Making": {
        "title": "Prompt Making",
        "category": "Prompt Making",
        "description": "Learn how to write clear and effective AI instructions.",
        "level": "Beginner to Advanced",
        "icon": "✨",
        "lessons": [
            {
                "title": "Introduction to Prompt Engineering",
                "explanation": (
                    "Prompt engineering involves designing instructions and "
                    "context to guide an AI system toward a useful response."
                ),
                "example": "Ask for a five-step explanation with one example per step.",
                "practice": [
                    {
                        "question": "What usually makes a prompt more useful?",
                        "options": [
                            "Clear goals and relevant context",
                            "Contradictory instructions",
                            "Missing task details",
                            "Unrelated information"
                        ],
                        "answer": 1,
                        "explanation": "Clear goals and context help guide the response."
                    }
                ]
            }
        ]
    },

    "Content Creation": {
        "title": "Content Creation",
        "category": "Content Creation",
        "description": "Learn research, writing, editing and content strategy.",
        "level": "Beginner to Advanced",
        "icon": "✍️",
        "lessons": [
            {
                "title": "Introduction to Content Creation",
                "explanation": (
                    "Content creation involves planning and producing useful "
                    "material for a particular audience and purpose."
                ),
                "example": "Create a tutorial with a clear title, steps and examples.",
                "practice": [
                    {
                        "question": "What should guide content planning?",
                        "options": [
                            "Audience needs and purpose",
                            "Random topics only",
                            "Unverified claims",
                            "Unrelated formatting"
                        ],
                        "answer": 1,
                        "explanation": "Effective content responds to audience needs."
                    }
                ]
            }
        ]
    }
}


# ---------------------------------------------------------
# DATABASE SCHEMA
# ---------------------------------------------------------

def create_schema(connection):
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            option1 TEXT NOT NULL,
            option2 TEXT NOT NULL,
            option3 TEXT NOT NULL,
            option4 TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            hint TEXT,
            category TEXT DEFAULT 'Python'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT,
            mobile TEXT,
            profile_picture TEXT,
            education TEXT,
            location TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leaderboard (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            total_questions INTEGER NOT NULL,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            category TEXT NOT NULL,
            score INTEGER DEFAULT 0,
            total_questions INTEGER DEFAULT 0,
            percentage REAL DEFAULT 0,
            completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS learning_topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            category TEXT NOT NULL,
            level TEXT DEFAULT 'Beginner',
            icon TEXT DEFAULT '📚'
        )
    """)

    # Migrate older databases without dropping their data.
    question_columns = {
        row[1]
        for row in cursor.execute("PRAGMA table_info(questions)").fetchall()
    }

    if "hint" not in question_columns:
        cursor.execute("ALTER TABLE questions ADD COLUMN hint TEXT")

    if "category" not in question_columns:
        cursor.execute(
            "ALTER TABLE questions ADD COLUMN category TEXT DEFAULT 'Python'"
        )

    user_columns = {
        row[1]
        for row in cursor.execute("PRAGMA table_info(users)").fetchall()
    }

    for column, definition in (
        ("email", "TEXT"),
        ("mobile", "TEXT"),
        ("profile_picture", "TEXT"),
        ("education", "TEXT"),
        ("location", "TEXT"),
    ):
        if column not in user_columns:
            cursor.execute(
                f"ALTER TABLE users ADD COLUMN {column} {definition}"
            )

    connection.commit()


# ---------------------------------------------------------
# QUESTION GENERATION
# ---------------------------------------------------------
def build_questions():
    """Build quiz questions from lesson practice exercises."""

    all_questions = []

    for topic in CURRICULUM.values():

        category = topic["category"]

        for lesson in topic["lessons"]:

            lesson_title = lesson["title"]

            # Extract subtopic from the lesson title.
            # Example: "Python Basics: Variables"
            # Subtopic = "Python Basics"
            if ":" in lesson_title:
                subtopic = lesson_title.split(":", 1)[0].strip()
            else:
                subtopic = lesson_title.strip()

            for practice in lesson.get("practice", []):

                options = practice["options"]
                answer_number = practice["answer"]

                if len(options) != 4:
                    raise ValueError(
                        f"{lesson_title}: each question must have 4 options."
                    )

                if not 1 <= answer_number <= 4:
                    raise ValueError(
                        f"{lesson_title}: answer must be between 1 and 4."
                    )

                question_text = practice["question"]
                hint = practice.get("hint", "")

                all_questions.append((
                    question_text,
                    options[0],
                    options[1],
                    options[2],
                    options[3],
                    str(answer_number),
                    hint or f"Think about the key concepts covered in {lesson_title}.",
                    category,
                    subtopic,
                ))

    return all_questions
# ---------------------------------------------------------
# DATABASE SEEDING
# ---------------------------------------------------------

def seed_database():

    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

    connection = sqlite3.connect(DATABASE)

    try:
        create_schema(connection)
        cursor = connection.cursor()

        # Add subtopic column safely if it does not already exist.
        columns = {
            row[1]
            for row in cursor.execute(
                "PRAGMA table_info(questions)"
            ).fetchall()
        }

        if "subtopic" not in columns:
            cursor.execute(
                "ALTER TABLE questions ADD COLUMN subtopic TEXT"
            )

        # Add a default profile only if the users table is empty.
        cursor.execute("SELECT COUNT(*) FROM users")

        if cursor.fetchone()[0] == 0:
            cursor.execute("""
                INSERT INTO users
                    (username, email, mobile, profile_picture, education, location)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                "Sri Devi",
                "",
                "",
                "default.png",
                "B.Sc. Computer Science",
                "",
            ))

        # Synchronize topic metadata without deleting existing records.
        for topic in CURRICULUM.values():

            cursor.execute(
                "SELECT id FROM learning_topics WHERE title = ? LIMIT 1",
                (topic["title"],)
            )

            row = cursor.fetchone()

            values = (
                topic["description"],
                topic["category"],
                topic["level"],
                topic["icon"],
            )

            if row:
                cursor.execute("""
                    UPDATE learning_topics
                    SET description = ?,
                        category = ?,
                        level = ?,
                        icon = ?
                    WHERE id = ?
                """, (*values, row[0]))

            else:
                cursor.execute("""
                    INSERT INTO learning_topics
                        (title, description, category, level, icon)
                    VALUES (?, ?, ?, ?, ?)
                """, (topic["title"], *values))

        # Collect existing questions to prevent duplicates.
        existing = {
            (
                str(row[0]).strip().casefold(),
                str(row[1] or "").strip().casefold()
            )
            for row in cursor.execute(
                "SELECT question, category FROM questions"
            ).fetchall()
        }

        # Generate questions from the current lesson bank.
        bank = build_questions()

        inserted_by_category = Counter()
        skipped = 0

        for (
            question,
            option1,
            option2,
            option3,
            option4,
            answer,
            hint,
            category,
            subtopic
        ) in bank:

            key = (
                str(question).strip().casefold(),
                str(category or "").strip().casefold()
            )

            # Update the subtopic of an existing question.
            if key in existing:

                cursor.execute("""
                    UPDATE questions
                    SET subtopic = ?
                    WHERE LOWER(TRIM(question)) = LOWER(TRIM(?))
                    AND LOWER(TRIM(COALESCE(category, ''))) =
                        LOWER(TRIM(COALESCE(?, '')))
                """, (subtopic, question, category))

                skipped += 1
                continue

            # Insert a new question with its subtopic.
            cursor.execute("""
                INSERT INTO questions
                    (
                        question,
                        option1,
                        option2,
                        option3,
                        option4,
                        correct_answer,
                        hint,
                        category,
                        subtopic
                    )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                question,
                option1,
                option2,
                option3,
                option4,
                answer,
                hint,
                category,
                subtopic,
            ))

            existing.add(key)
            inserted_by_category[category] += 1

        connection.commit()

        # Display database setup information.
        print("=" * 55)
        print("AI Tora database setup completed!")
        print(f"Database: {DATABASE}")
        print(f"Learning topics: {len(CURRICULUM)}")
        print(f"Questions in current lesson bank: {len(bank)}")
        print(
            f"New questions inserted: "
            f"{sum(inserted_by_category.values())}"
        )
        print(f"Duplicate questions skipped: {skipped}")
        print("-" * 55)

        for topic in CURRICULUM.values():

            category = topic["category"]

            cursor.execute(
                "SELECT COUNT(*) FROM questions WHERE category = ?",
                (category,)
            )

            total = cursor.fetchone()[0]

            print(
                f"{topic['title']}: {total} total questions "
                f"({inserted_by_category[category]} new)"
            )

        print("=" * 55)
        print(
            "Existing user, leaderboard, progress and question "
            "rows preserved."
        )

    finally:
        connection.close()


if __name__ == "__main__":
    seed_database()