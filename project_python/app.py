import tkinter as tk
#from tkinter import messagebox
from PIL import Image, ImageTk#, ImageDraw       #Python Imaging Library
from tic_tac_toe import tic_tac_toe
from rock_paper import rock_paper_scissors
from _number_guess import number_guessing_game
from hangman import hangman
from jumbled_words import jumbled_words

def close():
    root.quit()

#main window
root = tk.Tk()
root.title("Game Launcher")
root.attributes('-fullscreen', True)  
root.configure(bg='black')


heading = tk.Label(root, text="Game-o-Rumble", font=("Rabbid Highway Sign II", 50), fg="white", bg="black")
heading.pack(pady=70)


def load_image(path, size):
    img = Image.open(path)
    img = img.resize(size, Image.LANCZOS)  #LANCZOS for reducing image size+Maintain good quality
    return ImageTk.PhotoImage(img)

image_size = (200, 200)  
tic_tac_toe_image = load_image("python\project_python\images\_tic tac toe.png", image_size)
rock_paper_scissors_image = load_image("python\project_python\images\_rock paper scissors.png", image_size)
guess_the_number_image = load_image("python\project_python\images\_guess the number.jpeg", image_size)
hangman_image = load_image("python\project_python\images\_hangman-.jpg", image_size)
jumbled_words_image = load_image("python\project_python\images\_jumbled words.png", image_size)


frame1 = tk.Frame(root, bg='black')
frame1.pack(pady=20)
frame2 = tk.Frame(root, bg='black')
frame2.pack(pady=20)


tic_tac_toe_button = tk.Button(frame1, image=tic_tac_toe_image, command=tic_tac_toe, bg='black')
rock_paper_scissors_button = tk.Button(frame1, image=rock_paper_scissors_image, command=rock_paper_scissors, bg='black')
guess_the_number_button = tk.Button(frame1, image=guess_the_number_image, command=number_guessing_game, bg='black')

hangman_button = tk.Button(frame2, image=hangman_image, command=hangman, bg='black')
jumbled_words_button = tk.Button(frame2, image=jumbled_words_image, command=jumbled_words, bg='black')


tic_tac_toe_button.pack(side=tk.LEFT, padx=10)
rock_paper_scissors_button.pack(side=tk.LEFT, padx=10)
guess_the_number_button.pack(side=tk.LEFT, padx=10)

hangman_button.pack(side=tk.LEFT, padx=10)
jumbled_words_button.pack(side=tk.LEFT, padx=10)


close_button = tk.Button(root, text="Close", command=close, font=("Arial", 14), bg='red', fg='white')
close_button.pack(pady=20)

root.mainloop()
