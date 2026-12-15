class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # sort both string and check if they are equal
        # newS = sorted(s)
        # newT = sorted(t)
        # return newS == newT

        #count the frq of each cahr and check if its same in both strings

        if len(s) != len(t):
            return False
        char_arr = [0]*26
        for i in range(len(s)):
            char_arr[ord(s[i]) - ord("a")] +=1
            char_arr[ord(t[i]) - ord("a")] -=1
        
        for i in range(26):
            if char_arr[i]!=0:
                return False
        return True            
