class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        curmax = [nums[0], 0]
        for i in range(k):
            if nums[i] > curmax[0]:
                curmax[0] = nums[i]
                curmax[1] = i
        res = []

        for r in range(k-1, len(nums)):
            if nums[r] > curmax[0]:
                curmax = [nums[r], r]
            if r-curmax[1]+1 > k: #value expired, find new
                l = curmax[1]+1
                curmax[0] = nums[l]
                curmax[1] = l
                while l <= r:
                    if nums[l] > curmax[0]:
                        curmax[0] = nums[l]
                        curmax[1] = l
                    l += 1
            res.append(curmax[0])
        
        return res