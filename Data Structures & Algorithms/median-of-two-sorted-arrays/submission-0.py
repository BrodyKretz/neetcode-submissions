class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):  # search the shorter list
            nums1, nums2 = nums2, nums1  #
        total = len(nums1) + len(nums2)  #
        half = total // 2  # size of the left half
        low, high = 0, len(nums1) - 1  # search positions
        l1, r1 = float("inf"), 0  # fake values so the loop starts
        l2, r2 = float("inf"), 0  #
        odd = total % 2 != 0  #

        while not (l1 <= r2 and l2 <= r1):  # added the colon
            m1 = (low + high) // 2  # cut in nums1
            m2 = half - m1 - 2  # cut in nums2 is forced
            l1 = nums1[m1] if m1 >= 0 else float("-inf")  # values beside the cuts
            r1 = nums1[m1 + 1] if m1 + 1 < len(nums1) else float("inf")  #
            l2 = nums2[m2] if m2 >= 0 else float("-inf")  #
            r2 = nums2[m2 + 1] if m2 + 1 < len(nums2) else float("inf")  #

            if l1 > r2:
                # nums1 gave too many  #
                high = m1 - 1  #
            if l2 > r1:
                # nums1 gave too few  #
                low = m1 + 1  #

        # median is findable
        if odd:  #
            return min(r1, r2)
        else:
            return (max(l1, l2) + min(r1, r2)) / 2