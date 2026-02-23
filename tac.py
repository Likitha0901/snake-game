import random

board=["-","-","-"
      "-","-","-"
      "-","-","-"]
currentplayer = "x"
winner = None
gameRunning = True

def printBoard(board):
    print(board[0]+"|"+board[1]+"|"+board[2])
    print("--------")
    print(board[3]+"|"+board[4]+"|"+board[5])
    print("--------")
    print(board[6]+"|"+board[7]+"|"+board[8])

    def playerinput(board):
        inp=int(input("enter a number 1-9:"))
        if inp>=1 and inp<=9 and board[imp-1]== "--":
            board[imp-1]=currentplayer
        else:
            print("oops player is alredy in that spot!")

    def checkHorizontle(board):
        global winner
        if board[0]==board[1]==board[2] and board[1] !="-":
            winner = board[0]
            return True
        
        elif board[3]==board[4]==board[5] and board[3] !="-":
            winner = board[3]
            return True
        elif board[6]==board[7]==board[8] and board[6] !="-":
            winner=board[6]
            return True
        
def checkRow(board):
    global winner
    if board[0]==board[3]==board[6] and board[0] !="-":
        winner = board[0]
        return True
    elif board[1]==board[4]==board[7] and board[1] !="-":
        winner = board[1]
        return True
    elif board[2]==board[5]==board[8] and board[2] !="-":
        winner = board[2]
        return True

def checkDiag(board):
    global winner 
    if board[0]==board[4]==board[8] and board[0] !="-":
        winner = board[0]
        return True
    elif board[2]==board[4]==board[6] and board[2] !="-":
        winner = board[2]
        return True
    
def checkTie(board):
    global gameRunning
    if "-"not in board:
        printBoard(board)
        print("it is a Tie!")
        gameRunning = False

def checkWin():
    if checkDiag(board) or checkHorizontle(board) or checkRow(board):
      print(f"The Winner is {Winner}") 

def switchplayer():
    global currentplayer
    if currentplayer =="x":
        currentplayer = "0"
    else:
        currentplayer = "x"


while gameRunning:
    printBoard(board)
    playerinput(board)
    checkWin()
    checkTie(board)
    switchplayer()

