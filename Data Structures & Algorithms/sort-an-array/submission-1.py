class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.merge_sort(nums,0,len(nums)-1)
        return nums


    def merge_sort(self, arr, left , right):
        if left>=right:
            return
        
        mid = left + (right-left)//2

        self.merge_sort(arr, left , mid)
        self.merge_sort(arr,mid+1,right)
        self.merge(arr,left,right, mid)
    
    def merge(self,arr, l , r, m):
        left , right = arr[l:m+1], arr[m+1:r+1]
        i=l
        j=0
        k=0
        while j < len(left) and k < len(right):
            if left[j]<right[k]:
                arr[i] = left[j]
                j+=1
            else:
                arr[i] = right[k]
                k+=1
            i+=1
        
        while j < len(left):
            arr[i] = left[j]
            i+=1
            j+=1
        
        while k < len(right):
            arr[i] = right[k]
            k+=1
            i+=1
        
        