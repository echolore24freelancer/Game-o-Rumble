import tkinter as tk


def tic_tac_toe():
    game_window = tk.Toplevel()
    game_window.attributes('-fullscreen', True)  # Enable full screen
    game_window.configure(bg='black')

    def close_game():
        game_window.destroy()

    def restart_game():
        game_window.destroy()
        tic_tac_toe()

    heading = tk.Label(game_window, text="Tic Tac Toe", font=("Rabbid Highway Sign II", 50), fg="white", bg="black")
    heading.pack(pady=10)

    #  top right
    options_frame = tk.Frame(game_window, bg='black')
    options_frame.place(relx=1.0, rely=0.0, anchor='ne')  # Place the options frame at the top right

    replay_button = tk.Button(options_frame, text="Replay", command=restart_game, font=("Arial", 14), bg='green', fg='white')
    replay_button.pack(side=tk.LEFT, padx=10)

    close_button = tk.Button(options_frame, text="Close", command=close_game, font=("Arial", 14), bg='red', fg='white')
    close_button.pack(side=tk.LEFT, padx=10)

    # Game logic and variables
    current_player = "X"
    board = ["" for _ in range(9)]
    buttons = []
    winner_label = tk.Label(game_window, text="", font=("Arial", 36), fg="white", bg="black")
    winner_label.pack(pady=10)

    def check_winner():
        winning_combinations = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                                (0, 3, 6), (1, 4, 7), (2, 5, 8),
                                (0, 4, 8), (2, 4, 6)]
        for a, b, c in winning_combinations:
            if board[a] == board[b] == board[c] != "":
                return board[a]
        return None

    def on_button_click(i):
        nonlocal current_player
        if board[i] == "":
            board[i] = current_player
            buttons[i].config(text=current_player, state="disabled")
            winner = check_winner()
            if winner:
                winner_label.config(text=f"{winner} wins!")
                disable_all_buttons()
            elif "" not in board:
                winner_label.config(text="It's a tie!")
            else:
                current_player = "O" if current_player == "X" else "X"

    def disable_all_buttons():
        for button in buttons:
            button.config(state="disabled")

    # Create game buttons
    game_frame = tk.Frame(game_window, bg='black')
    game_frame.pack(pady=50)

    for i in range(9):
        btn = tk.Button(game_frame, text="", font=("Arial", 36), width=5, height=2,
                        command=lambda i=i: on_button_click(i))
        buttons.append(btn)
        btn.grid(row=i//3, column=i%3, padx=5, pady=5)

if __name__ == "__main__":
    tic_tac_toe()
