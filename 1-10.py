import random

print(" Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 10...")

secret_number = random.randint(1, 10)

for attempt in range(1, 4):
    guess = int(input(f"Attempt {attempt}: Make a guess → "))

    if guess == secret_number:
        print(" Correct! You guessed the number!")
        break
    elif guess < secret_number:
        print("Too low! Try a higher number.")
    else:
        print("Too high! Try a lower number.")

else:
    print(" Sorry, you're out of tries. The number was", secret_number)

print("Thanks for playing!")
