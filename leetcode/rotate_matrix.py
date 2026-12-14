
matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]

def print_matrix(temp):
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            print(matrix[i][j], end=" ")
        print()
    print(temp)
    print()
print_matrix(None)

def rotate_matrix():
    for circle_ind in range(len(matrix) // 2):
        side_len = len(matrix) - 2 * (circle_ind)
        temp = [0] * (side_len - 1)

        #copying elements
        i, j = circle_ind, 0
        for k in range(side_len - 1):
            temp[k] = matrix[i][k + circle_ind]
        #right col
        i, j = circle_ind, len(matrix) - circle_ind - 1
        for k in range(side_len - 1):
            matrix[i + k][j], temp[k] = temp[k], matrix[i + k][j]
        #down row
        i, j = len(matrix) - circle_ind - 1, len(matrix) - circle_ind - 1
        for k in range(side_len - 1):
            matrix[i][j - k], temp[k] = temp[k], matrix[i][j - k]
        #left col
        i, j = len(matrix) - circle_ind - 1, circle_ind
        for k in range(side_len - 1):
            matrix[i - k][j], temp[k] = temp[k], matrix[i - k][j]
        #up row
        i, j = circle_ind, circle_ind
        for k in range(side_len - 1):
            matrix[i][j + k] = temp[k]
#transpose and reverse each row
# def rotate_matrix():
#     for i in range(len(matrix)):
#         for j in range(len(matrix)):
#             if i == j:
#                 continue
#             matrix[i][j] = matrix[j][i]
#     for i in range(len(matrix)):
#         matrix[i] = matrix[i][::-1]
    

rotate_matrix()
print()
for i in range(len(matrix)):
    for j in range(len(matrix)):
        print(matrix[i][j], end=" ")
    print()