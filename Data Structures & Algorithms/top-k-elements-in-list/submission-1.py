class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []

        freq_count = defaultdict(int)
        for num in nums:
            freq_count[num]+=1
        
        arrs = [[] for _ in range(len(nums)+1)]

        for num,cnt in freq_count.items():
            arrs[cnt].append(num)
        
        for idx in range(len(arrs)-1,0,-1):
            for i in arrs[idx]:
                res.append(i)
                if len(res) == k:
                    return res
        
        return res