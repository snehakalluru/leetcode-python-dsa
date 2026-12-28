class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        #value = ()
        #unique_nums1 = list(set(nums1))
        #unique_nums2 = list(set(nums2))
        #if value(unique_nums1 == unique_nums2):
            return list(set(nums1) & set(nums2))
        