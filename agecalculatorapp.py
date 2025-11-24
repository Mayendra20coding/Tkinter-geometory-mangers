import tkinter as tk
from tkinter import messagebox
from datetime import date
def calculate_age():
    try:
        d = int(day_entry.get())
        m = int(month_entry.get())
        y = int(year_entry.get())
        dob = date(y, m, d)
        today = date.today()
        age = today.year - dob.year
        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1
        messagebox.showinfo("Age", f"Your age is: {age} years")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for date, month, and year.")
root = tk.Tk()
root.title("Age Calculator")
tk.Label(root, text="Enter Day:").grid(row=0, column=0)
day_entry = tk.Entry(root)
day_entry.grid(row=0, column=1)
tk.Label(root, text="Enter Month:").grid(row=1, column=0)
month_entry = tk.Entry(root)
month_entry.grid(row=1, column=1)
tk.Label(root, text="Enter Year:").grid(row=2, column=0)
year_entry = tk.Entry(root)
year_entry.grid(row=2, column=1)
calc_button = tk.Button(root, text="Calculate Age", command=calculate_age)
calc_button.grid(row=3, column=0, columnspan=2, pady=10)
root.mainloop()