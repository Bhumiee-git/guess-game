import random

def play_game():
    secret_number = random.randint(1, 20)
    attempts_allowed = 5
    attempts = 0
    
    print("--- Welcome to the Guessing Game! ---")
    print(f"I'm thinking of a number between 1 and 20. You have {attempts_allowed} tries.")

    while attempts < attempts_allowed:
        try:
            # Get input and convert to integer
            guess = int(input(f"\nAttempt {attempts + 1}/{attempts_allowed} - Take a guess: "))
            
            # Check if number is in range
            if guess < 1 or guess > 20:
                print("Please enter a number between 1 and 20.")
                continue
                
            attempts += 1

            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"🏆 Correct! You found it in {attempts} tries.")
                return # Exit the function since they won

        except ValueError:
            # This runs if the user enters text instead of a number
            print("Invalid input! Please enter a whole number.")

    print(f"\nGame Over! You've run out of tries. The number was {secret_number}.")

if __name__ == "__main__":
    play_game()