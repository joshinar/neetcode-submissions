class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        cur = {}
        for s in strs:
            val = "".join(sorted(s))
            if val in cur:
                cur[val].append(s)
            else:
                cur[val] = [s]
        return list(cur.values())