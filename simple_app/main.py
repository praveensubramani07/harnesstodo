import tkinter as tk
from flask import Flask
from simple_app.pages.todo import render_todo_page
from simple_app.api import create_todo, delete_todo

app = Flask(__name__)

# Initialize Flask app
@app.route('/')
def home():
    return "Welcome to the Simple App!"

@app.route('/todos')
def todo_page():
    return render_todo_page()

def on_button_click():
    label.config(text="Button Clicked!")

def main():
    root = tk.Tk()
    root.title("Simple App")
    root.geometry("400x300")

    # Navigation Frame
    nav_frame = tk.Frame(root)
    nav_frame.pack(fill=tk.X, padx=10, pady=10)

    tk.Button(nav_frame, text="Home", command=lambda: show_page('home')).pack(side=tk.LEFT)
    tk.Button(nav_frame, text="Todos", command=lambda: show_page('todos')).pack(side=tk.LEFT, padx=10)

    # Content Frame
    content_frame = tk.Frame(root)
    content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    # Home Page
    def render_home():
        content_frame.winfo_children()[0].destroy()
        frame = tk.Frame(content_frame)
        frame.pack(fill=tk.BOTH, expand=True)
        tk.Label(frame, text="Hello, World!").pack(pady=20)
        tk.Button(frame, text="Click Me", command=on_button_click).pack(pady=10)
        return frame

    # Todo Page
    def render_todos():
        content_frame.winfo_children()[0].destroy()
        return render_todo_page(content_frame)

    # Page Router
    def show_page(page):
        if page == 'home':
            render_home()
        elif page == 'todos':
            render_todos()

    # Initialize Home
    render_home()

    root.mainloop()

if __name__ == "__main__":
    main()
