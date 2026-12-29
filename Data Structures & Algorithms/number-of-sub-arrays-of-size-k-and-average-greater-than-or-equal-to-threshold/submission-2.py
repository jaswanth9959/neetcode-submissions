class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        # l=0
        # cur_sum = sum(arr[l:l+k])
        # cnt = 1 if cur_sum/k >= threshold else 0
        # for r in range(k,len(arr)):
        #     if r-l+1 > k:
        #         cur_sum-=arr[l]
        #         l+=1
        #     cur_sum+=arr[r]
        #     cnt+= 1 if cur_sum/k >= threshold else 0
            
        # return cnt

        cur_sum = sum(arr[:k])
        cnt = int(cur_sum/k >= threshold)

        for r in range(k, len(arr)):
            cur_sum += arr[r] - arr[r-k]
            cnt += int( cur_sum/k >= threshold)
        return cnt

        