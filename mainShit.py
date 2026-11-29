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

class Physics():
    gravity = 10
    bounce_factor = 0.90  # Energy loss on bounce
    yvel = 0, xvel = 0, ycor = 0, xcor = 0

    def setYvel(yvel):
        Physics.yvel = yvel

    def setXvel(xvel):
        Physics.xvel = xvel

    def setYcor(ycor):
        Physics.ycor = ycor

    def setXcor(xcor):
        Physics.xcor = xcor

    def appGravity(yvel):
        yvel += Physics.gravity
        return yvel

    def upPosVelocityY(ycor, yvel):
        new_y = ycor + yvel
        return new_y

    def upPosVelocityX(xcor, xvel):
        new_x = xcor + xvel
        return new_x

"""
This Physics Class must handle or contain all
all of the functions that computes any physics related computations.
It must handle the following:
- Object collision
- Gravity
- Momentum
- Spring function for the string and othes
- Computation of the force
"""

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
    ground_y = -250      # Ground level (y-coordinate)
    ground2_y = -100
    wall_x = 360 # Wall elvel (x-coordinate)
    wall_negx = -360

    def __init__(self, *args, **kwargs):
        turt.Turtle.__init__(self, *args, **kwargs)
        # Screen set up
        self.screen = turt.Screen()
        self.screen.title("Gravity Simulation with Turtle")
        self.screen.bgcolor("skyblue")
        self.screen.setup(width=800, height=600)

        # Setting up the turles
        self.shape("circle")
        self.shapesize(2)
        self.goto(50, 150)

        # Other turtle
        self.otherTurtle = turt.Turtle()
        self.otherTurtle.shape("circle")
        self.otherTurtle.shapesize(2)
        self.otherTurtle.goto(-50,200)

        self.startFunction(self, self.otherTurtle)

    def startFunction(turtA, turtB) -> None:
        while True:

        

"""
This class must include the following:
- Constants
- Functions for:
    - start function??
"""

        #turtt = turt.Turtle()
        #turtt.goto(50, 150)

#ball = turtle.Turtle()
# ball.shape("circle")
# ball.color("red")
# ball.penup()
# ball.goto(50, 150)  # Start height
# ball.shapesize(5)
            


if __name__ == "__main__":
    testObj = mainshit()
    testObj.mainloop()
