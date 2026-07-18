import random

chances = 0
wordlist = ["huh", "what", "wow", "feather", "shotgun", "food"]

chosenword = random.choice(wordlist)
letter = input("enter you letter: ")

if letter in chosenword:
    print("you win")
else:
    print("lol")

print("")

print(f"letter was _{chosenword}_")