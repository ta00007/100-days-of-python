from turtle import Turtle, Screen
import time

#Defining all the function
class paddle(Turtle):
    def __init__(self,x,y):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=7, stretch_len=1)
        self.penup()
        self.color("white")
        self.goto(x,y)
        self.speed("fastest")
#for paddle movement
def paddle_up(paddle):
    y = paddle.ycor()
    if y+45 < 250:
        y += 45
        paddle.sety(y)

def paddle_down(paddle):
    y = paddle.ycor()
    if y-45 > -250:
        y -= 45
        paddle.sety(y)




