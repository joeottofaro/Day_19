from turtle import Turtle, Screen
import random

# Screen and Var setup. y is being used to set the starting position for the first turtle
screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput("Make your bet", "Which turtle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y = -100


def starting_line(color_list, y):
    """ Returns a list of turtles with different colors and starting y positions """
    racer_turtles = []
    for color in color_list:
        racing_turtle = Turtle("turtle")
        racing_turtle.penup()
        racing_turtle.color(color)
        racing_turtle.goto(-235, y)
        y += 35
        racer_turtles.append(racing_turtle)
    return racer_turtles


def race(racer):
    is_race_on = False
    if user_bet:
        is_race_on = True
    # Will move each racer a random distance between 0 and 10 up til they race a x position of 230
    # Once the race is over we check the winning turtle to the users bet
    while is_race_on:
        for i in range(6):
            rand_distance = random.randint(0, 10)
            racer[i].forward(rand_distance)
            if racer[i].xcor() > 230:
                is_race_on = False
                winning_turtle = racer[i].pencolor()
                if winning_turtle.lower() == user_bet.lower():
                    print(f"You've won! The {winning_turtle} turtle is the winner!")
                else:
                    print(f"You've lost! The {winning_turtle} turtle is the winner!")


# Calling the race function with the returned list of turtles from starting_line.
race(starting_line(colors, y))
screen.exitonclick()
screen.exitonclick()
