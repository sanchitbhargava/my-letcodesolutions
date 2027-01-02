class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)

        diff = sum(nums) - n * (n + 1) // 2

        square_diff = sum(x * x for x in nums) - (n * (n + 1) * (2 * n + 1) // 6)

        duplicate = ( diff + square_diff // diff) // 2
        missing = duplicate - diff

        return [duplicate, missing]