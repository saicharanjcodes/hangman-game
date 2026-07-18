import random

chances = 0
wordlist = ["huh", "what", "wow", "feather", "shotgun", "food"]

chosenword = random.choice(wordlist)

guesswordlist = []

for i in chosenword:
    guesswordlist += "_"

while True:

    letter = input("enter you letter: ")
    
    for letters in range(len(chosenword)):
            i = chosenword[letters]
            if letter == i:
                guesswordlist[letters] = letter  
                print(guesswordlist)