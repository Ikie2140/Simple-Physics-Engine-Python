import tkinter as tk
from tkinter import ttk

def log_message(message: str) -> None:
    print(f"[LOG] {message}")

stringg = input("Your name? ")
# print(*objects, sep=' ', end='\n', file=sys.stdout, flush=false)
print(f'Hello, {stringg}')
print("Hello," + stringg, sep = ' ', end = '')
print("Hello, " + stringg)
log_message("Shit")

# Comments

"""
Comments too?
Yep, it is
"""






