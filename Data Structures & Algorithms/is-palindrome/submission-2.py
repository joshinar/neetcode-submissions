class Solution:
    def alpNum(self, c):
        return ("A" <=c <="Z" or "a" <=c <="z" or "0" <=c <="9")
    def isPalindrome(self, s: str) -> bool:
        new_str="".join(s.split(" "))
        n=len(new_str)
        l=0
        r=n-1
        while l <r:
            while l <r and not self.alpNum(new_str[l]):
                l+=1
            while r >l and not self.alpNum(new_str[r]):
                r-=1
            if new_str[l].lower()!=new_str[r].lower():
                return False
            l+=1
            r-=1
        return True



        