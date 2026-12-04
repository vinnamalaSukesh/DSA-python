def fib(n: int) -> int:
    arr = [0] * (n + 1)
    if n == 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    arr[0], arr[1] = 0, 1
    for i in range(1, n):
        arr[i + 1] = arr[i] + arr[i - 1]
    return arr[-1]

print(fib(5))