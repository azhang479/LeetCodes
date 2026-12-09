class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        #Since we know the numbers are 0...len and 1 number is missing, we can add up all the values and subtract what we know the total value should be if no numbers are missing, resulting in our number.
        total = len(nums)
        real = 0
        for i in range(len(nums)):
            real += nums[i]
            total += i

        return total - real
