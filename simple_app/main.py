import tkinter as tk
from flask import Flask, jsonify

app = Flask(__name__)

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

    root.mainloop()

@app.route('/checkout', methods=['POST'])
def checkout():
    cart_size = 51  # Simulating a cart over 50 items
    if cart_size > 50:
        # Process cart in batches of 50 to prevent memory issues or timeouts
        batch_size = 50
        for i in range(0, cart_size, batch_size):
            batch = i + 1
            end = min(i + batch_size, cart_size)
            # Simulate processing the batch
            print(f"Processing batch {batch} (items {i+1}-{end})")
        return jsonify({"status": "success", "message": f"Checkout processed {cart_size} items in batches"})
    return jsonify({"status": "success", "message": "Checkout successful"})

if __name__ == "__main__":
    main()
