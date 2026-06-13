MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },  
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

RESOURSE = {
    "water": 2000,
    "milk": 1000,
    "coffee": 500,
    "money": 0,
}

money = {"penny":0.01,
         "dime":0.1,
         "nickel":0.05,
         "quarter":0.25}
def espresso():
    #requirment for making espresso
    req_water = MENU["espresso"]["ingredients"]['water']
    req_coffee = MENU["espresso"]["ingredients"]['coffee']
    #available resourse
    available_water = RESOURSE['water']  
    available_coffee = RESOURSE['coffee']
    if available_coffee>=req_coffee and available_water>=req_water:
        RESOURSE["water"]-=req_water
        RESOURSE["coffee"]-=req_coffee
        RESOURSE["money"] += 1.5
        print("Enjoy you espresso coffee")
        print("Rest of the money is: $", f"{total - 1.5:.2f}" ,"refunded")
    else:
        print("We are really sorry!😔")
        print("we are out of resources.")


def cappuccino():
    #requirment for making cappuccino
    req_water = MENU["cappuccino"]["ingredients"]["water"]
    req_coffee = MENU["cappuccino"]["ingredients"]["coffee"]
    req_milk = MENU["cappuccino"]["ingredients"]['milk']
    #available resourse
    available_water = RESOURSE["water"]
    available_coffee = RESOURSE["coffee"]
    available_milk = RESOURSE["milk"]
    
    if available_water>=req_water and available_coffee>=req_coffee and available_milk>=req_milk:
        RESOURSE["water"]-=req_water
        RESOURSE["coffee"]-=req_coffee
        RESOURSE["milk"]-=req_milk
        RESOURSE["money"] += 3.0
        print("Enjoy you cappuccino coffee")
        print("Rest of the money is: $", f"{total - 3.0:.2f}" ,"refunded")
    else:
        print("We are really sorry!😔")
        print("we are out of resources.")
        
def latte():
    #requirment for making latte
    req_water = MENU["latte"]["ingredients"]["water"]
    req_coffee = MENU["latte"]["ingredients"]["coffee"]
    req_milk = MENU["latte"]["ingredients"]['milk']
    #available resourse
    available_water = RESOURSE["water"]
    available_coffee = RESOURSE["coffee"]
    available_milk = RESOURSE["milk"]
    
    if available_water>=req_water and available_coffee>=req_coffee and available_milk>=req_milk:
        RESOURSE["water"]-=req_water
        RESOURSE["coffee"]-=req_coffee
        RESOURSE["milk"]-=req_milk
        RESOURSE["money"] += 2.5
        print("Enjoy you latte coffee")
        print("Rest of the money is: $", f"{total - 2.5:.2f}" ,"refunded")
    else:
        print("We are really sorry!😔")
        print("we are out of resources.")
def report():
    print(f"Water: {RESOURSE['water']}ml")
    print(f"Milk: {RESOURSE['milk']}ml")
    print(f"Coffee: {RESOURSE['coffee']}g")
    print(f"Money: ${RESOURSE['money']}")
temp = "yes"
while temp != "no":
    coffee = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if coffee == "espresso":
        penny = int(input("How many pennies?: "))
        dime = int(input("How many dimes?: "))
        nickel = int(input("How many nickels?: "))
        quarter = int(input("How many quarters?: "))
        total = penny*money["penny"] + dime*money["dime"] + nickel*money["nickel"] + quarter*money["quarter"]
        if total >= 1.5:
            print("The total amount is: $", total)
            espresso()
        else:
            print("Sorry that's not enough money. Money refunded.")
    elif coffee == "cappuccino":
        penny = int(input("How many pennies?: "))
        dime = int(input("How many dimes?: "))
        nickel = int(input("How many nickels?: "))
        quarter = int(input("How many quarters?: "))
        total = penny*money["penny"] + dime*money["dime"] + nickel*money["nickel"] + quarter*money["quarter"]
        if total >= 3.0:
            print("The total amount is: $", total)
            cappuccino()
        else:
            print("Sorry that's not enough money. Money refunded.")
    elif coffee == "latte":
        penny = int(input("How many pennies?: "))
        dime = int(input("How many dimes?: "))
        nickel = int(input("How many nickels?: "))
        quarter = int(input("How many quarters?: "))
        total = penny*money["penny"] + dime*money["dime"] + nickel*money["nickel"] + quarter*money["quarter"]
        if total >= 2.5:
            print("The total amount is: $", total)
            latte()
        else:
            print("Sorry that's not enough money. Money refunded.")
    elif coffee == "report":
        report()
    else:
        print("Invalid input. Please try again.")
    temp = input("Do you want to order another coffee? (yes/no): ").lower()