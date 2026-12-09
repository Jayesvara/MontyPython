print("Snakes and Ladders")
print("Two players race to square 100")

first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")

player_position = 0
computer_position = 0
GOAL_SQUARE = 100
winner = ""

print("Matchup:", first_player_name, "vs", second_player_name)

player_position = 9

print(first_player_name + ":", player_position)
print(second_player_name + ":", computer_position)

computer_roll = int(input("Enter computer die [1-6]: "))

if computer_position == 0:
    if computer_roll == 1:
        computer_position = 1
else:
    candidate_position = computer_position + computer_roll
    if candidate_position <= GOAL_SQUARE:
        computer_position = candidate_position

print(first_player_name + ":", player_position)
print(second_player_name + ":", computer_position)