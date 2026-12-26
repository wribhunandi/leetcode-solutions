class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        ans= []
        for num in nums:
            count = 0
            for j in range(len(nums)):
                if num>nums[j]:
                    count += 1
            ans.append(count)
        return ans
                


        