import random

secret = random.randint(1, 10)
guess = 0
while guess != secret:
    guess = int(input("Guess a number (1-10): "))
    if guess < secret:
        print("Too low! Try higher.")
    elif guess > secret:
        print("Too high! Try lower.")
    else:
        print("You got it!")