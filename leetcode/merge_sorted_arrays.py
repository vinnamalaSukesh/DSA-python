from typing import List

def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        m -= 1
        n -= 1
        while m >= 0 and n >= 0:
            if nums1[m] >= nums2[n]:
                nums1[m + n + 1] = nums1[m]
                m -= 1
            else:
                nums1[m + n + 1] = nums2[n]
                n -= 1
        while n >= 0:
            nums1[n] = nums2[n]
            n -= 1
        return nums1

print(merge([1, 2, 3, 0, 0, 0], 3, [4, 5, 6], 3))