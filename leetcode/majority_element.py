def majorityElement(nums) -> int:
    cand, count = None, 0
    for num in nums:
        print(f"loop start cand = {cand} num={num} count={count}")
        if cand != num:
            if count == 0:
                cand = num
                count += 1
            else:
                count -= 1
        else:
            count += 1
        print(f"loop end cand = {cand} num={num} count={count}")
    return cand

print([6, 5, 5])