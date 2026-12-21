class Solution:
    def check(self, nums: List[int]) -> bool:
        count=0
        ini = nums[0]
        for i in range(1,len(nums)):
            if ini>nums[i]:
                count+=1
            ini=nums[i]
        if nums[0]<ini:
            count+=1
        return count<=1