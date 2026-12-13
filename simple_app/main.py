import tkinter as tk
from todo import TodoApp

class TodoUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo App")
        self.root.geometry("400x400")
        self.app = TodoApp()

        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        self.add_button = tk.Button(root, text="Add", command=self.add_item)
        self.add_button.pack(pady=5)

        self.listbox = tk.Listbox(root, height=10, width=50)
        self.listbox.pack(pady=10)
        self.listbox.bind("<Double-Button-1>", self.toggle_item)

        self.delete_button = tk.Button(root, text="Delete", command=self.delete_item)
        self.delete_button.pack(pady=5)

        self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for i, todo in enumerate(self.app.get_todos()):
            status = "[x] " if todo["completed"] else "[ ] "
            self.listbox.insert(tk.END, f"{status}{todo['text']}")

    def add_item(self):
        text = self.entry.get()
        if text:
            self.app.add_todo(text)
            self.entry.delete(0, tk.END)
            self.refresh_list()

    def toggle_item(self, event):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            self.app.toggle_todo(index)
            self.refresh_list()

    def delete_item(self):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            self.app.delete_todo(index)
            self.refresh_list()

def main():
    root = tk.Tk()
    app = TodoUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
