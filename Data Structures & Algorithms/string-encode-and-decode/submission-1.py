class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for st in strs:
            res += str(len(st))+"#"+st 
        return res

    def decode(self, s: str) -> List[str]:

        res = []
        i=0
        while i < len(s):
            num=""
            while s[i] != "#":
                num+=s[i]
                i+=1
            i+=1
            st = s[i:i+int(num)]
            res.append(st)
            i+=int(num)
        
        return res
            
            


