class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l=len(word1)
        r=len(word2)
        output=""
        if(l==r):
            for i in range(l):
                output+=word1[i]
                output+=word2[i]
            return output
        elif(l>r):
            index=0
            for i in range(r):
                output+=word1[i]
                output+=word2[i]
                index+=1
            output+=word1[index:]
            return output
        else:
            index=0
            for i in range(l):
                output+=word1[i]
                output+=word2[i]
                index+=1
            output+=word2[index:]
            return output
            
