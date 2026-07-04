class Solution(object):
    def wiggleMaxLength(self, nums):
        if len(nums) < 2:
            return len(nums)
        prevDiff = 0
        count = 1
        for i in range(1, len(nums)):
            currDiff = nums[i] - nums[i - 1]
            if (currDiff > 0 and prevDiff <= 0) or \
               (currDiff < 0 and prevDiff >= 0):
                count += 1
                prevDiff = currDiff

        return count
