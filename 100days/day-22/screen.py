import time
from turtle import Turtle, Screen
from paddle import paddle, paddle_up, paddle_down
from ball import L_SCORE, ball, R_SCORE
#Defining all the function

#for paddle movement
def paddle_up(paddle):
    y = paddle.ycor()
    if y+30 < 250:
        y += 30
        paddle.sety(y)

def paddle_down(paddle):
    y = paddle.ycor()
    if y-30 > -250:
        y -= 30
        paddle.sety(y)
        

##########################################################
#screen setup
screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("PONG GAME")
screen.listen()
screen.update()
time.sleep(0.1)
temp = Turtle()

#right paddle
right_paddle = paddle(350,0)

#left paddle
left_paddle = paddle(-350,0)

#ball
Ball = ball()
Ball.move()
#function for right paddle movement
screen.onkey(lambda: paddle_up(right_paddle), "Up")
screen.onkey(lambda: paddle_down(right_paddle), "Down")

#function for left paddle movement
screen.onkey(lambda: paddle_up(left_paddle), "w")
screen.onkey(lambda: paddle_down(left_paddle), "s")

write1 = Turtle()
write1.hideturtle()
write1.write(f"Score: {L_SCORE} : {R_SCORE}", align="center", font=("Courier", 24, "normal"))
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    Ball.move()

    #detect collision with wall
    if Ball.ycor() > 280 or Ball.ycor() < -280:
        Ball.bounce()

    #detect collision with paddle
    if (Ball.distance(right_paddle) < 50 and Ball.xcor() > 320) or (Ball.distance(left_paddle) < 50 and Ball.xcor() < -320):
        Ball.x_move *= -1
        
    #detect when paddle misses
    if Ball.xcor() > 380:
        Ball.goto(0,0)
        Ball.x_move *= -1
        R_SCORE += 1
        temp.clear()
        temp.hideturtle()
        temp.color("white")
        temp.write(f"Score: {L_SCORE} : {R_SCORE}", align="center", font=("Courier", 24, "normal"))
        
    if Ball.xcor() < -380:
        Ball.goto(0,0)
        Ball.x_move *= -1
        L_SCORE += 1
        temp.clear()
        temp.hideturtle()
        temp.color("white")
        temp.write(f"Score: {L_SCORE} : {R_SCORE}", align="center", font=("Courier", 24, "normal"))

screen.exitonclick()