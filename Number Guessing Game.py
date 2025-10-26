import random  # Corrected import

print("Hi! Welcome to the Number Guessing Game.\nYou have 7 chances to guess the number. Let's start!")

# Get lower and upper bounds from the user
low = int(input("Enter the Lower Bound: "))
high = int(input("Enter the Upper Bound: "))

print(f"\nYou have 7 chances to guess the number between {low} and {high}. Let's start!")

# Generate the random number using the user's bounds
random_value = random.randint(low, high)
ch = 7  # Total number of chances
gc = 0  # Guess count

while gc < ch:
    gc += 1

    # Input validation (optional, but good practice):
    while True:
        try:
            guess = int(input('Enter your guess: '))
            if low <= guess <= high:
                break
            else:
                print(f"Please enter a number between {low} and {high}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    if guess == random_value:  # Corrected variable name
        print(f'Correct! The number is {random_value}. You guessed it in {gc} attempts.')
        break  # Exit the loop immediately on a correct guess

    # Check for game over *only* if the guess was wrong
    elif gc >= ch:
        print(f'Sorry! The number was {random_value}. Better luck next time.')
        # No need for a separate break, the while loop condition (gc < ch) handles exiting

    elif guess > random_value:  # Corrected variable name
        print('Too High! Try a lower number.')
        print(f'You have {ch - gc} attempts left.')  # Added remaining attempts message

    elif guess < random_value:  # Corrected variable name
        print('Too Low! Try a higher number.')
        print(f'You have {ch - gc} attempts left.') # Added remaining attempts message