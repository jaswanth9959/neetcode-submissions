class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        count = l = 0

        for num in nums:
            if num != val:
                nums[l] = num
                l+=1
                count+=1
        
        return count
        