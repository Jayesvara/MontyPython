
print("Snakes and Ladders")
print("Human player vs Computer")

player_name=input("Enter player name: ")
computer_name="Computer"

print("Player:",player_name)
print("Player:",player_name)
print("Matchup:",player_name,"vs",computer_name)

GOAL_SQUARE=100
player_position=0
computer_position=0

print("Starting positions")
print(player_name+":",player_position)
print(computer_name+":",computer_position)
print("Goal square:",GOAL_SQUARE)
print("Next turn:",player_name)

player_roll=int(input("Enter "+player_name+"’s die [1-6]: "))
if player_roll==1:
    print(player_name,"enters:",player_position,"→ 1")
    player_position=1
else:
    print(player_name,"needs a 1 to enter")

print("Positions:",player_name,player_position+",",computer_name,computer_position)

computer_roll=int(input("Enter computer die [1-6]: "))
if computer_roll==1:
    print(computer_name,"enters:",computer_position,"→ 1")
    computer_position=1
else:
    print(computer_name,"needs a 1 to enter")

print("Positions:",player_name,player_position+",",computer_name,computer_position)

player_roll=int(input("Enter "+player_name+"’s die [1-6]: "))
new_pos=player_position+player_roll
print(player_name,"moves:",player_position,"→",new_pos)
player_position=new_pos
print("Positions:",player_name,player_position+",",computer_name,computer_position)

computer_roll=int(input("Enter computer die [1-6]: "))
new_pos=computer_position+computer_roll
print(computer_name,"moves:",computer_position,"→",new_pos)
computer_position=new_pos
print("Positions:",player_name,player_position+",",computer_name,computer_position)

player_position=97
computer_position=92

for _ in range(2):
    print("Finish-rule check")
    player_roll=int(input("Enter "+player_name+"’s die [1-6]: "))
    candidate=player_position+player_roll

    if candidate>GOAL_SQUARE:
        print(player_name,"at",str(player_position)+": overshoot")
    elif candidate==GOAL_SQUARE:
        print(player_name,"at",str(player_position)+": wins at",GOAL_SQUARE)
        player_position=candidate

    print("Positions:",player_name,player_position+",",computer_name,computer_position)

print("Main game resumes")
player_position=7
computer_position=7

for _ in range(2):
    player_roll=int(input("Enter "+player_name+"’s die [1-6]: "))
    new_pos=player_position+player_roll
    print(player_name,"moves:",player_position,"→",new_pos)
    player_position=new_pos
    print("Positions:",player_name,player_position+",",computer_name,computer_position)

    computer_roll=int(input("Enter computer die [1-6]: "))
    new_pos=computer_position+computer_roll
    print(computer_name,"moves:",computer_position,"→",new_pos)
    computer_position=new_pos
    print("Positions:",player_name,player_position+",",computer_name,computer_position)

player_position=94
computer_position=98

for _ in range(2):
    print("Finish-rule check")
    computer_roll=int(input("Enter computer die [1-6]: "))
    candidate=computer_position+computer_roll

    if candidate>GOAL_SQUARE:
        print(computer_name,"at",str(computer_position)+": overshoot")
    elif candidate==GOAL_SQUARE:
        print(computer_name,"at",str(computer_position)+": wins at",GOAL_SQUARE)
        computer_position=candidate

    print("Positions:",player_name,player_position+",",computer_name,computer_position)
