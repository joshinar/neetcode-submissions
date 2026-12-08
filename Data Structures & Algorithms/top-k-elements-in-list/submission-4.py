class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter={}
        for n in nums:
            if n in counter:
                counter[n]+=1
            else:
                counter[n]=1

        count = []
        for i in range(len(nums)+1):
            count.append([])
        for num,freq in counter.items():
            count[freq].append(num)
        i=len(count)-1
        res=[]
        while i>=0:
            if len(res)>=k:
                return res
            if len(count[i])!=0:
                res.extend(count[i])
                
            i-=1

        