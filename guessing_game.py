# 🎮 NUMBER GUESSING GAME
# Built by Nestor - combining all 7 lessons!

import random # 📦 Gives us the ability to pick random numbers

def play_game():
    print("=" * 45)
    print("🎮 WELCOME TO THE NUMBER GUESSING GAME! 🎮")
    print("=" * 45)
    print("\nI'm thinking of a number between 1 and 100.")
    print("Can you guess what it is? I'll give you hints!\n")

    # 🤖 Computer picks a secret number
    secret_number = random.randint(1, 100)
    attempts = 0
    
    while True: # 🔁 Keep looping until guessed correctly
        try:
            # 🎯 Get the player's guess
            guess_input = input("Your guess: ")
            guess = int(guess_input)
            attempts = attempts + 1

            # 🧠 Check the guess
            if guess < secret_number:
                print("📉 Too LOW! Try a bigger number. \n")
            elif guess > secret_number:
                print("📈 Too HIGH! Try a smaller number. \n")
            else:
                # ✅ Player wins!
                print("🎉🎉🎉 YOU GOT IT!!! 🎉🎉🎉")
                print(f"✅ The secret number was: {secret_number}")
                print(f"🏆 IT took you {attempts} attempt(s)!")
                break # Exit the loop - game over!

        except ValueError:
            print("❌ Please type a valid whole number!\n")
        
    print("\nThanks for playing! 👋 Come back soon!\n")

    # ▶️ Start the game!
    if __name__ == "__main__":
        play_game()