# def spiral_matrix(matrix):
#     m, n = len(matrix), len(matrix[0])
#     visited = [[0 for _ in range(n)] for _ in range(m)]
#     result = [matrix[0][0]]
#     visited[0][0] = 1
#     i, j, dir = 0, 0, "right"
    
#     while True:
#         if dir == "right":
#             j += 1
#             while j < n and visited[i][j] == 0:
#                 result.append(matrix[i][j])
#                 visited[i][j] = 1
#                 j += 1
#             j -= 1
#             if i + 1 >= m or visited[i + 1][j] != 0:
#                 return result
#             dir = "down"
        
#         elif dir == "down":
#             i += 1
#             while i < m and visited[i][j] == 0:
#                 result.append(matrix[i][j])
#                 visited[i][j] = 1
#                 i += 1
#             i -= 1
#             if j < 1 or visited[i][j - 1] != 0:
#                 return result
#             dir = "left"

#         elif dir == "left":
#             j -= 1
#             while j >= 0 and visited[i][j] == 0:
#                 result.append(matrix[i][j])
#                 visited[i][j] = 1
#                 j -= 1
#             j += 1
#             if i < 1 or visited[i - 1][j] != 0:
#                 return result
#             dir = "up"
#         elif dir == "up":
#             i -= 1
#             while i >= 0 and visited[i][j] == 0:
#                 result.append(matrix[i][j])
#                 visited[i][j] = 1
#                 i -= 1
#             i += 1
#             if j + 1 >= n or visited[i][j + 1] != 0:
#                 return result
#             dir = "right"

def spiral_matrix(matrix):
    #With no extra space
    circle_no = 1
    m, n = len(matrix), len(matrix[0])
    if m == 1: return matrix[0]
    if n == 1: return [matrix[i][0] for i in range(m)]
    result, count = [], m * n
    i, j = 0, 0

    while len(result) < count:
        for _ in range(n - circle_no):
            result.append(matrix[i][j])
            j += 1
        if len(result) == count: return result

        for _ in range(m - circle_no):
            result.append(matrix[i][j])
            i += 1
        if len(result) == count: return result
        
        for _ in range(n - circle_no):
            result.append(matrix[i][j])
            j -= 1
        if len(result) == count: return result
        
        for _ in range(m - circle_no):
            result.append(matrix[i][j])
            i -= 1
        if len(result) == count: return result
        i +=  1
        j += 1
        circle_no += 1
    return result

print(spiral_matrix([[7],[9],[6]]))