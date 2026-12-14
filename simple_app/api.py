from flask import Flask, jsonify, request
from todos import TodoStore

app = Flask(__name__)
todo_store = TodoStore()

@app.route('/api/todos', methods=['GET'])
def get_todos():
    todos = todo_store.get_all()
    return jsonify([{'id': t.id, 'title': t.title, 'description': t.description, 'status': t.status, 'user_id': t.user_id} for t in todos])

@app.route('/api/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    todo = todo_store.create(data['title'], data['description'], data['user_id'])
    return jsonify({'id': todo.id, 'title': todo.title, 'description': todo.description, 'status': todo.status, 'user_id': todo.user_id}), 201

@app.route('/api/todos/<int:id>', methods=['PUT'])
def update_todo_status(id):
    data = request.get_json()
    status = data.get('status')
    todo = todo_store.update_status(id, status)
    if todo:
        return jsonify({'id': todo.id, 'title': todo.title, 'description': todo.description, 'status': todo.status, 'user_id': todo.user_id})
    return jsonify({'error': 'Todo not found'}), 404
