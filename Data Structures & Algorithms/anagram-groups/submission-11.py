class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count={}
        for s in strs:
            key = "".join(sorted(s))
            if key in count:
                count[key].append(s)
            else:
                count[key]=[s]
        return list(count.values())