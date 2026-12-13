import tkinter as tk
from calculator import Calculator

def on_button_click():
    label.config(text="Button Clicked!")

def main():
    root = tk.Tk()
    root.title("Simple App")
    root.geometry("300x400")

    label = tk.Label(root, text="Hello, World!")
    label.pack(pady=20)

    button = tk.Button(root, text="Click Me", command=on_button_click)
    button.pack(pady=10)

    # Calculator Integration
    calc = Calculator()
    calc_frame = tk.Frame(root)
    calc_frame.pack(pady=20)

    display_var = tk.StringVar()
    display_var.set(str(calc.result))
    display = tk.Label(calc_frame, textvariable=display_var, font=('Arial', 14), width=15, relief="sunken", anchor="e")
    display.pack(pady=5)

    # Button Grid
    buttons = [
        '7', '8', '9', '/',
        '4', '5', '6', '*',
        '1', '2', '3', '-',
        'C', '0', '=', '+'
    ]

    for i, btn_text in enumerate(buttons):
        btn = tk.Button(calc_frame, text=btn_text, width=5, height=2, command=lambda t=btn_text: handle_calc_button(t, calc, display_var))
        btn.grid(row=i // 4, column=i % 4, padx=5, pady=5)

    root.mainloop()

def handle_calc_button(text, calc, display_var):
    try:
        num = float(text)
        calc.add(num)
    except ValueError:
        if text == 'C':
            calc.clear()
        elif text == '=':
            pass # Result is already updated by the last operation
        else:
            # Handle operators
            # For simplicity in this demo, we assume the user enters the full expression or we just update the display
            # A full implementation would track the current operation state.
            # Here we just update the display to show the last result or the operator pressed.
            pass
    display_var.set(str(calc.result))

if __name__ == "__main__":
    main()
