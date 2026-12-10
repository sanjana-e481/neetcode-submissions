class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n1 = len(nums1)
        n2 = len(nums2)

        left_items = (n1 + n2 + 1) // 2

        if n1 > n2:
            nums1, nums2 = nums2, nums1
            n1, n2 = n2, n1
        
        l = 0
        r = n1

        while l <= r:
            x_left = (l+r) // 2
            x_right = n1 - x_left

            y_left = left_items - x_left
            y_right = n2 - y_left

            if x_left > 0 and y_right > 0 and nums1[x_left - 1] > nums2[y_left]:
                r = x_left - 1
            elif y_left > 0 and x_right > 0 and nums2[y_left - 1] > nums1[x_left]:
                l = x_left + 1
            else:
                res = []
                if x_left:
                    res.append(nums1[x_left - 1])
                if y_left:
                    res.append(nums2[y_left - 1])
                res = max(res)

                if not (n1 + n2) % 2:
                    res_right = []
                    if x_right:
                        res_right.append(nums1[x_left])
                    if y_right:
                        res_right.append(nums2[y_left])
                    res = (res + min(res_right)) / 2.0
                
                return res
        
        return -1