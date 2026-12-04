def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        low_index = i
        for j in range(i + 1, n):
            if arr[low_index] > arr[j]:
                low_index = j
        if i != j:
            arr[low_index], arr[i] = arr[i], arr[low_index]
    return arr

print(selection_sort([3, 4, 2, 1, 5, -1]))