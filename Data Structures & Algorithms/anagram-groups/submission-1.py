class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        char_arr = [0]*26
        grouped_anagrams = defaultdict(list)
        for s in strs:
            for i in range(len(s)):
                char_arr[ord(s[i]) - ord("a")]+=1
            grouped_anagrams[tuple(char_arr)].append(s)
            char_arr = [0]*26
        
        return list(grouped_anagrams.values())