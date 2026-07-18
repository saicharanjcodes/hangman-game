import random

chances = 0
wordlist = ["huh", "what", "wow", "feather", "shotgun", "food"]

chosenword = random.choice(wordlist)

guesswordlist = []

for i in chosenword:
    guesswordlist += "_"

while True:
    found = False
    letter = input("enter you letter: ")
    
    for letters in range(len(chosenword)):
        i = chosenword[letters]
        if letter == i:
            found = True
            guesswordlist[letters] = letter  
            print(guesswordlist)
            
    if "_" not in guesswordlist:
        print("You win") 

    if not found:
        print("nah")
    else:
        continue