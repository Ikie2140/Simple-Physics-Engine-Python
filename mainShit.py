import turtle as turt
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as mb
import time

class mainshit(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        # Adding a title to the window
        self.wm_title("PROCEDURAL ANIMATION DEMO")
        self.geometry("700x700")
        button = tk.Button(self, text = "Test Procedural Animation", command = lambda: self.game(True))
        b2 = tk.Button(self, text = "Test Basic Pathfinding", command = lambda: self.game(2))
        button.pack()
        b2.pack()

    def game(self, bool) -> None:
        if (bool == True):
            game = ProcedAnim()
        else:
            game = testingPhysics()
        self.withdraw()


class ProcedAnim(turt.Turtle):
    def __init__(self, *args, **kwargs):
        turt.Turtle.__init__(self, *args, **kwargs)

#screen = turtle.Screen()
#screen.title("Gravity Simulation with Turtle")
#screen.bgcolor("skyblue")
#screen.setup(width=800, height=600)
#screen.tracer(0)

#screen.listen()
#screen.update()
#time.sleep(0.02) 

class testingPhysics(turt.Turtle):
    def __init__(self, *args, **kwargs):
        turt.Turtle.__init__(self, *args, **kwargs)
        self.screen = turt.Screen()
        self.screen.title("Gravity Simulation with Turtle")
        self.screen.bgcolor("skyblue")
        self.goto(50, 150)
        #turtt = turt.Turtle()
        #turtt.goto(50, 150)

            


if __name__ == "__main__":
    testObj = mainshit()
    testObj.mainloop()
