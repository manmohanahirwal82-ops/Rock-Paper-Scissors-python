import tkinter as tk
import random

# Choices
choices = ["Rock", "Paper", "Scissors"]

# Scores
user_score = 0
computer_score = 0
draw_score = 0

def play(user_choice):
    global user_score, computer_score, draw_score

    computer_choice = random.choice(choices)

    user_label.config(text=f"Your Choice: {user_choice}")
    computer_label.config(text=f"Computer Choice: {computer_choice}")

    if user_choice == computer_choice:
        result = "It's a Draw!"
        draw_score += 1

    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):

        result = "You Win!"
        user_score += 1

    else:
        result = "Computer Wins!"
        computer_score += 1

    result_label.config(text=result)

    score_label.config(
        text=f"Your Score: {user_score}   "
             f"Computer Score: {computer_score}   "
             f"Draws: {draw_score}"
    )

def reset_game():
    global user_score, computer_score, draw_score

    user_score = 0
    computer_score = 0
    draw_score = 0

    user_label.config(text="Your Choice:")
    computer_label.config(text="Computer Choice:")
    result_label.config(text="")
    score_label.config(
        text="Your Score: 0   Computer Score: 0   Draws: 0"
    )

# Main Window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("500x400")
root.resizable(False, False)
root.configure(bg="#1E1E2F")

# Heading
heading = tk.Label(
    root,
    text="Rock Paper Scissors",
    font=("Arial", 22, "bold"),
    bg="#1E1E2F",
    fg="#00FFFF"
)
heading.pack(pady=15)

# Buttons Frame
frame = tk.Frame(root, bg="#1E1E2F")
frame.pack()

# Rock Button
rock_btn = tk.Button(
    frame,
    text="Rock",
    font=("Arial", 14, "bold"),
    width=10,
    bg="#F44336",
    fg="white",
    command=lambda: play("Rock")
)
rock_btn.grid(row=0, column=0, padx=10)

# Paper Button
paper_btn = tk.Button(
    frame,
    text="Paper",
    font=("Arial", 14, "bold"),
    width=10,
    bg="#4CAF50",
    fg="white",
    command=lambda: play("Paper")
)
paper_btn.grid(row=0, column=1, padx=10)

# Scissors Button
scissors_btn = tk.Button(
    frame,
    text="Scissors",
    font=("Arial", 14, "bold"),
    width=10,
    bg="#FF9800",
    fg="white",
    command=lambda: play("Scissors")
)
scissors_btn.grid(row=0, column=2, padx=10)

# Labels
user_label = tk.Label(
    root,
    text="Your Choice:",
    font=("Arial", 14),
    bg="#1E1E2F",
    fg="white"
)
user_label.pack(pady=10)

computer_label = tk.Label(
    root,
    text="Computer Choice:",
    font=("Arial", 14),
    bg="#1E1E2F",
    fg="white"
)
computer_label.pack()

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    bg="#1E1E2F",
    fg="yellow"
)
result_label.pack(pady=20)

score_label = tk.Label(
    root,
    text="Your Score: 0   Computer Score: 0   Draws: 0",
    font=("Arial", 12, "bold"),
    bg="#1E1E2F",
    fg="#00FF7F"
)
score_label.pack()

# Reset Button
reset_btn = tk.Button(
    root,
    text="Reset Game",
    font=("Arial", 12, "bold"),
    width=15,
    bg="#2196F3",
    fg="white",
    command=reset_game
)
reset_btn.pack(pady=20)

# Exit Button
exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12, "bold"),
    width=15,
    bg="#9C27B0",
    fg="white",
    command=root.destroy
)
exit_btn.pack()

root.mainloop()