class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter={}
        for n in nums:
            if n in counter:
                counter[n]+=1
            else:
                counter[n]=1
        res=[[] for _ in range(len(nums)+1)]
        for key, val in counter.items():
            res[val].append(key)

        index=len(res)-1
        output=[]
        while index>=0:
            if len(output)==k:
                return output
            if len(res[index])!=0:
                output.extend(res[index])
            index-=1
        return output


        