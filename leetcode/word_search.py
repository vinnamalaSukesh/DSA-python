# def match_word(board, word, check_ind, visited, i, j):
#     if check_ind == len(word):
#         return True
#     #left
#     if j - 1 > -1 and board[i][j - 1] == word[check_ind] and (i, j - 1) not in visited:
#         visited.add((i, j - 1))
#         if match_word(board, word, check_ind + 1, visited, i, j - 1):
#             return True 
#         visited.remove((i, j - 1))
#     #top
#     if i - 1 > -1 and board[i - 1][j] == word[check_ind] and (i - 1, j) not in visited:
#         visited.add((i - 1, j))
#         if match_word(board, word, check_ind + 1, visited, i - 1, j):
#             return True
#         visited.remove((i - 1, j))
#     #right
#     if j + 1 < len(board[0]) and board[i][j + 1] == word[check_ind] and (i, j + 1) not in visited:
#         visited.add((i, j + 1))
#         if match_word(board, word, check_ind + 1, visited, i, j + 1):
#             return True
#         visited.remove((i, j + 1))
#     #bottom
#     if i + 1 < len(board) and board[i + 1][j] == word[check_ind] and (i + 1, j) not in visited:
#         visited.add((i + 1, j))
#         if match_word(board, word, check_ind + 1, visited, i + 1, j):
#             return True
#         visited.remove((i + 1, j))
#     return False

# from collections import Counter

# def match_word(board, word, check_ind, i, j):
#     if check_ind == len(word):
#         return True
#     #left
#     if j - 1 > -1 and board[i][j - 1] == word[check_ind]:
#         ele, board[i][j] = board[i][j], "#"
#         if match_word(board, word, check_ind + 1, i, j - 1):
#             return True 
#         board[i][j] = ele
#     #top
#     if i - 1 > -1 and board[i - 1][j] == word[check_ind]:
#         ele, board[i][j] = board[i][j], "#"
#         if match_word(board, word, check_ind + 1, i - 1, j):
#             return True
#         board[i][j] = ele
#     #right
#     if j + 1 < len(board[0]) and board[i][j + 1] == word[check_ind]:
#         ele, board[i][j] = board[i][j], "#"
#         if match_word(board, word, check_ind + 1, i, j + 1):
#             return True
#         board[i][j] = ele
#     #bottom
#     if i + 1 < len(board) and board[i + 1][j] == word[check_ind]:
#         ele, board[i][j] = board[i][j], "#"
#         if match_word(board, word, check_ind + 1, i + 1, j):
#             return True
#         board[i][j] = ele
#     return False

# def word_search(board, word):
#     board_count = Counter(ele for row in board for ele in row)
#     word_count = Counter(word)
#     if any(word_count[c] > board_count[c] for c in word_count):
#         return False
#     for i in range(len(board)):
#         for j in range(len(board[0])):
#             if board[i][j] == word[0]:
#                 ele, board[i][j] = board[i][j], "#"
#                 if match_word(board, word, 1, i, j):
#                     return True
#                 board[i][j] = ele
#     return False








def match_word(board, word, check_ind, i, j):
    if check_ind == len(word): return True
    #top
    if i > 0 and board[i - 1][j] == word[check_ind]:
        ele, board[i - 1][j] = board[i - 1][j], '#'
        if match_word(board, word, check_ind + 1, i - 1, j): return True
        board[i - 1][j] = ele
    #right
    if j + 1 < len(board[0]) and board[i][j + 1] == word[check_ind]:
        ele, board[i][j + 1] = board[i][j + 1], '#'
        if match_word(board, word, check_ind + 1, i, j + 1): return True
        board[i][j + 1] = ele
    #bottom
    if i + 1 < len(board) and board[i + 1][j] == word[check_ind]:
        ele, board[i + 1][j] = board[i + 1][j], '#'
        if match_word(board, word, check_ind + 1, i + 1, j): return True
        board[i + 1][j] = ele
    #left
    if j > 0 and board[i][j - 1] == word[check_ind]:
        ele, board[i][j - 1] = board[i][j - 1], '#'
        if match_word(board, word, check_ind + 1, i, j - 1): return True
        board[i][j - 1] = ele
    return False

from collections import Counter
def word_search(board, word):
    board_words_freq = Counter(ele for row in board for ele in row)
    word_freq = Counter(word)
    if any(word_freq[c] > board_words_freq[c] for c in word_freq):
        return False
    for i in range(len(board)):
        for j in range(len(board[0])):
            if word[0] == board[i][j]:
                ele, board[i][j] = board[i][j], '#'
                if match_word(board, word, 1, i, j): return True
                board[i][j] = ele
    return False

print(word_search([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "SEE"))