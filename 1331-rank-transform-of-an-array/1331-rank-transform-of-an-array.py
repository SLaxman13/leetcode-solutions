class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        rank = {}
        ans = []
        temp = sorted(arr)
        i = 1
        for s in temp:
            if s not in rank:
                rank[s] = i
                i+=1
        for key in arr:
                ans.append(rank[key])
        return ans
