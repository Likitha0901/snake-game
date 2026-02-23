import random

# Initialize player positions
players = {
    "Player 1": 0,
    "Player 2": 0
}

# Dice roll function
def roll_dice():
    return random.randint(1, 6)

# Move a player based on the dice roll
def move_player(player, roll):
    position = players[player]
    if position == 0:
        if roll == 6:
            players[player] = 1
            print(f"{player} rolled a 6 and entered the board at position 1!")
        else:
            print(f"{player} needs a 6 to enter the board.")
    else:
        if position + roll <= 57:
            players[player] += roll
            print(f"{player} moved to position {players[player]}.")
        else:
            print(f"{player} rolled {roll}, but can't move beyond position 57.")

# Check if a player has won
def check_winner(player):
    if players[player] == 57:
        print(f"\n🏆 {player} has won the game! Congratulations! 🎉")
        return True
    return False

# Main game loop
def play_game():
    game_over = False
    turn_order = ["Player 1", "Player 2"]
    print("🎮 Welcome to Ludo (Simplified Version)!")
    print("Each player has one token. Reach position 57 to win!\n")

    while not game_over:
        for player in turn_order:
            input(f"\n{player}, press Enter to roll the dice...")
            roll = roll_dice()
            print(f"{player} rolled a {roll} 🎲")

            move_player(player, roll)

            if check_winner(player):
                game_over = True
                break

            # Extra turn if roll is 6
            while roll == 6 and not game_over:
                print(f"{player} gets an extra turn for rolling a 6!")
                input("Press Enter to roll again...")
                roll = roll_dice()
                print(f"{player} rolled a {roll} 🎲")

                move_player(player, roll)

                if check_winner(player):
                    game_over = True
                    break

play_game()

