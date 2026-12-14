from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory storage for todos
todos = []

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Retrieve the list of todo items."""
    return jsonify(todos)

@app.route('/api/todos', methods=['POST'])
def create_todo():
    """Create a new todo item."""
    data = request.get_json()
    if not data or 'task' not in data:
        return jsonify({'error': 'Invalid data'}), 400
    
    new_todo = {
        'id': len(todos) + 1,
        'task': data['task']
    }
    todos.append(new_todo)
    return jsonify(new_todo), 201

@app.route('/')
def index():
    """Serve the todo page."""
    return app.send_static_file('index.html')

if __name__ == "__main__":
    app.run(debug=True, port=5000)
