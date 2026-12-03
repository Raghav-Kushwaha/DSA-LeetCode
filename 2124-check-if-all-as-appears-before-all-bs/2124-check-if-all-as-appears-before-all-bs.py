class Solution:
    def checkString(self, s: str) -> bool:
        ocb=False
        for i in s:
            if i=='b':
                ocb=True
            if ocb and i=='a':
                return False
        return True