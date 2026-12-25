import turtle
import pandas as pd
data = pd.read_csv("50_states.csv")
screen = turtle.Screen()

screen.title("US states game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

tur = turtle.turtles()
name = ""
data_dict = data.state.to_dict()
print(data_dict)