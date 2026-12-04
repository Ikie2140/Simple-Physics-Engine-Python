import turtle as turt
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as mb
import time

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

class Physics():
    gravity: float = 10
    bounce_factor = 0.90  # Energy loss on bounce

    def __init__ (self, y, x, yvel=0, xvel=0):
        self.ycor = y
        self.xcor = x
        self.yvel = yvel
        self.xvel = xvel
        self.weight = 0
        self.Force = 0
        self.Ftheta = 0

    def setYvel(self, yvel):
        self.yvel = yvel

    def getYvel(self):
        return self.yvel

    def setXvel(self, xvel):
        self.xvel = xvel

    def getXvel(self):
        return self.xvel

    def setYcor(self, ycor):
        self.ycor = ycor

    def getYcor(self):
        return self.ycor

    def setXcor(self, xcor):
        self.xcor = xcor

    def getXcor(self):
        return self.xcor

# force related stuff
    def setYFcom(self, yFcom):
        self.yFcom = yFcom

    def setXFcom(self, xFcom):
        self.xFcom = xFcom

    def setFtheta(self, Ftheta):
        self.Ftheta = Ftheta

    def getXdistanceObj_with_respectTo(self, other):
        self.dx = self.getXcor() - other.getXcor()
        return self.dx

    def getYdistanceObj_with_respectTo(self, other):
        self.dy = self.getYcor() - other.getYcor()
        return self.dy

# Pythagorean Theorem
    def getDistance(self, other):
        distance = (self.getXdistanceObj_with_respectTo(other)**2 + self.getYdistanceObj_with_respectTo(other)**2) ** 0.5
        return distance

    def xRelativeV(self, other):
        dvx = self.getXvel() - other.getXvel()
        return dvx

    def yRelativeY(self, other):
        dvy = self.getYvel() - other.getYvel()
        return dvy

    def ObjCollision(self, objB):
        distance = self.getDistance(objB)
        if distance <= self.paramForCollision():
            self.nx = self.getXdistanceObj_with_respectTo(objB) / distance
            self.ny = self.getYdistanceObj_with_respectTo(objB) / distance

            dvx = self.xRelativeV(objB)
            dvy = self.yRelativeY(objB)

            dot = dvx * self.nx + dvy * self.ny

            if dot <= 0:
                # reflect velocity
                self.xvel -= dot * self.nx
                self.yvel -= dot * self.ny

                objB.setXvel(objB.getXvel() - dot * self.nx)
                objB.setYvel(objB.getYvel() - dot * self.ny)

    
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
TRYING SOMETHING NEW HERE, CREATING A TURTLE OBJECT CREATION CLASS

I'm considering that I should implement the physics aspect here
so that once you create an object here, they already have physics applied
But how will it handle collisions with other objects of the same class?
    Perhaps make it into separate function that checks the collision with other entities or objects like it
"""

class turtObjHandling(turt.RawTurtle, Physics):
    pass
# set up the 
    def __init__(self, screen, withPhysics, color, y, x, shappe, size = 5):
        super().__init__(screen)
        self.penup()
        self.color(color)
        self.x = x
        self.y = y
        self.xvel = self.getXvel()
        self.yvel = self.getYvel()
        self.sety(y)
        self.setx(x)
        self.shape(shappe)
        self.penup()
        self.angle = 0
        self.size = size
        self.shapesize(self.size)
        self.param = 0
        self.wPhysics: bool = withPhysics

    def turnRight(self, angle):
        self.angle = angle
        self.right(self.angle)

    def paramForCollision(self):
        self.param = (self.size * 2) * 10
        return self.param

    def setXcoord(self, x):
        self.x = x
        self.sety(self.x)

    def getXcoord(self):
        return self.x

    def setYcoord(self, y):
        self.y = y
        self.sety(self.y)

    def getYcoord(self):
        return self.y

    def setPhysics(self):
        if self.hasPhysics == True:
            self.xvel = self.getXvel
            self.yvel = self.getYvel
            def setXvelo(self, xv):
                self.xvel = xv
                self.setXvel(self.xv)

            def setYvelo(self, yv):
                self.yvel = yv
                self.setYvel(self.yv)

            def getXvelo(self):
                return self.xvel

            def getYvelo(self):
                return self.yvel
            
            def appPhysics(self, ground_y, wall_x):
                if self.hasPhysics == True:
                    self.appGravity()

                    self.setx(self.upPosVelocityX())
                    self.sety(self.upPosVelocityY())

                    self.yv = self.YCollisionCheck(self.ground_y)
                    self.xv = self.XCollisionCheck(self.wall_x)

    def overlapCheck(self, other):
        overlap = 20 - self.getDistance(other)
        if overlap > 0:
            self.setx(self.xcor() + self.nx * overlap/2)
            self.sety(self.ycor() + self.ny * overlap/2)

            other.setx(other.xcor() + other.nx * overlap/2)
            other.sety(other.ycor() + other.ny * overlap/2)
        
"""
What i'm currently working on
"""
class ballStringTest():
    wall_x = 360 # Wall elvel (x-coordinate)
    ground_y = -250      # Ground level (y-coordinate)
    def __init__(self):
        self.screen = turt.Screen()
        self.screen.title("My game")
        self.screen.bgcolor("skyblue")
        self.screen.setup(width=800, height=600)
        self.screen.tracer(0)
        # this list is for the multiple objects creation
        # But I wonder if i can store a list in a list for when I decided to give them limbs
        self.objects = []

    def createTurtObj(self, bool):
        if bool == True:
            obj = turtObjHandling(self.screen, True, "red", 50, 100, "circle", 5)
        else:
            obj = turtObjHandling(self.screen, True, "blue", -50,200, "circle", 5)
        self.objects.append(obj)


    def run(self):
        # it is said that despite being outside the while loop, it should work as intended
        # it is said that it should only be registered once, which I assume meant, only declared once
        # and since the screen is already listening then that means when pressing Up or Down, it automatically invokes these guys
        self.screen.onkey(lambda: self.createTurtObj(True), "Up")
        self.screen.onkey(lambda: self.createTurtObj(False), "Down")
        self.screen.listen()
        while True:
            for i in self.objects:
                # for when theres other objects for the collision part
                #for j in self.objects:
                    physicsObj = Physics(x = i.getYcoord(),y = i.getXcoord(),yvel= i.getYvel(), xvel=i.getXvel())
                    physicsObj.appGravity(i, self.ground_y, self.wall_x)

                    # will definitely change this part

            self.screen.update()
            time.sleep(0.02)


"""
Initial design but I'm currently trying somehing else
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

            self.ObjCollision(self.turtB)
            self.overlapCheck(self.turtB)

            self.screen.listen()
            self.screen.update()
            time.sleep(0.02)



ballStringTest().run()

"""
This class must include the following:
- Constants
- Functions for:
    - start function??
"""
"""
if __name__ == "__main__":
    testObj = ballStringPhysicsTest()
    testObj.mainloop()
"""