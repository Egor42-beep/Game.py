import random
secret_number = random.randint(1, 100)
name = input("What is your name? ")
print("Welcome " + name + "! Lets play !")
guess = int(input("Guess the number berween 1 and 100"))
attempts = 1

while guess != secret_number:
    if guess > secret_number:
        print("Too hight! Try again!")
    elif guess < secret_number:
        print("Too low! Try again!")
    guess = int(input("Guess again: "))
    attempts = attempts + 1
print("You got it! Well done " + name + "!")
print("It took you " + str(attempts) + " attempts!")