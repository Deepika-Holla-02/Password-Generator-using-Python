import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip


def generate_password(length=12, strength="strong", exclude_confusing=True):
    """Generate a random password with given options."""
    letters_lower = string.ascii_lowercase
    letters_upper = string.ascii_uppercase
    numbers = string.digits
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?"

    # Remove confusing characters
    if exclude_confusing:
        letters_lower = letters_lower.replace("l", "")
        letters_upper = letters_upper.replace("O", "")
        numbers = numbers.replace("0", "").replace("1", "")

    if strength == "easy":
        char_pool = letters_lower + letters_upper
    elif strength == "medium":
        char_pool = letters_lower + letters_upper + numbers
    else:  # strong
        char_pool = letters_lower + letters_upper + numbers + symbols

    password = []

    # Enforce strong rules
    if strength == "strong":
        password.append(random.choice(letters_lower))
        password.append(random.choice(letters_upper))
        password.append(random.choice(numbers))
        password.append(random.choice(symbols))

    while len(password) < length:
        password.append(random.choice(char_pool))

    random.shuffle(password)
    return "".join(password)


def on_generate():
    try:
        length = int(length_var.get())
        strength = strength_var.get()
        count = int(count_var.get())
        if length < 4:
            messagebox.showwarning("Weak Length", "Password length should be at least 4!")
            return

        password_box.delete(1.0, tk.END)
        for i in range(count):
            pwd = generate_password(length, strength)
            password_box.insert(tk.END, f"{i+1}. {pwd}\n")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers!")


def copy_password():
    pwd = password_box.get("1.0", tk.END).strip()
    if pwd:
        last_pwd = pwd.splitlines()[-1].split(". ", 1)[-1]
        pyperclip.copy(last_pwd)
        messagebox.showinfo("Copied", "Last password copied to clipboard!")
    else:
        messagebox.showwarning("No Password", "Generate a password first!")


# Tkinter UI 
root = tk.Tk()
root.title("🔐 Advanced Password Generator")

# Window size
window_width, window_height = 500, 400

# Center the window
center_x = (root.winfo_screenwidth() - window_width) // 2
center_y = (root.winfo_screenheight() - window_height) // 2

root.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")
root.resizable(False, False)

# Styles
style = ttk.Style()
style.configure("TButton", font=("Arial", 10), padding=6)
style.configure("TLabel", font=("Arial", 10))
style.configure("TCombobox", padding=4)

# Frame
frame = ttk.Frame(root, padding=20)
frame.pack(fill="both", expand=True)

# Password Length
ttk.Label(frame, text="Password Length:").grid(row=0, column=0, sticky="w", pady=5)
length_var = tk.StringVar(value="12")
ttk.Entry(frame, textvariable=length_var, width=10).grid(row=0, column=1, sticky="w")

# Strength
ttk.Label(frame, text="Strength:").grid(row=1, column=0, sticky="w", pady=5)
strength_var = tk.StringVar(value="strong")
strength_menu = ttk.Combobox(frame, textvariable=strength_var, values=["easy", "medium", "strong"], state="readonly", width=10)
strength_menu.grid(row=1, column=1, sticky="w")

# Count
ttk.Label(frame, text="Number of Passwords:").grid(row=2, column=0, sticky="w", pady=5)
count_var = tk.StringVar(value="1")
ttk.Entry(frame, textvariable=count_var, width=10).grid(row=2, column=1, sticky="w")

# Buttons
ttk.Button(frame, text="Generate", command=on_generate).grid(row=3, column=0, pady=10, sticky="w")
ttk.Button(frame, text="Copy Last Password", command=copy_password).grid(row=3, column=1, pady=10, sticky="w")

# Output Box
ttk.Label(frame, text="Generated Password(s):").grid(row=4, column=0, sticky="w", pady=5)
password_box = tk.Text(frame, height=10, width=50, wrap="word", font=("Consolas", 10))
password_box.grid(row=5, column=0, columnspan=2, pady=5)

root.mainloop()
