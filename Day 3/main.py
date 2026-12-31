import os
import random


def random_xy(max):
    return random.randint(0, max - 1)


# 1. Make Grid
def Innitialise_grid():
    # This is where the grid will be created. You will need to implement the logic to create a grid, place the player and treasure, and place obstacles on the grid.
    pass


# 2. Display the grid
def DisplayGrid(Grid, max):
    print()
    for Row in range(max):
        for Col in range(max):
            print(Grid[Row][Col], end="  ")


def Playgame():
    pass
    # This is where the game logic will go. You will need to implement the game loop, handle player input, and update the grid accordingly.
    Won = False    
    if Won == True:
    
        print("CONGRATULATIONS!")
        print("YOU FOUND THE TREASURE!")
        print("YOU WIN!")
    
    else:
    
        print("GAME OVER!")
        print("YOU RAN OUT OF MOVES.")
    
if __name__ == "__main__":
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.csv")

    Playgame()