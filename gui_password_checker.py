import tkinter as tk
from tkinter import messagebox

def check_password():
    password = entry.get()

    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()-_=+[]{};:,.<>?/" for c in password)

    score = 0
    if length >= 8: score += 1
    if has_upper: score += 1
    if has_lower: score += 1
    if has_digit: score += 1
    if has_special: score += 1

    if score <= 2:
        result = "❌ Weak Password"
    elif score <= 4:
        result = "⚠️ Medium Password"
    else:
        result = "✅ Strong Password"

    messagebox.showinfo("Result", result)

# GUI window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("350x200")

label = tk.Label(root, text="Enter Password:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, show="*", width=30)
entry.pack(pady=5)

button = tk.Button(root, text="Check Strength", command=check_password)
button.pack(pady=20)

root.mainloop()
