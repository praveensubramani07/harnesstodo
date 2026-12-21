from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

# File-based storage for tasks
TASKS_FILE = 'tasks.json'

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f)

tasks = load_tasks()

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task = request.form.get('task')
    if task:
        tasks.append(task)
        save_tasks(tasks)
    return redirect(url_for('index'))

# API Endpoints
@app.route('/api/tasks', methods=['GET', 'POST'])
def api_tasks():
    global tasks
    if request.method == 'POST':
        task = request.json.get('task')
        if task:
            tasks.append(task)
            save_tasks(tasks)
        return '', 201
    return json.dumps(tasks), 200

@app.route('/api/tasks/<int:id>', methods=['DELETE', 'PUT'])
def api_task(id):
    global tasks
    if id < 0 or id >= len(tasks):
        return '', 404
    if request.method == 'DELETE':
        tasks.pop(id)
        save_tasks(tasks)
        return '', 204
    elif request.method == 'PUT':
        new_task = request.json.get('task')
        if new_task:
            tasks[id] = new_task
            save_tasks(tasks)
        return '', 200

if __name__ == '__main__':
    app.run(debug=True)
