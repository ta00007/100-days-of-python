import random
rock = '''_______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)'''

paper = '''_______
---'   ____)____
      (__________)
      (__________)
      (__________)
---.__________)'''

scissors = '''_______
---'   ____)____
      (__________)
      (__________)
      (____)
---.__(___)'''
while True:
      computer_choice = random.choice(["rock", "paper", "scissors"])
      user_choice = input("What do you choose?\n rock \n paper \n scissors \n")
      if user_choice == "rock" and computer_choice == "scissors":
            print("You chose rock")
            print(rock)
            print("Computer chose scissors")
            print(scissors)
            print('You win!')
            print("(-*-*-*-*-*--*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-`)")
      elif user_choice == "paper" and computer_choice == "rock":
            print("You chose paper")
            print(paper)
            print("Computer chose rock")
            print(rock)
            print('You win!')
            print("(-*-*-*-*-*--*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-`)")
      elif user_choice == "scissors" and computer_choice == "paper":
            print("You chose scissors")
            print(scissors)
            print("Computer chose paper")
            print(paper)
            print('You win!')
            print("(-*-*-*-*-*--*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-`)")
      elif user_choice == computer_choice:
            print(f"You both chose {user_choice}")
            if user_choice == "rock":
                  print(rock)
            elif user_choice == "paper":
                  print(paper)
            else:
                  print(scissors)
            print("It's a draw!")
            print("(-*-*-*-*-*--*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-`)")
      elif user_choice == "rock" and computer_choice == "paper":
            print("You chose rock")
            print(rock)
            print("Computer chose paper")
            print(paper)
            print('You lose!')
            print("(-*-*-*-*-*--*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-`)")
      elif user_choice == "paper" and computer_choice == "scissors":
            print("You chose paper")
            print(paper)
            print("Computer chose scissors")
            print(scissors)
            print('You lose!')
            print("(-*-*-*-*-*--*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-`)")
      elif user_choice == "scissors" and computer_choice == "rock":
            print("You chose scissors")
            print(scissors)
            print("Computer chose rock")
            print(rock)
            print('You lose!')
            print("(-*-*-*-*-*--*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-`)")
      else:
            print("Invalid input. Please choose rock, paper, or scissors.")
