first_player_name=input("Enter the First Player: ")
second_player_name=input("Enter the Second Player: ")
player_die_value=int(input("Enter player die [1-6]: "))
computer_die_value=int(input("Enter computer die [1-6]: "))

player_position=0
computer_position=0
GOAL_SQUARE=100

print("First Player:",first_player_name)
print("Second Player:",second_player_name)
print("Player roll:",player_die_value)
print("Computer roll:",computer_die_value)

print("Setup and rolls")
print("First Player:",first_player_name)
print("Second Player:",second_player_name)
print("Player roll:",player_die_value)
print("Computer roll:",computer_die_value)

print("Matchup:",first_player_name,"vs",second_player_name)
print("Starting positions")
print(first_player_name+":",player_position)
print(second_player_name+":",computer_position)
print("Goal square:",GOAL_SQUARE)
print("Next turn:",first_player_name,"(die",player_die_value,")")
print("Following turn:",second_player_name,"(die",computer_die_value,")")