import tkinter as tk

def add_task():
    task = entry.get()
    if task:
        tasks_list.insert(tk.END, task)
        entry.delete(0, tk.END)

def delete_task():
    selection = tasks_list.curselection()
    if selection:
        tasks_list.delete(selection[0])

def main():
    global tasks_list, entry
    root = tk.Tk()
    root.title("Simple Todo App")
    root.geometry("400x300")

    # Task List
    tasks_list = tk.Listbox(root, width=40, height=10)
    tasks_list.pack(pady=10)

    # Input Entry
    entry = tk.Entry(root, width=40)
    entry.pack(pady=5)

    # Add Button
    add_button = tk.Button(root, text="Add Task", command=add_task)
    add_button.pack(pady=5)

    # Delete Button
    delete_button = tk.Button(root, text="Delete Task", command=delete_task)
    delete_button.pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
