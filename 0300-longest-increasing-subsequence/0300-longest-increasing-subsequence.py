class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        #DP? 
        #dp[i] stores longest subsequence starting at i
        #We actually dont even need DP with this approach I think
        #we can just keep max counters


        #nevermind I think we need dp
        #dp[i] should store longest subsequence up to that point 
        #Check all values before it, find the largest that is still below our number, and stick itself in there
        #It will be dp[i] = dp[val] + 1 where val is the next highest number
        #Then our max is just max of the dp array

        if len(nums) == 0:
            return 0
        #Find next greatest element to replace with in tails or append
        #l will be the replacement index
        tails = []
        for i in range(len(nums)):
            if len(tails) == 0 or tails[-1] < nums[i]:
                tails.append(nums[i])
                continue

            l = 0
            r = len(tails) - 1
            while l < r:
                midpoint = (r - l) // 2 + l
                if tails[midpoint] == nums[i]:
                    l = midpoint
                    break
                if tails[midpoint] < nums[i]:
                    l = midpoint + 1
                elif tails[midpoint] > nums[i]:
                    r = midpoint


            tails[l] = nums[i]

        return len(tails)
                    


            

