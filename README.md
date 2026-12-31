# AI-TORA
AI-powered learning platform built with Flask, Python, SQLite and Groq API, featuring personalized lessons, interactive quizzes and structured learning paths.
💜 AI Tora – Learn Beyond Your Limits

<p align="center">
  <strong>An AI-Powered Personalized Learning Platform</strong>
</p><p align="center">
  Learn smarter. Practice better. Grow beyond limits.
</p>---

📌 About the Project

AI Tora is an AI-powered educational web application designed to make technology learning more accessible, interactive, and personalized.

The platform combines Artificial Intelligence with structured learning paths to help students learn programming and various technology-related subjects at their own pace.

Powered by the Groq API, AI Tora generates learning content, explanations, quizzes, and personalized learning recommendations.

Whether someone is a beginner starting their programming journey or an advanced learner improving their technical knowledge, AI Tora provides a structured environment to support their learning journey.

✨ Key Features

🤖 AI-Powered Learning

- AI-generated lessons and explanations.
- Interactive AI learning assistant.
- Personalized learning recommendations.
- AI-generated practice questions and quizzes.

📚 Structured Learning Paths

- Four learning levels:
  - Beginner
  - Intermediate
  - Advanced
  - Pro
- Organized modules and subtopics.
- Step-by-step lessons.
- Progressive learning experience.

📝 Interactive Assessments

- Multiple-choice questions.
- Level-based entrance assessments.
- Practice quizzes after lessons.
- Score-based learning progression.
- Course completion assessments.

📊 Student Progress Tracking

- Track completed lessons.
- Monitor quiz performance.
- Follow learning progress.
- Continue previously started courses.

👤 User Management

- User registration and login.
- Personalized student profiles.
- Saved learning progress.
- Individual learning experience.

🛠️ Technologies Used

Technology| Purpose
Python| Backend programming
Flask| Web application framework
HTML5| Website structure
CSS3| Styling and animations
JavaScript| Frontend interactivity
SQLite| Database management
Groq API| AI-powered content generation

🏗️ Project Architecture

AI Tora follows a Flask-based full-stack web application architecture.

Frontend: HTML, CSS and JavaScript provide the user interface and interactive learning experience.

Backend: Python Flask handles application routes, authentication, learning operations and communication with the AI service.

Database: SQLite stores application data, including user information, quizzes, conversations and learning progress.

AI Integration: Groq API powers AI-generated educational content and assistant responses.

📂 Project Structure

AI-Tora/
│
├── app.py
│
├── database/
│   └── quiz.db
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── profile.html
│   ├── learn.html
│   ├── learn_topic.html
│   └── ai_assistant.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md

Note: This is an illustrative structure. Additional templates, stylesheets and application files may exist in the complete project.

⚙️ Installation and Setup

Follow these steps to run AI Tora on your local computer.

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the Project Folder

cd ai-tora

3. Create a Virtual Environment

python -m venv .venv

4. Activate the Virtual Environment

Windows:

.venv\Scripts\activate

macOS / Linux:

source .venv/bin/activate

5. Install Required Libraries

If you do not have a requirements file yet, install the core dependencies:

pip install Flask groq python-dotenv

SQLite is included with Python through its built-in "sqlite3" module.

If your project uses additional packages, install those as well.

6. Configure the Groq API

AI Tora uses the Groq API for its AI-powered functionalities.

1. Create an API key through the Groq developer platform.
2. Create a ".env" file in the project root.
3. Add your API configuration:

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b

Never share or upload your private API key.

7. Run the Application

python app.py

Open your browser and visit:

http://127.0.0.1:5000

Your AI Tora application should now be running locally.

🔑 Environment Configuration

The application uses environment variables to configure its AI integration.

Variable| Description
"GROQ_API_KEY"| API key for Groq authentication
"GROQ_MODEL"| AI model used for content generation

The default model configured in the application is "openai/gpt-oss-20b", unless overridden through environment configuration.

🗄️ Database

AI Tora uses SQLite for storing and managing application data.

The database is located at:

database/quiz.db

The database supports application features such as:

- User accounts and authentication.
- Quiz questions and results.
- AI-generated learning content.
- AI conversation history.
- Lesson and learning progress.

🎯 Learning Methodology

AI Tora follows a structured learning approach:

          LEARNING LEVEL
                 |
              MODULE
                 |
              SUBTOPIC
                 |
               LESSONS
                 |
            PRACTICE QUIZ
                 |
          PROGRESS TRACKING

Students can choose a suitable learning level and progress through organized lessons and assessments.

The platform uses quiz performance and lesson completion to support progressive learning.

🔮 Future Enhancements

Some planned improvements for AI Tora include:

- More technology courses and learning resources.
- Enhanced AI-powered personalized learning.
- Advanced learning analytics.
- Additional interactive learning activities.
- Improved achievement and certification system.
- Voice-enabled AI learning assistance.

🔐 Security

- Keep API keys private.
- Store sensitive credentials in environment variables.
- Do not commit ".env" files.
- Use appropriate authentication and input validation.
- Protect user information and application data.

👩‍💻 Developer

Created by: Sri Devi

AI Tora is a personal full-stack web development project created to explore the integration of Artificial Intelligence into modern educational platforms.

❤️ Acknowledgements

- "Python" (https://www.python.org/)
- "Flask" (https://flask.palletsprojects.com/)
- "Groq" (https://groq.com/)
- "SQLite" (https://www.sqlite.org/)

---

<p align="center">
  <strong>AI Tora – Learn Beyond Your Limits 💜</strong>
</p><p align="center">
  Making technology education smarter, simpler, and more interactive through AI.
</p>
