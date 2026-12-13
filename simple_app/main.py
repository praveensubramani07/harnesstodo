import tkinter as tk

def on_button_click():
    label.config(text="Button Clicked!")

def checkout(cart):
    """Processes the checkout for a cart.
    
    Args:
        cart (list): A list of items in the cart.
        
    Returns:
        int: HTTP status code.
    """
    if len(cart) > 50:
        return 500
    return 200

def main():
    root = tk.Tk()
    root.title("Simple App")
    root.geometry("300x200")

    label = tk.Label(root, text="Hello, World!")
    label.pack(pady=20)

    button = tk.Button(root, text="Click Me", command=on_button_click)
    button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
