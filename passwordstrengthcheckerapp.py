import tkinter as tk
from tkinter import messagebox

def check_strength():
    pwd = password_entry.get()
    length = len(pwd)

    if length == 0:
        messagebox.showerror("Error", "Password cannot be empty!")
        return

    if length < 6:
        strength = "Weak Password ❌"
    elif 6 <= length <= 10:
        strength = "Medium Password ⚠️"
    else:
        strength = "Strong Password ✅"

    strength_label.config(text=f"{strength} (Length: {length})")

# --------------- UI SETUP ---------------

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("350x180")
root.resizable(False, False)

tk.Label(root, text="Enter Password:").pack(pady=5)
password_entry = tk.Entry(root, show="*", width=25)
password_entry.pack()

tk.Button(root, text="Check Strength", command=check_strength).pack(pady=10)

strength_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
strength_label.pack()

root.mainloop()