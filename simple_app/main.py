import tkinter as tk
from tkinter import messagebox
from .models import Task


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo App")
        self.tasks = []

        # UI Elements
        self.task_entry = tk.Entry(root, width=50)
        self.task_entry.pack(pady=10)

        self.add_button = tk.Button(root, text="Add Task", command=self.add_task)
        self.add_button.pack(pady=5)

        self.task_listbox = tk.Listbox(root, width=50)
        self.task_listbox.pack(pady=10)

        self.task_listbox.bind('<<ListboxSelect>>', self.on_select)

        self.toggle_button = tk.Button(root, text="Toggle Complete", command=self.toggle_complete)
        self.toggle_button.pack(pady=5)

        self.delete_button = tk.Button(root, text="Delete Task", command=self.delete_task)
        self.delete_button.pack(pady=5)

        self.render_tasks()

    def add_task(self):
        content = self.task_entry.get()
        if content:
            self.tasks.append(Task(content))
            self.task_entry.delete(0, tk.END)
            self.render_tasks()
        else:
            messagebox.showwarning("Warning", "Please enter a task content.")

    def render_tasks(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            status = "[x]" if task.completed else "[ ]"
            self.task_listbox.insert(tk.END, f"{status} {task.content}")

    def on_select(self, event):
        pass

    def toggle_complete(self):
        selection = self.task_listbox.curselection()
        if selection:
            index = selection[0]
            self.tasks[index].completed = not self.tasks[index].completed
            self.render_tasks()

    def delete_task(self):
        selection = self.task_listbox.curselection()
        if selection:
            index = selection[0]
            del self.tasks[index]
            self.render_tasks()
