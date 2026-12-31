document.addEventListener("DOMContentLoaded", function () {

    // =====================================================
    // GET QUESTIONS
    // =====================================================

    const quizData = document.getElementById("quiz-data");

    if (!quizData) {
        console.error("Quiz data not found.");
        return;
    }

    let questions = [];

    try {
        questions = JSON.parse(quizData.textContent);
    } catch (error) {
        console.error("Failed to read quiz data:", error);
        return;
    }

    if (!questions || questions.length === 0) {
        console.error("No questions available.");

        const questionElement = document.getElementById("question");

        if (questionElement) {
            questionElement.textContent = "No questions available.";
        }

        return;
    }

    console.log("Quiz questions loaded:", questions);


    // =====================================================
    // ELEMENTS
    // =====================================================

    const questionElement = document.getElementById("question");
    const answersElement = document.getElementById("answers");
    const questionCount = document.getElementById("question-count");
    const progressPercent = document.getElementById("progress-percent");
    const progressFill = document.getElementById("quiz-progress-fill");
    const nextButton = document.getElementById("next-btn");
    const hintButton = document.getElementById("hint-btn");
    const hintText = document.getElementById("hint-text");
    const categoryElement = document.getElementById("question-category");

    const quizWorkspace = document.querySelector(".ai-quiz-workspace");

    // Result elements
    const resultScreen = document.getElementById("quiz-result-screen");
    const resultTitle = document.getElementById("result-title");
    const resultMessage = document.getElementById("result-message");
    const finalScore = document.getElementById("final-score");
    const totalScore = document.getElementById("total-score");
    const resultPercentage = document.getElementById("result-percentage");
    const resultAnimation = document.getElementById("result-animation");
    const reviewList = document.getElementById("answer-review-list");

    const retryButton = document.getElementById("retry-quiz-btn");
    const leaderboardButton = document.getElementById("leaderboard-btn");


    // =====================================================
    // VARIABLES
    // =====================================================

    let currentQuestion = 0;
    let selectedAnswer = false;
    let finished = false;
    let score = 0;
    let savingScore = false;

    // Store each selected answer separately.
    const userAnswers = new Array(questions.length).fill(null);


    // =====================================================
    // GET CATEGORY
    // =====================================================

    function getCategory() {

        const category = document.getElementById("quiz-category");

        if (category && category.dataset.category) {
            return category.dataset.category;
        }

        if (questions[0] && questions[0].category) {
            return questions[0].category;
        }

        return "General";
    }


    // =====================================================
    // GET OPTIONS
    // =====================================================

    function getOptions(question) {

        return [
            question.option1,
            question.option2,
            question.option3,
            question.option4
        ];
    }


    // =====================================================
    // SHOW QUESTION
    // =====================================================

    function showQuestion() {

        const question = questions[currentQuestion];

        if (!question) {
            finishQuiz();
            return;
        }

        selectedAnswer = false;

        // Question
        questionElement.textContent = question.question;

        // Category
        categoryElement.textContent =
            question.category || getCategory();

        // Question count
        questionCount.textContent =
            `Question ${currentQuestion + 1} / ${questions.length}`;

        // Progress
        const percent = Math.round(
            (currentQuestion / questions.length) * 100
        );

        progressPercent.textContent = `${percent}%`;
        progressFill.style.width = `${percent}%`;

        // Clear previous answers
        answersElement.innerHTML = "";

        // Options
        const options = getOptions(question);

        options.forEach(function (option, index) {

            const button = document.createElement("button");

            button.type = "button";
            button.className = "answer-option";
            button.dataset.index = index;

            // Letter
            const letter = document.createElement("span");

            letter.className = "answer-letter";
            letter.textContent = ["A", "B", "C", "D"][index];

            // Text
            const text = document.createElement("span");

            text.className = "answer-text";
            text.textContent = option ?? "";

            button.appendChild(letter);
            button.appendChild(text);

            // Click
            button.addEventListener("click", function () {

                selectAnswer(button, index);

            });

            answersElement.appendChild(button);

        });

            // Hint
            hintText.textContent = "";
            hintText.style.display = "none";

            if (question.hint && question.hint.trim() !== "") {
                hintText.textContent = question.hint;

                hintButton.style.display = "inline-flex";
                hintButton.textContent = "💡 Show Hint";
            } else {
                hintButton.style.display = "none";
            }
        // Next button
        nextButton.disabled = true;

        if (currentQuestion === questions.length - 1) {

            nextButton.textContent = "Finish Quiz →";

        } else {

            nextButton.textContent = "Next Question →";

        }

    }


    // =====================================================
    // SELECT ANSWER
    // =====================================================

    function selectAnswer(button, index) {

        const allButtons =
            document.querySelectorAll(".answer-option");

        // Remove previous selection
        allButtons.forEach(function (item) {

            item.classList.remove("answer-selected");

        });

        // Highlight selected answer
        button.classList.add("answer-selected");

        // Remember answer
        userAnswers[currentQuestion] = index;

        selectedAnswer = true;

        nextButton.disabled = false;

    }


    // =====================================================
    // FIND CORRECT ANSWER
    // =====================================================

    function getCorrectIndex(correctAnswer, question) {

        if (
            correctAnswer === null ||
            correctAnswer === undefined
        ) {
            return -1;
        }

        const answer = String(correctAnswer).trim();

        // Numeric answer: 1, 2, 3, 4
        if (["1", "2", "3", "4"].includes(answer)) {

            return parseInt(answer, 10) - 1;

        }

        // Letter answer: A, B, C, D
        const upper = answer.toUpperCase();

        if (upper === "A") return 0;
        if (upper === "B") return 1;
        if (upper === "C") return 2;
        if (upper === "D") return 3;

        // Exact option text
        const options = getOptions(question);

        return options.findIndex(function (option) {

            return String(option ?? "").trim().toLowerCase() ===
                answer.toLowerCase();

        });

    }


    // =====================================================
    // GET QUESTION'S CORRECT ANSWER
    // =====================================================

    function getQuestionCorrectIndex(question) {

        const possibleFields = [
            "correct_answer",
            "correctAnswer",
            "answer",
            "correct",
            "correct_option"
        ];

        for (const field of possibleFields) {

            if (
                question[field] !== undefined &&
                question[field] !== null
            ) {

                return getCorrectIndex(
                    question[field],
                    question
                );

            }

        }

        console.error(
            "Correct answer field not found for question:",
            question
        );

        return -1;

    }


    // =====================================================
    // NEXT QUESTION
    // =====================================================

    nextButton.addEventListener("click", function () {

        if (!selectedAnswer || finished) {
            return;
        }

        // Last question
        if (currentQuestion >= questions.length - 1) {

            finishQuiz();
            return;

        }

        // Next
        currentQuestion++;

        showQuestion();

    });


    // =====================================================
    // HINT
    // =====================================================

    hintButton.addEventListener("click", function () {

        const question = questions[currentQuestion];

        if (!question || !question.hint) {
            return;
        }

        if (hintText.style.display === "none") {

            hintText.textContent = question.hint;
            hintText.style.display = "block";
            hintButton.textContent = "💡 Hide Hint";

        } else {

            hintText.style.display = "none";
            hintButton.textContent = "💡 Show Hint";

        }

    });


    // =====================================================
    // CALCULATE SCORE
    // =====================================================

    function calculateScore() {

        let correctCount = 0;

        questions.forEach(function (question, index) {

            const correctIndex =
                getQuestionCorrectIndex(question);

            const selectedIndex = userAnswers[index];

            if (
                correctIndex !== -1 &&
                selectedIndex === correctIndex
            ) {

                correctCount++;

            }

        });

        return correctCount;

    }


    // =====================================================
    // SHOW RESULT MESSAGE
    // =====================================================

    function showResultMessage() {

        resultAnimation.innerHTML = "";

        if (score >= 26) {

            resultTitle.textContent = "Outstanding! 🎉";

            resultMessage.textContent =
                "Amazing work! You've mastered this quiz. " +
                "Keep shining and reaching new heights!";

            resultAnimation.textContent = "🏆";

            resultScreen.classList.add("excellent-result");

            createConfetti();

        } else if (score > 20) {

            resultTitle.textContent = "Great Effort! 🌟";

            resultMessage.textContent =
                "You're doing really well! Keep practising, " +
                "keep learning, and you'll get even better!";

            resultAnimation.textContent = "⭐";

            resultScreen.classList.add("good-result");

        } else {

            resultTitle.textContent = "Keep Learning! 💜";

            resultMessage.textContent =
                "Don't give up! Every attempt makes you stronger. " +
                "Learn from your mistakes and try again next time!";

            resultAnimation.textContent = "💪";

            resultScreen.classList.add("try-again-result");

        }

    }


    // =====================================================
    // SCORE ANIMATION
    // =====================================================

    function animateScore() {

        let current = 0;

        const duration = 1200;
        const steps = Math.max(score, 1);
        const interval = duration / steps;

        finalScore.textContent = "0";

        const counter = setInterval(function () {

            current++;

            finalScore.textContent = Math.min(current, score);

            if (current >= score) {

                clearInterval(counter);

            }

        }, interval);

    }


    // =====================================================
    // CONFETTI ANIMATION
    // =====================================================

    function createConfetti() {

        for (let i = 0; i < 65; i++) {

            const piece = document.createElement("span");

            piece.className = "quiz-confetti";

            piece.textContent =
                ["✦", "✧", "●", "★"][Math.floor(Math.random() * 4)];

            piece.style.left = Math.random() * 100 + "%";

            piece.style.animationDelay =
                Math.random() * 2 + "s";

            piece.style.animationDuration =
                (2 + Math.random() * 3) + "s";

            resultScreen.appendChild(piece);

        }

    }


    // =====================================================
    // REVIEW ANSWERS
    // =====================================================

    function showAnswerReview() {

        reviewList.innerHTML = "";

        questions.forEach(function (question, index) {

            const selectedIndex = userAnswers[index];

            const correctIndex =
                getQuestionCorrectIndex(question);

            const options = getOptions(question);

            const isCorrect =
                correctIndex !== -1 &&
                selectedIndex === correctIndex;

            const card = document.createElement("article");

            card.className = "answer-review-card";

            card.classList.add(
                isCorrect ? "review-correct" : "review-wrong"
            );


            // Review heading
            const heading = document.createElement("div");

            heading.className = "review-question-heading";


            const questionNumber = document.createElement("span");

            questionNumber.className = "review-question-number";

            questionNumber.textContent =
                `Question ${index + 1}`;


            const status = document.createElement("span");

            status.className = "review-status";

            status.textContent =
                isCorrect ? "✓ Correct" : "✕ Incorrect";


            heading.appendChild(questionNumber);
            heading.appendChild(status);


            // Question text
            const questionText = document.createElement("h3");

            questionText.className = "review-question-text";

            questionText.textContent = question.question;


            // Selected answer
            const selectedText = document.createElement("p");

            selectedText.className = "review-selected-answer";

            if (selectedIndex !== null) {

                selectedText.textContent =
                    "Your answer: " + options[selectedIndex];

            } else {

                selectedText.textContent = "Your answer: Not answered";

            }


            card.appendChild(heading);
            card.appendChild(questionText);
            card.appendChild(selectedText);


            // Correct answer when wrong
            if (!isCorrect) {

                const correctText = document.createElement("p");

                correctText.className = "review-correct-answer";

                if (correctIndex !== -1) {

                    correctText.textContent =
                        "✓ Correct answer: " + options[correctIndex];

                } else {

                    correctText.textContent =
                        "Correct answer could not be identified.";

                }

                card.appendChild(correctText);

            }


            reviewList.appendChild(card);

        });

    }


    // =====================================================
    // SAVE SCORE AUTOMATICALLY
    // =====================================================

    async function saveScore() {

        if (savingScore) {
            return;
        }

        savingScore = true;

        const data = {

            score: score,

            total_questions: questions.length,

            category: getCategory()

        };

        try {

            const response = await fetch("/save-score", {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify(data)

            });

            const result = await response.json();

            if (!response.ok || !result.success) {

                throw new Error(
                    result.message || "Unable to save score."
                );

            }

            console.log("Quiz score saved successfully.");

        } catch (error) {

            console.error("Score saving failed:", error);

            savingScore = false;

            const saveError = document.createElement("p");

            saveError.className = "quiz-save-error";

            saveError.textContent =
                "Your result is shown, but saving failed. " +
                "Please check your connection and try again.";

            resultScreen.appendChild(saveError);

        }

    }


    // =====================================================
    // FINISH QUIZ
    // =====================================================

    async function finishQuiz() {

        if (finished) {
            return;
        }

        finished = true;

        // Calculate score
        score = calculateScore();

        const percentage = Math.round(
            (score / questions.length) * 100
        );

        // Complete progress
        if (progressFill) {

            progressFill.style.width = "100%";

        }

        if (progressPercent) {

            progressPercent.textContent = "100%";

        }

        // Hide quiz workspace
        if (quizWorkspace) {

            quizWorkspace.style.display = "none";

        }

        // Show result screen
        if (resultScreen) {

            resultScreen.style.display = "block";

        } else {

            console.error("Quiz result screen not found.");

            return;

        }

        // Display scores
        finalScore.textContent = "0";

        totalScore.textContent = questions.length;

        resultPercentage.textContent =
            `${percentage}% Score`;

        // Result message
        showResultMessage();

        // Score animation
        animateScore();

        // Answer review
        showAnswerReview();

        // Save automatically
        await saveScore();

        // Scroll to result
        window.scrollTo({

            top: 0,

            behavior: "smooth"

        });

    }


    // =====================================================
    // RETRY QUIZ
    // =====================================================

    retryButton.addEventListener("click", function () {

        window.location.reload();

    });


    // =====================================================
    // LEADERBOARD
    // =====================================================

    leaderboardButton.addEventListener("click", function () {

        window.location.href = "/leaderboard";

    });


    // =====================================================
    // START QUIZ
    // =====================================================

    showQuestion();

});