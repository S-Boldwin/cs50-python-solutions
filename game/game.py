from random import randint

while True:
    try:

        level= int(input("Level: "))
        if level >0:
            break
    except ValueError:
        pass
while True:
    try:
        num = randint(1,level)
        guess = int(input("Guess: "))
        if guess==num:
            print("Just right!")
            exit()
        elif guess > num:
            print("Too large!")
        elif guess < num:
            print("Too small!")
    except ValueError:
        pass


