from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()


def move_forwards():
    tim.forward(10)


def move_backwards():
    tim.backward(10)


def move_left():
    tim.left(10)


def move_right():
    tim.right(10)


def clear_screen():
    tim.clear()
    tim.penup()
    tim.hideturtle()
    tim.home()
    tim.showturtle()
    tim.pendown()


# Using onkeypress listeners to call our 5 functions
screen.listen()
screen.onkeypress(move_forwards, "w")
screen.onkeypress(move_backwards, "s")
screen.onkeypress(move_left, "a")
screen.onkeypress(move_right, "d")
screen.onkey(clear_screen, "c")
screen.exitonclick()
