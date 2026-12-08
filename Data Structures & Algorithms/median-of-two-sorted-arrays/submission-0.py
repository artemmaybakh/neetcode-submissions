class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
    
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        start = 0
        end = len(nums1)
        half = (len(nums1) + len(nums2)) // 2
        mid_1 = (start + end) // 2
        mid_2 = half - mid_1
        
        left1 = nums1[mid_1 - 1] if mid_1 > 0 else float("-inf")
        left2 = nums2[mid_2 - 1] if mid_2 > 0 else float("-inf")
        right1 = nums1[mid_1] if mid_1 < len(nums1) else float("inf")
        right2 = nums2[mid_2] if mid_2 < len(nums2) else float("inf")
        
        while left1 > right2 or right1 <  left2:
            
            if left1 > right2:
                end = mid_1 - 1
                
            elif right1 < left2:
                start = mid_1 + 1   
                
            mid_1 = (start + end) // 2
            mid_2 = half - mid_1
            
            left1 = nums1[mid_1 - 1] if mid_1 > 0 else float("-inf")
            left2 = nums2[mid_2 - 1] if mid_2 > 0 else float("-inf")
            right1 = nums1[mid_1] if mid_1 < len(nums1) else float("inf")
            right2 = nums2[mid_2] if mid_2 < len(nums2) else float("inf")
            
        max_left = max(left1, left2)
        min_right = min(right1, right2)
            
            
        if (len(nums1) + len(nums2)) % 2 == 0:
            return (max_left + min_right) / 2
        return min_right