class Solution:
    def transformArray(self, arr: List[int]) -> List[int]:
        changed = True
        while changed:
            changed = False
            prev = arr[0]
            for i in range(1,len(arr)-1):
                cur = arr[i]
                nxt = arr[i+1]
                if prev> cur and nxt > cur:
                    arr[i] = cur+1
                    changed = True
                elif prev< cur and nxt < cur:
                    arr[i] = cur-1
                    changed = True
                prev = cur
        return arr

        