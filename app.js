const SAMPLE_TASKS = [
    { id: 1, text: "Design the new landing page", completed: false },
    { id: 2, text: "Review pull requests", completed: true },
    { id: 3, text: "Update documentation", completed: false }
];

const todoForm = document.getElementById("todoForm");
const taskInput = document.getElementById("taskInput");
const todoList = document.getElementById("todoList");
const themeToggle = document.getElementById("themeToggle");
const sunIcon = document.getElementById("sunIcon");
const moonIcon = document.getElementById("moonIcon");
const taskCount = document.getElementById("taskCount");
const sidebarOpenCount = document.getElementById("sidebarOpenCount");
const sidebarDoneCount = document.getElementById("sidebarDoneCount");

document.addEventListener("DOMContentLoaded", () => {
    loadTasks();
    loadTheme();
});

todoForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const taskText = taskInput.value.trim();

    if (!taskText) {
        return;
    }

    const newTask = {
        id: Date.now(),
        text: taskText,
        completed: false
    };

    SAMPLE_TASKS.push(newTask);
    renderTasks(SAMPLE_TASKS);
    taskInput.value = "";
    taskInput.focus();
});

todoList.addEventListener("change", (event) => {
    if (event.target.type !== "checkbox") {
        return;
    }

    const id = Number(event.target.id.replace("task-", ""));
    const task = SAMPLE_TASKS.find((item) => item.id === id);

    if (!task) {
        return;
    }

    task.completed = event.target.checked;
    renderTasks(SAMPLE_TASKS);
});

todoList.addEventListener("dragover", (event) => {
    event.preventDefault();
    const afterElement = getDragAfterElement(todoList, event.clientY);
    const draggable = document.querySelector(".dragging");

    if (!draggable) {
        return;
    }

    if (afterElement == null) {
        todoList.appendChild(draggable);
    } else {
        todoList.insertBefore(draggable, afterElement);
    }
});

themeToggle.addEventListener("click", () => {
    const isLightModeClassApplied = document.body.classList.toggle("light-mode");

    if (isLightModeClassApplied) {
        sunIcon.style.display = "block";
        moonIcon.style.display = "none";
    } else {
        sunIcon.style.display = "none";
        moonIcon.style.display = "block";
    }
});

function loadTasks() {
    renderTasks(SAMPLE_TASKS);
}

function renderTasks(tasks) {
    todoList.innerHTML = "";

    const activeCount = tasks.filter((task) => !task.completed).length;
    const completedCount = tasks.filter((task) => task.completed).length;

    taskCount.textContent = `${activeCount} task${activeCount !== 1 ? "s" : ""} remaining`;
    sidebarOpenCount.textContent = String(activeCount);
    sidebarDoneCount.textContent = String(completedCount);

    if (tasks.length === 0) {
        todoList.innerHTML = '<li class="empty-message">No tasks yet. Add one above!</li>';
        return;
    }

    tasks.forEach((task) => {
        const li = document.createElement("li");
        li.className = task.completed ? "completed" : "";
        li.setAttribute("draggable", "true");
        li.dataset.id = String(task.id);

        const checkboxWrapper = document.createElement("div");
        checkboxWrapper.className = "checkbox-wrapper";
        checkboxWrapper.innerHTML = `
            <input type="checkbox" id="task-${task.id}" ${task.completed ? "checked" : ""}>
            <label for="task-${task.id}" class="custom-checkbox" aria-label="Mark ${escapeHtml(task.text)} complete">
                <svg viewBox="0 0 24 24" aria-hidden="true"><polyline points="20 6 9 17 4 12"></polyline></svg>
            </label>
        `;

        const textSpan = document.createElement("span");
        textSpan.className = "task-content";
        textSpan.textContent = task.text;

        li.appendChild(checkboxWrapper);
        li.appendChild(textSpan);
        todoList.appendChild(li);
    });

    attachDragEvents();
}

function attachDragEvents() {
    const draggables = document.querySelectorAll('li[draggable="true"]');

    draggables.forEach((draggable) => {
        draggable.addEventListener("dragstart", () => {
            draggable.classList.add("dragging");
        });

        draggable.addEventListener("dragend", () => {
            draggable.classList.remove("dragging");
            updateTaskOrder();
        });
    });
}

function updateTaskOrder() {
    const newOrderIds = Array.from(todoList.children)
        .filter((li) => !li.classList.contains("empty-message"))
        .map((li) => Number(li.dataset.id));

    const reorderedTasks = [];
    newOrderIds.forEach((id) => {
        const task = SAMPLE_TASKS.find((item) => item.id === id);
        if (task) {
            reorderedTasks.push(task);
        }
    });

    SAMPLE_TASKS.length = 0;
    SAMPLE_TASKS.push(...reorderedTasks);
}

function loadTheme() {
    sunIcon.style.display = "none";
    moonIcon.style.display = "block";
}

function getDragAfterElement(container, y) {
    const draggableElements = [...container.querySelectorAll("li:not(.dragging):not(.empty-message)")];

    return draggableElements.reduce((closest, child) => {
        const box = child.getBoundingClientRect();
        const offset = y - box.top - box.height / 2;

        if (offset < 0 && offset > closest.offset) {
            return { offset, element: child };
        }

        return closest;
    }, { offset: Number.NEGATIVE_INFINITY }).element;
}

function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}
