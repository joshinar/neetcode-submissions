class Solution:
    def alpNum(self, c):
        return ("A" <=c <="Z" or "a" <=c <="z" or "0" <=c <="9")
    def isPalindrome(self, s: str) -> bool:
        l=0
        r=len(s)-1
        while l <r:
            while l <r and not self.alpNum(s[l]):
                l+=1
            while r >l and not self.alpNum(s[r]):
                r-=1
            if s[l].lower()!=s[r].lower():
                return False
            l+=1
            r-=1
        return True



        