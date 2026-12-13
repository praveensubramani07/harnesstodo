import tkinter as tk
import sqlite3
import os

# Database setup
DB_NAME = 'todos.db'

def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS todos
                          (id INTEGER PRIMARY KEY AUTOINCREMENT,
                           task TEXT NOT NULL,
                           completed INTEGER DEFAULT 0)''')
        conn.commit()
        conn.close()

def add_todo():
    task = entry.get()
    if task:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO todos (task) VALUES (?)', (task,))
        conn.commit()
        conn.close()
        entry.delete(0, tk.END)
        view_todos()

def view_todos():
    listbox.delete(0, tk.END)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT task, completed FROM todos')
    for row in cursor.fetchall():
        status = "[x]" if row[1] else "[ ]"
        listbox.insert(tk.END, f"{status} {row[0]}")
    conn.close()

def toggle_complete():
    selection = listbox.curselection()
    if selection:
        index = selection[0]
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM todos')
        row_id = cursor.fetchall()[index][0]
        cursor.execute('UPDATE todos SET completed = NOT completed WHERE id = ?', (row_id,))
        conn.commit()
        conn.close()
        view_todos()

def delete_todo():
    selection = listbox.curselection()
    if selection:
        index = selection[0]
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM todos')
        row_id = cursor.fetchall()[index][0]
        cursor.execute('DELETE FROM todos WHERE id = ?', (row_id,))
        conn.commit()
        conn.close()
        view_todos()

def main():
    init_db()
    root = tk.Tk()
    root.title("Todo App")
    root.geometry("400x400")

    tk.Label(root, text="New Task:").pack(pady=5)
    global entry
    entry = tk.Entry(root)
    entry.pack(pady=5)

    tk.Button(root, text="Add Task", command=add_todo).pack(pady=5)

    global listbox
    listbox = tk.Listbox(root, height=10)
    listbox.pack(pady=5)
    view_todos()

    tk.Button(root, text="Toggle Complete", command=toggle_complete).pack(pady=5)
    tk.Button(root, text="Delete Task", command=delete_todo).pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
