class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for s in strs:
            count=len(s)
            res += str(count) + "#" + s
        return res



    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i<len(s):
            j=s.find("#",i)
            count=int(s[i:j])
            res.append(s[j+1:j+1+count])
            i=j+1+count
            
        return res
            


