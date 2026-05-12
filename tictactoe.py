## Tristan Wintsch | CSIT 111 | EXTRA CREDIT | 04/29/2026

## Arrays
ticTacToe = ['#','#','#','#','#','#','#','#','#']
example = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
solutionSet = [(0,1,2), (3,4,5), (6,7,8), ## Horizontal wins
        (0,3,6), (1,4,7), (2,5,8), ## Vertical wins
        (0,4,8), (2,4,6)] ## Diagonal wins
import random

## Function to print board
def showBoard(board):
    print("")
    print("---")
    for a in range(len(board)):
        print(board[a], end="")
        #increment so the nine #'s will be in three rows of three
        if a == 2 or a == 5 or a == 8:
            print("")
    print("---")
    print("")


## Introduce user to program
def intro():
    print("Hey there! Let's play a game of tic tac toe!")
    print("Here's how we will play. You'll be given a blank board and you will select where to place your 'X' or 'O' based off the positions number equivalent. For example:")
    showBoard(example)
    print("If you're playing 'X's and select '5' that's where your 'X' will go!")
    example[4] = 'X'
    showBoard(example)
    
    print("Alright, you'll be playing against a robot so show us the strength of human will!")

## Get user selection and pick robot selection based of given input
def getSelection():
    ## Get user selection
    while True:
        playerChoice = input("Would you like to play O's or X's: ").upper()
        if playerChoice != 'O' and playerChoice != 'X':
            print("Enter a valid input.")
        else:
            break
    ## Set robot selection based off user selection
    if playerChoice == 'X':
        botChoice = 'O'
    else:
        botChoice = 'X'
    
    return playerChoice, botChoice

def updateBoard(playerChoice, botChoice):
    showBoard(ticTacToe)
    while True:
        ## Check input is valid
        while True: 
            ## Make sure input is an int
            while True:
                try:
                    x = int(input("Select your position: "))
                    break
                except:
                    print("Enter in a number.")

            ## Check if input is within the use case
            if x > 9 or x < 1:
                print("That number is invalid!")
            else:
                break

        ## Check if the chosen move is possible
        if ticTacToe[x-1] == playerChoice:
            print("You've already placed a", playerChoice, "there!")
        elif ticTacToe[x-1] == botChoice:
            print("The bot has already placed", botChoice, "there!")
        else:
            break
    ## Assign player choice to appropriate position
    ticTacToe[x-1] = playerChoice

## Function to check if ticTacToe array has no open spots. i.e no '#' values
def checkValid():
    if all(i != '#' for i in ticTacToe):
        return False
    else:
        return True


## Function to make the robot move
def botMove(playerChoice, botChoice):

    ## Set position of robot as a random value between 0 and 8
    botPos = random.randint(0,8)

    ## check if it is possible to make a move based on the chekValid() function
    canMove = checkValid()

    ## As long as a move is still possible check if the random value has been taken by the player already
    while canMove != False:
        if ticTacToe[botPos] == playerChoice or ticTacToe[botPos] == botChoice:
            botPos = random.randint(0,8)
        else: ## Assign valid random value in array to botChoice
            ticTacToe[botPos] = botChoice
            botPos = botPos + 1
            print("Bot places a", botChoice, "at position", botPos)
            break

def checkWin(playerChoice, botChoice):
    ## Checks each item in array solution set
    for items in solutionSet:

        ## Goes over every solution set and checks if there is a winning solution.
        if ticTacToe[items[0]] == ticTacToe[items[1]] == ticTacToe[items[2]] == playerChoice:
            showBoard(ticTacToe)
            print("You win!")
            return False
        elif ticTacToe[items[0]] == ticTacToe[items[1]] == ticTacToe[items[2]] == botChoice:
            showBoard(ticTacToe)
            print("You lose!")
            return False

        ## If there are no more #'s present and no win found return a stale mate
    if all(i != '#' for i in ticTacToe):
        showBoard(ticTacToe)
        print("Stale Mate!")
        return False
    
    ## function for confirming if user would like to continue
def keepGoing():
    while True:
            keepGoing = input("Would you like to play again?(y/n) ").lower()
            if keepGoing == 'n':
                restart = False
                break
            elif keepGoing == 'y':
                restart = True
                break
            else:
                print("Enter a valid input (y/n)")

    if restart == False:
        print("Thank you for playing!")
        return False

def main():
    ## Allow array outside of main to be edited.
    global ticTacToe
    
    intro()

    while True:
        ## Get values from intro function
        playerChoice, botChoice = getSelection()
        
        while True:
            ## updateBoard based off player move and robot move and check for a win or loss.
            updateBoard(playerChoice, botChoice)
            if checkWin(playerChoice, botChoice) == False:
                break
            botMove(playerChoice, botChoice)
            if checkWin(playerChoice, botChoice) == False:
                break

        ## check if user wants to continue
        if keepGoing() == False:
            break

        ## Reset board for if player chooses to play again
        ticTacToe = ['#','#','#','#','#','#','#','#','#']
main()

    




        
