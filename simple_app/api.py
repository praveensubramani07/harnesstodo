from simple_app.models import Todo

# In-memory storage for todos
_todos = []

def get_todos():
    return _todos

def create_todo(title):
    new_todo = Todo(title)
    _todos.append(new_todo)
    return new_todo

def delete_todo(todo_id):
    global _todos
    _todos = [t for t in _todos if t.id != todo_id]
    return True
