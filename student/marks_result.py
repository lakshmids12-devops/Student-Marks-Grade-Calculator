
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Student Marks & Grade Calculator")
root.geometry("550x700")
root.configure(bg="#151A25")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="STUDENT GRADE CALCULATOR",
    font=("Arial", 19, "bold"),
    bg="#151A25",
    fg="white"
)
title.pack(pady=20)

# Student Name
tk.Label(
    root,
    text="Student Name",
    font=("Arial", 12),
    bg="#151A25",
    fg="white"
).pack(pady=5)

name_entry = tk.Entry(
    root,
    font=("Arial", 13),
    width=30,
    justify="center"
)
name_entry.pack(pady=8)

# Subject Marks
entries = []

for i in range(1, 6):
    tk.Label(
        root,
        text=f"Subject {i} Marks",
        font=("Arial", 11),
        bg="#151A25",
        fg="white"
    ).pack(pady=3)

    entry = tk.Entry(
        root,
        font=("Arial", 12),
        width=20,
        justify="center"
    )
    entry.pack(pady=3)
    entries.append(entry)

# Result Display
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 13, "bold"),
    bg="#151A25",
    fg="white",
    justify="center"
)
result_label.pack(pady=10)


# Enter Name Function
def enter_name():
    if not name_entry.get().strip():
        messagebox.showwarning(
            "Warning",
            "Please enter student name."
        )
        name_entry.focus_set()
        return

    enter_btn.pack_forget()
    calculate_btn.pack(pady=8)
    entries[0].focus_set()


# Calculate Function
def calculate(event=None):

    name = name_entry.get().strip()

    if not name:
        messagebox.showwarning("Warning", "Enter student name.")
        return

    try:
        marks = [int(entry.get()) for entry in entries]

        for mark in marks:
            if mark < 0 or mark > 100:
                messagebox.showerror(
                    "Invalid Marks",
                    "Enter marks between 0 and 100."
                )
                return

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter marks in all five subjects."
        )
        return

    total = sum(marks)
    average = total / 5
    percentage = (total / 500) * 100

    # Subject-level Fail Rule
    failed_subjects = [
        i + 1 for i, mark in enumerate(marks) if mark < 25
    ]

    if failed_subjects:
        grade = "FAIL"
        color = "#FF5252"

        failed_text = "Failed Subject(s): " + ", ".join(
            str(i) for i in failed_subjects
        )

    else:
        failed_text = ""

        if percentage >= 90:
            grade = "A Grade"
        elif percentage >= 75:
            grade = "B Grade"
        elif percentage >= 60:
            grade = "C Grade"
        else:
            grade = "PASS"

        color = "#4CAF50"

    result_label.config(
        text=(
            f"Student: {name}\n"
            f"Total: {total}/500\n"
            f"Average: {average:.2f}\n"
            f"Percentage: {percentage:.2f}%\n"
            f"Grade: {grade}\n"
            f"{failed_text}"
        ),
        fg=color
    )

    calculate_btn.pack_forget()
    new_student_btn.pack(pady=8)


# New Student Function
def new_student():

    name_entry.delete(0, tk.END)

    for entry in entries:
        entry.delete(0, tk.END)

    result_label.config(text="")

    new_student_btn.pack_forget()
    calculate_btn.pack_forget()

    enter_btn.pack(pady=8)
    name_entry.focus_set()


# Focus Next Entry
def focus_next(event, next_entry):
    next_entry.focus_set()
    return "break"


# Buttons
enter_btn = tk.Button(
    root,
    text="ENTER →",
    font=("Arial", 12, "bold"),
    bg="#2878D0",
    fg="white",
    width=20,
    height=1,
    command=enter_name
)

calculate_btn = tk.Button(
    root,
    text="CALCULATE",
    font=("Arial", 12, "bold"),
    bg="#159B72",
    fg="white",
    width=20,
    height=1,
    command=calculate
)

new_student_btn = tk.Button(
    root,
    text="NEW STUDENT ↻",
    font=("Arial", 12, "bold"),
    bg="#2878D0",
    fg="white",
    width=20,
    height=1,
    command=new_student
)

# Enter Key Navigation
name_entry.bind(
    "<Return>",
    lambda event: (enter_name(), "break")
)

for i in range(4):
    entries[i].bind(
        "<Return>",
        lambda event, next_entry=entries[i + 1]:
        focus_next(event, next_entry)
    )

entries[4].bind("<Return>", calculate)

# Start Program
enter_btn.pack(pady=8)
name_entry.focus_set()

root.mainloop()
