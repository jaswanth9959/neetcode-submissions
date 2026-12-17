class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        wt = []

        end = 0

        for arr,time in customers:
            start = max(end,arr)
            end = start + time
            wt.append(end-arr)

        return sum(wt)/len(wt)

        