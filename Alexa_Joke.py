# Alexa Jokes - Assessment 1
# Editor: Abdullah Bin Asif
# Student ID: 2023882

import tkinter as tk  # Brings the tkinter module into the python program
import random  # Gives access to pseudornadom numbers
# defines the root variable as an object representing the main GUI window.
root = tk.Tk()


root.title("Alexa Tell Me A Joke!")  # The title for the window
root.geometry("600x800")  # Dimensions for the window size
root.resizable(False, False)  # Prevents the resizing of the GUI window
root.config(bg="#F7B462")  # Background color for the window


# A jokes list that includes all the jokes

Jokes = ["Why did the zombies get divorced? \nTheir marriage was dead!",

         "Why did the lion go to therapy? \nHe found out his wife was a cheetah!",

         "Did you hear about the couple of bed bugs? \nThey got married in the spring!",

         "Which one of your kids will never grow up and move out? \nYour husband!",

         "Why is being married worse than going to work? \nAt least at work, you might get a new boss!",

         "How are boys similar to wine? \nThey take years and years and years to mature!",

         "Why is a good doctor able to stay calm? \nHe has a lot of patients!",

         "What the best way to criticize your boss? \nVery quietly, so she can’t hear you!",

         "Why did the marketer dump her boyfriend? \nLack of engagement!",

         "What’s a pirate’s favorite meeting style? \nA webinarrrrr!",

         "What does Nemo have in common with my dad? \nNeither can be found!",

         "What did the cow say to the leather chair? \n“Hi Mom!”",

         "When does a joke become a dad joke? \nWhen it leaves and never comes back!",

         "Who makes the most money off of Father’s Day? \nTherapists!",

         "Why don’t cannibals eat clowns? \nBecause they taste funny!",

         "Why don’t graveyards ever get overcrowded? \nBecause people are dying to get in!",

         "Why don’t orphans get their driver’s license? \nBecause they don’t know where home is!",

         "What’s the best part about dead batteries? \nFree of charge!",

         "Why did the old man fall into the well? \nBecause he couldn’t see that well!",

         "Why don’t we play hide and seek in cemeteries? \nBecause good luck finding someone who hasn’t already won!",

         "Why do blind people hate skydiving? \nIt scares the heck out of their dog!",

         "What’s red and bad for your teeth? \nA brick!"]


def start_alexa():  # Defines the start_alexa function
    # gets the entry from user, removes spaces, and turns it to lowercase
    command = entry.get().strip().lower()
    if command == "alexa tell me a joke":  # Checks if the user enterd the right command
        joke = random.choice(Jokes)  # if yes, then share a joke
        response_label.config(
            # Response format
            text=f"Alexa: {joke}", fg="#333333", font=("Arial", 18))
        entry.delete(0, tk.END)  # Clears the entry box
        entry.pack_forget()  # Removes the entry box
        start_button.pack_forget()  # removes the start button
        joke_button.pack(pady=10)
    else:  # Display this text if user enters the wrong command
        response_label.config(
            text="Alexa: Sorry, I didn't understand that. Try typing 'Alexa tell me a joke.'", fg="red")


def tell_joke():  # Defines the tell_joke function
    joke = random.choice(Jokes)  # Generates random jokes
    # Format for the displayed joke
    response_label.config(text=f"Alexa: {joke}", fg="#333333")


def exit_app():  # Defines the exit_app function
    root.destroy()  # closes the program


# tkinter label
title = tk.Label(root, text=".·:*¨ ✘ Alexa Jokes! ✘ ¨*:·.", font=(
    "Arial", 22, "bold"), bg="#FFF9E6", fg="#444")
title.pack(pady=20)

# Tkinter label to ge the user to type the command
response_label = tk.Label(root, text="Type 'Alexa tell me a joke' below to begin!", font=("Arial", 18),
                          wraplength=550, justify="center", padx=20, pady=10, height=6)
response_label.pack(pady=10, fill="x")

# tkinter entry box
entry = tk.Entry(root, font=("Arial", 14), justify="center", width=35)
entry.pack(pady=10)

# tkinter start button
start_button = tk.Button(root, text="Submit", font=(
    "Arial", 14), bg="#FFD580", command=start_alexa)
start_button.pack(pady=10)

# Tkunter Buttons

joke_button = tk.Button(root, text="Tell Me a Joke", font=("Arial", 14),
                        bg="#FFD580", command=tell_joke)  # Generates more jokes
joke_button.pack_forget()

exit_button = tk.Button(root, text="Exit", font=("Arial", 14),
                        bg="#FFD580", command=exit_app)  # Exits the application
exit_button.pack(padx=10)

# Runs the program
root.mainloop()
