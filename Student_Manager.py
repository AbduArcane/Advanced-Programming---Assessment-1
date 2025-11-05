# Student Manager - Assessment 1
# Editor: Abdullah Bin Asif
# Student ID: 2023882

import tkinter as tk  # Brings the tkinter module into the python program
# imports scrolledtext and message box widgets
from tkinter import scrolledtext, messagebox


def load_data(filename):  # defines the load_data function with filename as its parameter
    students = []  # a students variable to store data
    try:
        with open(filename, "r") as file:  # try to open the student data file and process each line
            lines = file.readlines()[1:]
            for line in lines:
                # splits each line into parts and clean whitespace
                parts = [x.strip() for x in line.split(",")]
                if len(parts) == 6:  # converts everything to intergers
                    sid, name, c1, c2, c3, exam = parts
                    c1, c2, c3, exam = map(int, [c1, c2, c3, exam])
                    total_cw = c1 + c2 + c3
                    total = total_cw + exam
                    # Assigns the grade based on percentage achieved
                    percent = (total / 160) * 100
                    if percent >= 70:
                        grade = "A"
                    elif percent >= 60:
                        grade = "B"
                    elif percent >= 50:
                        grade = "C"
                    elif percent >= 40:
                        grade = "D"
                    else:
                        grade = "F"
                    students.append({  # Store the processed data in this format
                        "id": sid,
                        "name": name,
                        "cw": total_cw,
                        "exam": exam,
                        "percent": round(percent, 2),
                        "grade": grade
                    })
    except FileNotFoundError:  # error handling incase file was not found
        messagebox.showerror("Error", f"File '{filename}' was not found.")
    return students


def view_all():  # defines the view_all function
    # clears the output box and displays a message incase no data is found
    output_box.delete(1.0, tk.END)
    if not students:
        output_box.insert(tk.END, "No data available.\n")
        return

    total_percent = 0  # initial percentage
    for s in students:
        output_box.insert(
            tk.END,
            f"Name: {s['name']}\n"
            f"ID: {s['id']}\n"
            f"Coursework Total: {s['cw']}\n"
            f"Exam Mark: {s['exam']}\n"
            f"Overall %: {s['percent']}\n"
            f"Grade: {s['grade']}\n"
            f"{'-'*40}\n"
        )
        total_percent += s['percent']
    avg = total_percent / len(students)  # Calculates the average
    # displays the total number of studens in the output box
    output_box.insert(tk.END, f"\nTotal Students: {len(students)}")
    # display the class average percentage
    output_box.insert(tk.END, f"\nAverage Percentage: {round(avg, 2)}%\n")


def view_individual():  # defines the view_individual function
    # get the name, removes spaces and turns it to lowercase
    name = name_entry.get().strip().lower()
    output_box.delete(1.0, tk.END)  # clears the output box
    if not name:
        messagebox.showinfo("Info", "Please enter a student name.")
        return
    found = False
    for s in students:
        # Searches for the student by name or ID
        if name in s['name'].lower() or name == s['id']:
            found = True  # if found, display the details in the following format
            output_box.insert(
                tk.END,
                f"Name: {s['name']}\n"
                f"ID: {s['id']}\n"
                f"Coursework Total: {s['cw']}\n"
                f"Exam Mark: {s['exam']}\n"
                f"Overall %: {s['percent']}\n"
                f"Grade: {s['grade']}\n"
            )
            break
    if not found:  # if not found, show the following message
        output_box.insert(tk.END, "Student not found.\n")


def highest_score():  # defines the highest_score function
    output_box.delete(1.0, tk.END)  # clears the output box
    if not students:
        return
    # finds the student with the highest percentage
    top = max(students, key=lambda x: x["percent"])
    output_box.insert(
        tk.END,
        f"Highest Score\n"
        f"Name: {top['name']}\n"
        f"ID: {top['id']}\n"
        f"Coursework Total: {top['cw']}\n"
        f"Exam Mark: {top['exam']}\n"
        f"Overall %: {top['percent']}\n"
        f"Grade: {top['grade']}\n"

    )  # displays the results in this format


def lowest_score():  # defines the lowest_score function
    output_box.delete(1.0, tk.END)  # clears the output box
    if not students:
        return
    # finds the student with the lowest percentage
    low = min(students, key=lambda x: x["percent"])
    output_box.insert(
        tk.END,
        f"Lowest Score\n"
        f"Name: {low['name']}\n"
        f"ID: {low['id']}\n"
        f"Coursework Total: {low['cw']}\n"
        f"Exam Mark: {low['exam']}\n"
        f"Overall %: {low['percent']}\n"
        f"Grade: {low['grade']}\n"

    )  # displays the results in this format


def clear_output():  # defines the clear_output function
    output_box.delete(1.0, tk.END)  # clears the output box
    name_entry.delete(0, tk.END)  # clears the name entry box


# defines the root variable as an object representing the main GUI window.
root = tk.Tk()
root.title("Student Manager")  # The title for the window
root.geometry("855x500")  # Dimensions for the window size
root.config(bg="#939393")  # Background color for the window

# Loads the data from the studentMarks.txt file
students = load_data("studentMarks.txt")

# tkinter lable
title = tk.Label(root, text="Student Manager",
                 font=("Arial", 25, "bold"), bg="#aaaaaa")
title.pack(pady=10)

# Tkinter frame
frame = tk.Frame(root, bg="#f9f9f9")
frame.pack(pady=10)

# Tkinter buttons
tk.Button(root, text="View All Records", width=20, font=("Arial", 12),
          command=view_all).pack(side="left", padx=10, pady=5)
tk.Button(root, text="Highest Score", width=20, font=("Arial", 12),
          command=highest_score).pack(side="left", padx=10, pady=5)
tk.Button(root, text="Lowest Score", width=20, font=("Arial", 12),
          command=lowest_score).pack(side="left", padx=10, pady=5)


# tkinter label
tk.Label(root, text="Enter Student Name/ID:",
         font=("Arial", 12), bg="#f9f9f9").pack()

# tkinter entry
name_entry = tk.Entry(root, font=("Arial", 12), width=30, justify="center")
name_entry.pack(pady=5)

# tkinter button
tk.Button(root, text="View Individual Record",
          font=("Arial", 12), command=view_individual).pack(pady=5)


# creates a scrollable text box for displaying output messages and student data
output_box = scrolledtext.ScrolledText(
    root, wrap=tk.WORD, width=80, height=15, font=("Arial", 11))
output_box.pack(pady=10)

# button_frame variable with a tkinter frame
button_frame = tk.Frame(root, bg="#f9f9f9")
button_frame.pack(pady=5)

# Tkinter button
tk.Button(button_frame, text="Clear", width=10, font=("Arial", 12),
          command=clear_output).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Exit", width=10, font=("Arial", 12),
          command=exit).grid(row=0, column=1, padx=10)

# runs the program
root.mainloop()
