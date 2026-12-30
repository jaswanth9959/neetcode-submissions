class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        def binarySearch(arr, x):
            l=0
            r=len(arr)-1
            res = 0
            while l<=r:
                mid = (l+r)//2
                if arr[mid] == x:
                    return mid
                elif arr[mid]< x:
                    res = l
                    l+=1
                else:
                    r-=1
            return res
        
        i = binarySearch(arr,x)
        j=i+1
        res = []
        while k>0 and i>=0 and j<len(arr):
            if abs(x-arr[i])<= abs(x-arr[j]):
                res.append(arr[i])
                i-=1
            else:
                res.append(arr[j])
                j+=1
            k-=1
        
        while k>0 and i>=0:
            res.append(arr[i])
            i-=1
            k-=1
        
        while k>0 and j<len(arr):
            res.append(arr[j])
            j+=1
            k-=1
        
        return sorted(res)
