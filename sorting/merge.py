def merge(arr, low, mid, high):
    left, right = low, mid + 1
    temp = []
    while left <= mid and right <= high:
        if arr[left] < arr[right]:
            temp.append(arr[left])
            left += 1
        else:
            temp.append(arr[right])
            right += 1
    while left <= mid:
        temp.append(arr[left])
        left += 1
    while right <= high:
        temp.append(arr[right])
        right += 1
    ind = 0
    for i in range(low, high + 1):
        arr[i] = temp[ind]
        ind += 1
    return arr

def merge_sort(arr, low, high):
    if low >= high:
        return 
    mid = (low + high) // 2
    merge_sort(arr, low, mid)
    merge_sort(arr, mid + 1, high)
    return merge(arr, low, mid, high)

print(merge_sort([3, 4, 2, 1, 5, -1], 0, 5))