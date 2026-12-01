class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n<10:
            return False
        for i in range (0,11):
            if n<10-i:
                return i%2==1
            n-=(10-i)
        return False
