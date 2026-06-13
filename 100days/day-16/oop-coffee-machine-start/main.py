from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
menu = Menu().get_items()
coffee = Menu().find_drink("latte")
report = CoffeeMaker().report()
coffee_maker = CoffeeMaker().is_resource_sufficient(coffee)
if coffee_maker:
    if MoneyMachine().make_payment(coffee.cost):
        CoffeeMaker().make_coffee(coffee)
