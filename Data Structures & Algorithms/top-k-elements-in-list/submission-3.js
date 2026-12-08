class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number[]}
     */
    topKFrequent(nums, k) {
        const count={}
        const arr = Array.from({ length: nums.length + 1 }, () => []);
        for (let i=0;i<nums.length;i++){
            if(count[nums[i]])count[nums[i]]++
            else count[nums[i]]=1
        }
        for (const key in count){
            arr[count[key]].push(Number(key))
        }
        const res=[]
        let i=arr.length-1
        while(i>=0){
            if(res.length==k)return res
            if(arr[i].length!=0)res.push(...arr[i])
            i--
        }
    }
}
