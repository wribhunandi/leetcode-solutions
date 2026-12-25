class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        counter1 = 0
        counter2 = 0
        for i in nums:
            if i == 1:
                counter1 += 1
                if counter1>counter2:
                    counter2 = counter1
            else:
                counter1 = 0
        return counter2
        
        