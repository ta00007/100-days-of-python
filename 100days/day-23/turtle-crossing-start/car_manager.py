import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self):
        self.cars = []
        self.car_speed = STARTING_MOVE_DISTANCE

    def create_car(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            new_car = Turtle()
            new_car.shape("square")
            new_car.shapesize(stretch_len=2, stretch_wid=1)
            new_car.color(random.choice(COLORS))
            new_car.penup()
            random_y = random.randint(-250, 250)
            new_car.goto(300, random_y)
            self.cars.append(new_car)

    def move_cars(self):
        for car in self.cars:
            car.backward(self.car_speed)

        for car in self.cars[:]:
            if car.xcor() < -320:
                car.hideturtle()
                self.cars.remove(car)

    def level_up(self):
        self.car_speed += MOVE_INCREMENT

    def check_collision(self, player):
        for car in self.cars:
            if abs(car.xcor() - player.xcor()) < 20 and abs(car.ycor() - player.ycor()) < 10:
                return True
        return False
