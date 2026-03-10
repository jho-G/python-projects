import tkinter as tk
import random

number = random.randint(1, 50)
attempts = 0

def check_guess():
    global attempts
    guess = int(entry.get())
    attempts += 1

    if guess < number:
        result_label.config(text="Too Low!")
    elif guess > number:
        result_label.config(text="Too High!")
    else:
        result_label.config(text=f"Correct! Attempts: {attempts}")

root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("300x200")

title = tk.Label(root, text="Guess the Number (1-50)")
title.pack()

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Submit Guess", command=check_guess)
button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()