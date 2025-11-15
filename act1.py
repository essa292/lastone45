import tkinter as tk
import random

score = 0

# Function to move the button and update score
def move_button():
    global score
    x = random.randint(50, 300)
    y = random.randint(50, 300)
    button.place(x=x, y=y)
    score += 1
    score_label.config(text=f"Score: {score}")

# Create main window
window = tk.Tk()
window.title("Click the Button Game")
window.geometry("400x400")

# Score label
score_label = tk.Label(window, text="Score: 0", font=("Arial", 14))
score_label.pack()

# Button to click
button = tk.Button(window, text="Click Me!", command=move_button)
button.place(x=150, y=150)

# Run the game
window.mainloop()
