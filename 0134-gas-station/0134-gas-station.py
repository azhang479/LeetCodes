class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        #What if we do that but search each element only once?

        #Have an array that stores delta (cost - gas)
        #This stores the amount of gas gained/lost after visiting our current station
        #If added up thats less than 0, impossible?
        #[-2, -2, -2, 3, 3] = 0 -> possible
        #We can keep a counter. If it is possible, then a solution exists and is unique. So, if we keep a running total counter and it reaches below 0, then any of those numbers cannot be the start as those will also reach below 0 at some point. We can reset at that point. We then return the first that does not reach 0 by the end of the array, if possible. If impossible we return -1.
        delta = []
        total = 0
        running = 0
        indx = 0
        for i in range(len(gas)):
            num = gas[i] - cost[i]
            delta.append(num)
            total += num
            running += num
            if running < 0:
                indx = i + 1
                running = 0
        #impossible
        if total < 0:
            return -1

        return indx

        #O(n^2) solution: start at every gas station, try and travel around
        for i in range(len(gas)):
            currGas = gas[i]
            curr = i
            while currGas >= 0:
                #travel to next gas station or run out of gas
                currGas -= cost[curr]
                if currGas < 0:
                    break

                #Move curr
                curr = (curr + 1) % len(gas)
                #Fill up at next station
                currGas += gas[curr]
                #Will be next time curr == i
                if curr == i:
                    return curr

        #never ended
        return -1
