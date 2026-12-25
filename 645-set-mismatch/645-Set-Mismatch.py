class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        a={}
        for num in nums:
            if num in a:
                a[num] +=1
            else:
                a[num] =1
        duplicate = 0
        missing = 0

        for key, value in a.items():
            if value == 2:
                duplicate = key

        for num in range(1, len(nums) + 1):
            if num not in a:
                missing = num

        return [duplicate, missing]
            



        