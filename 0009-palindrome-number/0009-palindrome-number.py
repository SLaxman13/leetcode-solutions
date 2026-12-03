class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        o = x
        rev = 0
        while x!=0:
            d = x%10
            x = x//10
            rev = rev*10 + d
        return o == rev