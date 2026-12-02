class Solution:
    def canJump(self, nums: list[int]) -> bool:
        #DP approach I think?
        #start from the last index
        #move backwards index by index, checking those infront of it from 0 -> max jumps
        #if any is true, set to true. Else, set to false

        #We just need to get to index i if index i is true
        #We check backwards in num. If any of them can reach index i, then we set new index i to that index. If not, then none of them will be able to reach the end. 
        #This works since we can jump UP TO x steps

        i = len(nums)-1
        for j in range(len(nums)-2, -1, -1):
            if j + nums[j] >= i:
                i = j
                
        return i == 0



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