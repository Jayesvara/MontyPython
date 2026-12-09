game_title = "Snakes and Ladders"
print(game_title)
print("Two players race to square 100")

first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")

print(f"First Player: {first_player_name}")
print(f"Second Player: {second_player_name}")

player_position = 0
computer_position = 0

player_die_value = int(input("Enter player die [1-6]: "))
print(f"Player roll: {player_die_value}")

computer_die_value = int(input("Enter computer die [1-6]: "))
print(f"Computer roll: {computer_die_value}")
