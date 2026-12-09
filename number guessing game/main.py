import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
# generates the computer number which the user has to guess
computer_number = random.randint(1, 100)
difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
hard = 5
easy = 10
attempts = 0
# assigns the number of attempts the user has
if difficulty == "easy":
    attempts += easy
else:
    attempts += hard
# displays the number of attempts the user has
print(f"You have {attempts} attempts remaining to guess the number.")
# prompts user to guess a number
guess = int(input("Make a guess: "))
# evaluates the guessed number
if guess == computer_number:
    print(f"You got it! The answer was {guess}.")
elif guess < computer_number:
    print("Too low.\nGuess again.")
elif guess < computer_number:
    print("Too high.\nGuess again.")