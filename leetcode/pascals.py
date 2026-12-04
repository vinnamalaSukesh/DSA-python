def generate(numRows: int):
    tri = [[1]]
    for i in range(1, numRows):
        prev = tri[-1]
        tri.append([1] + [i + j for i, j in zip(prev[:-1], prev[1:])] + [1]) 
    return tri

print(generate(5))