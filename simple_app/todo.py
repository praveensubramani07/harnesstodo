class TodoApp:
    def __init__(self):
        self.todos = []

    def add_todo(self, text):
        self.todos.append({"text": text, "completed": False})

    def view_todos(self):
        return self.todos

    def toggle_todo(self, index):
        if 0 <= index < len(self.todos):
            self.todos[index]["completed"] = not self.todos[index]["completed"]

    def delete_todo(self, index):
        if 0 <= index < len(self.todos):
            self.todos.pop(index)
