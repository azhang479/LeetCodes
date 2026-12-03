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

        dp = [1]

        #For each value
        for i in range(1, len(nums)):
            currVal = nums[i]
            minVal = -float("inf")
            minIndx = -1
            maxFound = 0
            #Find where it goes in the array
            for j in range(i, -1, -1):
                if nums[j] == minVal and dp[j] > dp[minIndx]:
                    minIndx = j
                    maxFound = dp[j]
                elif nums[j] < currVal and nums[j] > minVal and dp[j] > maxFound:
                    minIndx = j
                    minVal = nums[j]
                    maxFound = dp[j]
            #lowest number so far, set to 1
            if minIndx == -1:
                dp.append(1)
            else:
                dp.append(dp[minIndx] + 1)
                
        print(dp)
        return max(dp)
            

