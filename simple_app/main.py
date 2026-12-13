import tkinter as tk
from todo import TodoApp

def on_button_click():
    label.config(text="Button Clicked!")

def main():
    root = tk.Tk()
    root.title("Simple App")
    root.geometry("400x300")

    todo_app = TodoApp()

    label = tk.Label(root, text="Hello, World!")
    label.pack(pady=20)

    button = tk.Button(root, text="Click Me", command=on_button_click)
    button.pack(pady=10)

    # Todo App UI Elements
    entry = tk.Entry(root)
    entry.pack(pady=5)

    add_button = tk.Button(root, text="Add Todo", command=lambda: add_todo_logic(entry, todo_app))
    add_button.pack(pady=5)

    listbox = tk.Listbox(root)
    listbox.pack(pady=5)

    def update_listbox():
        listbox.delete(0, tk.END)
        for todo in todo_app.view_todos():
            status = "[x] " if todo["completed"] else "[ ] "
            listbox.insert(tk.END, f"{status}{todo['text']}")

    def add_todo_logic(entry_widget, app):
        text = entry_widget.get()
        if text:
            app.add_todo(text)
            entry_widget.delete(0, tk.END)
            update_listbox()

    def toggle_todo_logic(event):
        selection = listbox.curselection()
        if selection:
            index = selection[0]
            todo_app.toggle_todo(index)
            update_listbox()

    def delete_todo_logic(event):
        selection = listbox.curselection()
        if selection:
            index = selection[0]
            todo_app.delete_todo(index)
            update_listbox()

    listbox.bind("<Double-1>", toggle_todo_logic)
    listbox.bind("<Delete>", delete_todo_logic)

    root.mainloop()

if __name__ == "__main__":
    main()
