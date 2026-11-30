class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxi = 0
        mini = prices[0]
        for i in prices:
            if i<mini:
                mini = i
            profit = i-mini
            if profit> maxi:
                maxi = profit
        return maxi