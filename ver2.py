import random

chances = 0
wordlist = ["huh", "what", "wow", "feather", "shotgun", "food"]

chosenword = random.choice(wordlist)

while True:
        chances += 1

        if chances < 4:
            letter = input("enter you letter (3 chances): ")

            for i in chosenword:
                if letter == i:
                    print("you right")
                else:
                    print("wrong")  
        else:
            break       

guess = input("whats the word: ")

if guess == chosenword:
    print("yea")
else:
    print("nah")