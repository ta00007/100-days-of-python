from turtle import Turtle, Screen
import time
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

starting_positions = [(0, 0), (-20, 0), (-40, 0)]

segments = []
for position in starting_positions:
    new_segment = Turtle("square")
    new_segment.color("white")
    new_segment.penup()
    new_segment.goto(position)
    segments.append(new_segment)
    
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

def move():
    for seg_num in range(len(segments) - 1, 0, -1):
        new_x = segments[seg_num - 1].xcor()
        new_y = segments[seg_num - 1].ycor()
        segments[seg_num].goto(new_x, new_y)
    segments[0].forward(MOVE_DISTANCE)


def go_up():
    if segments[0].heading() != DOWN:
        segments[0].setheading(UP)


def go_down():
    if segments[0].heading() != UP:
        segments[0].setheading(DOWN)


def go_left():
    if segments[0].heading() != RIGHT:
        segments[0].setheading(LEFT)


def go_right():
    if segments[0].heading() != LEFT:
        segments[0].setheading(RIGHT)

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

food = Turtle("circle")
food.color("blue")
food.shapesize(stretch_len=0.5, stretch_wid=0.5)
food.penup()
food.goto(random.randint(-14, 14) * 20, random.randint(-14, 14) * 20)


def refresh_food():
    new_x = random.randint(-14, 14) * 20
    new_y = random.randint(-14, 14) * 20
    food.goto(new_x, new_y)


def add_segment():
    new_segment = Turtle("square")
    new_segment.color("white")
    new_segment.penup()
    new_segment.goto(segments[-1].position())
    segments.append(new_segment)


game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    move()
    head = segments[0]

    if head.distance(food) < 15:
        refresh_food()
        add_segment()

    if head.xcor() > 280 or head.xcor() < -280 or head.ycor() > 280 or head.ycor() < -280:
        game_is_on = False
        screen.title("Snake Game - Game Over")

screen.exitonclick()