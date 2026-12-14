from flask import Blueprint, jsonify, request

# In-memory storage for todos
todos = [
    {"id": 1, "title": "Learn Flask", "completed": False},
    {"id": 2, "title": "Build a Todo App", "completed": True}
]

# Create a blueprint for todo routes
todos_bp = Blueprint('todos', __name__, url_prefix='/api/todos')

@todos_bp.route('', methods=['GET'])
def get_todos():
    """Retrieve the list of todo items."""
    return jsonify(todos)

@todos_bp.route('', methods=['POST'])
def create_todo():
    """Create a new todo item."""
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({"error": "Title is required"}), 400
    
    new_todo = {
        "id": len(todos) + 1,
        "title": data['title'],
        "completed": False
    }
    todos.append(new_todo)
    return jsonify(new_todo), 201

@todos_bp.route('/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update a todo item's status."""
    data = request.get_json()
    if not data or 'completed' not in data:
        return jsonify({"error": "Completed status is required"}), 400
    
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = data['completed']
            return jsonify(todo)
    
    return jsonify({"error": "Todo not found"}), 404
