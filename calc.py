import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="ridge", justify="right")
entry.pack(fill="x", padx=10, pady=10)

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '=', '+')
]

frame = tk.Frame(root)
frame.pack()

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == "=":
            b = tk.Button(row_frame, text=btn, font=("Arial", 18),
                          command=calculate)
        else:
            b = tk.Button(row_frame, text=btn, font=("Arial", 18),
                          command=lambda b=btn: click(b))
        b.pack(side="left", expand=True, fill="both")

clear_btn = tk.Button(root, text="Clear", font=("Arial", 18),
                      bg="red", fg="white", command=clear)
clear_btn.pack(fill="x", padx=10, pady=10)

# Run app
root.mainloop()
