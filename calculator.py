import tkinter as tk

# ---------- Window Setup ----------
root = tk.Tk()
root.title("Animated Calculator")
root.geometry("360x520")
root.resizable(False, False)
root.configure(bg="#1e1e2f")

# ---------- Display ----------
display = tk.Entry(
    root,
    font=("Segoe UI", 28),
    bg="#2c2c3e",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)
display.pack(fill="both", ipadx=8, ipady=20, padx=15, pady=20)

# ---------- Functions ----------
def append(value):
    display.insert(tk.END, value)

def clear_display():
    display.delete(0, tk.END)

def delete_last():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# ---------- Hover Effect ----------
def on_enter(e):
    e.widget["bg"] = "#444466"

def on_leave(e):
    e.widget["bg"] = "#3b3b55"

# ---------- Buttons Layout ----------
buttons_frame = tk.Frame(root, bg="#1e1e2f")
buttons_frame.pack()

buttons = [
    ('C', 1, 0), ('⌫', 1, 1), ('%', 1, 2), ('/', 1, 3),
    ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('*', 2, 3),
    ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('-', 3, 3),
    ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
    ('0', 5, 0), ('.', 5, 1), ('=', 5, 2)
]

for (text, row, col) in buttons:
    action = None
    if text == "C":
        action = clear_display
    elif text == "⌫":
        action = delete_last
    elif text == "=":
        action = calculate
    else:
        action = lambda x=text: append(x)

    btn = tk.Button(
        buttons_frame,
        text=text,
        font=("Segoe UI", 18),
        bg="#3b3b55",
        fg="white",
        activebackground="#555577",
        activeforeground="white",
        bd=0,
        width=5,
        height=2,
        command=action
    )

    btn.grid(row=row, column=col, padx=8, pady=8)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# Make "=" wider
buttons_frame.grid_columnconfigure(2, weight=1)

# ---------- Keyboard Support ----------
def key_event(event):
    key = event.char
    if key in "0123456789+-*/.%":
        append(key)
    elif event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        delete_last()
    elif event.keysym == "Escape":
        clear_display()

root.bind("<Key>", key_event)

root.mainloop()
