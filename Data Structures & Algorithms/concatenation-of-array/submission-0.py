class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        a = []
        for j in range(2):
            for i in nums:
                a.append(i)
        return a