import random
import csv
import auth
import cipher


def random_xy(max):
    return random.randint(0, max - 1)

# 1. Initialise the grid
def InitialiseGrid(max):
    Grid = []
    for Row in range(max):
        NewRow = []
        for Col in range(max):
            NewRow.append(".")
        Grid.append(NewRow)

    Grid[0][0] = "P"
    Grid[-1][-1] = "T"
    for _ in range(max):
        while True:
            Row = random_xy(max)
            Col = random_xy(max)
            if (Grid[Row][Col] == "." and
                all(abs(Row - SafeRow) + abs(Col - SafeCol) != 1
                    for SafeRow, SafeCol in ((0, 0), (max - 1, max - 1)))):
                Grid[Row][Col] = "#"
                break

    return Grid


# 2. Display the grid
def DisplayGrid(Grid, max):
    for Row in range(max):
        for Col in range(max):
            print(Grid[Row][Col], end="  ")

        print()


# 3. Play the game
def PlayGame():
    Difficuilty = input("Enter Difficulty Level. Easy (1), Medium (2) or Hard (3)\n>>> ")
    while Difficuilty not in ("1", "2", "3"):
        print("Invalid input!\n")
        Difficuilty = input("Enter Difficulty Level. Easy (1), Medium (2) or Hard (3)\n>>> ")

    match Difficuilty:
        case "1":
            max = 5
        case "2":
            max = 6
        case "3":
            max = 7
    Grid = InitialiseGrid(max)

    PlayerRow = 0
    PlayerCol = 0

    Moves = 15
    Won = False

    print("Find the treasure and avoid the walls.")

    # 4. Main game loop
    while Moves > 0 and Won == False:
        DisplayGrid(Grid, max)
        print("Moves remaining:", Moves)
        Direction = input(
            "Enter your move (W/A/S/D): "
        ).upper()

        NewRow = PlayerRow
        NewCol = PlayerCol

        # 5. Calculate the new position

        if Direction == "W":
            NewRow = PlayerRow - 1

        elif Direction == "S":
            NewRow = PlayerRow + 1

        elif Direction == "A":
            NewCol = PlayerCol - 1

        elif Direction == "D":
            NewCol = PlayerCol + 1

        else:
            print("Invalid direction!")
            continue

        # 6. Check grid boundaries

        if (NewRow < 0 or NewRow >= max or
            NewCol < 0 or NewCol >= max):
            print("You cannot move outside the grid!")
            continue

        # 7. Check for walls

        if Grid[NewRow][NewCol] == "#":

            print("There is a wall! You cannot move there.")
            continue

        # 8. Check for treasure

        if Grid[NewRow][NewCol] == "T":

            Won = True

    

        Grid[PlayerRow][PlayerCol] = "."

        PlayerRow = NewRow
        PlayerCol = NewCol

        Grid[PlayerRow][PlayerCol] = "P"

        # Reduce remaining moves

        Moves = Moves - 1

    DisplayGrid(Grid, max)

    # 11. Display game result

    if Won == True:

        print("CONGRATULATIONS!")
        print("YOU FOUND THE TREASURE!")
        print("YOU WIN!")

    else:

        print("GAME OVER!")
        print("YOU RAN OUT OF MOVES.")

import os

password = []
# PlayGame()

csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.csv")
with open(csv_path, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        password.append(str(cipher.encrypt(row["Password"], int(row["Key"]))))
with open(csv_path, "w", newline="", encoding="utf-8") as g:
    reader = csv.DictReader(g)
    for row in reader:
        row["Password"] = password[i]

for i in range(len(password)):
    print(password[i])
