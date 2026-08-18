import tkinter as tk

# --- 1. FUNCTIONS FOR CALCULATOR LOGIC ---

def button_click(number):
    """Adds the clicked number or operator to the display screen."""
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(number))

def button_clear():
    """Clears the display screen."""
    entry.delete(0, tk.END)

def button_equal():
    """Evaluates the math expression on the screen and shows the result."""
    try:
        expression = entry.get()
        # eval() calculates the string expression automatically (e.g., "2+3" becomes 5)
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception as e:
        # Handles errors like dividing by zero or broken math syntax
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# --- 2. SETTING UP THE APP WINDOW ---

root = tk.Tk()
root.title("Simple Calculator")

# Create the display screen where numbers appear
entry = tk.Entry(root, width=16, font=("Arial", 24), borderwidth=5, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# --- 3. DEFINING THE BUTTONS ---

# We define the text, row, and column for each button
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# --- 4. CREATING AND PLACING THE BUTTONS ON A GRID ---

for (text, row, col) in buttons:
    if text == '=':
        btn = tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 14), command=button_equal)
    elif text == 'C':
        btn = tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 14), command=button_clear)
    else:
        # lambda allows us to pass the specific button text into the click function
        btn = tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 14), 
                        command=lambda t=text: button_click(t))
    
    # Place the button in the correct grid position
    btn.grid(row=row, column=col, sticky="nsew")

# Start the application loop (keeps the window open)
root.mainloop()
