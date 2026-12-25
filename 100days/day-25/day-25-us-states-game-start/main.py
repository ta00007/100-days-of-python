import turtle
import pandas as pd
data = pd.read_csv("50_states.csv")
screen = turtle.Screen()

screen.title("US states game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
temp_list = []
tur = turtle.Turtle()
name = ""
data_dict = data.state.to_dict()
print(data_dict)
while name != "exit":
    name = screen.textinput("State_name","Name the states in USA")
    for key,value in data_dict.items():
        if name  == value:
            x = int(data[data.state == value].x)
            y = int(data[data.state == value].y)
            tur.penup()
            tur.hideturtle()
            tur.goto(x, y)
            tur.pendown()
            tur.write(value)
            temp_list.append(value)
else:
    print("Game Over")
    pd.DataFrame(temp_list).to_csv("states_guessed.csv")
screen.exitonclick()