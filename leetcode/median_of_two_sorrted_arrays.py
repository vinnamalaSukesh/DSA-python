import math

def findMedianSortedArrays(nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    
    n, m = len(nums1), len(nums2)
    low, high = 0, n
    half = (n + m) //2
    while low <= high:
        mid = (low + high) // 2
        left1 = nums1[mid - 1] if mid > 0 

print(findMedianSortedArrays([3, 4], [1, 2]))