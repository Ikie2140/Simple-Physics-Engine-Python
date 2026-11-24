import tkinter as tk
from tkinter import ttk

def log_message(message: str) -> None:
    print(f"[LOG] {message}")

stringg = input("Your name? ")
print(f'Hello, {stringg}')
print("Hello," + stringg, sep = ' ', end = '')
print("Hello, " + stringg)
log_message("Shit")

# Comments

"""
Comments too?
Yep, it is
"""




