# #oop is used for modeling for real life models
# import another_module
# print(another_module.variable)

# import turtle 
# myscreen = turtle.Screen()
# print(myscreen.canvheight)

from prettytable import PrettyTable

# Initialize the table
table = PrettyTable()

table.add_column("pokemon", ["pikachu", "squirtle", "charmander"])
table.add_column("type", ["electric", "water", "fire"])
table.align = "l"
print(table)