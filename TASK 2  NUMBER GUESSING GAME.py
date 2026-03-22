import random

def play_guessing_game():
    print("--- 🎯 Welcome to the Number Guessing Game! ---")
    print("I have picked a number between 1 and 100.")
    
    # Random number generate karna
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7  # Level set kar diya (Standard 7 attempts enough hote hain)

    while attempts < max_attempts:
        try:
            # User se guess lena
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts}: Enter your guess: "))
            attempts += 1

            # Comparison Logic
            if guess < secret_number:
                print("Too low! 📉 Try a bigger number.")
            elif guess > secret_number:
                print("Too high! 📈 Try a smaller number.")
            else:
                print(f"🎉 BOOM! Correct! You guessed it in {attempts} attempts.")
                break
        
        except ValueError:
            print("❌ Invalid input! Please enter a whole number.")

    if guess != secret_number:
        print(f"\nGame Over! 💀 You've run out of attempts. The number was {secret_number}.")

# Game shuru karein?
if __name__ == "__main__":
    play_guessing_game()
