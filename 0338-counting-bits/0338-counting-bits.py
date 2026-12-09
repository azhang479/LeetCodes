class Solution:
    def countBits(self, n: int) -> list[int]:
        if n == 0:
            return [0]
        if n == 1:
            return [0, 1]
        ret = [0, 1]
        for i in range(2, n + 1):
            appended = ret[i >> 1]
            if i % 2 != 0:
                appended += 1
            ret.append(appended)

        return ret