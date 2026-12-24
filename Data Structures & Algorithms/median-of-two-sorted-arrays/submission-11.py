class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

         
        
        if len(nums1) > len(nums2):  
            nums1, nums2 = nums2, nums1 
        low, high, l1, l2, r1, r2 = 0, len(nums1) - 1, float("inf"), float("inf"), 0, 0

        while not (l1 <= r2 and l2 <= r1):  
            m1 = (low + high) // 2
            m2 = ((len(nums1) + len(nums2)) // 2 ) - m1 - 2  

            l1 = nums1[m1] if m1 >= 0 else float("-inf") 
            r1 = nums1[m1 + 1] if m1 + 1 < len(nums1) else float("inf")  
            l2 = nums2[m2] if m2 >= 0 else float("-inf")  
            r2 = nums2[m2 + 1] if m2 + 1 < len(nums2) else float("inf")  

            if l1 > r2:            
                high = m1 - 1  
            if l2 > r1:
                low = m1 + 1  

        if (len(nums1) + len(nums2)) % 2 != 0 :  
            return min(r1, r2)
        else:
            return (max(l1, l2) + min(r1, r2)) / 2