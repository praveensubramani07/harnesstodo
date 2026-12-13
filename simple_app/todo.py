import json
import os

class TodoApp:
    def __init__(self):
        self.todos = []
        self.filename = "todos.json"
        self.load_todos()

    def load_todos(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    self.todos = json.load(f)
            except (json.JSONDecodeError, IOError):
                self.todos = []

    def save_todos(self):
        with open(self.filename, "w") as f:
            json.dump(self.todos, f)

    def add_todo(self, text):
        self.todos.append({"text": text, "completed": False})
        self.save_todos()

    def delete_todo(self, index):
        if 0 <= index < len(self.todos):
            del self.todos[index]
            self.save_todos()

    def toggle_todo(self, index):
        if 0 <= index < len(self.todos):
            self.todos[index]["completed"] = not self.todos[index]["completed"]
            self.save_todos()

    def get_todos(self):
        return self.todos
