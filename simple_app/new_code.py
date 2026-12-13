import tkinter as tk


def on_button_click():
    """Updates the label text when the button is clicked."""
    label.config(text="Button Clicked!")


def main():
    """Main function to initialize and run the GUI application."""
    root = tk.Tk()
    root.title("Simple App")
    root.geometry("300x200")

    # Create a label displaying 'Hello, World!'
    label = tk.Label(root, text="Hello, World!")
    label.pack(pady=20)

    # Create a button that calls on_button_click when pressed
    button = tk.Button(root, text="Click Me", command=on_button_click)
    button.pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
