Code for Dice Roll Simulation with Stats

import tkinter as tk
import random

dice_faces = ["\u2680", "\u2681", "\u2682", "\u2683", "\u2684", "\u2685"]

root = tk.Tk()
root.title("Dice Roll Simulation")
root.geometry("400x400")

def animate_dice(count, rolls_left):
    if count < 10:  
        face = random.choice(dice_faces)
        dice_label.config(text=face)
        root.after(100, animate_dice, count + 1, rolls_left)
    else:
        final_roll = random.randint(1, 6)
        dice_label.config(text=dice_faces[final_roll - 1])
        result_list.insert(tk.END, f"Roll {rolls_left}: {final_roll}")

        if rolls_left > 1:
            root.after(300, animate_dice, 0, rolls_left - 1)

def start_simulation():
    result_list.delete(0, tk.END)
    try:
        rolls = int(entry.get())
        if rolls <= 0:
            raise ValueError
        animate_dice(0, rolls)
    except ValueError:
        result_list.insert(tk.END, "Please enter a valid number!")


title = tk.Label(root, text="🎲 Dice Roll Simulator 🎲", font=("Arial", 16))
title.pack(pady=10)

entry_label = tk.Label(root, text="Enter number of rolls:")
entry_label.pack()

entry = tk.Entry(root, width=10, justify="center")
entry.pack(pady=5)

roll_button = tk.Button(root, text="Roll Dice", command=start_simulation)
roll_button.pack(pady=10)

dice_label = tk.Label(root, text="🎲", font=("Arial", 80))
dice_label.pack(pady=10)

result_list = tk.Listbox(root, width=30, height=8)
result_list.pack(pady=10)

root.mainloop()