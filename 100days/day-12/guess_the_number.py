print('''=================================================
  G U E S S   T H E   N U M B E R   G A M E
=================================================
       [ ? ]       [ ? ]       [ ? ]''')
import random
choosen_number = random.randint(1,100)
difficulty = input("What difficulty you want 'easy' or 'hard': ")

def hard(choosen_number):
    c = 0
    print("Ohhh!! You have choosen hard so you have 5 lives")
    while c!=5:
        c+=1
        guessed_number = int(input("Enter the number you have choosen"))
        if guessed_number>choosen_number:
            small(guessed_number)
        elif guessed_number<choosen_number:
            small(guessed_number)
        else:
            equal()
            break
def easy(choosen_number):
    c = 0
    print('you have choosen easy so you have 10')
    while c!= 10:
        c+=1
        guessed_number = int(input("Enter the number you are guessing"))
        if guessed_number>choosen_number:
            greater(guessed_number)
        elif guessed_number<choosen_number:
            small(guessed_number)
        else:
            equal()  
            break
def greater(guessed_number):
    print(f"The number {guessed_number} is greater than choosen number")
    
def small(guessed_number):
    print(f"The number {guessed_number} is smaller than choosen number")
    
def equal():
    print(f"You Guessed The Number Correctly")
    
if difficulty.lower() == 'easy':
    easy(choosen_number)
    
elif difficulty.lower() == 'hard':
    hard(choosen_number)

