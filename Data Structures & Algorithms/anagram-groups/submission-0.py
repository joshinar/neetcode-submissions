class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans=[]
        curmap={}
        for s in strs:
            sort_s="".join(sorted(s))
            if sort_s in curmap:
                curmap[sort_s].append(s)
            else:
                curmap[sort_s]=[s]
        for k, v in curmap.items():
            ans.append(v)
        return ans
        