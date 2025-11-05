# Maths Quiz - Assessment 1
# Editor: Abdullah Bin Asif
# Student ID: 2023882

import tkinter as tk  # Brings the tkinter module into the python program
import random  # Gives access to pseudornadom numbers

# defines the root variable as an object representing the main GUI window.
root = tk.Tk()
root.title("Maths Quiz")  # The title for the window
root.geometry("600x500")  # Dimensions for the window size
root.config(bg="#FFFFFF")  # Background color for the window

difficulty = None  # Sets the difficulty to none
score = 0  # Sets the score to zero
question_num = 1  # Begins the program with the first question
correct_ans = 0  # Sets the number of correct answers to zero
attempts = 0  # Sets the number of attempts made to 0


def randomInt(level):  # Defines a function named randomInt with "level" as a parameter
    if level == "easy":  # if statement that begins with easy level
        min_val, max_val = 1, 9  # if the scores are between these values, set it as easy mode
    elif level == "moderate":  # elif set the mode as moderate
        min_val, max_val = 10, 99
    elif level == "advanced":  # elif set the mode to advanced
        min_val, max_val = 1000, 9999
    else:
        min_val, max_val = 1, 9

    # Adds random number to both number1 and number2 variables through the random module
    number1 = random.randint(min_val, max_val)
    number2 = random.randint(min_val, max_val)
    return number1, number2  # returns both


def decideOperation():  # defines the decideOperation function
    # returns random choice of operations such as addition (+) or subtraction (-)
    return random.choice(['+', "-"])


def clear_window():  # defines the clear_window function
    for widget in root.winfo_children():  # returns all widgets that are children of root
        widget.destroy()  # Clears the GUI


def show_menu():  # defines the show_menu function
    clear_window()  # Clears the GUI
    tk.Label(root, text="Select Difficulty", font=(
        # Tkinter lable that displays "Select Difficulty"
        "Arial", 18), bg="#ffffff").pack(pady=20)

    tk.Button(root, text="Easy", width=15, font=("Arial", 14),
              # Tkinter button that starts the easy questions
              command=lambda: start_quiz("easy")).pack(pady=10)
    tk.Button(root, text="Moderate", width=15, font=("Arial", 14),
              # Tkinter button that starts the moderate questions
              command=lambda: start_quiz("moderate")).pack(pady=10)
    tk.Button(root, text="Advanced", width=15, font=("Arial", 14),
              # Tkinter button that starts the advanced questions
              command=lambda: start_quiz("advanced")).pack(pady=10)


def start_quiz(level):  # defines the start_quiz function with level as the parameter
    # global allows us to use the following variables outside of start_quiz function
    global difficulty, score, question_num
    difficulty = level  # difficulty variable
    score = 0  # Score varible set to 0
    question_num = 1  # question_num variable set to first question
    load_question()  # load_question allows to load the following questions after first


def load_question():  # defines the load_question function
    # global allows us to use the following variables outside of start_quiz function
    global number1, number2, op, correct_ans, question_num, attempts
    clear_window()  # Clears the GUI

    if question_num > 10:  # an if statement that checks if the user has asked for more than 10 questions
        show_results()  # if true then show results
        return

    # generates two random numbers based on difficulty levels
    number1, number2 = randomInt(difficulty)
    op = decideOperation()  # generates an operation such as + or -
    correct_ans = number1 + number2 if op == '+' else number1 - \
        number2  # this varibale sets the rules for the equation

    attempts = 1  # adds one attempt made

    tk.Label(root, text=f"Question {question_num}/10",
             # tkinter label to display the current question number
             font=("Arial", 16, "bold"), bg="#FFFFFF").pack(pady=10)

    tk.Label(root, text=f"{number1} {op} {number2} = ",
             # tkinter label to display the question
             font=("Arial", 22, "bold"), bg="#FFFFFF").pack(pady=10)

    # tkinter entry that is set to the answer_entry variable
    answer_entry = tk.Entry(root, font=("Arial", 16), bg="#FFFFFF")
    answer_entry.pack(pady=10)
    answer_entry.focus()

    # tkinter label that is set to the feedback label
    feedback = tk.Label(root, text="", font=("Arial", 14), bg="#FFFFFF")
    feedback.pack(pady=5)

    def check_answer():  # defines the check_answer function

        # global allows us to use the following variables outside of start_quiz function
        global score, question_num, attempts
        try:  # error handling
            # gets the users input, removes extra spaces, and turns it into an integer
            user_answer = int(answer_entry.get().strip())

            if user_answer == correct_ans:  # if function that checks if the  user has given the correct answer
                if attempts == 1:  # increase the number of attempts by 1
                    feedback.config(text="Correct! +10 points",
                                    fg="green")  # give this feedback
                    score += 10  # Add 10 to the score
                else:
                    feedback.config(
                        # if the user gave answer on the second try, give them 5 points
                        text=f"Correct! +5 points!", fg="red")
                    score += 5  # adds 5 to the score
                # disables the answer entry
                answer_entry.config(state="disabled")
                # disables the submit button
                submit_button.config(state="disabled")
                tk.Button(root, text="Next Question", font=(
                    # tk button for moving on the next question
                    "Arial", 14), command=next_question).pack(pady=10)
            else:
                if attempts == 1:  # if statement that checks if its the users first attembpt
                    # give the feedback if they failed the first attempt
                    feedback.config(text="Wrong! Try Again", fg="red")
                    attempts = 2  # If the user failed both attempts
                    # gives 0 score and moves on
                    answer_entry.delete(0, tk.END)
                    answer_entry.focus()
                else:
                    feedback.config(
                        # feedback and shows the correct answer after 2 failed attempts
                        text=f"Wrong! Correct Answer: {correct_ans}", fg="red")
                    answer_entry.config(state="disabled")
                    submit_button.config(state="disabled")
                    tk.Button(root, text="Next Question", font=(
                        "Arial", 14), command=next_question).pack(pady=12)

        except ValueError:  # This code only runs if an error is made by the user

            # tells the user to enter a valid number
            feedback.config(text="Enter a valid number.", fg="orange")

    submit_button = tk.Button(root, text="Submit", font=(
        "Arial", 14), command=check_answer)  # Tkinter button for submitting
    submit_button.pack(pady=10)


def next_question():  # defines the next_question function
    global question_num  # global allows us to use the following variables outside of function
    question_num += 1  # moves to the next question
    load_question()


def show_results():  # defines the show_results function
    clear_window()  # clears the GUI

# A list that stores all the grades from A to F with their respective values
    grade = ("A+" if score >= 90 else
             "A" if score >= 80 else
             "B" if score >= 70 else
             "C" if score >= 60 else
             "D" if score >= 50 else "F")

    tk.Label(root, text="Quiz Complete!", font=(
        # tkinter label that displays Quiz complete
        "Arial", 20, "bold"), bg="#FFFFFF").pack(pady=20)
    tk.Label(root, text=f"Your Score: {score}/100", font=(
        # tkinter label that displays the score
        "Arial", 16, "bold"), bg="#FFFFFF").pack(pady=5)
    tk.Label(root, text=f"Grade: {grade}", font=(
        # tkinter label that display the final grade
        "Arial", 16, "bold"), bg="#EDDCD8").pack(pady=5)

    tk.Button(root, text="Play Again", font=(
        # tkinter button to play again
        "Arial", 14), command=show_menu).pack(pady=10)
    tk.Button(root, text="Exit", font=(
        # tkinter button to exit the program
        "Arial", 14), command=root.destroy).pack(pady=5)


show_menu()
root.mainloop()  # runs the program
