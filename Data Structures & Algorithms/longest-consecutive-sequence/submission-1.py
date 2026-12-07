class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        # sort the values in array from small to big
        sorted_nums = sorted(nums)
        # track current longest cons seq
        current = 1
        # track best longest cons seq
        best = 1

        for i in range(1, len(sorted_nums)):
            x = sorted_nums[i] - sorted_nums[i - 1]
            if x == 0:
                continue
            elif x == 1:
                current += 1
            else:
                current = 1
            best = max(best, current)
        return best

