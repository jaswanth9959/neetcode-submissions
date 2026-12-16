class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = cur_sum = 0

        pre_sum = {0:1}

        for num in nums:
            cur_sum +=num
            diff = cur_sum - k

            if diff in pre_sum:
                res+=pre_sum[diff]
            pre_sum[cur_sum] = 1 + pre_sum.get(cur_sum,0)
        
        return res
        