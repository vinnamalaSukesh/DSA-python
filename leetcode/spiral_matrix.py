# def spiral_matrix(matrix):
#     result = []
#     top, left = 0, 0
#     right, bottom = len(matrix[0]) - 1, len(matrix) - 1
#     while top <= bottom and left <= right:
#         if top == bottom:
#             result.extend(matrix[top][left: right + 1])
#             break
#         if left == right:
#             for i in range(top, bottom + 1):
#                 result.append(matrix[i][left])
#             break
#         result.extend(matrix[top][left: right])
#         result.extend(matrix[i][right] for i in range(top, bottom))
#         result.extend(matrix[bottom][right: left: -1])
#         result.extend(matrix[i][left] for i in range(bottom, top, -1))
#         left += 1 ;top += 1 ;right -= 1 ;bottom -= 1
#     return result
        
def spiral_matrix(matrix):
    result = []
    top, left = 0, 0
    bottom, right = len(matrix) - 1, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        if top == bottom: 
            result.extend(matrix[top][left: right + 1])
            break
        if left == right:
            for j in range(top, bottom + 1):
                result.append(matrix[j][left])
            break
        #top
        result.extend(matrix[top][left: right])
        #right
        for i in range(top, bottom):
            result.append(matrix[i][right])
        #bottom
        result.extend(matrix[bottom][right: left: -1])
        #left
        for i in range(bottom, top, -1):
            result.append(matrix[i][left])
        top, bottom, left, right = top + 1, bottom - 1, left + 1, right - 1
    return result

print(spiral_matrix([[1,2,3],[4,5,6],[7,8,9]]))