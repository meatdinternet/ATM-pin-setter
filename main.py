import tkinter as tk


root = tk.Tk()
root.title("ATM PIN Setup")
root.geometry("550x440")

# Account details
account_frame = tk.LabelFrame(root, text="Account Details", relief=tk.RAISED, bd=3)
account_frame.place(x=20, y=20, width=300, height=190)

tk.Label(account_frame, text="Name:").place(x=10, y=15)
name_entry = tk.Entry(account_frame, relief=tk.SUNKEN, bd=2)
name_entry.place(x=110, y=15, width=165)

tk.Label(account_frame, text="Account number:").place(x=10, y=55)
account_entry = tk.Entry(account_frame, relief=tk.SUNKEN, bd=2)
account_entry.place(x=110, y=55, width=165)

tk.Label(account_frame, text="PIN:").place(x=10, y=95)
pin_entry = tk.Entry(account_frame, show="*", relief=tk.SUNKEN, bd=2)
pin_entry.place(x=110, y=95, width=165)

# Keypad buttons
keypad_frame = tk.LabelFrame(root, text="Keypad", relief=tk.RAISED, bd=3)
keypad_frame.place(x=350, y=20, width=180, height=190)

for number in range(1, 10):
    row = (number - 1) // 3
    column = (number - 1) % 3
    tk.Button(
        keypad_frame,
        text=str(number),
        command=lambda digit=number: pin_entry.insert(tk.END, str(digit)),
        relief=tk.RAISED,
        bd=2,
    ).grid(row=row, column=column, padx=8, pady=5)

tk.Button(
    keypad_frame,
    text="0",
    command=lambda: pin_entry.insert(tk.END, "0"),
    relief=tk.RAISED,
    bd=2,
).grid(row=3, column=1, padx=8, pady=5)


def show_details():
    details = (
        "Name: " + name_entry.get() + "\n"
        + "Account number: " + account_entry.get() + "\n"
        + "PIN: " + "*" * len(pin_entry.get())
    )
    output.delete("1.0", tk.END)
    output.insert(tk.END, details)


tk.Button(
    root,
    text="Show entered details",
    command=show_details,
    relief=tk.RAISED,
    bd=3,
).place(x=20, y=230, width=510, height=35)

output = tk.Text(root, height=5, relief=tk.SUNKEN, bd=3)
output.place(x=20, y=285, width=510, height=125)

root.mainloop()
