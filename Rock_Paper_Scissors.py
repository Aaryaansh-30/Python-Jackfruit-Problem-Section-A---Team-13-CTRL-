Code for Rock , Paper and Scissor

import random
import tkinter as tk

c = ['r','p','s']
C = {'r':'rock','p':'paper','s':'scissors'}

def f1(a):
    b = random.choice(c)
    l1 = [C[a],C[b]]

    if a == b:
        label.config(text=str(l1) + "\nIts A Tie")
    elif a == 'r' and b == 'p':
        label.config(text=str(l1) + "\nYou Lose")
    elif a == 'p' and b == 'r':
        label.config(text=str(l1) + "\nYou Win")
    elif a == 'p' and b == 's':
        label.config(text=str(l1) + "\nYou Lose")
    elif a == 's' and b == 'p':
        label.config(text=str(l1) + "\nYou Win")
    elif a == 's' and b == 'r':
        label.config(text=str(l1) + "\nYou Lose")
    elif a == 'r' and b == 's':
        label.config(text=str(l1) + "\nYou Win")


#UI Code

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("300x250")

tk.Label(root, text="Choose", font=("Arial",14)).pack(pady=10)

tk.Button(root, text="Rock", width=10, command=lambda:f1('r')).pack(pady=5)
tk.Button(root, text="Paper", width=10, command=lambda:f1('p')).pack(pady=5)
tk.Button(root, text="Scissors", width=10, command=lambda:f1('s')).pack(pady=5)

label = tk.Label(root, text="", font=("Arial",12))
label.pack(pady=15)

root.mainloop()