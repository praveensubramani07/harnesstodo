# harnesstodo

A simple, static Todo application built with plain HTML, CSS, and JavaScript.

## Features

- **Add Tasks**: Enter a new task in the input field and click 'Add Task'.
- **Mark Complete**: Click 'Done' to mark a task as complete (strikethrough style applied).
- **Undo Completion**: Click 'Undo' to mark a task as incomplete again.
- **Delete Tasks**: Click 'Delete' to remove a task from the list (with confirmation).
- **Persistence**: All tasks are saved to the browser's `localStorage`, so data persists across page reloads.

## Architecture

This is a client-side only application.
- **HTML**: Semantic structure for the task list and input form.
- **CSS**: Basic styling for layout and visual feedback (e.g., completed tasks).
- **JavaScript**: Handles DOM manipulation, event listeners, and `localStorage` interaction.

## Running the App

Simply open `index.html` in any modern web browser. No server or build process is required.
