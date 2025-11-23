import random


def orel_reshka():
    # Simulate a coin toss
    result = random.choice(['orel', 'reshka'])
    return result


def play_game():
    print("Welcome to the Orel Reshka Game!")
    user_choice = input("Choose 'orel' or 'reshka': ").strip().lower()

    if user_choice not in ['orel', 'reshka']:
        print("Invalid choice! Please choose 'orel' or 'reshka'.")
        return

    toss_result = orel_reshka()
    print(f"The coin shows: {toss_result}")

    if user_choice == toss_result:
        print("Congratulations! You guessed correctly.")
    else:
        print("Sorry, you guessed wrong. Better luck next time!")

# Uncomment the line below to play the game
# play_game()
