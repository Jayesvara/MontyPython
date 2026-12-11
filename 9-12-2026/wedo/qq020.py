positions = [int(input()), int(input())]
turn = 0

while True:
    roll = int(input())
    if positions[turn] == 0:
        if roll == 1:
            positions[turn] = 1
    elif positions[turn] + roll <= 20:
        positions[turn] += roll
    print(positions[0], positions[1])
    if positions[turn] == 20:
        print(f"Player {turn + 1} wins")
        break
    turn = 1 - turn
   
   '''turnvalue=0
player1Position=0
gamewon


dieValue=input("Enter a die value")
while (gamewon==0):
  if turnvalue%2==0:
    print("Player 1 turn")
  if (player1Position==0):
    if (dieValue==1):
      playerPosition=1
  if (player1Position==100):
    gamewon=1
  turnvalue=turnvalue+1
else:
  print("Player 2 turn")
  turnvalue=turnvalue+1
    '''