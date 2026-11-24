import turtle as turt
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as mb

class mainshit(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        # Adding a title to the window
        self.wm_title("PROCEDURAL ANIMATION DEMO")
        self.geometry("700x700")
        button = tk.Button(self, text = "Play!", command = turty)
        button.pack()

class turty(turt.Turtle):
    def __init__(self, *args, **kwargs):
        turt.Turtle.__init__(self, *args, **kwargs)


if __name__ == "__main__":
    testObj = mainshit()
    testObj.mainloop()

