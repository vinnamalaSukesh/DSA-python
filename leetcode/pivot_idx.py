from typing import List

def pivotIndex(nums: List[int]) -> int:
    sumOfNums = sum(nums)
    leftSum = 0
    for i in range(len(nums)):
        if sumOfNums == 2 * leftSum + nums[i]:
            return i
        leftSum += nums[1]

print(pivotIndex([1,7,3,6,5,6]))