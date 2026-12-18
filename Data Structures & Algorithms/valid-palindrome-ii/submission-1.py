class Solution:
    def validPalindrome(self, s: str) -> bool:
        i= 0
        j = len(s)-1
        while i<j:
            if s[i]!= s[j]:
                skipl,skipr = s[i+1:j+1], s[i:j]
                return skipl == skipl[::-1] or skipr == skipr[::-1]
            i+=1
            j-=1
        return True
        