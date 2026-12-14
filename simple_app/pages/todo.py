import tkinter as tk
from tkinter import messagebox
from simple_app.api import get_todos, create_todo, delete_todo

def render_todo_page(root):
    frame = tk.Frame(root)
    frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

    # Title
    tk.Label(frame, text="Todo List", font=("Arial", 16, "bold")).pack(pady=(0, 20))

    # Listbox to display todos
    listbox = tk.Listbox(frame, height=10, width=50)
    listbox.pack(pady=10)

    # Input Frame
    input_frame = tk.Frame(frame)
    input_frame.pack(pady=10)

    tk.Label(input_frame, text="New Todo:").pack(side=tk.LEFT)
    entry = tk.Entry(input_frame, width=30)
    entry.pack(side=tk.LEFT, padx=5)

    # Buttons Frame
    btn_frame = tk.Frame(frame)
    btn_frame.pack(pady=10)

    def add_todo():
        title = entry.get()
        if title:
            create_todo(title)
            entry.delete(0, tk.END)
            refresh_list(listbox)
        else:
            messagebox.showwarning("Warning", "Please enter a todo title.")

    def delete_todo_action():
        selection = listbox.curselection()
        if selection:
            index = selection[0]
            todos = get_todos()
            if index < len(todos):
                delete_todo(todos[index].id)
                refresh_list(listbox)
        else:
            messagebox.showwarning("Warning", "Please select a todo to delete.")

    tk.Button(btn_frame, text="Add", command=add_todo).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Delete", command=delete_todo_action).pack(side=tk.LEFT, padx=5)

    def refresh_list(list_widget):
        list_widget.delete(0, tk.END)
        for todo in get_todos():
            status = "[x]" if todo.completed else "[ ]"
            list_widget.insert(tk.END, f"{status} {todo.title}")

    refresh_list(listbox)
    return frame
