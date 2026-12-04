def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        j = i
        while(j > 0 and arr[j] > arr[j - 1]):
            j -= 1
        arr[j], arr[j - 1] = arr[j - 1], arr[j]
    return arr

print(insertion_sort([3, 4, 2, 1, 5, -1]))