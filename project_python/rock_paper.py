import tkinter as tk
from tkinter import messagebox
import random

def rock_paper_scissors():
    game_window = tk.Toplevel()
    game_window.attributes('-fullscreen', True)  # Enable full screen
    game_window.configure(bg='black')

    def close_game():
        game_window.destroy()

    def restart_game():
        game_window.destroy()
        rock_paper_scissors()

    heading = tk.Label(game_window, text="Rock Paper Scissors", font=("Rabbid Highway Sign II", 50), fg="white", bg="black")
    heading.pack(pady=30)

    # top right
    options_frame = tk.Frame(game_window, bg='black')
    options_frame.place(relx=1.0, rely=0.0, anchor='ne')

    replay_button = tk.Button(options_frame, text="Replay", command=restart_game, font=("Arial", 14), bg='green', fg='white')
    replay_button.pack(side=tk.LEFT, padx=10)

    close_button = tk.Button(options_frame, text="Close", command=close_game, font=("Arial", 14), bg='red', fg='white')
    close_button.pack(side=tk.LEFT, padx=10)

    # Game logic and variables
    choices = ["Rock", "Paper", "Scissors"]
    user_choice = tk.StringVar()
    result_label = tk.Label(game_window, text="", font=("Arial", 36), fg="white", bg="black")
    result_label.pack(pady=20)

    def determine_winner(user_choice):
        computer_choice = random.choice(choices)
        if user_choice == computer_choice:
            result = "It's a tie!"
        elif (user_choice == "Rock" and computer_choice == "Scissors") or \
             (user_choice == "Paper" and computer_choice == "Rock") or \
             (user_choice == "Scissors" and computer_choice == "Paper"):
            result = "You win!"
        else:
            result = "Computer wins!"
        result_label.config(text=f"Computer chose {computer_choice}. {result}")

    # Create game buttons with text
    game_frame = tk.Frame(game_window, bg='black')
    game_frame.pack(pady=50)

    rock_button = tk.Button(game_frame, text="Rock", font=("Arial", 36), width=10, height=2,
                            command=lambda: determine_winner("Rock"), bg='gray')
    paper_button = tk.Button(game_frame, text="Paper", font=("Arial", 36), width=10, height=2,
                             command=lambda: determine_winner("Paper"), bg='gray')
    scissors_button = tk.Button(game_frame, text="Scissors", font=("Arial", 36), width=10, height=2,
                                command=lambda: determine_winner("Scissors"), bg='gray')

    rock_button.grid(row=0, column=0, padx=10, pady=10)
    paper_button.grid(row=0, column=1, padx=10, pady=10)
    scissors_button.grid(row=0, column=2, padx=10, pady=10)

if __name__ == "__main__":
    rock_paper_scissors()
