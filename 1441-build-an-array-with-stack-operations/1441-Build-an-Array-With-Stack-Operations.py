class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ans = []
        j =0
        for i in range(1, n + 1):
            if j<len(target) and i == target[j]:
                ans.append("Push")
                j += 1
            else:
                ans.append("Push")
                ans.append("Pop")
            if j == len(target):
                break
        return ans



        