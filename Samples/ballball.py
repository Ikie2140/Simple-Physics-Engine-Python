import turtle
import time

# --- Screen setup ---
screen = turtle.Screen()
screen.title("Gravity Simulation with Turtle")
screen.bgcolor("skyblue")
screen.setup(width=800, height=600)
screen.tracer(0)  # Turn off auto updates for smoother animation

# --- Ball setup ---
ball = turtle.Turtle()
ball.shape("circle")
ball.color("red")
ball.penup()
ball.goto(50, 150)  # Start height
ball.shapesize(5)

tuball = turtle.Turtle()
tuball.shape("square")
tuball.color("blue")
tuball.penup()
tuball.goto(-50,200)
tuball.shapesize(5)

# --- Physics variables ---
gravity = -0.981      # Acceleration (negative means downward)
velocity_y = 0       # Initial vertical velocity
velocity_x = 10
bounce_factor = 0.90  # Energy loss on bounce
ground_y = -250      # Ground level (y-coordinate)
wall_x = 360 # Wall elvel (x-coordinate)
wall_negx = -360

velocity_2y = 0       # Initial vertical velocity
velocity_2x = -15

def plusspeed(x, y):
    global velocity_x
    velocity_x += 10
    velocity_y += 10

# --- Main loop ---
while True:
    # Apply gravity
    velocity_y += gravity
    velocity_2y += gravity

    # Update ball position
    new_y = ball.ycor() + velocity_y
    ball.sety(new_y)
    new_x = ball.xcor() + velocity_x
    ball.setx(new_x)

    new_y = tuball.ycor() + velocity_2y
    tuball.sety(new_y)
    new_x = tuball.xcor() + velocity_2x
    tuball.setx(new_x)

    # Check for collision with ground
    if ball.ycor() <= ground_y:
        ball.sety(ground_y)
        velocity_y = velocity_y * -bounce_factor  # Reverse and reduce speed

        # Stop bouncing if velocity is very small
        if abs(velocity_y) < 0.1:
            velocity_y = 0

    if ball.xcor() >= wall_x:
        ball.setx(wall_x)
        velocity_x = -velocity_x * bounce_factor

        if abs(velocity_x) < 0.1:
            velocity_x = 0

    if ball.xcor() <= wall_negx:
        ball.setx(wall_negx)
        velocity_x = -velocity_x * bounce_factor

        if abs(velocity_x) < 0.1:
            velocity_x = 0

    if tuball.ycor() <= ground_y:
        tuball.sety(ground_y)
        velocity_2y = velocity_2y * -bounce_factor  # Reverse and reduce speed

        # Stop bouncing if velocity is very small
        if abs(velocity_2y) < 0.1:
            velocity_2y = 0

    if tuball.xcor() >= wall_x:
        tuball.setx(wall_x)
        velocity_2x = -velocity_2x * bounce_factor

        if abs(velocity_2x) < 0.1:
            velocity_2x = 0

    if tuball.xcor() <= wall_negx:
        tuball.setx(wall_negx)
        velocity_2x = -velocity_2x * bounce_factor

        if abs(velocity_2x) < 0.1:
            velocity_2x = 0

    dx = ball.xcor() - tuball.xcor()
    dy = ball.ycor() - tuball.ycor()
    distance = (dx**2 + dy**2) ** 0.5

    if ball.distance(tuball) <= 100:

        # 
        nx = dx / distance
        ny = dy / distance

        # relative velocity
        dvx = velocity_x - velocity_2x
        dvy = velocity_y - velocity_2y

        # check if moving toward each other
        dot = dvx * nx + dvy * ny

        if dot <= 0:  # only collide if approaching

            # reflect velocities
            velocity_x -= dot * nx
            velocity_y -= dot * ny

            velocity_2x += dot * nx
            velocity_2y += dot * ny

    # separate them
    overlap = 20 - distance

    if overlap > 0:
        correction = overlap / 2 + 0.01  # small extra push

        ball.setx(ball.xcor() + nx * overlap/2)
        ball.sety(ball.ycor() + ny * overlap/2)

        tuball.setx(tuball.xcor() - nx * overlap/2)
        tuball.sety(tuball.ycor() - ny * overlap/2)


    screen.onkeypress(plusspeed)

    print(new_x)
    # Update the screen
    screen.listen()
    screen.update()
    time.sleep(0.02)  # Control frame rate