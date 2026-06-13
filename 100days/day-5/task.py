import random
print("WELCOME TO THE PYPASSWORD GENERATOR!")
length_password = int(input("How many characters would you like your password to have? "))
numbers_password = int(input("How many numbers would you like in your password? "))
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!#$%&()*+"
password = []
pwd = ""
for i in range(length_password-numbers_password):
    password.append(random.choice(letters))
for i in range(numbers_password):
    password.append(random.choice(numbers))
    
random.shuffle(password)
print(*password, sep="")