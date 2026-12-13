import tkinter as tk
from calculator import Calculator

def on_button_click():
    label.config(text="Button Clicked!")

def main():
    root = tk.Tk()
    root.title("Simple App")
    root.geometry("300x200")

    label = tk.Label(root, text="Hello, World!")
    label.pack(pady=20)

    button = tk.Button(root, text="Click Me", command=on_button_click)
    button.pack(pady=10)

    # Initialize and pack the Calculator
    calc = Calculator(root)
    calc.pack(fill=tk.BOTH, expand=True)

    root.mainloop()

if __name__ == "__main__":
    main()
