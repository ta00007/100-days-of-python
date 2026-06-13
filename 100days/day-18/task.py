# from turtle import Turtle
# timmy = Turtle()
# deg = 60
# n= 2
# for i in range(10):
#     n+=1
#     d = ((n-2)*180)/n
#     for j in range(i+3):
#         timmy.forward(100)
#         timmy.left(180-d)
        
# screen = timmy.getscreen()
# screen.exitonclick()
import random
from turtle import Turtle
timmy = Turtle()
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
timmy.width(10)
for i in range(1000):
    timmy.color(random.choice(colors))
    timmy.forward(20)
    timmy.setheading(random.choice([0, 90, 180, 270]))
    print(i)
screen = timmy.getscreen()
screen.exitonclick()
import random
from turtle import Turtle
timmy = Turtle()
timmy.speed("fastest")
timmy.width(2)
for i in range(361):
    timmy.color(random.random(),random.random(),random.random())

    timmy.circle(100)
    timmy.left(1)
screen = timmy.getscreen()
screen.exitonclick()

# import random
# from turtle import Turtle
# timmy = Turtle()
# for i in range(100):
#     timmy.color(random.random(),random.random(),random.random())
#     timmy.circle(100-i)
# screen = timmy.getscreen()
# screen.exitonclick()
    
    
    
# from turtle import Turtle, Screen
# import random

# # 1. Screen Setup
# screen = Screen()
# screen.colormode(255)
# # Set the screen size so the grid fits nicely
# screen.setup(width=600, height=600)

# # 2. Turtle Setup
# timmy = Turtle()
# timmy.speed("fastest")
# timmy.penup() # We lift the pen up so Timmy doesn't draw lines between the dots
# timmy.hideturtle() # Hides the turtle icon so we only see the painting

# # 3. Your Color List
# color_list = [
#     (245, 242, 237), (246, 241, 244), (239, 242, 247), (237, 244, 240), 
#     (215, 148, 86), (217, 79, 60), (45, 94, 145), (232, 219, 89), 
#     (23, 27, 40), (150, 64, 92), (37, 19, 14), (212, 67, 86), 
#     (42, 23, 30), (154, 70, 59), (115, 168, 198), (194, 137, 159), 
#     (35, 132, 91), (75, 165, 93), (122, 180, 138), (235, 220, 11), 
#     (231, 168, 181), (98, 44, 67), (52, 55, 102), (158, 177, 54), 
#     (18, 38, 26), (29, 167, 201), (107, 44, 40), (235, 171, 160), 
#     (166, 210, 192), (151, 207, 222), (99, 125, 164), (35, 78, 49), 
#     (181, 187, 210), (83, 66, 30), (16, 80, 108)
# ]

# # 4. Grid Configuration
# dot_count = 100 # Total dots to draw (10x10 grid)
# dots_per_row = 10
# spacing = 50 # Distance between dots

# # Start position (bottom-left corner of the grid)
# start_x = -225
# start_y = -225
# timmy.setheading(0) # Face right
# timmy.goto(start_x, start_y)

# # 5. Drawing Loop
# for dot in range(1, dot_count + 1):
#     # Pick a random color from your list
#     random_color = random.choice(color_list)
#     timmy.color(random_color)
    
#     # Draw a dot with a radius of 20
#     timmy.dot(20)
#     timmy.forward(spacing)
    
#     # Check if we reached the end of a row
#     if dot % dots_per_row == 0:
#         # Calculate the Y coordinate for the next row up
#         row_number = dot // dots_per_row
#         new_y = start_y + (row_number * spacing)
        
#         # Move back to the start of the row, but up one level
#         timmy.goto(start_x, new_y)

# # Keeps the window open
# screen.exitonclick()