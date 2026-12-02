class Solution:
    def canJump(self, nums: list[int]) -> bool:
        #DP approach I think?
        #start from the last index
        #move backwards index by index, checking those infront of it from 0 -> max jumps
        #if any is true, set to true. Else, set to false

        dp = [False for _ in range(len(nums))]
        dp[-1] = True
        for i in range(len(nums)-2, -1, -1):
            for check_num in range(nums[i] + 1):
                if i + check_num >= len(dp):
                    break
                if dp[i+check_num] == True:
                    dp[i] = True
                    break
        
        return dp[0]