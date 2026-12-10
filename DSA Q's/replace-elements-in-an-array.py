class Solution:
    def arrayChange(self, nums, operations):
        positions = {}

        for i in range(len(nums)):
            positions[nums[i]] = i

        for old, new in operations:
            index = positions[old]
            nums[index] = new

            del positions[old]
            positions[new] = index

        return nums
