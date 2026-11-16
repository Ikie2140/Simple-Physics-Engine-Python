import turtle

screen = turtle.Screen()
screen.title("Move Turtle Example")
screen.bgcolor("black")
screen.setup(width=800, height=600)

a = 0

player = turtle.Turtle()
player.shape("turtle")
player.color("white")
player.speed(a)


def move_forward():
    player.forward(a)  # Move 20 pixels forward

def move_backward():
    player.backward(a)  # Move 20 pixels backward

def turn_left():
    player.left(90)  # Rotate 15 degrees left

def turn_right():
    player.right(90)  # Rotate 15 degrees right

def speed_up():
    global a
    a=a+1
    player.speed(a)
    print(a)

def speed_down():
    global a
    a=a-1
    player.speed(a)
    print(a)

def printt():
    print(a)

# --- Keyboard bindings ---
screen.listen()  # Start listening for key presses
screen.onkeypress(move_forward, "w")
screen.onkeypress(move_backward, "s")
screen.onkeypress(turn_left, "a")
screen.onkeypress(turn_right, "d")
screen.onkeypress(speed_up, "Up")
screen.onkeypress(speed_down, "Down")
screen.onkeypress(printt, "p")

screen.mainloop()