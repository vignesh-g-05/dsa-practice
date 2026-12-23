class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        differences = dict[int, int]()
        for i in range(len(nums)):
            if nums[i] in differences:
                return [differences[nums[i]], i]
            differences[target - nums[i]] = i
        return []
