"use strict";

/* =========================================================
   AI TORA — AI ASSISTANT
   Flask backend: app.py
   Preserves chat history, AI responses, code copying,
   conversation menus, topic suggestions and sidebar resizing.
   ========================================================= */

document.addEventListener("DOMContentLoaded", () => {

    // -------------------------------------------------------
    // 1. HTML ELEMENTS
    // -------------------------------------------------------

    const $ = (selector, root = document) =>
        root.querySelector(selector);

    const $$ = (selector, root = document) =>
        [...root.querySelectorAll(selector)];

    const sidebar = $("#sidebar");
    const sidebarOverlay = $("#sidebarOverlay");
    const sidebarResizer = $("#sidebarResizer");

    const openSidebarButton = $("#openSidebar");
    const closeSidebarButton = $("#closeSidebar");

    const newChatButton = $("#newChatButton");
    const chatHistory = $("#chatHistory");

    const chatTitle = $("#chatTitle");
    const chatScroll = $("#chatScroll");

    const welcomeScreen = $("#welcomeScreen");
    const messagesContainer = $("#messages");

    const messageInput = $("#messageInput");
    const sendButton = $("#sendButton");
    const characterCount = $("#characterCount");

    const renameDialog = $("#renameDialog");
    const renameInput = $("#renameInput");
    const confirmRenameButton = $("#confirmRename");
    const cancelRenameButton = $("#cancelRename");

    const deleteDialog = $("#deleteDialog");
    const deleteDialogMessage = $("#deleteDialogMessage");
    const confirmDeleteButton = $("#confirmDelete");
    const cancelDeleteButton = $("#cancelDelete");

    const MAX_MESSAGE_LENGTH = 5000;

    // -------------------------------------------------------
    // 2. CHAT STATE
    // -------------------------------------------------------

    let conversations = [];
    let currentConversationId = null;

    let isSending = false;
    let abortController = null;
    let requestVersion = 0;

    let pendingDeleteConversation = null;
    let pendingRenameConversation = null;

    function createConversation() {
        return {
            id: null,
            title: "New chat",
            messages: [],
            loaded: true
        };
    }

    let activeDraft = createConversation();

    function getCurrentConversation() {
        if (currentConversationId === null) {
            return activeDraft;
        }

        return conversations.find(
            conversation =>
                Number(conversation.id) ===
                Number(currentConversationId)
        ) || null;
    }

    function getOrCreateConversation() {
        let conversation = getCurrentConversation();

        if (!conversation) {
            activeDraft = createConversation();
            currentConversationId = null;
            conversation = activeDraft;
        }

        return conversation;
    }

    // -------------------------------------------------------
    // 3. SAFE HTML AND API HELPERS
    // -------------------------------------------------------

    function escapeHTML(value) {
        return String(value ?? "").replace(
            /[&<>"']/g,
            character => ({
                "&": "&amp;",
                "<": "&lt;",
                ">": "&gt;",
                '"': "&quot;",
                "'": "&#39;"
            })[character]
        );
    }

    async function apiRequest(url, options = {}) {
        const headers = {
            Accept: "application/json",
            ...(options.headers || {})
        };

        if (options.body && !headers["Content-Type"]) {
            headers["Content-Type"] = "application/json";
        }

        const response = await fetch(url, {
            ...options,
            credentials: "same-origin",
            headers
        });

        let data = {};

        try {
            data = await response.json();
        } catch {
            // The server did not return JSON.
        }

        if (response.status === 401) {
            window.location.href = "/login";
            throw new Error("Please log in again.");
        }

        if (!response.ok || data.success === false) {
            throw new Error(
                data.error ||
                data.message ||
                `Request failed (${response.status}).`
            );
        }

        return data;
    }

    // -------------------------------------------------------
    // 4. NOTIFICATIONS
    // -------------------------------------------------------

    function showNotification(message, type = "info") {
        let toast = $("#aiToraNotification");

        if (!toast) {
            toast = document.createElement("div");
            toast.id = "aiToraNotification";
            toast.setAttribute("role", "status");
            toast.setAttribute("aria-live", "polite");

            Object.assign(toast.style, {
                position: "fixed",
                right: "24px",
                bottom: "24px",
                zIndex: "99999",
                maxWidth: "min(360px, calc(100vw - 32px))",
                padding: "12px 16px",
                borderRadius: "10px",
                fontSize: "13px",
                lineHeight: "1.5",
                background: "#171b24",
                color: "#f1f4fa",
                border: "1px solid #343a46",
                boxShadow: "0 8px 30px rgba(0,0,0,.35)",
                opacity: "0",
                transform: "translateY(8px)",
                transition:
                    "opacity .2s ease, transform .2s ease"
            });

            document.body.appendChild(toast);
        }

        clearTimeout(toast._timer);

        toast.textContent = message;

        if (type === "error") {
            toast.style.borderColor = "#ff7883";
        } else if (type === "success") {
            toast.style.borderColor = "#43e8a0";
        } else {
            toast.style.borderColor = "#343a46";
        }

        toast.style.opacity = "1";
        toast.style.transform = "translateY(0)";

        toast._timer = setTimeout(() => {
            toast.style.opacity = "0";
            toast.style.transform = "translateY(8px)";
        }, 2800);
    }

    // -------------------------------------------------------
    // 5. CLIPBOARD
    // -------------------------------------------------------

    async function copyText(text) {
        try {
            if (navigator.clipboard && window.isSecureContext) {
                await navigator.clipboard.writeText(text);
            } else {
                const textarea =
                    document.createElement("textarea");

                textarea.value = text;
                textarea.setAttribute("readonly", "");

                Object.assign(textarea.style, {
                    position: "fixed",
                    left: "-9999px",
                    top: "0",
                    opacity: "0"
                });

                document.body.appendChild(textarea);
                textarea.select();

                const copied =
                    document.execCommand("copy");

                textarea.remove();

                if (!copied) {
                    throw new Error("Copy failed.");
                }
            }

            showNotification("Copied to clipboard!", "success");

        } catch (error) {
            console.error("Copy error:", error);

            showNotification(
                "Unable to copy automatically.",
                "error"
            );
        }
    }

    // -------------------------------------------------------
    // 6. MARKDOWN RENDERING
    // -------------------------------------------------------

    function renderInlineMarkdown(text) {
        let html = escapeHTML(text);

        // Inline code
        html = html.replace(
            /`([^`\n]+)`/g,
            "<code>$1</code>"
        );

        // Bold
        html = html.replace(
            /\*\*(.+?)\*\*/g,
            "<strong>$1</strong>"
        );

        html = html.replace(
            /__(.+?)__/g,
            "<strong>$1</strong>"
        );

        // Italic
        html = html.replace(
            /(^|[^*])\*([^*\n]+)\*(?!\*)/g,
            "$1<em>$2</em>"
        );

        // Links
        html = html.replace(
            /\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g,
            (match, label, rawURL) => {
                try {
                    const url = new URL(rawURL);

                    if (
                        url.protocol !== "http:" &&
                        url.protocol !== "https:"
                    ) {
                        return label;
                    }

                    return (
                        `<a href="${escapeHTML(url.href)}" ` +
                        `target="_blank" ` +
                        `rel="noopener noreferrer">${label}</a>`
                    );

                } catch {
                    return label;
                }
            }
        );

        return html;
    }

    function renderMarkdown(markdown) {
        const lines = String(markdown ?? "")
            .replace(/\r\n/g, "\n")
            .split("\n");

        const output = [];

        let paragraph = [];
        let listItems = [];
        let listType = null;

        let inCode = false;
        let codeLanguage = "";
        let codeLines = [];

        function flushParagraph() {
            if (!paragraph.length) return;

            output.push(
                `<p>${paragraph
                    .map(renderInlineMarkdown)
                    .join("<br>")}</p>`
            );

            paragraph = [];
        }

        function flushList() {
            if (!listItems.length) return;

            const tag = listType === "ol" ? "ol" : "ul";

            output.push(
                `<${tag}>` +
                listItems.map(
                    item =>
                        `<li>${renderInlineMarkdown(item)}</li>`
                ).join("") +
                `</${tag}>`
            );

            listItems = [];
            listType = null;
        }

        // Each code block gets exactly one Copy code button.
        function flushCode() {
            const language =
                escapeHTML(codeLanguage.trim() || "Code");

            const code =
                escapeHTML(codeLines.join("\n"));

            output.push(`
                <div class="code-block ai-code-block">
                    <div class="code-block-header ai-code-header">
                        <span>${language}</span>

                        <button
                            type="button"
                            class="copy-code-button ai-copy-code"
                            data-copy-code
                            aria-label="Copy code"
                        >Copy code</button>
                    </div>

                    <pre><code>${code}</code></pre>
                </div>
            `);

            codeLines = [];
            codeLanguage = "";
        }

        for (const line of lines) {
            const fence = line.match(/^\s*```(.*)$/);

            if (fence) {
                if (!inCode) {
                    flushParagraph();
                    flushList();

                    inCode = true;
                    codeLanguage = fence[1];
                } else {
                    flushCode();
                    inCode = false;
                }

                continue;
            }

            if (inCode) {
                codeLines.push(line);
                continue;
            }

            if (!line.trim()) {
                flushParagraph();
                flushList();
                continue;
            }

            // Headings
            const heading = line.match(/^(#{1,6})\s+(.+)$/);

            if (heading) {
                flushParagraph();
                flushList();

                const level = heading[1].length;

                output.push(
                    `<h${level}>` +
                    renderInlineMarkdown(heading[2]) +
                    `</h${level}>`
                );

                continue;
            }

            // Bullet lists
            if (/^\s*[-*+]\s+/.test(line)) {
                flushParagraph();

                if (listType && listType !== "ul") {
                    flushList();
                }

                listType = "ul";

                listItems.push(
                    line.replace(/^\s*[-*+]\s+/, "")
                );

                continue;
            }

            // Numbered lists
            if (/^\s*\d+[.)]\s+/.test(line)) {
                flushParagraph();

                if (listType && listType !== "ol") {
                    flushList();
                }

                listType = "ol";

                listItems.push(
                    line.replace(/^\s*\d+[.)]\s+/, "")
                );

                continue;
            }

            // Blockquotes
            if (/^\s*>\s?/.test(line)) {
                flushParagraph();
                flushList();

                output.push(
                    `<blockquote>` +
                    renderInlineMarkdown(
                        line.replace(/^\s*>\s?/, "")
                    ) +
                    `</blockquote>`
                );

                continue;
            }

            paragraph.push(line);
        }

        if (inCode) {
            flushCode();
        }

        flushParagraph();
        flushList();

        return output.join("");
    }

    // -------------------------------------------------------
    // 7. MESSAGE ELEMENTS
    // -------------------------------------------------------

    function createMessageElement(message) {
        const role =
            message.role === "assistant"
                ? "assistant"
                : "user";

        const row = document.createElement("article");

        row.className =
            `message-row ${role} ai-message ai-message-${role}`;

        row.dataset.role = role;

        if (message.error) {
            row.classList.add("error");
        }

        if (role === "assistant") {
            const avatar = document.createElement("div");

            avatar.className = "message-avatar";
            avatar.textContent = "✦";

            row.appendChild(avatar);
        }

        const content = document.createElement("div");

        content.className =
            "message-content ai-message-content";

        const author = document.createElement("div");

        author.className = "message-author";
        author.textContent =
            role === "user" ? "You" : "AI Tora";

        const bubble = document.createElement("div");

        bubble.className = "message-bubble";

        if (role === "user") {
            // User content is text, not HTML.
            bubble.textContent = message.content;
        } else {
            bubble.innerHTML = renderMarkdown(message.content);
        }

        content.append(author, bubble);
        row.appendChild(content);

        return row;
    }

    // -------------------------------------------------------
    // 8. WELCOME SCREEN AND CHAT DISPLAY
    // -------------------------------------------------------

    function showWelcomeScreen() {
        if (welcomeScreen) {
            welcomeScreen.hidden = false;
            welcomeScreen.style.display = "";
        }

        if (messagesContainer) {
            messagesContainer.replaceChildren();
        }
    }

    function hideWelcomeScreen() {
        if (welcomeScreen) {
            welcomeScreen.hidden = true;
            welcomeScreen.style.display = "none";
        }
    }

    function updateChatTitle() {
        if (!chatTitle) return;

        const conversation = getCurrentConversation();

        chatTitle.textContent =
            conversation && conversation.messages.length
                ? conversation.title || "AI Tutor"
                : "AI Tutor";

        chatTitle.title = chatTitle.textContent;
    }

    function renderConversation() {
        if (!messagesContainer) return;

        const previousScrollTop =
            chatScroll ? chatScroll.scrollTop : 0;

        const conversation = getCurrentConversation();
        const messages = conversation?.messages || [];

        messagesContainer.replaceChildren();

        updateChatTitle();

        if (!messages.length) {
            showWelcomeScreen();

            if (chatScroll) {
                chatScroll.scrollTop = 0;
            }

            return;
        }

        hideWelcomeScreen();

        messagesContainer.hidden = false;

        messages.forEach(message => {
            messagesContainer.appendChild(
                createMessageElement(message)
            );
        });

        // Preserve the user's reading position.
        requestAnimationFrame(() => {
            if (chatScroll) {
                chatScroll.scrollTop = previousScrollTop;
            }
        });
    }

    function showTypingIndicator() {
        if (!messagesContainer) return;

        $("#typingIndicator")?.remove();

        hideWelcomeScreen();

        const row = document.createElement("article");

        row.id = "typingIndicator";
        row.className =
            "message-row assistant ai-message ai-message-assistant";

        const avatar = document.createElement("div");

        avatar.className = "message-avatar";
        avatar.textContent = "✦";

        const content = document.createElement("div");

        content.className =
            "message-content ai-message-content";

        const author = document.createElement("div");

        author.className = "message-author";
        author.textContent = "AI Tora";

        const bubble = document.createElement("div");

        bubble.className = "message-bubble";

        const dots = document.createElement("div");

        dots.className = "typing-indicator";
        dots.setAttribute(
            "aria-label",
            "AI Tora is thinking"
        );

        for (let i = 0; i < 3; i++) {
            dots.appendChild(document.createElement("span"));
        }

        bubble.appendChild(dots);

        content.append(author, bubble);
        row.append(avatar, content);

        messagesContainer.appendChild(row);
    }

    function hideTypingIndicator() {
        $("#typingIndicator")?.remove();
    }

    // -------------------------------------------------------
    // 9. INPUT STATE
    // -------------------------------------------------------

    function updateInputState() {
        if (!messageInput) return;

        const length = messageInput.value.length;

        if (characterCount) {
            characterCount.textContent =
                `${length} / ${MAX_MESSAGE_LENGTH}`;
        }

        if (sendButton) {
            sendButton.disabled =
                isSending ||
                !messageInput.value.trim() ||
                length > MAX_MESSAGE_LENGTH;
        }

        messageInput.style.height = "auto";

        messageInput.style.height =
            `${Math.min(messageInput.scrollHeight, 180)}px`;
    }

    // -------------------------------------------------------
    // 10. SIDEBAR OPEN AND CLOSE
    // -------------------------------------------------------

    function openSidebar() {
        document.body.classList.remove("sidebar-collapsed");

        sidebar?.classList.add("open");

        sidebarOverlay?.classList.add(
            "visible",
            "active"
        );

        document.body.classList.add("sidebar-open");
    }

    function closeSidebar() {
        sidebar?.classList.remove("open");

        sidebarOverlay?.classList.remove(
            "visible",
            "active"
        );

        document.body.classList.remove("sidebar-open");

        if (window.matchMedia("(min-width: 761px)").matches) {
            document.body.classList.add("sidebar-collapsed");
        }
    }

    openSidebarButton?.addEventListener("click", () => {
        const collapsed =
            document.body.classList.contains("sidebar-collapsed");

        const mobileOpen =
            sidebar?.classList.contains("open");

        if (
            collapsed ||
            (
                window.matchMedia("(max-width: 760px)").matches &&
                !mobileOpen
            )
        ) {
            openSidebar();
        } else {
            closeSidebar();
        }
    });

    closeSidebarButton?.addEventListener(
        "click",
        closeSidebar
    );

    sidebarOverlay?.addEventListener(
        "click",
        closeSidebar
    );

    // -------------------------------------------------------
    // 11. SIDEBAR RESIZING
    // -------------------------------------------------------

    const SIDEBAR_MIN_WIDTH = 240;
    const SIDEBAR_MAX_WIDTH = 430;

    let isResizingSidebar = false;

    function setSidebarWidth(width) {
        const safeWidth = Math.max(
            SIDEBAR_MIN_WIDTH,
            Math.min(SIDEBAR_MAX_WIDTH, width)
        );

        document.documentElement.style.setProperty(
            "--tora-sidebar-width",
            `${safeWidth}px`
        );

        try {
            localStorage.setItem(
                "aiToraSidebarWidth",
                String(safeWidth)
            );
        } catch (_) {
            // Local storage may be disabled.
        }
    }

    // Restore the user's previous sidebar width.
    try {
        const savedWidth = Number(
            localStorage.getItem("aiToraSidebarWidth")
        );

        if (
            savedWidth >= SIDEBAR_MIN_WIDTH &&
            savedWidth <= SIDEBAR_MAX_WIDTH
        ) {
            setSidebarWidth(savedWidth);
        }
    } catch (_) {}

    if (sidebarResizer && sidebar) {
        sidebarResizer.addEventListener(
            "pointerdown",
            event => {
                if (
                    window.matchMedia("(max-width: 760px)").matches ||
                    document.body.classList.contains("sidebar-collapsed")
                ) {
                    return;
                }

                isResizingSidebar = true;

                document.body.classList.add(
                    "sidebar-resizing"
                );

                sidebarResizer.setAttribute(
                    "aria-valuenow",
                    String(Math.round(
                        sidebar.getBoundingClientRect().width
                    ))
                );

                event.preventDefault();
            }
        );

        // Listen on window so dragging continues even if
        // the pointer moves away from the resize handle.
        window.addEventListener(
            "pointermove",
            event => {
                if (!isResizingSidebar) return;

                setSidebarWidth(event.clientX);
            }
        );

        function stopSidebarResize() {
            if (!isResizingSidebar) return;

            isResizingSidebar = false;

            document.body.classList.remove(
                "sidebar-resizing"
            );
        }

        window.addEventListener(
            "pointerup",
            stopSidebarResize
        );

        window.addEventListener(
            "pointercancel",
            stopSidebarResize
        );

        sidebarResizer.addEventListener(
            "keydown",
            event => {
                const currentWidth =
                    sidebar.getBoundingClientRect().width;

                if (event.key === "ArrowLeft") {
                    event.preventDefault();

                    setSidebarWidth(currentWidth - 16);
                }

                if (event.key === "ArrowRight") {
                    event.preventDefault();

                    setSidebarWidth(currentWidth + 16);
                }

                if (event.key === "Escape") {
                    event.preventDefault();

                    closeSidebar();
                }
            }
        );
    }

    // -------------------------------------------------------
    // 12. THREE-DOT CONVERSATION MENUS
    // -------------------------------------------------------

    function closeAllConversationMenus(except = null) {
        $$(".conversation-menu").forEach(menu => {
            if (menu !== except) {
                menu.hidden = true;
            }
        });

        $$(".conversation-menu-trigger").forEach(button => {
            const menu =
                button.parentElement?.querySelector(
                    ".conversation-menu"
                );

            if (menu !== except) {
                button.setAttribute(
                    "aria-expanded",
                    "false"
                );
            }
        });
    }

    function createMenuButton(
        label,
        action,
        className = ""
    ) {
        const button = document.createElement("button");

        button.type = "button";

        button.className =
            `conversation-menu-item ${className}`.trim();

        // Text only: no emojis.
        button.textContent = label;

        button.addEventListener("click", async event => {
            event.stopPropagation();

            closeAllConversationMenus();

            try {
                await action();
            } catch (error) {
                showNotification(
                    error.message || "Something went wrong.",
                    "error"
                );
            }
        });

        return button;
    }

    function createConversationMenu(conversation) {
        const wrapper = document.createElement("div");

        wrapper.className = "conversation-menu-wrapper";

        const trigger = document.createElement("button");

        trigger.type = "button";
        trigger.className = "conversation-menu-trigger";
        trigger.textContent = "⋯";

        trigger.setAttribute(
            "aria-label",
            "Conversation options"
        );

        trigger.setAttribute(
            "aria-haspopup",
            "true"
        );

        trigger.setAttribute(
            "aria-expanded",
            "false"
        );

        const menu = document.createElement("div");

        menu.className = "conversation-menu";
        menu.hidden = true;

        menu.append(
            createMenuButton(
                "Rename",
                () => renameConversation(conversation)
            ),
            createMenuButton(
                "Delete",
                () => deleteConversation(conversation),
                "danger"
            )
        );

        trigger.addEventListener("click", event => {
            event.stopPropagation();

            const shouldOpen = menu.hidden;

            closeAllConversationMenus(menu);

            menu.hidden = !shouldOpen;

            trigger.setAttribute(
                "aria-expanded",
                String(shouldOpen)
            );
        });

        wrapper.append(trigger, menu);

        return wrapper;
    }

    document.addEventListener("click", event => {
        if (
            !event.target.closest(
                ".conversation-menu-wrapper"
            )
        ) {
            closeAllConversationMenus();
        }
    });

    document.addEventListener("keydown", event => {
        if (event.key === "Escape") {
            closeAllConversationMenus();
        }
    });

    // -------------------------------------------------------
    // 13. RENAME DIALOG
    // -------------------------------------------------------

    function renameConversation(conversation) {
        if (!conversation || conversation.id === null) {
            return;
        }

        pendingRenameConversation = conversation;

        if (!renameDialog || !renameInput) {
            showNotification(
                "Rename dialog is unavailable.",
                "error"
            );

            return;
        }

        renameInput.value =
            conversation.title || "New chat";

        renameDialog.hidden = false;

        renameInput.focus();
        renameInput.select();
    }

    async function confirmRenameConversation() {
        const conversation = pendingRenameConversation;

        if (!conversation) return;

        const title = renameInput.value.trim();

        if (!title) {
            showNotification(
                "Chat name cannot be empty.",
                "error"
            );

            return;
        }

        if (title.length > 100) {
            showNotification(
                "Chat name must contain 100 characters or fewer.",
                "error"
            );

            return;
        }

        confirmRenameButton.disabled = true;

        try {
            const data = await apiRequest(
                `/api/ai-conversations/${conversation.id}`,
                {
                    method: "PATCH",
                    body: JSON.stringify({ title })
                }
            );

            conversation.title =
                data.conversation?.title ||
                data.title ||
                title;

            renameDialog.hidden = true;

            pendingRenameConversation = null;

            renderConversationHistory();
            updateChatTitle();

            showNotification(
                "Conversation renamed successfully!",
                "success"
            );

        } catch (error) {
            showNotification(
                error.message || "Could not rename conversation.",
                "error"
            );

        } finally {
            confirmRenameButton.disabled = false;
        }
    }

    confirmRenameButton?.addEventListener(
        "click",
        confirmRenameConversation
    );

    cancelRenameButton?.addEventListener("click", () => {
        renameDialog.hidden = true;
        pendingRenameConversation = null;
    });

    renameInput?.addEventListener("keydown", event => {
        if (event.key === "Enter") {
            event.preventDefault();
            confirmRenameConversation();
        }

        if (event.key === "Escape") {
            renameDialog.hidden = true;
            pendingRenameConversation = null;
        }
    });

    // -------------------------------------------------------
    // 14. DELETE DIALOG
    // -------------------------------------------------------

    function deleteConversation(conversation) {
        if (!conversation || conversation.id === null) {
            return;
        }

        pendingDeleteConversation = conversation;

        if (deleteDialog) {
            if (deleteDialogMessage) {
                deleteDialogMessage.textContent =
                    `Delete "${conversation.title || "New chat"}"? ` +
                    "This will permanently delete its messages.";
            }

            deleteDialog.hidden = false;
        }
    }

    async function confirmDeleteConversation() {
        const conversation = pendingDeleteConversation;

        if (!conversation) return;

        confirmDeleteButton.disabled = true;

        try {
            await apiRequest(
                `/api/ai-conversations/${conversation.id}`,
                { method: "DELETE" }
            );

            const deletedId = Number(conversation.id);

            conversations = conversations.filter(
                item => Number(item.id) !== deletedId
            );

            if (
                Number(currentConversationId) === deletedId
            ) {
                currentConversationId = null;
                activeDraft = createConversation();

                renderConversation();
            }

            deleteDialog.hidden = true;
            pendingDeleteConversation = null;

            renderConversationHistory();

            showNotification(
                "Conversation deleted successfully!",
                "success"
            );

        } catch (error) {
            showNotification(
                error.message || "Could not delete conversation.",
                "error"
            );

        } finally {
            confirmDeleteButton.disabled = false;
        }
    }

    confirmDeleteButton?.addEventListener(
        "click",
        confirmDeleteConversation
    );

    cancelDeleteButton?.addEventListener("click", () => {
        deleteDialog.hidden = true;
        pendingDeleteConversation = null;
    });

    // -------------------------------------------------------
    // 15. LOAD CHAT HISTORY FROM FLASK
    // -------------------------------------------------------

    async function loadConversationHistory() {
        const data = await apiRequest(
            "/api/ai-conversations"
        );

        const serverItems =
            Array.isArray(data.conversations)
                ? data.conversations
                : [];

        const previousConversations = conversations;

        conversations = serverItems.map(item => {
            const id = Number(item.id);

            const existing = previousConversations.find(
                conversation =>
                    Number(conversation.id) === id
            );

            return {
                ...existing,
                ...item,
                id,
                title: item.title || "New chat",

                // Preserve messages already displayed locally.
                messages: existing?.messages || [],

                loaded: existing?.loaded || false
            };
        });

        renderConversationHistory();
    }

    function renderConversationHistory() {
        if (!chatHistory) return;

        chatHistory.replaceChildren();

        const entries = [...conversations];

        if (
            activeDraft &&
            activeDraft.messages.length === 0 &&
            currentConversationId === null
        ) {
            entries.unshift(activeDraft);
        }

        if (!entries.length) {
            const empty = document.createElement("div");

            empty.className = "history-empty";

            empty.textContent =
                "Your conversations will appear here.";

            chatHistory.appendChild(empty);

            return;
        }

        entries.forEach(conversation => {
            const row = document.createElement("div");

            row.className = "conversation-history-row";

            const isActive =
                conversation.id === null
                    ? currentConversationId === null
                    : Number(conversation.id) ===
                      Number(currentConversationId);

            if (isActive) {
                row.classList.add("active");
            }

            const openButton =
                document.createElement("button");

            openButton.type = "button";

            openButton.className =
                "history-item conversation-history-item";

            openButton.textContent =
                conversation.title || "New chat";

            openButton.title = openButton.textContent;

            openButton.addEventListener("click", async () => {
                if (isSending) {
                    showNotification(
                        "Wait for the current response to finish.",
                        "info"
                    );

                    return;
                }

                if (conversation.id === null) {
                    currentConversationId = null;
                    activeDraft = conversation;

                    renderConversation();
                    renderConversationHistory();

                    closeSidebar();

                } else {
                    await openConversation(conversation.id);
                }
            });

            row.appendChild(openButton);

            if (conversation.id !== null) {
                row.appendChild(
                    createConversationMenu(conversation)
                );
            }

            chatHistory.appendChild(row);
        });
    }

    // -------------------------------------------------------
    // 16. OPEN AN EXISTING CONVERSATION
    // -------------------------------------------------------

    async function openConversation(conversationId) {
        if (isSending) return;

        const version = ++requestVersion;

        try {
            const id = Number(conversationId);

            const data = await apiRequest(
                `/api/ai-conversations/${encodeURIComponent(id)}`
            );

            if (version !== requestVersion) return;

            const item = data.conversation || {};

            currentConversationId = Number(item.id ?? id);

            let conversation = conversations.find(
                entry =>
                    Number(entry.id) === currentConversationId
            );

            if (!conversation) {
                conversation = {
                    id: currentConversationId,
                    title: item.title || "New chat",
                    messages: [],
                    loaded: true
                };

                conversations.unshift(conversation);
            }

            conversation.title =
                item.title || conversation.title || "New chat";

            conversation.messages =
                (Array.isArray(data.messages) ? data.messages : [])
                    .map(message => ({
                        role:
                            message.role === "assistant"
                                ? "assistant"
                                : "user",

                        content: String(message.content ?? "")
                    }));

            conversation.loaded = true;

            activeDraft = createConversation();

            renderConversation();
            renderConversationHistory();

            closeSidebar();

        } catch (error) {
            console.error(
                "Could not open conversation:",
                error
            );

            showNotification(
                error.message || "Could not open this conversation.",
                "error"
            );
        }
    }

    // -------------------------------------------------------
    // 17. START A NEW CHAT
    // -------------------------------------------------------

    function startNewChat() {
        if (isSending) {
            showNotification(
                "Wait for the current AI response to finish.",
                "info"
            );

            return;
        }

        requestVersion++;

        currentConversationId = null;
        activeDraft = createConversation();

        if (messageInput) {
            messageInput.value = "";
            messageInput.disabled = false;
        }

        renderConversation();
        renderConversationHistory();

        closeSidebar();

        updateInputState();

        messageInput?.focus();
    }

    newChatButton?.addEventListener(
        "click",
        startNewChat
    );

    // -------------------------------------------------------
    // 18. SEND MESSAGE TO AI TORA
    // -------------------------------------------------------

    async function sendMessage(suggestedText = null) {
        if (!messageInput || isSending) return;

        const text = String(
            suggestedText !== null
                ? suggestedText
                : messageInput.value
        ).trim();

        if (!text) return;

        if (text.length > MAX_MESSAGE_LENGTH) {
            showNotification(
                `Messages are limited to ${MAX_MESSAGE_LENGTH} characters.`,
                "error"
            );

            return;
        }

        const conversation = getOrCreateConversation();

        const version = ++requestVersion;

        const originalId = conversation.id;

        isSending = true;

        abortController = new AbortController();

        messageInput.value = "";
        messageInput.disabled = true;

        updateInputState();

        if (!conversation.messages.length) {
            conversation.title =
                text.length > 60
                    ? `${text.slice(0, 60).trim()}…`
                    : text;
        }

        // Immediately display the user's message.
        conversation.messages.push({
            role: "user",
            content: text
        });

        renderConversation();
        renderConversationHistory();

        showTypingIndicator();
        updateInputState();

        try {
            const payload = {
                message: text
            };

            if (
                originalId !== null &&
                originalId !== undefined
            ) {
                payload.conversation_id = Number(originalId);
            }

            // This endpoint matches app.py.
            const data = await apiRequest(
                "/api/ai-chat",
                {
                    method: "POST",
                    signal: abortController.signal,
                    body: JSON.stringify(payload)
                }
            );

            if (version !== requestVersion) return;

            const answer =
                data.answer ??
                data.response ??
                data.message;

            if (
                typeof answer !== "string" ||
                !answer.trim()
            ) {
                throw new Error(
                    "AI Tora returned an empty response."
                );
            }

            const returnedId = Number(
                data.conversation_id
            );

            if (
                !Number.isSafeInteger(returnedId) ||
                returnedId <= 0
            ) {
                throw new Error(
                    "The server did not return a valid conversation ID."
                );
            }

            // Store the server-generated conversation ID.
            conversation.id = returnedId;

            // Keep the AI answer in the current conversation.
            conversation.messages.push({
                role: "assistant",
                content: answer
            });

            conversation.loaded = true;

            currentConversationId = returnedId;

            // Add the conversation to local history BEFORE
            // refreshing the sidebar from the server.
            const existingIndex = conversations.findIndex(
                item => Number(item.id) === returnedId
            );

            if (existingIndex >= 0) {
                conversations[existingIndex] = conversation;
            } else {
                conversations.unshift(conversation);
            }

            if (activeDraft === conversation) {
                activeDraft = createConversation();
            }

            // Render the answer immediately.
            renderConversation();
            renderConversationHistory();

            // Refresh titles/history without discarding messages.
            try {
                await loadConversationHistory();

                const refreshed = conversations.find(
                    item => Number(item.id) === returnedId
                );

                if (
                    refreshed &&
                    (!refreshed.messages ||
                        refreshed.messages.length === 0)
                ) {
                    refreshed.messages =
                        conversation.messages.slice();

                    refreshed.loaded = true;
                }

            } catch (historyError) {
                // The AI response is already displayed.
                console.error(
                    "History refresh failed:",
                    historyError
                );
            }

            if (version === requestVersion) {
                currentConversationId = returnedId;

                renderConversation();
                renderConversationHistory();
            }

        } catch (error) {
            if (version !== requestVersion) return;

            if (error.name !== "AbortError") {
                console.error(
                    "AI Tora chat error:",
                    error
                );

                conversation.messages.push({
                    role: "assistant",
                    content:
                        error.message ||
                        "Something went wrong. Please try again.",
                    error: true
                });

                renderConversation();

                showNotification(
                    error.message ||
                    "AI Tora could not respond.",
                    "error"
                );
            }

        } finally {
            if (version === requestVersion) {
                isSending = false;
                abortController = null;

                hideTypingIndicator();

                if (messageInput) {
                    messageInput.disabled = false;
                }

                updateInputState();
                renderConversationHistory();

                messageInput?.focus();
            }
        }
    }

    // -------------------------------------------------------
    // 19. SEND BUTTON AND KEYBOARD
    // -------------------------------------------------------

    sendButton?.addEventListener(
        "click",
        () => sendMessage()
    );

    messageInput?.addEventListener(
        "input",
        updateInputState
    );

    messageInput?.addEventListener(
        "keydown",
        event => {
            if (
                event.key === "Enter" &&
                !event.shiftKey &&
                !event.isComposing
            ) {
                event.preventDefault();

                if (!sendButton?.disabled) {
                    sendMessage();
                }
            }
        }
    );

    // -------------------------------------------------------
    // 20. TOPIC SUGGESTIONS
    // -------------------------------------------------------

    // Clicking a topic sends it directly to AI Tora.
    // It no longer merely fills the typing box.

    $$("[data-prompt]").forEach(button => {
        button.addEventListener("click", () => {
            if (isSending) return;

            const prompt =
                button.dataset.prompt || "";

            if (prompt.trim()) {
                sendMessage(prompt);
            }
        });
    });

    // -------------------------------------------------------
    // 21. CODE COPY BUTTONS
    // -------------------------------------------------------

    // Only copy buttons inside individual code blocks work here.
    // No separate whole-response Copy button is generated.

    messagesContainer?.addEventListener(
        "click",
        event => {
            const button = event.target.closest(
                "[data-copy-code]"
            );

            if (!button) return;

            const code = button
                .closest(".ai-code-block")
                ?.querySelector("pre code")
                ?.textContent;

            if (typeof code === "string") {
                copyText(code);
            }
        }
    );

    // -------------------------------------------------------
    // 22. CLOSE SIDEBAR AFTER SELECTING AN ACTION
    // -------------------------------------------------------

    sidebar?.addEventListener("click", event => {
        const action = event.target.closest("button, a");

        if (!action) return;

        if (
            action.id === "openSidebar" ||
            action.id === "closeSidebar" ||
            action.classList.contains(
                "conversation-menu-trigger"
            )
        ) {
            return;
        }

        // Do not close the sidebar when choosing Rename/Delete.
        if (action.closest(".conversation-menu")) {
            return;
        }

        if (
            window.matchMedia("(max-width: 760px)").matches
        ) {
            closeSidebar();
        }
    });

    // -------------------------------------------------------
    // 23. INITIALIZE
    // -------------------------------------------------------

    async function initializeChat() {
        updateInputState();
        showWelcomeScreen();

        try {
            await loadConversationHistory();
        } catch (error) {
            console.error(
                "Could not initialize AI Tora:",
                error
            );

            if (chatHistory) {
                chatHistory.replaceChildren();

                const empty = document.createElement("div");

                empty.className =
                    "history-empty chat-history-error";

                empty.textContent =
                    "Couldn't load chat history. Try refreshing.";

                chatHistory.appendChild(empty);
            }
        }

        renderConversationHistory();
    }

    initializeChat();

});