import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.title("Turtle Crossing")
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

game_is_on = True

screen.listen()
screen.onkey(player.move_up, "Up")

while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.move_cars()

    if car_manager.check_collision(player):
        scoreboard.game_over()
        game_is_on = False
        break

    if player.ycor() > 280:
        player.reset_player()
        car_manager.level_up()
        scoreboard.increase_level()
        scoreboard.write("the score is",scoreboard.level)

screen.exitonclick()
