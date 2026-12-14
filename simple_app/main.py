from flask import Flask
from simple_app.todo_api import app

if __name__ == '__main__':
    app.run(debug=True)
