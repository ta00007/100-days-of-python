import pandas as pd
data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
color_grey = len(data[data["primary_fur_color"] == "Gray"])
color_black = len(data[data["primary_fur_color"] == "Black"])
color_cinnamon = len(data[data["primary_fur_color"] == "Cinnamon"])

print(color_grey)
print(color_black)
print(color_cinnamon)