print("Snakes and Ladders")
print("Two players race to square 100")

first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")

player_position = 0
computer_position = 0
GOAL_SQUARE = 100
winner = ""

print("Matchup:", first_player_name, "vs", second_player_name)

player_position = 97
computer_position = 92

player_roll = int(input("Enter player die [1-6]: "))

candidate_position = player_position + player_roll

if candidate_position <= GOAL_SQUARE:
    player_position = candidate_position

if candidate_position == GOAL_SQUARE:
    winner = first_player_name

print(first_player_name + ":", player_position)
print(second_player_name + ":", computer_position)

if winner == "":
    computer_roll = int(input("Enter computer die [1-6]: "))

    candidate_position = computer_position + computer_roll

    if candidate_position <= GOAL_SQUARE:
        computer_position = candidate_position

    if candidate_position == GOAL_SQUARE:
        winner = second_player_name

    print(first_player_name + ":", player_position)
    print(second_player_name + ":", computer_position)

if winner != "":
    print("Winner:", winner)