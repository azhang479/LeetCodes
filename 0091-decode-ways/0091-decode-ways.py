class Solution:
    def numDecodings(self, s: str) -> int:
        #0 only valid if previous number is a 1 or a 2 (removes a digit)
        #0 invalid otherwise
        #If 2 was the previous # and digit is 1-6, add previous 2 ways
        #If 1 was the previous # and digit is 1-9, add previous 2 ways
        #else, doesnt change

        if len(s) == 0:
            return 0

        ways = [0] * len(s)
        if s[0] == "0":
            return 0

        ways[0] = 1
        
        if len(s) == 1:
            return ways[0]

        if s[1] == "0":
            if (s[0] == "1" or s[0] == "2"):
                ways[1] = 1
            else:
                return 0
        elif s[1] >= "1" and s[1] <= "6":
            if s[0] == "2" or s[0] == "1":
                ways[1] = 2
            else:
                ways[1] = 1
        else:
            if s[0] == "1":
                ways[1] = 2
            else:
                ways[1] = 1


        for x in range(2, len(s)):
            print("loop")
            digit = s[x]
            if digit == "0":
                if (s[x-1] == "1" or s[x-1] == "2"):
                    ways[x] = ways[x-2]
                else:
                    return 0
            elif digit >= "1" and digit <= "6":
                if s[x-1] == "2" or s[x-1] == "1":
                    ways[x] = ways[x-1] + ways[x-2]
                else:
                    ways[x] = ways[x-1]
            else:
                if s[x-1] == "1":
                    ways[x] = ways[x-1] + ways[x-2]
                else:
                    ways[x] = ways[x-1]
        
        print(ways)
                
        
        return ways[len(s)-1]