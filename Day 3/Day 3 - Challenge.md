# Secret Treasure Finding Game
### Description
As the name suggest a GAME is to be made today! *So get your brain to start sprinting cz this ain't gonna be easy!*

The task comes in 3 parts:
#### 1. Treasure Finding Game
The game is a basically a 5 by 5 grid that has 4 main elements:
1. `P` = Player
2. `T` = Treasure/Goal
3. `#` = Wall/Immovable-object
4. `.` = Movable/Empty-space
As your common sense might dictate, the `P` indicator is the player icon and can move around on the grid. The `#` are immovable so you must parkour your way around them and reach the `T` which apon landing means level complete. 

The grid display may look something like this:
```
P  .  .  .  .  
.  .  .  .  #  
.  #  .  .  .  
#  .  .  .  .  
.  #  #  .  T 
```

Every level has a set number of moves. Exhausting them and still not reaching the `T` looses you the round. The player must not obviously be able to escapes the confines of the grid. The `DisplayGrid(...)` function is provided to you to give you an idea of the program. *Relatively Simple mechanics just a little lengthy code.*

#### 2. Log-In Authentication
In order to play the game, you must authenticate under your Username and password. *Cz who would want somebody else playing on their account?* You must use the resources as provided. 
#### 3.  Encryption Lock
As soon as you start to perform the second part you'll notice the `CSV` provided has credentials that are encrypted by a certain algorithm using a key thats also provided. *I wonder what that algorithm is*. You must decrypt the password each time a matching username is provided and compare. **YOU MUST NOT** make any change to the `CSV` file. Likewise on a new registration, the password **MUST** be encrypted and stored using a randomly generated key. Code for this key functionality may or may not already be in the code provided.
### Optional
1. ##### Varying Levels
	-  You may use the `random_xy(...)` function to help you on this.
	-  Make sure that it must not be impossible to complete a level. *You cant phase through walls stupid!*
2. ##### Varying Grid Sizes
	-  You may ask the user for different size of grid. 
	-  To limit the scope of this game you may only use 5, 6 and 7 size. 
	-  likewise ensure appropriate moves limit.
3. ##### Any other creative additions are appreciated.

### Tips
-  Nested Lists
-  `import file`
-  Can use Ghost position to check the new position before movement
-  May Luck be on your side cz the judge sure wont.  ; )