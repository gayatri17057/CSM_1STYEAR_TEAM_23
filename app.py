import tkinter as tk
import random

root = tk.Tk()  # Capital T in Tk
root.title("Dice Roller")
root.geometry("400x400")  # Use 'x' instead of '*'
root.config(bg="#0f1724")  # Fix the hex color and close quotes properly

dice_faces = {
    1: [(0, 0)],
    2: [(0, 0), (2, 2)],
    3: [(0, 0), (1, 1), (2, 2)],
    4: [(0, 0), (0, 2), (2, 0), (2, 2)],
    5: [(0, 0), (0, 2), (1, 1), (2, 0), (2, 2)],
    6: [(0, 0), (0, 1), (0, 2), (2, 0), (2, 1), (2, 2)],
}

# Label to display dice face (currently just number)
dice_label = tk.Label(root, text="Dice", font=("Arial", 120), bg="#0f1724", fg="white")
dice_label.pack(pady=20)

# Label for instructions
result_label = tk.Label(root, text="Click roll to start", font=("Arial", 18, "bold"), fg="white", bg="#0f1724")
result_label.pack(pady=10)

def roll_dice():
    number = random.randint(1, 6)
    dice_label.config(text=str(number))
    result_label.config(text=f"You rolled a {number}")

# Roll button
roll_button = tk.Button(
    root,
    text="Roll Dice",
    command=roll_dice,
    font=("Arial", 16, "bold"),
    bg="#f59e0b",
    fg="black",
    padx=20,
    pady=10,
)
roll_button.pack(pady=20)

# Exit button
exit_button = tk.Button(
    root,
    text="Exit",
    command=root.quit,
    font=("Arial", 14),
    bg="#444444",
    fg="white",
    padx=10,
    pady=5,
)
exit_button.pack(pady=10)

root.mainloop()
