class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return "".join(sorted(s)) == "".join(sorted(t))
        if len(s)!=len(t):
            return False
        count={}
        new_c={}
        for c in s:
            if c in count:
                count[c]+=1
            else:
                count[c]=1
        for a in t:
            if a in new_c:
                new_c[a]+=1
            else:
                new_c[a]=1
        for k in count:
            if k not in new_c:
                return False
            if count[k]!=new_c[k]:
                return False
        return True
