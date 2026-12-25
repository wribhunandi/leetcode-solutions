class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
         seen = {}

         for index, number in enumerate(nums):
            needed = target - number
            if needed in seen:
                return [seen[needed], index]
            seen[number] = index