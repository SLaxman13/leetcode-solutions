class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        tot =[]
        for i in accounts:
            ans = 0
            for j in i:
                ans+=j
            tot.append(ans)
        return max(tot)
        