import tkinter as tk
import random

def hangman():
    game_window = tk.Toplevel()
    game_window.attributes('-fullscreen', True)  # Enable full screen
    game_window.configure(bg='black')

    def close_game():
        game_window.destroy()

    def restart_game():
        game_window.destroy()
        hangman()

    heading = tk.Label(game_window, text="Hangman", font=("Rabbid Highway Sign II", 50), fg="white", bg="black")
    heading.pack(pady=30)

    
    options_frame = tk.Frame(game_window, bg='black')
    options_frame.place(relx=1.0, rely=0.0, anchor='ne')

    replay_button = tk.Button(options_frame, text="Replay", command=restart_game, font=("Arial", 14), bg='green', fg='white')
    replay_button.pack(side=tk.LEFT, padx=10)

    close_button = tk.Button(options_frame, text="Close", command=close_game, font=("Arial", 14), bg='red', fg='white')
    close_button.pack(side=tk.LEFT, padx=10)



    # logic 
    words = ["python", "hangman", "coding", "algorithm","variable","function","loop","list","tuple","string","syntax","lambda","operator","recursion"]
    word_to_guess = random.choice(words)
    guessed = ["_" for _ in word_to_guess]
    attempts = 6

    def update_display():
        word_label.config(text=" ".join(guessed))
        attempts_label.config(text=f"Attempts left: {attempts}")

    def check_guess():
        nonlocal attempts
        guess = entry.get().lower()
        entry.delete(0, tk.END)

        if len(guess) == 1 and guess.isalpha():
            if guess in word_to_guess:
                for i, letter in enumerate(word_to_guess):
                    if letter == guess:
                        guessed[i] = guess
            else:
                attempts -= 1

            if attempts == 0:
                result_label.config(text=f"You lost! The word was {word_to_guess}.")
                disable_input()
            elif "_" not in guessed:
                result_label.config(text="Congratulations, you won!")
                disable_input()

            update_display()
        else:
            result_label.config(text="Invalid input. Please enter a single letter.")

    def disable_input():
        entry.config(state='disabled')
        guess_button.config(state='disabled')

    # input field and buttons
    input_frame = tk.Frame(game_window, bg='black')
    input_frame.pack(pady=20)

    entry = tk.Entry(input_frame, font=("Arial", 24))
    entry.pack(side=tk.LEFT, padx=10)

    guess_button = tk.Button(input_frame, text="Guess", command=check_guess, font=("Arial", 14), bg='blue', fg='white')
    guess_button.pack(side=tk.LEFT, padx=10)

    word_label = tk.Label(game_window, text=" ".join(guessed), font=("Arial", 36), fg="white", bg='black')
    word_label.pack(pady=20)

    attempts_label = tk.Label(game_window, text=f"Attempts left: {attempts}", font=("Arial", 24), fg="white", bg='black')
    attempts_label.pack(pady=10)

    result_label = tk.Label(game_window, text="", font=("Arial", 36), fg="white", bg='black')
    result_label.pack(pady=20)

if __name__ == "__main__":
    hangman()
