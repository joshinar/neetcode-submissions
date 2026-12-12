from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        cur = defaultdict(list)
        for s in strs:
            val = "".join(sorted(s))
            cur[val].append(s)
        return list(cur.values())