from flask import Flask, render_template, request, jsonify
from simple_app.todo_api import todos_bp

app = Flask(__name__, template_folder='templates')

# Register the todo blueprint
app.register_blueprint(todos_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
