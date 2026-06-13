#making a blackjack game
import random
print("Welcome to the Blackjack Game")
print('''          _____
         |A .  | _____
         | /.\ ||A ^  | _____
         |(_._)|| / \ ||A _  | _____
         |  |  || \ / || ( ) ||A_ _ |
         |____V||  .  ||(_'_)||( v )|
                |____V||  |  || \ / |
                       |____V||  .  |
                              |____V|
''')
def new_card():
    return random.randint(1,10)
def condition():
    if sum(com_card) <= 21 and sum(com_card) > sum(your_card):
        print(f"Computer's cards are {com_card} and your cards are {your_card}.\n Computer wins")
    elif sum(com_card) <= 21 and sum(com_card) < sum(your_card):
        print(f"Computer's cards are {com_card} and your cards are {your_card}.\n You win")
    elif sum(com_card) <= 21 and sum(com_card) == sum(your_card):
        print(f"Computer's cards are {com_card} and your cards are {your_card}.\n It's a draw")
your_card = [new_card(), new_card()]
com_card = [new_card(), new_card()]
print(f"Your cards are {your_card} ")
print(f"computer's first card is {com_card[0]} ")
y_n = input("Type 'y' to get another card, type 'n' to pass: ")
if y_n.lower() == 'y':
    your_card.append(new_card())
    if sum(your_card) > 21:
        print(f"Your cards are {your_card} is greater then 21.\n You lose")
    else:
        condition()
else:
    length = len(com_card)
    while sum(com_card) < 21 and length < 5:
        length = len(com_card)
        com_card.append(new_card())
        if sum(com_card) > 21:
            print(f"Computer's cards are {com_card} is greater then 21.\n You win")
            break
    if sum(com_card) <= 21:
        condition()
        
    
