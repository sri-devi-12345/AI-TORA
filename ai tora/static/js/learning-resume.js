(() => {
    "use strict";

    const page = document.querySelector("[data-learning-topic-id]");

    if (!page) return;

    const topicId = Number(page.dataset.learningTopicId);

    if (!Number.isInteger(topicId) || topicId < 1) return;

    let saveTimer = null;
    let restoringPosition = true;
    let lastSavedPosition = -1;

    // Find the lesson currently closest to the top of the viewport.
    function getCurrentLessonIndex() {
        const lessons = document.querySelectorAll(
            "[data-lesson-index]"
        );

        let currentIndex = 0;
        let smallestDistance = Infinity;

        lessons.forEach((lesson) => {
            const rect = lesson.getBoundingClientRect();
            const distance = Math.abs(rect.top);

            if (rect.top <= window.innerHeight && distance < smallestDistance) {
                smallestDistance = distance;
                currentIndex = Number(lesson.dataset.lessonIndex);
            }
        });

        return currentIndex;
    }

    // Save the current lesson and scroll position.
    async function saveProgress() {
        if (restoringPosition) return;

        const scrollY = Math.max(0, Math.round(window.scrollY));
        const lessonIndex = getCurrentLessonIndex();

        try {
            const response = await fetch("/api/learning-resume", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                credentials: "same-origin",
                keepalive: true,
                body: JSON.stringify({
                    topic_id: topicId,
                    lesson_index: lessonIndex,
                    scroll_y: scrollY
                })
            });

            if (response.ok) {
                lastSavedPosition = scrollY;
            }
        } catch (error) {
            console.error("Could not save learning progress:", error);
        }
    }

    // Debounce saves while the user scrolls.
    function scheduleSave() {
        if (restoringPosition) return;

        clearTimeout(saveTimer);

        saveTimer = setTimeout(() => {
            const scrollY = Math.max(0, Math.round(window.scrollY));

            if (scrollY !== lastSavedPosition) {
                saveProgress();
            }
        }, 700);
    }

    // Restore the last saved position when Continue Learning is clicked.
    async function restoreProgress() {
        const params = new URLSearchParams(window.location.search);

        if (params.get("resume") !== "1") {
            restoringPosition = false;
            return;
        }

        try {
            const response = await fetch(
                `/api/learning-resume?topic_id=${topicId}`,
                { credentials: "same-origin" }
            );

            if (!response.ok) return;

            const data = await response.json();

            if (data.success && data.has_progress) {
                const savedPosition = Math.max(
                    0,
                    Number(data.scroll_y) || 0
                );

                // Wait for page layout before restoring scrolling.
                requestAnimationFrame(() => {
                    window.scrollTo({
                        top: savedPosition,
                        behavior: "auto"
                    });

                    lastSavedPosition = savedPosition;

                    setTimeout(() => {
                        restoringPosition = false;
                    }, 300);
                });
            } else {
                restoringPosition = false;
            }
        } catch (error) {
            console.error("Could not restore learning progress:", error);
            restoringPosition = false;
        } finally {
            params.delete("resume");

            const query = params.toString();

            history.replaceState(
                {},
                "",
                window.location.pathname +
                    (query ? `?${query}` : "") +
                    window.location.hash
            );
        }
    }

    window.addEventListener("scroll", scheduleSave, {
        passive: true
    });

    window.addEventListener("pagehide", () => {
        clearTimeout(saveTimer);

        if (!restoringPosition) {
            saveProgress();
        }
    });

    restoreProgress();
})();