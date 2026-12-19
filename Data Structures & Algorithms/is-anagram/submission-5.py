class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        l="".join(sorted(s))
        r="".join(sorted(t))
        for i in range(len(s)):
            if l[i]!=r[i]:
                return False
        return True
        