# 🪨✂️📃 ROCK PAPER SCISSORS GAME
# Built by Nestor

import random

def get_winner(player, computer):
    """Determine who wins the round"""
    if player == computer:
        return "tie"
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        return "player"
    else:
        return "computer"

def play_game():
    print("=" * 45)
    print("🪨✂️📃 ROCK - PAPER - SCISSORS! 🪨✂️📃")
    print("=" * 45)
    print("\nFirst to 3 Points wins the game!\n")

    choices = ["rock", "paper", "scissors"]
    player_score = 0
    computer_score = 0
    round_num = 1

    while player_score < 3 and computer_score < 3:
        print(f"--- Round {round_num} ---")

        # Get player's choice
        print("Your turn: rock, paper, or scissors?")
        player_choice = input("Try again: ").lower().strip()

        # Validate input
        while player_choice not in choices:
            print("❌ Oops! Please type: rock, paper, or scissors")
            player_choice = input("Try again: ").lower().strip()
        
        # Computer chooses randomly
        computer_choice = random.choice(choices)

        # Show both choices
        print(f"\nYou chose: {player_choice.upper()}")
        print(f"Computer chose: {computer_choice.upper()}")

        # Determin winner
        result = get_winner(player_choice, computer_choice)

        if result == "tie":
            print("🤝 It's a TIE! Same choice!")
        elif result == "player":
            print("🎉 YOU WIN this round! ✅")
            player_score += 1
        else:
            print("💻 COMPUTER wins this round! ❌")
            computer_score += 1

        # Show scoreboard
        print(f"\n📊 SCORE - You: {player_score} | Computer: {computer_score}")
        print("-" * 35)
        round_num += 1
        print()

    # Game Over - announce winner
    print("\n" + "=" * 45)
    if player_score > computer_score:
        print("🏆🏆🏆 CONGRATULATIONS - YOU WIN THE GAME!!! 🏆🏆🏆")
    else:
        print("💻 Computer wins this time - try again! Good game! 👏")
    print(f"Final Score - You: {player_score} | Computer: {computer_score}")
    print("=" * 45)
    print("\nThanks for playing! 👏\n")

# ▶️ Start the game!
if __name__ == "__main__":
    play_game()

    