import turtle as turt
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as mb
import time

class Physics():
    gravity: float = 10
    bounce_factor = 0.90  # Energy loss on bounce

    yvel: float = 0
    xvel = 0
    ycor = 0
    xcor = 0

    xFcom = 0
    yFcom = 0
    Force = 0
    Ftheta = 0

    def __init__ (self, ycor, xcor, yvel, xvel):
        self.ycor = ycor
        self.xcor = xcor
        self.yvel = yvel
        self.xvel = xvel
        self.Force = 0
        self.Ftheta = 0

    def setYvel(self, yvel):
        self.yvel = yvel

    def setXvel(self, xvel):
        self.xvel = xvel

    def setYcor(self, ycor):
        self.ycor = ycor

    def setXcor(self, xcor):
        self.xcor = xcor

    def setYFcom(self, yFcom):
        self.yFcom = yFcom

    def setXFcom(self, xFcom):
        self.xFcom = xFcom

    def setFtheta(self, Ftheta):
        self.Ftheta = Ftheta

    

    def appGravity(self):
        self.yvel = self.yvel + Physics.gravity
        return self.yvel

    def upPosVelocityY(self):
        new_y = self.ycor + self.yvel
        return new_y

    def upPosVelocityX(self):
        new_x = self.xcor + self.xvel
        return new_x

    def YCollisionCheck(self, ground_y):
        if self.ycor <= ground_y:
            self.yvel = self.yvel * - Physics.bounce_factor

            if abs(self.yvel) < 0.1:
                self.yvel = 0

            self.yvel = ground_y
            return self.yvel

    def XCollisionCheck(self, wall_x):
            if self.xcor >= wall_x:
                self.xvel = self.xvel * Physics.bounce_factor
    
                if abs(self.xvel) < 0.1:
                    self.xvel = 0

            self.xvel = wall_x

            if self.xcor <= -wall_x:
                self.xvel = -self.xvel * self.bounce_factor
                    
                if abs(self.xvel) < 0.1:
                    self.xvel = 0
                
            self.xvel = -wall_x
            return self.xvel

    #def objectCollitionCheck(self, otherTurtObj):

    # This function attaches two turtle obejcts to a string
    #def 

    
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


class ballStringPhysicsTest(turt.Turtle):
    ground_y = -250      # Ground level (y-coordinate)
    ground2_y = -100
    wall_x = 360 # Wall elvel (x-coordinate)
    wall_negx = -360

    x = 0
    y = 0
    xv = 10
    yv = 0

    x2 = 0
    y2 = 0
    x2v = 10
    y2v = 0

    def __init__(self, *args, **kwargs):
        turt.Turtle.__init__(self, *args, **kwargs)
        # Screen set up
        self.screen = turt.Screen()
        self.screen.title("Gravity Simulation with Turtle")
        self.screen.bgcolor("skyblue")
        self.screen.setup(width=800, height=600)
        self.screen.tracer(0)

        # Setting up the turtles
        self.shape("circle")
        self.shapesize(2)
        self.goto(50, 150)

        # Other turtle
        self.otherTurtle = turt.Turtle()
        self.otherTurtle.shape("circle")
        self.otherTurtle.shapesize(2)
        self.otherTurtle.goto(-50,200)

        self.startFunction(self, self.otherTurtle)

    def startFunction(self, turtA, turtB) -> None:
        while True:
            physicsLib = Physics(self.y, self.x, self.yv, self.xv)
            physicsLib2 = Physics(self.y2, self.x2, self.y2v, self.x2v)

            y2 = physicsLib.appGravity()
            y2v = physicsLib2.appGravity()

            turtA.setx(physicsLib.upPosVelocityX())
            turtA.sety(physicsLib.upPosVelocityY())

            turtB.setx(physicsLib2.upPosVelocityX())
            turtB.sety(physicsLib2.upPosVelocityY())

            self.yv = physicsLib.YCollisionCheck(self.ground_y)
            self.xv = physicsLib.XCollisionCheck(self.wall_x)
            self.y2v = physicsLib2.YCollisionCheck(self.ground_y)
            self.x2v = physicsLib2.XCollisionCheck(self.wall_x)

            self.screen.listen()
            self.screen.update()
            time.sleep(0.02)





        

"""
This class must include the following:
- Constants
- Functions for:
    - start function??
"""

if __name__ == "__main__":
    testObj = ballStringPhysicsTest()
    testObj.mainloop()