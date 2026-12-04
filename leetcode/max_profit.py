from typing import List

def maxProfit(prices: List[int]) -> int:
    maxProfit, boughtAt = 0, prices[0]
    for price in prices:
        profit = price - boughtAt
        if boughtAt > price:
            boughtAt = price
        elif(maxProfit < profit):
            maxProfit = profit
        print(f"maxProfit={maxProfit}  bought at={boughtAt} profit={profit}")
    return maxProfit

print(maxProfit([7,1,5,3,6,4]))