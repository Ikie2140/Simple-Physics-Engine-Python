import turtle as turt
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as mb
import time

class mainshit(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        # Adding a title to the window
        self.wm_title("BASIC PHYSICS ENGINE")
        self.geometry("700x700")
        self.configure(bg="skyblue")
        
        label = tk.Label(self, text="BASIC PHYSICS ENGINE", font=("Times New Roman", 18, "bold"))
        label.pack(padx=10, pady=(100, 0))
        
        frame = ttk.LabelFrame(self, text = "MAIN MENU", padding = 10, width = 350, height=350)
        frame.pack(fill="both", padx=20, pady=10, ipadx=20, ipady=10,expand=True, side= "top")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        frame.pack_propagate(False)
        
        button = tk.Button(frame, text = "Test Procedural Animation", command = lambda: self.game(True), width = 20, justify = "center", overrelief="solid")
        b2 = tk.Button(frame, text = "Test Basic Pathfinding", command = lambda: self.game(False), width = 20, justify = "center", overrelief= "solid")
        
        button.pack(side = "top")
        b2.pack(side = "top", pady=10)

    def game(self, bool) -> None:
        self.withdraw()
        if (bool == True):
            game = ProcedAnim()
        else:
            game = ballStringPhysicsTest()

class Physics():
    gravity = 10
    bounce_factor = 0.90  # Energy loss on bounce

    yvel = 0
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
        self.yvel += self.gravity
        return self.yvel

    def upPosVelocityY(self):
        new_y = self.ycor + self.yvel
        return new_y

    def upPosVelocityX(self):
        new_x = self.xcor + self.xvel
        return new_x

    def YCollisionCheck(self, ground_y):
        if self.ycor <= ground_y:
            self.yvel = self.yvel * -self.bounce_factor

            if abs(self.yvel) < 0.1:
                self.yvel = 0

            self.yvel = ground_y
            return self.yvel

    def XCollisionCheck(self, wall_x):
            if self.xcor >= wall_x:
                self.xvel = self.xvel * self.bounce_factor
    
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

"""
# for later, unsore how this coud work
class turtScrHandling(turt.TurtleScreen):
# set up the screen manager
    def __init__(self, title, bgcolor, shape):
            super().__init__(self)
            self.bgcolor()
            self.hideturtle()
            self.tracer(0)
"""

class turtObjHandling(turt.RawTurtle):
# set up the 
    def __init__(self, screen, color, y, x, shappe):
        super().__init__(screen)
        self.penup()
        self.color(color)
        self.sety(y)
        self.setx(x)
        self.shape(shappe)

    def setShapSize(self, size):
       self.shapesize(size)



     


    # This function is meant to take in two turtle objects that'll be connected
    #def attachTurtObj(self, otherTurt):
    #    self.
        
    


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
    y2 =0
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
            physicsLib = Physics(turtA.y, turtA.x, turtA.yv, turtA.xv)
            physicsLib2 = Physics(turtB.y2, turtB.x2, turtB.y2v, turtB.x2v)

            y2 = physicsLib.appGravity()
            y2v = physicsLib2.appGravity()

            turtA.setx(physicsLib.upPosVelocityX())
            turtA.sety(physicsLib.upPosVelocityY())

            turtB.setx(physicsLib2.upPosVelocityX())
            turtB.sety(physicsLib2.upPosVelocityY())

            yv = physicsLib.YCollisionCheck(turtA.ground_y)
            xv = physicsLib.XCollisionCheck(turtA.wall_x)
            y2v = physicsLib2.YCollisionCheck(turtB.ground_y)
            x2v = physicsLib2.XCollisionCheck(turtB.wall_x)

            self.screen.listen()
            self.screen.update()
            self.time.sleep(0.02)





        

"""
This class must include the following:
- Constants
- Functions for:
    - start function??
"""

if __name__ == "__main__":
    testObj = mainshit()
    testObj.mainloop()
