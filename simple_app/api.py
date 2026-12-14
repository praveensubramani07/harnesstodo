from flask import Flask, request, jsonify
from simple_app.models import Todo

app = Flask(__name__)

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

@app.route('/api/todos', methods=['POST'])
def api_create_todo():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    new_todo = create_todo(data['title'])
    return jsonify({'id': new_todo.id, 'title': new_todo.title, 'completed': new_todo.completed}), 201

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def api_delete_todo(todo_id):
    if delete_todo(todo_id):
        return jsonify({'message': 'Todo deleted successfully'}), 200
    return jsonify({'error': 'Todo not found'}), 404
