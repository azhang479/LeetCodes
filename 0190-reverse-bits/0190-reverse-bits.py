class Solution:
    def reverseBits(self, n: int) -> int:
        binary = f"{n:032b}"
        res = 0
        for i in range(len(binary)-1, -1, -1):
            res *= 2
            if binary[i] == '1':
                res += 1
        return res