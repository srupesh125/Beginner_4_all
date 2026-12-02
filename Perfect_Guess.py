import random

# Generate a random number between 1 and 100
target_number = random.randint(1, 100)
guesses = 0

print("I have selected a number between 1 and 100.")

while True:
    try:
        user_guess = int(input("Guess the number: "))
        guesses += 1

        if user_guess > target_number:
            print("lower number please")
        elif user_guess < target_number:
            print("higher number please")
        else:
            print(f"Congratulations! You guessed the number {target_number} in {guesses} guesses.")
            break
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
