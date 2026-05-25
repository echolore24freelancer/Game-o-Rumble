import tkinter as tk
import random

def jumbled_words():
    game_window = tk.Toplevel()
    game_window.attributes('-fullscreen', True)  
    game_window.configure(bg='black')

    def close_game():
        game_window.destroy()

    def restart_game():
        game_window.destroy()
        jumbled_words()

    heading = tk.Label(game_window, text="Jumbled Words Game", font=("Rabbid Highway Sign II", 50), fg="white", bg="black")
    heading.pack(pady=30)

    options_frame = tk.Frame(game_window, bg='black')
    options_frame.place(relx=1.0, rely=0.0, anchor='ne')

    replay_button = tk.Button(options_frame, text="Replay", command=restart_game, font=("Arial", 14), bg='green', fg='white')
    replay_button.pack(side=tk.LEFT, padx=10)

    close_button = tk.Button(options_frame, text="Close", command=close_game, font=("Arial", 14), bg='red', fg='white')
    close_button.pack(side=tk.LEFT, padx=10)

    # game logic 
    words = ["variable", "function", "loop", "module", "class", "dictionary", "tuple", "list", "string", "boolean", "integer", "float", "operator", "exception", "debug", "syntax", "indentation", "parameter", "argument", "recursion", "comprehension", "import", "lambda", "iterator", "generator"]
    word_to_guess = random.choice(words)
    jumbled_word = "".join(random.sample(word_to_guess, len(word_to_guess)))

    def check_guess():
        guess = entry.get().lower()
        if guess == word_to_guess:
            result_label.config(text="Correct! You guessed it right.", fg='green')
            disable_input()
        else:
            result_label.config(text="Incorrect! Try again.", fg='red')

    def disable_input():
        entry.config(state='disabled')
        guess_button.config(state='disabled')


    word_label = tk.Label(game_window, text=f"Jumbled word: {jumbled_word}", font=("Arial", 36), fg="white", bg='black')
    word_label.pack(pady=20)

    input_frame = tk.Frame(game_window, bg='black')
    input_frame.pack(pady=20)

    entry = tk.Entry(input_frame, font=("Arial", 24))
    entry.pack(side=tk.LEFT, padx=10)

    guess_button = tk.Button(input_frame, text="Guess", command=check_guess, font=("Arial", 14), bg='blue', fg='white')
    guess_button.pack(side=tk.LEFT, padx=10)

    result_label = tk.Label(game_window, text="", font=("Arial", 36), fg="white", bg='black')
    result_label.pack(pady=20)

if __name__ == "__main__":
    jumbled_words()
