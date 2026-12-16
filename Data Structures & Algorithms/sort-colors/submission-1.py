class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        # count = [0]*3

        # for num in nums:
        #     count[num]+=1
        # index = 0
        # for i in range(3):
        #     while count[i]:
        #         nums[index] = i
        #         count[i]-=1
        #         index+=1
        
        # return nums

        l=0
        r = len(nums)-1
        i =0

        while i<= r:
            if nums[i] == 0:
                nums[l],nums[i] = nums[i],nums[l]
                l+=1
            
            elif nums[i] == 2:
                nums[r],nums[i] = nums[i],nums[r]
                r-=1
                i-=1
            i+=1
        
        return nums

        

        