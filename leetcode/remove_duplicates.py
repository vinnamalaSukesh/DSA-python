from typing import List

def removeDuplicates(nums: List[int]) -> int:
    n = len(nums)
    if n == 1:
        return 1
    w = 1
    while w < n and nums[w] != nums[w - 1]:
        w += 1
    r = w + 1 
    print(f"w={w} r={r}")
    while r < n:
        print(f"w={w} r={r} nums={nums}")
        print()
        if nums[w] < nums[r]:
            nums[w], nums[w + 1] = nums[r], nums[r]
            w += 1
            r += 1
        else:
            r += 1
    return nums, w

print(removeDuplicates([0,0,1,1,1,2,2,3,3,4]))