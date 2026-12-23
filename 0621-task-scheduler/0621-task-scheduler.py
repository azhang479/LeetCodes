class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        nums = [0] * 26

        for task in tasks:
            nums[ord(task) - ord("A")] += 1
        
        heapq.heapify_max(nums)
        perRun = n + 1
        x = [0] * perRun
        runs = 0
        y = 0
        while nums[0] != 0:
            print(nums)
            counter = 0
            for i in range(perRun):
                if not nums:
                    runs += perRun - 26
                    break
                y = heapq.heappop_max(nums)
                runs += 1
                x[i] = y - 1

            for i in range(perRun):
                heapq.heappush_max(nums, x[i])

        for i in x:
            if i < 0:
                runs -= 1

        return runs