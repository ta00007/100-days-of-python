# from turtle import Turtle

# from sympy import true
# timmy = Turtle()
# screen = timmy.getscreen()
# screen.listen()
# def move_forward():
#     timmy.forward(10)
    
# def move_backward():
#     timmy.backward(10)

# def turn_left():
#     timmy.left(10)
    
# def turn_right():
#     timmy.right(10)
    
# def clear_screen():
#     timmy.clear()
#     timmy.penup()
#     timmy.goto(0,0)
#     timmy.pendown()

# screen.onkey(key = "Up", fun = move_forward)
# screen.onkey(key = "Down", fun = move_backward)
# screen.onkey(key = "Left", fun = turn_left)
# screen.onkey(key = "Right", fun = turn_right)
# screen.onkey(key = 'c', fun = clear_screen)
# screen.exitonclick()

import random
from turtle import Turtle, Screen   
turtle1 = Turtle()
turtle2 = Turtle()
turtle3 = Turtle()
turtle4 = Turtle()
turtle5 = Turtle()
turtle1.shape("turtle")
turtle1.color("red")
turtle2.shape("turtle")
turtle2.color("blue")
turtle3.shape("turtle")
turtle3.color("green")
turtle4.shape("turtle")
turtle4.color("orange")
turtle5.shape("turtle")
turtle5.color("purple")
turtle1.penup()
turtle1.goto(-300, 100)
turtle2.penup()
turtle2.goto(-300, 50)
turtle3.penup()
turtle3.goto(-300, 0)
turtle4.penup()
turtle4.goto(-300, -50)
turtle5.penup()
turtle5.goto(-300, -100)
screen = Screen()
screen.setup(width=800, height=600)

user_bet = screen.textinput(title="Make your bet", prompt="Which turtle do you bet on? (red, blue, green, orange, purple): ")
while True:
    turtle1.forward(random.randint(1, 10))
    turtle2.forward(random.randint(1, 10))
    turtle3.forward(random.randint(1, 10))
    turtle4.forward(random.randint(1, 10))
    turtle5.forward(random.randint(1, 10))
    if turtle1.xcor() >= 300:
        print("Red turtle wins!")
        break
    elif turtle2.xcor() >= 300:
        print("Blue turtle wins!")
        break
    elif turtle3.xcor() >= 300:
        print("Green turtle wins!")
        break
    elif turtle4.xcor() >= 300:
        print("Orange turtle wins!")
        break
    elif turtle5.xcor() >= 300:
        print("Purple turtle wins!")
        break  
    
if user_bet == "red" and turtle1.xcor() >= 300:
    print("Congratulations! You won the bet!")
elif user_bet == "blue" and turtle2.xcor() >= 300:
    print("Congratulations! You won the bet!")
elif user_bet == "green" and turtle3.xcor() >= 300:
    print("Congratulations! You won the bet!")
elif user_bet == "orange" and turtle4.xcor() >= 300:    
    print("Congratulations! You won the bet!")
elif user_bet == "purple" and turtle5.xcor() >= 300:
    print("Congratulations! You won the bet!")
else:
    print("Sorry, you lost the bet. Better luck next time!")
screen.exitonclick()