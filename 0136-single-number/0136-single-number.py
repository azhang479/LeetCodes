class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        #We can continuously XOR numbers, if a number is XOR'd twice, it will cancel out in the returned number
        ret = 0
        for num in nums:
            ret ^= num

        return ret