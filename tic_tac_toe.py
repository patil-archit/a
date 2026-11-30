board = [" "] * 9
def winner(board):
    wins = [(0, 1, 2), (0, 3, 6), (0, 4, 8), 
            (1, 4, 7), (2, 5, 8), (2, 4, 6), 
            (3, 4, 5), (6, 7, 8)]
    for a, b, c in wins:
        if(board[a] == board[b] == board[c] != " "):
            return board[a]
    if " " not in board:
        return "-"
    return None
def dfs(board, ai):
    w = winner(board)
    if(w == "X"):
        return 1
    elif(w == "O"):
        return -1
    elif(w == '-'):
        return 0
    if(ai):
        best = -999
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = max(best, dfs(board, False))
                board[i] = " "    
        return best
    else:
        best = 999
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = min(best, dfs(board, True))
                board[i] = " "    
        return best
def play():
    while True:
        for i in range(0, 9, 3):
            print(board[i], board[i+1], board[i+2])
        w = winner(board)
        if(w == "X" or w == "O"):
            print("winner is:", w)
            break
        elif(w == "-"):
            print("Draw")
            break
        pos = int(input("Choose position between 0 to 8: "))
        if(pos < 0 or pos > 8 or board[pos] != " "):
            print("Invalid")
            continue
        board[pos] = "O"
        w = winner(board)
        if(w == "X" or w == "O"):
            print("winner is:", w)
            break
        elif(w == "-"):
            print("Draw")
            break
        best = -999
        move = -1
        for i in range(9):
            if(board[i] == " "):
                board[i] = "X"
                score = dfs(board, False)
                board[i] = " "
                if(score > best):
                    best = score
                    move = i
        board[move] = "X"
play()