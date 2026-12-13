import tkinter as tk

def on_button_click():
    label.config(text="Button Clicked!")

def on_key_press(event):
    label.config(text="Key Pressed!")

def main():
    root = tk.Tk()
    root.title("Simple App")
    root.geometry("300x200")

    label = tk.Label(root, text="Hello, World!")
    label.pack(pady=20)

    button = tk.Button(root, text="Click Me", command=on_button_click)
    button.pack(pady=10)

    root.bind("<Key>", on_key_press)

    root.mainloop()

if __name__ == "__main__":
    main()
