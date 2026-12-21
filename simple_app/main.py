import tkinter as tk
import todo_db

def on_button_click():
    task_content = entry.get()
    if task_content:
        todo_db.add_task(task_content)
        entry.delete(0, tk.END)
        label.config(text="Task added successfully!")
    else:
        label.config(text="Please enter a task.")

def main():
    root = tk.Tk()
    root.title("Simple App")
    root.geometry("300x250")

    label = tk.Label(root, text="Hello, World!")
    label.pack(pady=20)

    entry = tk.Entry(root, width=30)
    entry.pack(pady=10)

    button = tk.Button(root, text="Add Task", command=on_button_click)
    button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
