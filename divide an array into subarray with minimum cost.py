class Solution:
    def minimumCost(self, nums):
        smallest = second = float('inf')

        for x in nums[1:]:
            if x < smallest:
                second = smallest
                smallest = x
            elif x < second:
                second = x

        return nums[0] + smallest + second
