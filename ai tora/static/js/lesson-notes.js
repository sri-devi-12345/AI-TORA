document.addEventListener("DOMContentLoaded", () => {
const lessonShell = document.querySelector("[data-learning-topic-id]");
const toggleButton = document.getElementById("notes-toggle");
const notesPanel = document.getElementById("notes-panel");
const notesTextarea = document.getElementById("lesson-note-text");
const saveButton = document.getElementById("save-lesson-note");
const statusMessage = document.getElementById("lesson-notes-status");


if (
    !lessonShell ||
    !toggleButton ||
    !notesPanel ||
    !notesTextarea ||
    !saveButton ||
    !statusMessage
) {
    return;
}

const topicId = Number(lessonShell.dataset.learningTopicId);
const lessonIndex = Number(lessonShell.dataset.lessonIndex);

let isSaving = false;

function showStatus(message, isError = false) {
    statusMessage.textContent = message;
    statusMessage.style.color = isError ? "#ff6b6b" : "#00f6ff";
}

function getNotesUrl() {
    const params = new URLSearchParams({
        topic_id: String(topicId),
        lesson_index: String(lessonIndex)
    });

    return `/api/lesson-notes?${params.toString()}`;
}

async function loadNotes() {
    showStatus("Loading your notes...");

    try {
        const response = await fetch(getNotesUrl(), {
            method: "GET",
            headers: {
                "Accept": "application/json"
            },
            credentials: "same-origin"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.message || "Unable to load your notes."
            );
        }

        notesTextarea.value = result.note || "";
        showStatus(
            result.updated_at
                ? `Last saved: ${result.updated_at}`
                : "No notes saved for this lesson yet."
        );
    } catch (error) {
        showStatus(error.message, true);
    }
}

async function saveNotes() {
    if (isSaving) {
        return;
    }

    isSaving = true;
    saveButton.disabled = true;
    showStatus("Saving your notes...");

    try {
        const response = await fetch("/api/lesson-notes", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            credentials: "same-origin",
            body: JSON.stringify({
                topic_id: topicId,
                lesson_index: lessonIndex,
                note: notesTextarea.value
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.message || "Unable to save your notes."
            );
        }

        showStatus(result.message || "Your notes have been saved!");
    } catch (error) {
        showStatus(error.message, true);
    } finally {
        isSaving = false;
        saveButton.disabled = false;
    }
}

toggleButton.addEventListener("click", async () => {
    const isOpening = notesPanel.hidden;

    notesPanel.hidden = !isOpening;
    toggleButton.setAttribute("aria-expanded", String(isOpening));
    toggleButton.textContent = isOpening
        ? "✖ Close Notes"
        : "✏️ Open Notes";

    if (isOpening) {
        await loadNotes();
    }
});

saveButton.addEventListener("click", saveNotes);


});
