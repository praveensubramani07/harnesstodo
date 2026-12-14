class Todo:
    def __init__(self, id, title, description, status, user_id):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.user_id = user_id

class TodoStore:
    def __init__(self):
        self.todos = []
        self.next_id = 1

    def get_all(self):
        return self.todos

    def create(self, title, description, user_id):
        todo = Todo(self.next_id, title, description, "pending", user_id)
        self.todos.append(todo)
        self.next_id += 1
        return todo

    def update_status(self, id, status):
        for todo in self.todos:
            if todo.id == id:
                todo.status = status
                return todo
        return None

    def get_by_id(self, id):
        for todo in self.todos:
            if todo.id == id:
                return todo
        return None
