class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        #BFS starting from all pacific squares, then all atlantic squares, marking each on the way. 
        dp = [[[False, False] for _ in range(len(heights[0]))] for _ in range(len(heights))]

        searchDirections = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        pQueue = deque([])
        pVisited = set()
        aQueue = deque([])
        aVisited = set()
        #Enqueue all the pacific and atlantic row edges
        for r in range(len(dp)):
            pQueue.append([r, 0])
            pVisited.add((r, 0))
            dp[r][0][0] = True
            aQueue.append([r, len(dp[0])-1])
            aVisited.add((r, len(dp[0])-1))
            dp[r][-1][1] = True

        #Enqueue all column edges
        for c in range(1, len(dp[0])):
            pQueue.append([0, c])
            pVisited.add((0, c))
            dp[0][c][0] = True
            aQueue.append([len(dp)-1, c-1])
            aVisited.add((len(dp)-1, c-1))
            dp[-1][c-1][1] = True
        
        print(aVisited)
        #Do all the pacific edges first
        while pQueue:
            r, c = pQueue.popleft()
            pVisited.add((r,c))
            for x, y in searchDirections:
                curr_r = r + x
                curr_c = c + y
                #Out of bounds
                if curr_r == -1 or curr_c == -1 or curr_r >= len(dp) or curr_c >= len(dp[0]):
                    continue
                #already checked
                if (curr_r, curr_c) in pVisited:
                    continue
                #Water can flow from them into us
                if heights[curr_r][curr_c] >= heights[r][c]:
                    dp[curr_r][curr_c][0] = True
                    pQueue.append([curr_r, curr_c])

        #Do all the atlantic edges 
        while aQueue:
            r, c = aQueue.popleft()
            print(f"starting from {r}, {c}")
            aVisited.add((r,c))
            for x, y in searchDirections:
                curr_r = r + x
                curr_c = c + y
                print(f"searching {curr_r}, {curr_c}")
                #Out of bounds
                if curr_r == -1 or curr_c == -1 or curr_r >= len(dp) or curr_c >= len(dp[0]):
                    print("out of bounds")
                    continue
                #already checked
                if (curr_r, curr_c) in aVisited:
                    print("already visited")
                    continue
                #Water can flow from them into us
                if heights[curr_r][curr_c] >= heights[r][c]:
                    print(f"setting {curr_r}, {curr_c}")
                    dp[curr_r][curr_c][1] = True
                    aQueue.append([curr_r, curr_c])
        
        print(dp)
        ret = []
        for r in range(len(dp)):
            for c in range(len(dp[0])):
                if dp[r][c] == [True, True]:
                    ret.append([r,c])

        return ret
                
                


