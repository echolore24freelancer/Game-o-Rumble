import tkinter as tk
import random

def number_guessing_game():
    game_window = tk.Toplevel()
    game_window.attributes('-fullscreen', True)  # Enable full screen
    game_window.configure(bg='black')

    def close_game():
        game_window.destroy()

    def restart_game():
        game_window.destroy()
        number_guessing_game()

    heading = tk.Label(game_window, text="Number Guessing Game", font=("Rabbid Highway Sign II", 50), fg="white", bg="black")
    heading.pack(pady=40)

    # Add options frame at the top right
    options_frame = tk.Frame(game_window, bg='black')
    options_frame.place(relx=1.0, rely=0.0, anchor='ne')

    replay_button = tk.Button(options_frame, text="Replay", command=restart_game, font=("Arial", 14), bg='green', fg='white')
    replay_button.pack(side=tk.LEFT, padx=10)

    close_button = tk.Button(options_frame, text="Close", command=close_game, font=("Arial", 14), bg='red', fg='white')
    close_button.pack(side=tk.LEFT, padx=10)

    # Game logic and variables
    number_to_guess = random.randint(1, 100)
    attempts = 0

    def check_guess():
        nonlocal attempts
        try:
            guess = int(entry.get())
        except ValueError:
            result_label.config(text="Invalid input. Please enter a number.")
            return

        attempts += 1
        if guess < number_to_guess:
            result_label.config(text="Too low! Try again.")
        elif guess > number_to_guess:
            result_label.config(text="Too high! Try again.")
        else:
            result_label.config(text=f"Correct! You guessed it in {attempts} attempts.")
            disable_input()

    def disable_input():
        entry.config(state='disabled')
        guess_button.config(state='disabled')

    # Create input field and buttons
    input_frame = tk.Frame(game_window, bg='black')
    input_frame.pack(pady=50)

    entry = tk.Entry(input_frame, font=("Arial", 24))
    entry.pack(side=tk.LEFT, padx=10)

    guess_button = tk.Button(input_frame, text="Guess", command=check_guess, font=("Arial", 14), bg='blue', fg='white')
    guess_button.pack(side=tk.LEFT, padx=10)

    result_label = tk.Label(game_window, text="", font=("Arial", 36), fg="white", bg='black')
    result_label.pack(pady=20)

if __name__ == "__main__":
    number_guessing_game()
