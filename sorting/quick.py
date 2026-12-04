def sort(arr, left, right):
    i, pivot, j = left, arr[right], right - 1
    while i <= j:
        while i <= j and arr[i] < pivot:
            i += 1
        while i <= j and arr[j] > pivot:
            j -= 1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1
        arr[i], arr[right] = arr[right], arr[i]
    return i

def quick_sort(arr, left, right):
    if left < right:
        part_pos = sort(arr, left, right)
        quick_sort(arr, left, part_pos - 1)
        quick_sort(arr, part_pos + 1, right)
    return arr

print(quick_sort([3, 4, 2, 1, 5, -1], 0, 5))