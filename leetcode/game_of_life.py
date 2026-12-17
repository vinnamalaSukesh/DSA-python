# Any live cell with fewer than two live neighbors dies as if caused by under-population.
# Any live cell with two or three live neighbors lives on to the next generation.
# Any live cell with more than three live neighbors dies, as if by over-population.
# Any dead cell with exactly three live neighbors becomes a live cell, as if by reproduction.
def print_matrix(matrix):
    width = max(len(str(ele)) for row in matrix for ele in row)
    for row in matrix:
        print(" ".join(str(ele).rjust(width) for ele in row))
    print()

def check_live_or_dead(board, i, j):
    sorrounding1s = 0
    top = i - 1 if i > 0 else i
    bottom = i + 1 if i + 1 < len(board) else i
    left = j - 1 if j > 0 else j
    right = j + 1 if j + 1 < len(board[0]) else j
    for m in range(top, bottom + 1):
        for n in range(left, right + 1):
            if m == i and n == j: continue
            if board[m][n] == 1: sorrounding1s += 1
    
    if board[i][j] == 0:
        return 1 if sorrounding1s == 3 else 0
    else:
        return 1 if sorrounding1s in [2, 3] else 0

def gameOfLife(board):
    copy_board = [row[:] for row in board]
    for i in range(len(board)):
        for j in range(len(board[0])):
            copy_board[i][j] = check_live_or_dead(board, i, j)
    return copy_board

matrix = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
print_matrix(gameOfLife(matrix))