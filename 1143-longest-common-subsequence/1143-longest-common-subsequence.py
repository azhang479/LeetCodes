class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        #dp[i][j] stores longest subsequence between text1 and text 2 starting from index i and index j
        #dp[i][j] = max(dp[i + 1][j], dp[i][j + 1]) Since its the maximum of removing a letter from either of those
        #If letters are equal, dp[i][j] = dp[i+1][j+1] + 1 since we can add a letter to the subsequence
        #Base cases are dp[len(text1)-1][j] and dp[i][len(text2)-1] = 0 or 1, if the last chars are equal then it is 1. else it is 0
        #We can just set all to 0 on creation

        dp = [[0 for _ in range(len(text2))] for _ in range(len(text1))]

        if text1[-1] == text2[-1]: dp[-1][-1] = 1
        #Base cases:
        for i in range(len(text1)-2, -1, -1):
            if text1[i] == text2[-1]:
                dp[i][-1] = 1
            else:
                dp[i][-1] = dp[i + 1][-1]

        for i in range(len(text2)-2, -1, -1):
            if text2[i] == text1[-1]:
                dp[-1][i] = 1
            else:
                dp[-1][i] = dp[-1][i+1]

        #We want to work backwards from the corner, filling up the table
        #For each starting length of i, we must check all starting length of j
        for i in range(len(text1)-2, -1, -1):
            for j in range(len(text2)-2, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] = dp[i+1][j+1] + 1
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])

        return dp[0][0]