import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get()
    if task:
        tasks_list.insert(tk.END, task)
        entry.delete(0, tk.END)

def delete_task():
    try:
        selected_index = tasks_list.curselection()[0]
        tasks_list.delete(selected_index)
    except IndexError:
        messagebox.showwarning("Warning", "No task selected")

def toggle_complete():
    try:
        selected_index = tasks_list.curselection()[0]
        current_text = tasks_list.get(selected_index)
        if current_text.startswith("[x] "):
            tasks_list.delete(selected_index)
            tasks_list.insert(selected_index, current_text[4:])
        else:
            tasks_list.delete(selected_index)
            tasks_list.insert(selected_index, f"[x] {current_text}")
    except IndexError:
        messagebox.showwarning("Warning", "No task selected")

def main():
    root = tk.Tk()
    root.title("Todo App")
    root.geometry("400x300")

    # Input Frame
    input_frame = tk.Frame(root)
    input_frame.pack(pady=10)

    entry = tk.Entry(input_frame, width=30)
    entry.pack(side=tk.LEFT, padx=5)

    add_button = tk.Button(input_frame, text="Add", command=add_task)
    add_button.pack(side=tk.LEFT)

    # Task List
    tasks_list = tk.Listbox(root, width=50, height=10)
    tasks_list.pack(pady=10)

    # Button Frame
    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)

    complete_button = tk.Button(button_frame, text="Mark Complete", command=toggle_complete)
    complete_button.pack(side=tk.LEFT, padx=5)

    delete_button = tk.Button(button_frame, text="Delete", command=delete_task)
    delete_button.pack(side=tk.LEFT, padx=5)

    root.mainloop()

if __name__ == "__main__":
    main()
