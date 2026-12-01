import turtle

class Ball(turtle.RawTurtle):
    def __init__(self, screen, color="red", y=0):
        super().__init__(screen)
        self.penup()
        self.shape("circle")
        self.color(color)
        self.sety(y)
        self.dx = 2

    def step(self):
        self.setx(self.xcor() + self.dx)
        if abs(self.xcor()) > 200:
            self.dx *= -1


class World:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(500, 400)
        self.screen.tracer(0)          # we'll redraw manually
        self.balls = [Ball(self.screen, "red", 50),
                      Ball(self.screen, "blue", -50)]

    def tick(self):
        for ball in self.balls:
            ball.step()
        self.screen.update()
        self.screen.ontimer(self.tick, 16)   # ~60 fps loop

    def run(self):
        self.tick()
        self.screen.mainloop()


World().run()