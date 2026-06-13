import random
stages = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]
word_list = ANIMALS = [
    "lion", "tiger", "bear", "wolf", "deer", "frog", "duck", "goat", 
    "hawk", "crab", "seal", "shark", "whale", "camel", "horse", "zebra",
    "monkey", "rabbit", "donkey", "spider", "lizard", "penguin", 
    "dolphin", "cheetah", "gorilla", "giraffe", "hamster", "leopard", 
    "panther", "octopus", "ostrich", "kangaroo", "alligator", "crocodile", 
    "chameleon", "platypus", "hedgehog", "porcupine", "flamingo", 
    "chimpanzee", "rhinoceros", "hippopotamus", "wolverine", "jellyfish", 
    "salamander", "anteater"
]

random_word = random.choice(word_list)
print(stages[0])
print(f"The word is {len(random_word)*'_'} letters long.")
c = 0
temp = ['_'] * len(random_word)
while c != 5:
    letter = input("Guess a letter: ").lower()
    if letter in random_word:
        for i in range(len(random_word)):
            if random_word[i] == letter:
                temp[i] = letter
        print(stages[c])
        if '_' not in temp:
            print("CONGRATS! YOU WIN!")
            break
        print(f"{' '.join(temp)}")
        
    else:
        c+=1
        print("WRONG GUESS!")
        print(stages[c])
        print(f"{' '.join(temp)}")
        