from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return redirect(url_for('todo'))

if __name__ == '__main__':
    app.run(debug=True)
